from flask import Blueprint, request, jsonify
from models import db, User, QuizResult
from ai_service import AIService

api = Blueprint('api', __name__)

# Mock user ID for now (no full auth implemented yet)
DEFAULT_USER_ID = 1

@api.route('/questions', methods=['GET'])
def get_questions():
    subject = request.args.get('subject', 'General')
    difficulty = request.args.get('difficulty', 'Medium')

    questions = AIService.generate_questions(subject, difficulty)
    return jsonify(questions)

@api.route('/submit', methods=['POST'])
def submit_quiz():
    data = request.json
    subject = data.get('subject')
    score = data.get('score')
    total = data.get('total')
    accuracy = (score / total) * 100 if total > 0 else 0
    
    # Ensure default user exists
    user = User.query.get(DEFAULT_USER_ID)
    if not user:
        user = User(id=DEFAULT_USER_ID, username="Student", password="password")
        db.session.add(user)
        db.session.commit()
    
    result = QuizResult(
        user_id=DEFAULT_USER_ID,
        subject=subject,
        score=score,
        total_questions=total,
        accuracy=accuracy
    )
    db.session.add(result)
    db.session.commit()
    
    feedback = AIService.analyze_performance([result])
    
    return jsonify({
        "message": "Quiz submitted successfully",
        "feedback": feedback,
        "score": score,
        "accuracy": accuracy
    })

@api.route('/dashboard', methods=['GET'])
def get_dashboard_data():
    user = User.query.get(DEFAULT_USER_ID)
    if not user:
        return jsonify({"stats": [], "ai_analysis": "No data yet."})

    results = QuizResult.query.filter_by(user_id=DEFAULT_USER_ID).all()
    
    stats = [{
        "subject": r.subject,
        "score": r.score,
        "total": r.total_questions,
        "accuracy": r.accuracy,
        "date": r.timestamp.strftime("%Y-%m-%d %H:%M")
    } for r in results]
    
    ai_analysis = AIService.analyze_performance(results)
    
    return jsonify({
        "stats": stats,
        "ai_analysis": ai_analysis
    })
