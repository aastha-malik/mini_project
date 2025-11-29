class Question:
    def __init__(self, text, options, correct_answer):
        self.text = text
        self.options = options
        self.correct_answer = correct_answer

    def is_correct(self, user_answer):
        return user_answer.lower() == self.correct_answer.lower()

class Quiz:
    def __init__(self, questions):
        self.questions = questions
        self.score = 0

    def start(self):
        for index, question in enumerate(self.questions, 1):
            print(f"\nQuestion {index}: {question.text}")
            for option in question.options:
                print(option)

            answer = input("Your answer: ")
            if question.is_correct(answer):
                print("✅ Correct!")
                self.score += 1
            else:
                print(f"❌ Wrong! The correct answer was: {question.correct_answer}")

        print(f"\n🎉 Quiz finished! Your final score: {self.score}/{len(self.questions)}")

if __name__ == "__main__":
    q1 = Question("What is the capital of France?", ["A) Berlin", "B) Paris", "C) Rome", "D) Madrid"], "B")
    q2 = Question("Which planet is known as the Red Planet?", ["A) Earth", "B) Venus", "C) Mars", "D) Jupiter"], "C")
    q3 = Question("What language are we coding in?", ["A) Java", "B) Python", "C) C++", "D) Ruby"], "B")

    questions = [q1, q2, q3]
    quiz = Quiz(questions)
    quiz.start()
