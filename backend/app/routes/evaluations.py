import uuid
from datetime import date

from flask import Blueprint, jsonify, request
from flask_jwt_extended import get_jwt_identity, jwt_required

from app import db
from app.models.answer import Answer
from app.models.corrective_action import CorrectiveAction
from app.models.environment import Environment
from app.models.evaluation import Evaluation
from app.models.question import Question
from app.models.user import User
from app.routes.actions import create_action_event, serialize_action, validate_action_payload
from app.utils.permissions import roles_required


evaluations_bp = Blueprint('evaluations', __name__, url_prefix='/api/evaluations')


def _parse_date(value):
    if not value:
        return date.today()
    return date.fromisoformat(value)


def serialize_answer(answer):
    return {
        'id': answer.id,
        'questionId': answer.question_id,
        'score': answer.score,
        'observation': answer.observation,
    }


def serialize_evaluation(evaluation):
    corrective_actions = CorrectiveAction.query.filter_by(evaluation_id=evaluation.id).all()
    return {
        'id': evaluation.id,
        'environmentId': evaluation.environment_id,
        'inspectorId': evaluation.inspector_id,
        'date': evaluation.date.isoformat() if evaluation.date else None,
        'averageScore': evaluation.average_score or 0,
        'status': evaluation.status,
        'answers': [serialize_answer(answer) for answer in evaluation.answers],
        'correctiveActions': [
            serialize_action(action, include_events=True)
            for action in corrective_actions
        ],
    }


@evaluations_bp.route('/', methods=['GET'])
@jwt_required()
def list_evaluations():
    evaluations = Evaluation.query.order_by(Evaluation.date.desc()).all()
    return jsonify([serialize_evaluation(evaluation) for evaluation in evaluations]), 200


@evaluations_bp.route('/<evaluation_id>', methods=['GET'])
@jwt_required()
def get_evaluation(evaluation_id):
    evaluation = Evaluation.query.get(evaluation_id)
    if not evaluation:
        return jsonify({'error': 'Avaliação não encontrada'}), 404
    return jsonify(serialize_evaluation(evaluation)), 200


@evaluations_bp.route('/', methods=['POST'])
@jwt_required()
@roles_required('admin', 'manager', 'inspector')
def create_evaluation():
    data = request.get_json() or {}
    answers = data.get('answers', [])
    corrective_actions = data.get('correctiveActions', [])

    if not data.get('environmentId') or not isinstance(answers, list) or not answers:
        return jsonify({'error': 'Ambiente e respostas são obrigatórios'}), 400
    if not Environment.query.get(data['environmentId']):
        return jsonify({'error': 'Ambiente não encontrado'}), 404
    if data.get('inspectorId') and not User.query.get(data['inspectorId']):
        return jsonify({'error': 'Inspetor não encontrado'}), 404
    if not isinstance(corrective_actions, list):
        return jsonify({'error': 'correctiveActions deve ser uma lista'}), 400

    valid_answers = []
    answered_question_ids = set()
    score_by_question = {}
    for answer_data in answers:
        score = answer_data.get('score')
        question_id = answer_data.get('questionId')
        if question_id is None or score is None:
            return jsonify({'error': 'Cada resposta deve ter pergunta e nota'}), 400
        if not isinstance(score, int) or score < 0 or score > 5:
            return jsonify({'error': 'Nota deve estar entre 0 e 5'}), 400
        if not Question.query.get(question_id):
            return jsonify({'error': 'Pergunta não encontrada'}), 404
        valid_answers.append(answer_data)
        answered_question_ids.add(question_id)
        score_by_question[question_id] = score

    valid_actions = []
    for action_data in corrective_actions:
        action_payload = {
            **action_data,
            'environmentId': data['environmentId'],
        }
        validated, error = validate_action_payload(
            action_payload,
            require_deadline=True,
            require_question=True,
        )
        if error:
            body, status = error
            return jsonify(body), status
        if action_payload['questionId'] not in answered_question_ids:
            return jsonify({'error': 'Ação corretiva deve referenciar uma pergunta respondida'}), 400
        if score_by_question[action_payload['questionId']] > 3:
            return jsonify({'error': 'Ação corretiva permitida apenas para notas até 3'}), 400
        valid_actions.append((action_payload, validated))

    average_score = sum(answer['score'] for answer in valid_answers) / len(valid_answers)
    evaluation = Evaluation(
        id=str(uuid.uuid4()),
        environment_id=data['environmentId'],
        inspector_id=data.get('inspectorId') or get_jwt_identity(),
        date=_parse_date(data.get('date')),
        average_score=round(average_score, 2),
        status=data.get('status', 'completed'),
    )
    db.session.add(evaluation)
    db.session.flush()

    for answer_data in valid_answers:
        db.session.add(Answer(
            id=str(uuid.uuid4()),
            evaluation_id=evaluation.id,
            question_id=answer_data['questionId'],
            score=answer_data['score'],
            observation=answer_data.get('observation'),
        ))

    for action_data, validated in valid_actions:
        action = CorrectiveAction(
            id=str(uuid.uuid4()),
            environment_id=data['environmentId'],
            employee_id=action_data['employeeId'],
            evaluation_id=evaluation.id,
            question_id=action_data['questionId'],
            description=action_data['description'],
            deadline_type=action_data.get('deadlineType'),
            deadline_date=validated['deadline_date'],
            observation=action_data.get('observation'),
            proof_image_url=action_data.get('proofImageUrl'),
            status='open',
        )
        db.session.add(action)
        db.session.flush()
        create_action_event(
            action,
            'created',
            user_id=get_jwt_identity(),
            from_status=None,
            to_status='open',
            observation=action_data.get('observation'),
        )

    db.session.commit()
    return jsonify(serialize_evaluation(evaluation)), 201
