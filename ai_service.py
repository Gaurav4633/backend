import random

# Mock AI Service
class AIService:
    @staticmethod
    def generate_questions(subject, difficulty, count=5):
        """
        Simulates AI generation of questions.
        In a real scenario, this would call an LLM API.
        """
        questions = []
        for i in range(count):
            q_id = i + 1
            if subject.lower() == "math":
                num1 = random.randint(1, 10 * (1 if difficulty == "Easy" else 2 if difficulty == "Medium" else 5))
                num2 = random.randint(1, 10 * (1 if difficulty == "Easy" else 2 if difficulty == "Medium" else 5))
                op = random.choice(['+', '-', '*'])
                question_text = f"What is {num1} {op} {num2}?"
                correct = str(eval(f"{num1} {op} {num2}"))
                # Generate mock wrong options
                options = {correct}
                while len(options) < 4:
                    options.add(str(int(correct) + random.randint(-5, 5)))
                
                questions.append({
                    "id": q_id,
                    "question_text": question_text,
                    "options": list(options),
                    "correct_answer": correct,
                    "explanation": f"The result of {num1} {op} {num2} is {correct}."
                })
            elif subject.lower() == "science":
                # Mock generic science questions
                topics = ["Photosynthesis", "Gravity", "Atoms", "Cells", "Energy"]
                topic = random.choice(topics)
                question_text = f"Question about {topic} ({difficulty} level)?"
                correct = "Correct Answer"
                options = ["Wrong A", "Correct Answer", "Wrong B", "Wrong C"]
                random.shuffle(options)
                questions.append({
                    "id": q_id,
                    "question_text": question_text,
                    "options": options,
                    "correct_answer": correct,
                    "explanation": f"Explanation for {topic} question."
                })
            else:
                 # Default mock
                question_text = f"This is a {difficulty} question about {subject}."
                correct = "Option A"
                options = ["Option A", "Option B", "Option C", "Option D"]
                questions.append({
                    "id": q_id,
                    "question_text": question_text,
                    "options": options,
                    "correct_answer": correct,
                    "explanation": "Default explanation."
                })
        
        return questions

    @staticmethod
    def analyze_performance(results):
        """
        Simulate AI analysis of user performance.
        """
        if not results:
            return "No data to analyze yet."
        
        avg_score = sum([r.accuracy for r in results]) / len(results)
        if avg_score > 80:
            return "Excellent performance! Keep it up. Try harder levels."
        elif avg_score > 50:
            return "Good job. Review your weak areas to improve."
        else:
            return "You need more practice. Focus on the basics."
