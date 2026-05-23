import uuid
from datetime import date

from flask import Blueprint, jsonify, request
from flask_jwt_extended import get_jwt_identity, jwt_required

from app import db
from app.models.corrective_action import CorrectiveAction
from app.models.environment import Environment
from app.models.user import User
from app.utils.permissions import roles_required


actions_bp = Blueprint('actions', __name__, url_prefix='/api/actions')


def _parse_date(value):
    if not value:
        return None
    return date.fromisoformat(value)


def serialize_action(action):
    environment = Environment.query.get(action.environment_id) if action.environment_id else None
    responsible = User.query.get(action.employee_id) if action.employee_id else None

    return {
        'id': action.id,
        'description': action.description,
        'environmentId': action.environment_id,
        'employeeId': action.employee_id,
        'evaluationId': action.evaluation_id,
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
    required_fields = ['environmentId', 'employeeId', 'description']
    if not all(data.get(field) for field in required_fields):
        return jsonify({'error': 'Campos obrigatórios ausentes'}), 400

    action = CorrectiveAction(
        id=str(uuid.uuid4()),
        environment_id=data['environmentId'],
        employee_id=data['employeeId'],
        evaluation_id=data.get('evaluationId'),
        description=data['description'],
        deadline_type=data.get('deadlineType'),
        deadline_date=_parse_date(data.get('deadlineDate')),
        observation=data.get('observation'),
        proof_image_url=data.get('proofImageUrl'),
        status=data.get('status', 'open'),
    )
    db.session.add(action)
    db.session.commit()
    return jsonify(serialize_action(action)), 201


@actions_bp.route('/<action_id>', methods=['PUT'])
@jwt_required()
def update_action(action_id):
    action = CorrectiveAction.query.get(action_id)
    if not action:
        return jsonify({'error': 'Ação corretiva não encontrada'}), 404

    current_user = User.query.get(get_jwt_identity())
    if not current_user:
        return jsonify({'error': 'Usuário não encontrado'}), 404

    allowed_admin_update = current_user.role in {'admin', 'manager', 'inspector'}
    allowed_responsible_update = current_user.role == 'responsible' and action.employee_id == current_user.id
    if not allowed_admin_update and not allowed_responsible_update:
        return jsonify({'error': 'Permissão negada'}), 403

    data = request.get_json() or {}
    if allowed_admin_update:
        action.description = data.get('description', action.description)
        action.environment_id = data.get('environmentId', action.environment_id)
        action.employee_id = data.get('employeeId', action.employee_id)
        action.evaluation_id = data.get('evaluationId', action.evaluation_id)
        action.deadline_type = data.get('deadlineType', action.deadline_type)
        if 'deadlineDate' in data:
            action.deadline_date = _parse_date(data.get('deadlineDate'))

    action.observation = data.get('observation', action.observation)
    action.proof_image_url = data.get('proofImageUrl', action.proof_image_url)
    action.status = data.get('status', 'answered' if allowed_responsible_update else action.status)

    db.session.commit()
    return jsonify(serialize_action(action)), 200


@actions_bp.route('/<action_id>/respond', methods=['POST'])
@jwt_required()
@roles_required('responsible', 'admin', 'manager', 'inspector')
def respond_action(action_id):
    action = CorrectiveAction.query.get(action_id)
    if not action:
        return jsonify({'error': 'Ação corretiva não encontrada'}), 404

    data = request.form if request.form else (request.get_json() or {})
    action.observation = data.get('observation', action.observation)
    action.proof_image_url = data.get('proofImageUrl', action.proof_image_url)
    action.status = 'answered'
    db.session.commit()
    return jsonify(serialize_action(action)), 200
