from datetime import date, timedelta

from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required

from app.models.answer import Answer
from app.models.environment import Environment
from app.models.evaluation import Evaluation
from app.models.question import Question


dashboard_bp = Blueprint('dashboard', __name__, url_prefix='/api/dashboard')


@dashboard_bp.route('/summary', methods=['GET'])
@jwt_required()
def dashboard_summary():
    environments = Environment.query.all()
    evaluations = Evaluation.query.all()
    thirty_days_ago = date.today() - timedelta(days=30)
    recent_evaluations = [
        evaluation for evaluation in evaluations
        if evaluation.date and evaluation.date >= thirty_days_ago
    ]

    scored_evaluations = [
        evaluation for evaluation in evaluations
        if evaluation.average_score is not None
    ]
    average_score = (
        sum(evaluation.average_score for evaluation in scored_evaluations) / len(scored_evaluations)
        if scored_evaluations else 0
    )

    environment_scores = []
    for environment in environments:
        env_evaluations = [
            evaluation for evaluation in scored_evaluations
            if evaluation.environment_id == environment.id
        ]
        score = (
            sum(evaluation.average_score for evaluation in env_evaluations) / len(env_evaluations)
            if env_evaluations else 0
        )
        environment_scores.append({
            'id': environment.id,
            'name': environment.name,
            'score': round(score, 2),
        })

    question_by_id = {question.id: question for question in Question.query.all()}
    pillar_totals = {}
    pillar_counts = {}
    for answer in Answer.query.all():
        question = question_by_id.get(answer.question_id)
        if not question or answer.score is None:
            continue
        pillar_totals[question.pillar] = pillar_totals.get(question.pillar, 0) + answer.score
        pillar_counts[question.pillar] = pillar_counts.get(question.pillar, 0) + 1

    pillar_scores = [
        {
            'pillar': pillar,
            'score': round(pillar_totals[pillar] / pillar_counts[pillar], 2),
        }
        for pillar in sorted(pillar_totals)
    ]

    return jsonify({
        'totalEnvironments': len(environments),
        'totalEvaluations': len(evaluations),
        'recentEvaluations': len(recent_evaluations),
        'averageScore': round(average_score, 2),
        'environmentScores': sorted(environment_scores, key=lambda item: item['score'], reverse=True),
        'pillarScores': pillar_scores,
    }), 200
