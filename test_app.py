import unittest
import json
from backend.app import create_app, db
from backend.models import User, QuizResult

class ExamSystemTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.config['TESTING'] = True
        self.app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
        self.client = self.app.test_client()
        
        self.app_context = self.app.app_context()
        self.app_context.push()
        
        db.create_all()
        # Create a default user
        if not User.query.get(1):
            user = User(id=1, username="Student", password="password")
            db.session.add(user)
            db.session.commit()

    def tearDown(self):
        db.session.remove()
        db.drop_all()
        self.app_context.pop()

    def test_get_questions(self):
        response = self.client.get('/api/questions?subject=Math&difficulty=Easy')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertTrue(len(data) > 0)
        self.assertIn('question_text', data[0])

    def test_submit_quiz(self):
        # First submit a quiz
        payload = {
            "subject": "Math",
            "score": 4,
            "total": 5
        }
        response = self.client.post('/api/submit', json=payload)
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['score'], 4)
        self.assertIn('feedback', data)

        # Check if dashboard reflects this
        response = self.client.get('/api/dashboard')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(len(data['stats']), 1)
        self.assertEqual(data['stats'][0]['score'], 4)

if __name__ == '__main__':
    unittest.main()
