import uuid
from datetime import date

from flask import Blueprint, jsonify, request
from flask_jwt_extended import get_jwt_identity, jwt_required

from app import db
from app.models.answer import Answer
from app.models.evaluation import Evaluation
from app.models.question import Question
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
    return {
        'id': evaluation.id,
        'environmentId': evaluation.environment_id,
        'inspectorId': evaluation.inspector_id,
        'date': evaluation.date.isoformat() if evaluation.date else None,
        'averageScore': evaluation.average_score or 0,
        'status': evaluation.status,
        'answers': [serialize_answer(answer) for answer in evaluation.answers],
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

    if not data.get('environmentId') or not isinstance(answers, list) or not answers:
        return jsonify({'error': 'Ambiente e respostas são obrigatórios'}), 400

    valid_answers = []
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

    db.session.commit()
    return jsonify(serialize_evaluation(evaluation)), 201
