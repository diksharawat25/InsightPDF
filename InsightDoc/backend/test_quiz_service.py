
from quiz_service import generate_quiz, evaluate_quiz

# Generate 5 questions from the uploaded PDF
quiz = generate_quiz(num_questions=5)

print("\n========== GENERATED QUIZ ==========")

for question in quiz["questions"]:

    print(f"\nQ{question['question_number']}. {question['question']}")

    for key, value in question["options"].items():
        print(f"{key}. {value}")


# Collect answers from the user
user_answers = {}

print("\n========== SUBMIT YOUR ANSWERS ==========")

for question in quiz["questions"]:

    number = str(question["question_number"])

    answer = input(
        f"Enter your answer for Q{number} (A/B/C/D): "
    )

    user_answers[number] = answer


# Evaluate answers
result = evaluate_quiz(quiz, user_answers)

print("\n========== QUIZ RESULT ==========")
print("Correct Answers:", result["correct_answers"])
print("Total Questions:", result["total_questions"])
print("Score:", result["score_out_of_10"], "/ 10")


print("\n========== ANSWER REVIEW ==========")

for item in result["results"]:

    print(f"\nQuestion {item['question_number']}")
    print("Your Answer:", item["selected_answer"])
    print("Correct Answer:", item["correct_answer"])
    print("Correct:", item["is_correct"])
    print("Explanation:", item["explanation"])
