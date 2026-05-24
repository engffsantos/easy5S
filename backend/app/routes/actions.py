import uuid
from datetime import date, datetime

from flask import Blueprint, jsonify, request
from flask_jwt_extended import get_jwt_identity, jwt_required

from app import db
from app.models.corrective_action import CorrectiveAction, CorrectiveActionEvent
from app.models.environment import Environment
from app.models.evaluation import Evaluation
from app.models.question import Question
from app.models.user import User
from app.utils.permissions import roles_required


actions_bp = Blueprint('actions', __name__, url_prefix='/api/actions')

VALID_DEADLINE_TYPES = {'short', 'medium', 'long'}
REVIEW_ROLES = {'admin', 'manager', 'inspector'}
RESPONDABLE_STATUSES = {'open', 'in_progress', 'rejected'}
TRANSITIONS = {
    'approved': {'answered'},
    'rejected': {'answered'},
    'in_progress': {'rejected'},
}


def _parse_date(value):
    if not value:
        return None
    return date.fromisoformat(value)


def create_action_event(action, event_type, user_id=None, from_status=None, to_status=None, observation=None):
    event = CorrectiveActionEvent(
        id=str(uuid.uuid4()),
        action_id=action.id,
        user_id=user_id,
        event_type=event_type,
        from_status=from_status,
        to_status=to_status,
        observation=observation,
    )
    db.session.add(event)
    return event


def serialize_event(event):
    return {
        'id': event.id,
        'actionId': event.action_id,
        'userId': event.user_id,
        'eventType': event.event_type,
        'fromStatus': event.from_status,
        'toStatus': event.to_status,
        'observation': event.observation,
        'createdAt': event.created_at.isoformat() if event.created_at else None,
    }


def serialize_action(action, include_events=True):
    environment = Environment.query.get(action.environment_id) if action.environment_id else None
    responsible = User.query.get(action.employee_id) if action.employee_id else None

    result = {
        'id': action.id,
        'description': action.description,
        'environmentId': action.environment_id,
        'employeeId': action.employee_id,
        'evaluationId': action.evaluation_id,
        'questionId': action.question_id,
        'deadlineType': action.deadline_type,
        'deadlineDate': action.deadline_date.isoformat() if action.deadline_date else None,
        'deadline': action.deadline_date.isoformat() if action.deadline_date else None,
        'observation': action.observation,
        'originalObservation': action.description,
        'proofImageUrl': action.proof_image_url,
        'status': action.status,
        'environment': {
            'id': environment.id,
            'name': environment.name,
        } if environment else None,
        'responsible': {
            'id': responsible.id,
            'name': responsible.name,
        } if responsible else None,
    }
    if include_events:
        result['events'] = [
            serialize_event(event)
            for event in sorted(action.events, key=lambda item: item.created_at or datetime.min)
        ]
    return result


def validate_action_payload(data, require_deadline=False, require_question=False):
    required_fields = ['environmentId', 'employeeId', 'description']
    if require_deadline:
        required_fields.extend(['deadlineType', 'deadlineDate'])
    if require_question:
        required_fields.append('questionId')

    if not all(data.get(field) for field in required_fields):
        return None, ({'error': 'Campos obrigatórios ausentes'}, 400)

    environment = Environment.query.get(data['environmentId'])
    if not environment:
        return None, ({'error': 'Ambiente não encontrado'}, 404)

    employee = User.query.get(data['employeeId'])
    if not employee:
        return None, ({'error': 'Responsável não encontrado'}, 404)

    evaluation_id = data.get('evaluationId')
    if evaluation_id and not Evaluation.query.get(evaluation_id):
        return None, ({'error': 'Avaliação não encontrada'}, 404)

    question_id = data.get('questionId')
    if question_id and not Question.query.get(question_id):
        return None, ({'error': 'Pergunta não encontrada'}, 404)

    deadline_type = data.get('deadlineType')
    if deadline_type and deadline_type not in VALID_DEADLINE_TYPES:
        return None, ({'error': 'Tipo de prazo inválido'}, 400)

    try:
        deadline_date = _parse_date(data.get('deadlineDate'))
    except ValueError:
        return None, ({'error': 'Data limite inválida'}, 400)

    return {
        'environment': environment,
        'employee': employee,
        'deadline_date': deadline_date,
    }, None


def get_current_user():
    user = User.query.get(get_jwt_identity())
    if not user:
        return None, (jsonify({'error': 'Usuário não encontrado'}), 404)
    return user, None


def can_review(user):
    return user.role in REVIEW_ROLES


def ensure_can_respond(action, user):
    if can_review(user):
        return None
    if user.role == 'responsible' and action.employee_id == user.id:
        return None
    return jsonify({'error': 'Permissão negada'}), 403


