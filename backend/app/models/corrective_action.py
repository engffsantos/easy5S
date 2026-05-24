# backend/app/models/corrective_action.py
from app import db

class CorrectiveAction(db.Model):
    __tablename__ = 'corrective_actions'
    id = db.Column(db.String, primary_key=True)
    environment_id = db.Column(db.String, db.ForeignKey('environments.id'))
    employee_id = db.Column(db.String, db.ForeignKey('users.id'))
    evaluation_id = db.Column(db.String, db.ForeignKey('evaluations.id'), nullable=True)
    question_id = db.Column(db.String, db.ForeignKey('questions.id'), nullable=True)
    description = db.Column(db.Text)
    deadline_type = db.Column(db.String)
    deadline_date = db.Column(db.Date)
    observation = db.Column(db.Text)
    proof_image_url = db.Column(db.String)
    status = db.Column(db.String)

    events = db.relationship('CorrectiveActionEvent', back_populates='action', cascade='all, delete-orphan')


class CorrectiveActionEvent(db.Model):
    __tablename__ = 'corrective_action_events'
    id = db.Column(db.String, primary_key=True)
    action_id = db.Column(db.String, db.ForeignKey('corrective_actions.id'), nullable=False)
    user_id = db.Column(db.String, db.ForeignKey('users.id'), nullable=True)
    event_type = db.Column(db.String, nullable=False)
    from_status = db.Column(db.String, nullable=True)
    to_status = db.Column(db.String, nullable=True)
    observation = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, nullable=False, server_default=db.func.now())

    action = db.relationship('CorrectiveAction', back_populates='events')
