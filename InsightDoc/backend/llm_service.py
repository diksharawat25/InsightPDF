
from groq import Groq
from config import get_groq_api_key

client = Groq(
    api_key=get_groq_api_key()
)

def generate_response(context, question):

    if not context.strip():
        return "No relevant information found in the uploaded PDF."

    if not question.strip():
        raise ValueError("Question cannot be empty.")

    system_prompt = """
    You are an intelligent PDF assistant.

    Answer the user's question using ONLY the
    information provided in the context.

    Instructions:
    1. Do not use outside knowledge.
    2. Do not make up facts or information.
    3. If the answer is not available in the context,
       clearly say that the information is not available
       in the uploaded PDF.
    4. Give clear, accurate and easy-to-understand answers.
    """

    user_prompt = f"""
    Context from the uploaded PDF:

    {context}

    User Question:

    {question}

    Answer based only on the given context.
    """


    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        temperature=0.3,
        max_completion_tokens=4096,
        reasoning_effort="low",
        include_reasoning=False
    )

    choice = response.choices[0]

    if choice.finish_reason == "length":
        raise ValueError(
            "LLM response reached token limit. "
            "Try reducing the input or increasing max_completion_tokens."
        )

    content = choice.message.content

    if not content:
        raise ValueError("Groq returned empty content.")

    return content