@actions_bp.route('/', methods=['GET'])
@jwt_required()
def list_actions():
    actions = CorrectiveAction.query.order_by(CorrectiveAction.deadline_date.asc()).all()
    return jsonify([serialize_action(action) for action in actions]), 200


@actions_bp.route('/', methods=['POST'])
@jwt_required()
@roles_required('admin', 'manager', 'inspector')
def create_action():
    data = request.get_json() or {}
    validated, error = validate_action_payload(data)
    if error:
        body, status = error
        return jsonify(body), status

    action = CorrectiveAction(
        id=str(uuid.uuid4()),
        environment_id=data['environmentId'],
        employee_id=data['employeeId'],
        evaluation_id=data.get('evaluationId'),
        question_id=data.get('questionId'),
        description=data['description'],
        deadline_type=data.get('deadlineType'),
        deadline_date=validated['deadline_date'],
        observation=data.get('observation'),
        proof_image_url=data.get('proofImageUrl'),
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
        observation=data.get('observation'),
    )
    db.session.commit()
    return jsonify(serialize_action(action)), 201


@actions_bp.route('/<action_id>', methods=['PUT'])
@jwt_required()
def update_action(action_id):
    action = CorrectiveAction.query.get(action_id)
    if not action:
        return jsonify({'error': 'Ação corretiva não encontrada'}), 404

    current_user, error = get_current_user()
    if error:
        return error

    permission_error = ensure_can_respond(action, current_user)
    if permission_error:
        return permission_error

    data = request.get_json() or {}
    if 'status' in data:
        return jsonify({'error': 'Use os endpoints especificos para alterar status'}), 400

    if can_review(current_user):
        action.description = data.get('description', action.description)
        action.environment_id = data.get('environmentId', action.environment_id)
        action.employee_id = data.get('employeeId', action.employee_id)
        action.evaluation_id = data.get('evaluationId', action.evaluation_id)
        action.question_id = data.get('questionId', action.question_id)
        action.deadline_type = data.get('deadlineType', action.deadline_type)
        if 'deadlineDate' in data:
            try:
                action.deadline_date = _parse_date(data.get('deadlineDate'))
            except ValueError:
                return jsonify({'error': 'Data limite inválida'}), 400

    action.observation = data.get('observation', action.observation)
    action.proof_image_url = data.get('proofImageUrl', action.proof_image_url)

    db.session.commit()
    return jsonify(serialize_action(action)), 200


@actions_bp.route('/<action_id>/respond', methods=['POST'])
@jwt_required()
def respond_action(action_id):
    action = CorrectiveAction.query.get(action_id)
    if not action:
        return jsonify({'error': 'Ação corretiva não encontrada'}), 404

    current_user, error = get_current_user()
    if error:
        return error

    permission_error = ensure_can_respond(action, current_user)
    if permission_error:
        return permission_error
    if action.status not in RESPONDABLE_STATUSES:
        return jsonify({'error': 'Ação corretiva não pode ser respondida neste status'}), 409

    data = request.form if request.form else (request.get_json() or {})
    previous_status = action.status
    action.observation = data.get('observation', action.observation)
    action.proof_image_url = data.get('proofImageUrl', action.proof_image_url)
    action.status = 'answered'
    create_action_event(
        action,
        'answered',
        user_id=current_user.id,
        from_status=previous_status,
        to_status=action.status,
        observation=action.observation,
    )
    db.session.commit()
    return jsonify(serialize_action(action)), 200


def transition_action(action_id, target_status, event_type):
    action = CorrectiveAction.query.get(action_id)
    if not action:
        return jsonify({'error': 'Ação corretiva não encontrada'}), 404

    current_user, error = get_current_user()
    if error:
        return error

    if not can_review(current_user):
        return jsonify({'error': 'Permissão negada'}), 403
    if action.status not in TRANSITIONS[target_status]:
        return jsonify({'error': 'Transição de status inválida'}), 409

    data = request.get_json() or {}
    previous_status = action.status
    action.status = target_status
    if data.get('observation'):
        action.observation = data['observation']
    create_action_event(
        action,
        event_type,
        user_id=current_user.id,
        from_status=previous_status,
        to_status=target_status,
        observation=data.get('observation'),
    )
    db.session.commit()
    return jsonify(serialize_action(action)), 200


@actions_bp.route('/<action_id>/approve', methods=['POST'])
@jwt_required()
def approve_action(action_id):
    return transition_action(action_id, 'approved', 'approved')


@actions_bp.route('/<action_id>/reject', methods=['POST'])
@jwt_required()
def reject_action(action_id):
    return transition_action(action_id, 'rejected', 'rejected')


@actions_bp.route('/<action_id>/reopen', methods=['POST'])
@jwt_required()
def reopen_action(action_id):
    return transition_action(action_id, 'in_progress', 'reopened')
