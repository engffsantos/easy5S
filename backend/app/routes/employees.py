import uuid

from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required
from werkzeug.security import generate_password_hash

from app import db
from app.models.user import User
from app.utils.permissions import roles_required


employees_bp = Blueprint('employees', __name__, url_prefix='/api/employees')

VALID_ROLES = {'admin', 'manager', 'inspector', 'responsible', 'student'}


def serialize_employee(user):
    return {
        'id': user.id,
        'fullName': user.name,
        'name': user.name,
        'email': user.email,
        'role': user.role,
    }


@employees_bp.route('/', methods=['GET'])
@jwt_required()
def list_employees():
    employees = User.query.order_by(User.name.asc()).all()
    return jsonify([serialize_employee(user) for user in employees]), 200


@employees_bp.route('/', methods=['POST'])
@jwt_required()
@roles_required('admin', 'manager')
def create_employee():
    data = request.get_json() or {}

    if not all(data.get(key) for key in ('fullName', 'email', 'password', 'role')):
        return jsonify({'error': 'Campos obrigatórios ausentes'}), 400

    if data['role'] not in VALID_ROLES:
        return jsonify({'error': 'Perfil inválido'}), 400

    existing_user = User.query.filter_by(email=data['email']).first()
    if existing_user:
        return jsonify({'error': 'Email já cadastrado'}), 409

    new_user = User(
        id=str(uuid.uuid4()),
        name=data['fullName'],
        email=data['email'],
        password=generate_password_hash(data['password']),
        role=data['role'],
    )

    db.session.add(new_user)
    db.session.commit()

    return jsonify(serialize_employee(new_user)), 201


@employees_bp.route('/<employee_id>', methods=['PUT'])
@jwt_required()
@roles_required('admin', 'manager')
def update_employee(employee_id):
    data = request.get_json() or {}
    user = User.query.get(employee_id)

    if not user:
        return jsonify({'error': 'Funcionário não encontrado'}), 404

    if data.get('role') and data['role'] not in VALID_ROLES:
        return jsonify({'error': 'Perfil inválido'}), 400

    email = data.get('email')
    if email and email != user.email and User.query.filter_by(email=email).first():
        return jsonify({'error': 'Email já cadastrado'}), 409

    user.name = data.get('fullName', data.get('name', user.name))
    user.email = email or user.email
    user.role = data.get('role', user.role)

    if data.get('password'):
        user.password = generate_password_hash(data['password'])

    db.session.commit()
    return jsonify(serialize_employee(user)), 200


@employees_bp.route('/<employee_id>', methods=['DELETE'])
@jwt_required()
@roles_required('admin', 'manager')
def delete_employee(employee_id):
    user = User.query.get(employee_id)
    if not user:
        return jsonify({'error': 'Funcionário não encontrado'}), 404

    db.session.delete(user)
    db.session.commit()
    return jsonify({'message': 'Funcionário excluído com sucesso'}), 200
