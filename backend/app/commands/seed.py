import uuid

from flask import Blueprint
from werkzeug.security import generate_password_hash

from app import db
from app.models.environment import Environment
from app.models.environment_employee import EnvironmentEmployee
from app.models.question import Question
from app.models.user import User


seed_bp = Blueprint("seed", __name__)


USERS = [
    ("Administrador", "admin@example.com", "123", "admin"),
    ("Gestor", "manager@example.com", "123", "manager"),
    ("Inspetor", "inspetor@example.com", "123", "inspector"),
    ("Responsável", "responsavel@example.com", "123", "responsible"),
]

ENVIRONMENTS = [
    ("Laboratório de TI", "laboratory", "A", "Laboratório com computadores e bancadas"),
    ("Sala 101", "classroom", "A", "Sala de aula teórica"),
    ("Oficina Mecânica", "workshop", "B", "Área prática de oficina"),
]

QUESTIONS = [
    ("O ambiente possui apenas materiais necessários para a atividade?", "seiri"),
    ("Materiais e ferramentas estão identificados e em local definido?", "seiton"),
    ("Pisos, bancadas e equipamentos estão limpos?", "seiso"),
    ("Há padrões visuais e procedimentos disponíveis?", "seiketsu"),
    ("Os padrões 5S estão sendo seguidos pela equipe?", "shitsuke"),
]


def _get_or_create_user(name, email, password, role):
    user = User.query.filter_by(email=email).first()
    if user:
        return user

    user = User(
        id=str(uuid.uuid4()),
        name=name,
        email=email,
        password=generate_password_hash(password),
        role=role,
    )
    db.session.add(user)
    return user


def _get_or_create_environment(name, env_type, block, description):
    environment = Environment.query.filter_by(name=name, block=block).first()
    if environment:
        return environment

    environment = Environment(
        id=str(uuid.uuid4()),
        name=name,
        type=env_type,
        block=block,
        description=description,
        status="active",
    )
    db.session.add(environment)
    return environment


def _get_or_create_question(text, pillar):
    question = Question.query.filter_by(text=text, pillar=pillar).first()
    if question:
        return question

    question = Question(
        id=str(uuid.uuid4()),
        text=text,
        pillar=pillar,
        is_active=True,
    )
    db.session.add(question)
    return question


def register_seed_commands(app):
    @app.cli.group("seed")
    def seed_group():
        """Comandos de seed do Easy5S."""

    @seed_group.command("init")
    def seed_init():
        users = [_get_or_create_user(*user_data) for user_data in USERS]
        environments = [_get_or_create_environment(*env_data) for env_data in ENVIRONMENTS]

        responsible = next(user for user in users if user.role == "responsible")
        for environment in environments:
            db.session.flush()
            existing_relation = EnvironmentEmployee.query.filter_by(
                environment_id=environment.id,
                employee_id=responsible.id,
            ).first()
            if not existing_relation:
                db.session.add(EnvironmentEmployee(
                    id=str(uuid.uuid4()),
                    environment_id=environment.id,
                    employee_id=responsible.id,
                ))

        for question_data in QUESTIONS:
            _get_or_create_question(*question_data)

        db.session.commit()
        print("Seed inicial aplicado com sucesso.")
