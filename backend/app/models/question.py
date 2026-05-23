# backend/app/models/question.py
from app import db

class Question(db.Model):
    __tablename__ = 'questions'
    id = db.Column(db.String, primary_key=True)
    text = db.Column(db.Text, nullable=False)
    pillar = db.Column(db.String, nullable=False)
    environment_type = db.Column(db.String, nullable=True)
    block = db.Column(db.String, nullable=True)
    environment_id = db.Column(db.String, db.ForeignKey('environments.id'), nullable=True)
    is_active = db.Column(db.Boolean, nullable=False, default=True)
