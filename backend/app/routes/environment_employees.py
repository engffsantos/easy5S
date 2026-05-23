import uuid

from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required

from app import db
from app.models.environment_employee import EnvironmentEmployee
from app.utils.permissions import roles_required


environment_employees_bp = Blueprint(
    'environment_employees',
    __name__,
    url_prefix='/api/environment_employees'
)


@environment_employees_bp.route('/', methods=['GET'])
@jwt_required()
def get_environment_employees():
    env_emps = EnvironmentEmployee.query.all()
    return jsonify([
        {
            'id': relation.id,
            'environmentId': relation.environment_id,
            'employeeId': relation.employee_id,
        }
        for relation in env_emps
    ]), 200


@environment_employees_bp.route('/', methods=['POST'])
@jwt_required()
@roles_required('admin', 'manager')
def create_environment_employees():
    data = request.get_json() or {}
    environment_id = data.get('environmentId')
    employee_ids = data.get('employeeIds', [])

    if not environment_id or not isinstance(employee_ids, list):
        return jsonify({'error': 'Dados inválidos'}), 400

    created = []
    for employee_id in employee_ids:
        existing = EnvironmentEmployee.query.filter_by(
            environment_id=environment_id,
            employee_id=employee_id,
        ).first()
        if existing:
            continue

        relation = EnvironmentEmployee(
            id=str(uuid.uuid4()),
            environment_id=environment_id,
            employee_id=employee_id,
        )
        db.session.add(relation)
        created.append(relation)

    db.session.commit()
    return jsonify({
        'message': 'Relacionamentos criados com sucesso',
        'created': len(created),
    }), 201
