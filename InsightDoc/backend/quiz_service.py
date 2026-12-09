
import json
import re
from pathlib import Path

from llm_service import generate_response

storage_dir = Path(__file__).parent / "storage"


def load_chunks():

    chunks_path = storage_dir / "chunks.json"

    if not chunks_path.is_file():
        raise FileNotFoundError(
            "chunks.json not found. Generate PDF embeddings first."
        )

    with open(chunks_path, "r", encoding="utf-8") as file:
        chunks = json.load(file)

    if not chunks:
        raise ValueError("No PDF content available for quiz generation.")

    return chunks


def prepare_context(chunks):

    context_parts = []

    for chunk in chunks:
        pages = ", ".join(
            str(page) for page in chunk["source_pages"]
        )

        context_parts.append(
            f"Source pages: {pages}\n{chunk['text']}"
        )

    return "\n\n".join(context_parts)


def create_study_notes(chunks, batch_size=3):

    if batch_size < 1:
        raise ValueError("Batch size must be at least 1.")

    study_notes = []

    for start in range(0, len(chunks), batch_size):

        batch = chunks[start:start + batch_size]
        context = prepare_context(batch)

        question = """
        Extract the important concepts, facts, definitions,
        processes, technologies and findings from this PDF content.

        Keep the information useful for creating a quiz.
        Use ONLY the given context.
        Do not add outside knowledge.
        Return concise study notes.
        """

        notes = generate_response(
            context=context,
            question=question
        )

        study_notes.append(notes)

    return "\n\n".join(study_notes)


def parse_quiz_response(response):

    response = response.strip()

    # Remove JSON code fences if the model returns them.
    response = re.sub(
        r"^```(?:json)?\s*|\s*```$",
        "",
        response,
        flags=re.IGNORECASE
    )

    try:
        return json.loads(response)

    except json.JSONDecodeError:
        # Try extracting the JSON object from extra text.
        start = response.find("{")
        end = response.rfind("}")

        if start == -1 or end == -1:
            raise ValueError("LLM did not return valid JSON.")

        try:
            return json.loads(response[start:end + 1])
        except json.JSONDecodeError as error:
            raise ValueError(
                "Could not parse quiz JSON response."
            ) from error


def validate_questions(questions, num_questions):

    if not isinstance(questions, list):
        raise ValueError("Quiz questions must be a list.")

    if len(questions) != num_questions:
        raise ValueError(
            f"Expected {num_questions} questions, "
            f"but received {len(questions)}."
        )

    for question in questions:

        if not isinstance(question, dict):
            raise ValueError("Invalid question format.")

        if not isinstance(question.get("question"), str):
            raise ValueError("Question text is missing.")

        options = question.get("options")

        if not isinstance(options, dict):
            raise ValueError("Question options are missing.")

        if set(options.keys()) != {"A", "B", "C", "D"}:
            raise ValueError("Each question must have options A, B, C and D.")

        if not all(
            isinstance(options[key], str) and options[key].strip()
            for key in ("A", "B", "C", "D")
        ):
            raise ValueError("All four options must contain text.")

        correct_answer = question.get("correct_answer")

        if correct_answer not in ("A", "B", "C", "D"):
            raise ValueError("Invalid correct answer.")

        if not isinstance(question.get("explanation"), str):
            raise ValueError("Question explanation is missing.")


def generate_quiz(num_questions=10):

    if not isinstance(num_questions, int) or isinstance(num_questions, bool):
        raise ValueError("Number of questions must be an integer.")

    if not 1 <= num_questions <= 20:
        raise ValueError("Question count must be between 1 and 20.")

    chunks = load_chunks()

    study_notes = create_study_notes(chunks)

    question_prompt = f"""
    Generate exactly {num_questions} multiple-choice questions
    using ONLY the study notes provided in the context.

    Requirements:
    1. Each question must have exactly four options: A, B, C and D.
    2. Only one option must be correct.
    3. Questions must test understanding of the PDF content.
    4. Do not use outside knowledge.
    5. Avoid duplicate or very similar questions.
    6. Include a short explanation for each correct answer.
    7. Do not create questions about information absent from the context.

    Return ONLY valid JSON in this exact structure:

    {{
        "questions": [
            {{
                "question": "Question text",
                "options": {{
                    "A": "Option A",
                    "B": "Option B",
                    "C": "Option C",
                    "D": "Option D"
                }},
                "correct_answer": "A",
                "explanation": "Reason why this option is correct."
            }}
        ]
    }}

    Generate exactly {num_questions} questions.
    """

    response = generate_response(
        context=study_notes,
        question=question_prompt
    )

    quiz_data = parse_quiz_response(response)

    questions = quiz_data.get("questions")

    validate_questions(questions, num_questions)

    # Keep correct answers separate from questions shown to the user.
    answer_key = []

    user_questions = []

    for index, question in enumerate(questions, start=1):

        user_questions.append({
            "question_number": index,
            "question": question["question"],
            "options": question["options"]
        })

        answer_key.append({
            "question_number": index,
            "correct_answer": question["correct_answer"],
            "explanation": question["explanation"]
        })

    return {
        "questions": user_questions,
        "answer_key": answer_key,
        "total_questions": len(user_questions)
    }


def evaluate_quiz(quiz, user_answers):

    if not isinstance(quiz, dict) or not isinstance(user_answers, dict):
        raise ValueError("Invalid quiz or answers format.")

    answer_key = quiz.get("answer_key", [])

    if not answer_key:
        raise ValueError("Quiz answer key is missing.")

    correct_count = 0
    results = []

    for item in answer_key:

        question_number = item["question_number"]
        correct_answer = item["correct_answer"]

        selected_answer = user_answers.get(str(question_number), "")
        
        if not isinstance(selected_answer, str):
            selected_answer = ""

        selected_answer = selected_answer.strip().upper()

        is_correct = selected_answer == correct_answer

        if is_correct:
            correct_count += 1

        results.append({
            "question_number": question_number,
            "selected_answer": selected_answer or None,
            "correct_answer": correct_answer,
            "is_correct": is_correct,
            "explanation": item["explanation"]
        })

    total_questions = len(answer_key)

    score = round(
        (correct_count / total_questions) * 10,
        2
    )

    return {
        "correct_answers": correct_count,
        "total_questions": total_questions,
        "score_out_of_10": score,
        "results": results
    }
