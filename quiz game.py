# quiz_game.py
import json
import random
from datetime import datetime

class QuizGame:
    def __init__(self):
        self.questions = []
        self.score = 0
        self.load_questions()
    
    def load_questions(self):
        """Load questions from file or create default"""
        try:
            with open('questions.json', 'r') as f:
                self.questions = json.load(f)
        except FileNotFoundError:
            # Default questions
            self.questions = [
                {
                    "question": "What is the capital of France?",
                    "options": ["London", "Berlin", "Paris", "Madrid"],
                    "answer": 2,
                    "category": "Geography"
                },
                {
                    "question": "Which programming language is known for data science?",
                    "options": ["Java", "C++", "Python", "JavaScript"],
                    "answer": 2,
                    "category": "Programming"
                },
                {
                    "question": "What is 2 + 2?",
                    "options": ["3", "4", "5", "6"],
                    "answer": 1,
                    "category": "Math"
                },
                {
                    "question": "Who painted the Mona Lisa?",
                    "options": ["Van Gogh", "Picasso", "Da Vinci", "Rembrandt"],
                    "answer": 2,
                    "category": "Art"
                },
                {
                    "question": "What is the largest ocean on Earth?",
                    "options": ["Atlantic", "Indian", "Arctic", "Pacific"],
                    "answer": 3,
                    "category": "Geography"
                }
            ]
            self.save_questions()
    
    def save_questions(self):
        """Save questions to file"""
        with open('questions.json', 'w') as f:
            json.dump(self.questions, f, indent=2)
    
    def add_question(self):
        """Add a new question to the quiz"""
        print("\n➕ Add New Question")
        question = input("Question: ")
        
        print("\nOptions:")
        options = []
        for i in range(4):
            option = input(f"Option {i+1}: ")
            options.append(option)
        
        answer = int(input("Correct option (1-4): ")) - 1
        
        category = input("Category: ")
        
        self.questions.append({
            "question": question,
            "options": options,
            "answer": answer,
            "category": category
        })
        
        self.save_questions()
        print("✅ Question added!")
    
    def take_quiz(self):
        """Take a quiz"""
        if not self.questions:
            print("No questions available!")
            return
        
        self.score = 0
        total = len(self.questions)
        
        # Shuffle questions
        quiz_questions = random.sample(self.questions, total)
        
        print(f"\n🎯 QUIZ START! (Total: {total} questions)")
        print("="*50)
        
        start_time = datetime.now()
        
        for i, q in enumerate(quiz_questions, 1):
            print(f"\nQuestion {i}/{total}")
            print(f"Category: {q['category']}")
            print(f"📝 {q['question']}")
            
            for j, option in enumerate(q['options'], 1):
                print(f"  {j}. {option}")
            
            try:
                answer = int(input("Your answer (1-4): ")) - 1
                
                if answer == q['answer']:
                    print("✅ Correct!")
                    self.score += 1
                else:
                    print(f"❌ Wrong! The correct answer was: {q['options'][q['answer']]}")
            except ValueError:
                print("❌ Invalid input! Moving to next question...")
        
        end_time = datetime.now()
        time_taken = (end_time - start_time).seconds
        
        # Show results
        percentage = (self.score / total) * 100
        print("\n" + "="*50)
        print("📊 QUIZ RESULTS")
        print("="*50)
        print(f"Score: {self.score}/{total} ({percentage:.1f}%)")
        print(f"Time taken: {time_taken} seconds")
        
        # Grade
        if percentage >= 90:
            print("🏆 Grade: A+ (Excellent!)")
        elif percentage >= 80:
            print("🎉 Grade: A (Very Good!)")
        elif percentage >= 70:
            print("👍 Grade: B (Good!)")
        elif percentage >= 60:
            print("📚 Grade: C (Fair)")
        else:
            print("💪 Keep practicing! You'll do better next time!")
        
        # Save score
        self.save_score(self.score, total, percentage)
    
    def save_score(self, score, total, percentage):
        """Save quiz score to history"""
        try:
            with open('scores.json', 'r') as f:
                scores = json.load(f)
        except FileNotFoundError:
            scores = []
        
        scores.append({
            "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "score": score,
            "total": total,
            "percentage": percentage
        })
        
        with open('scores.json', 'w') as f:
            json.dump(scores[-10:], f, indent=2)  # Keep last 10 scores
    
    def view_history(self):
        """View quiz history"""
        try:
            with open('scores.json', 'r') as f:
                scores = json.load(f)
            
            if not scores:
                print("No quiz history found!")
                return
            
            print("\n📜 QUIZ HISTORY")
            print("="*50)
            for i, score in enumerate(scores, 1):
                print(f"{i}. {score['date']} - Score: {score['score']}/{score['total']} ({score['percentage']:.1f}%)")
        except FileNotFoundError:
            print("No quiz history found!")

def main():
    quiz = QuizGame()
    
    while True:
        print("\n🎯 QUIZ GAME")
        print("1. Take Quiz")
        print("2. Add Question")
        print("3. View Quiz History")
        print("4. Exit")
        
        choice = input("Choose (1-4): ")
        
        if choice == "1":
            quiz.take_quiz()
        elif choice == "2":
            quiz.add_question()
        elif choice == "3":
            quiz.view_history()
        elif choice == "4":
            print("Thanks for playing! 👋")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()