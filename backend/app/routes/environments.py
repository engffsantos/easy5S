import uuid

from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required

from app import db
from app.models.environment import Environment
from app.models.environment_employee import EnvironmentEmployee
from app.models.user import User
from app.utils.permissions import roles_required


environments_bp = Blueprint('environments', __name__, url_prefix='/api/environments')


def serialize_environment(environment):
    return {
        'id': environment.id,
        'name': environment.name,
        'description': environment.description,
        'block': environment.block,
        'type': environment.type,
        'status': environment.status,
        'isActive': environment.status == 'active',
        'responsibleIds': [ee.employee_id for ee in environment.responsible_employees],
    }


@environments_bp.route('/', methods=['GET'])
@jwt_required()
def list_environments():
    environments = Environment.query.order_by(Environment.name.asc()).all()
    return jsonify([serialize_environment(environment) for environment in environments]), 200


@environments_bp.route('/', methods=['POST'])
@jwt_required()
@roles_required('admin', 'manager')
def create_environment_route():
    data = request.get_json() or {}
    required_fields = ['name', 'type', 'block', 'description']
    if not all(data.get(field) for field in required_fields):
        return jsonify({'error': 'Campos obrigatórios ausentes'}), 400

    responsible_ids = data.get('responsibleIds', [])
    if not isinstance(responsible_ids, list):
        return jsonify({'error': 'responsibleIds deve ser uma lista'}), 400

    try:
        environment = Environment(
            id=str(uuid.uuid4()),
            name=data['name'],
            type=data['type'],
            block=data['block'],
            description=data['description'],
            status=data.get('status', 'active'),
        )
        db.session.add(environment)
        db.session.flush()

        for employee_id in responsible_ids:
            user = User.query.get(str(employee_id))
            if user:
                db.session.add(EnvironmentEmployee(
                    id=str(uuid.uuid4()),
                    environment_id=environment.id,
                    employee_id=user.id,
                ))

        db.session.commit()
        return jsonify(serialize_environment(environment)), 201
    except Exception:
        db.session.rollback()
        return jsonify({'error': 'Erro ao criar ambiente'}), 500


@environments_bp.route('/<environment_id>', methods=['PUT'])
@jwt_required()
@roles_required('admin', 'manager')
def update_environment_route(environment_id):
    data = request.get_json() or {}
    environment = Environment.query.get(environment_id)

    if not environment:
        return jsonify({'error': 'Ambiente não encontrado'}), 404

    environment.name = data.get('name', environment.name)
    environment.type = data.get('type', environment.type)
    environment.block = data.get('block', environment.block)
    environment.description = data.get('description', environment.description)
    environment.status = data.get('status', environment.status)

    if 'responsibleIds' in data:
        if not isinstance(data['responsibleIds'], list):
            return jsonify({'error': 'responsibleIds deve ser uma lista'}), 400
        EnvironmentEmployee.query.filter_by(environment_id=environment.id).delete()
        for employee_id in data['responsibleIds']:
            user = User.query.get(str(employee_id))
            if user:
                db.session.add(EnvironmentEmployee(
                    id=str(uuid.uuid4()),
                    environment_id=environment.id,
                    employee_id=user.id,
                ))

    db.session.commit()
    return jsonify(serialize_environment(environment)), 200


@environments_bp.route('/<environment_id>', methods=['DELETE'])
@jwt_required()
@roles_required('admin', 'manager')
def delete_environment_route(environment_id):
    environment = Environment.query.get(environment_id)
    if not environment:
        return jsonify({'error': 'Ambiente não encontrado'}), 404

    environment.status = 'inactive'
    db.session.commit()
    return jsonify({'message': 'Ambiente inativado com sucesso'}), 200
