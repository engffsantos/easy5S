import uuid

from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required

from app import db
from app.models.question import Question
from app.utils.permissions import roles_required


questions_bp = Blueprint('questions', __name__, url_prefix='/api/questions')

VALID_PILLARS = {'seiri', 'seiton', 'seiso', 'seiketsu', 'shitsuke'}


def serialize_question(question):
    return {
        'id': question.id,
        'text': question.text,
        'pillar': question.pillar,
        'environmentType': question.environment_type,
        'block': question.block,
        'environmentId': question.environment_id,
        'isActive': question.is_active,
    }


@questions_bp.route('/', methods=['GET'])
@jwt_required()
def list_questions():
    include_inactive = request.args.get('includeInactive') == 'true'
    query = Question.query
    if not include_inactive:
        query = query.filter_by(is_active=True)
    questions = query.order_by(Question.pillar.asc(), Question.text.asc()).all()
    return jsonify([serialize_question(question) for question in questions]), 200


@questions_bp.route('/', methods=['POST'])
@jwt_required()
@roles_required('admin', 'manager')
def create_question():
    data = request.get_json() or {}
    if not data.get('text') or not data.get('pillar'):
        return jsonify({'error': 'Campos obrigatórios ausentes'}), 400
    if data['pillar'] not in VALID_PILLARS:
        return jsonify({'error': 'Pilar inválido'}), 400

    question = Question(
        id=str(uuid.uuid4()),
        text=data['text'],
        pillar=data['pillar'],
        environment_type=data.get('environmentType'),
        block=data.get('block'),
        environment_id=data.get('environmentId'),
        is_active=data.get('isActive', True),
    )
    db.session.add(question)
    db.session.commit()
    return jsonify(serialize_question(question)), 201


@questions_bp.route('/<question_id>', methods=['PUT'])
@jwt_required()
@roles_required('admin', 'manager')
def update_question(question_id):
    question = Question.query.get(question_id)
    if not question:
        return jsonify({'error': 'Pergunta não encontrada'}), 404

    data = request.get_json() or {}
    if data.get('pillar') and data['pillar'] not in VALID_PILLARS:
        return jsonify({'error': 'Pilar inválido'}), 400

    question.text = data.get('text', question.text)
    question.pillar = data.get('pillar', question.pillar)
    question.environment_type = data.get('environmentType', question.environment_type)
    question.block = data.get('block', question.block)
    question.environment_id = data.get('environmentId', question.environment_id)
    question.is_active = data.get('isActive', question.is_active)

    db.session.commit()
    return jsonify(serialize_question(question)), 200


@questions_bp.route('/<question_id>', methods=['DELETE'])
@jwt_required()
@roles_required('admin', 'manager')
def delete_question(question_id):
    question = Question.query.get(question_id)
    if not question:
        return jsonify({'error': 'Pergunta não encontrada'}), 404

    question.is_active = False
    db.session.commit()
    return jsonify({'message': 'Pergunta desativada com sucesso'}), 200
