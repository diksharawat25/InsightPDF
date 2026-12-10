
from fastapi import FastAPI, UploadFile, File, HTTPException
from pathlib import Path

from pydantic import BaseModel,Field
from qa_service import answer_question

from generate_embeddings import process_pdf
from build_faiss_index import build_faiss_index

from summary_service import generate_pdf_summary
from uuid import uuid4

from quiz_service import generate_quiz, evaluate_quiz
from concept_service import extract_important_concepts

app = FastAPI(
    title="InsightDoc API",
    description="AI-powered PDF Assistant",
    version="1.0.0"
)


BASE_DIR = Path(__file__).resolve().parent
UPLOAD_DIR = BASE_DIR / "storage" / "uploads"
STORAGE_DIR = BASE_DIR / "storage"

quiz_sessions = {}

UPLOAD_DIR.mkdir(parents=True, exist_ok=True)


@app.get("/")
def home():
    return {
        "message": "Welcome to InsightDoc API",
        "status": "Running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "Healthy",
        "application": "InsightDoc"
    }


@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):


    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed."
        )

    content = await file.read()

    if not content.startswith(b"%PDF-"):
        raise HTTPException(
            status_code=400,
            detail="Invalid PDF file."
        )

    if len(content) > 20 * 1024 * 1024:
        raise HTTPException(
            status_code=400,
            detail="PDF size must be less than 20 MB."
        )

    file_path = UPLOAD_DIR / "current.pdf"
    file_path.write_bytes(content)

    try:

        for filename in [
            "embeddings.npy",
            "chunks.json",
            "faiss_index.index"
        ]:
            artifact = STORAGE_DIR / filename

            if artifact.exists():
                artifact.unlink()

        embedding_result = process_pdf(file_path)

        index_result = build_faiss_index()

        quiz_sessions.clear()

        return {
            "message": "PDF uploaded and processed successfully!",
            "filename": file.filename,
            "size_in_bytes": len(content),
            "processing": embedding_result,
            "faiss_index": index_result
        }

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=f"PDF processing failed: {str(error)}"
        )

class QuestionRequest(BaseModel):
    question: str

class QuizRequest(BaseModel):
    num_questions: int = Field(default=10, ge=1, le=20)


class QuizSubmission(BaseModel):
    quiz_id: str
    answers: dict[str, str]

@app.post("/ask")
def ask_question(request: QuestionRequest):

    try:

        index_path = STORAGE_DIR / "faiss_index.index"
        chunks_path = STORAGE_DIR / "chunks.json"

        if not index_path.exists() or not chunks_path.exists():
            raise HTTPException(
                status_code=400,
                detail="Please upload a PDF first."
            )

        result = answer_question(request.question)

        return {
            "message": "Answer generated successfully!",
            "result": result
        }

    except HTTPException:
        raise

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Question answering failed: {str(error)}"
        )


@app.post("/summary")
def generate_summary():

    try:
        chunks_path = STORAGE_DIR / "chunks.json"
        index_path = STORAGE_DIR / "faiss_index.index"

        if not chunks_path.exists() or not index_path.exists():
            raise HTTPException(
                status_code=400,
                detail="Please upload a PDF first."
            )

        result = generate_pdf_summary()

        return {
            "message": "PDF summary generated successfully!",
            "result": result
        }

    except HTTPException:
        raise

    except (ValueError, FileNotFoundError) as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Summary generation failed: {str(error)}"
        )


@app.post("/quiz/generate")
def create_quiz(request: QuizRequest):

    try:

        chunks_path = STORAGE_DIR / "chunks.json"
        index_path = STORAGE_DIR / "faiss_index.index"

        if not chunks_path.exists() or not index_path.exists():
            raise HTTPException(
                status_code=400,
                detail="Please upload a PDF first."
            )

        quiz = generate_quiz(request.num_questions)

        quiz_id = str(uuid4())

        quiz_sessions[quiz_id] = quiz

        return {
            "message": "Quiz generated successfully!",
            "quiz_id": quiz_id,
            "questions": quiz["questions"],
            "total_questions": quiz["total_questions"]
        }

    except HTTPException:
        raise

    except (ValueError, FileNotFoundError) as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Quiz generation failed: {str(error)}"
        )


@app.post("/quiz/submit")
def submit_quiz(request: QuizSubmission):

    quiz = quiz_sessions.get(request.quiz_id)

    if quiz is None:
        raise HTTPException(
            status_code=404,
            detail="Quiz not found or expired. Generate a new quiz."
        )

    try:
        result = evaluate_quiz(
            quiz,
            request.answers
        )

        del quiz_sessions[request.quiz_id]

        return {
            "message": "Quiz evaluated successfully!",
            "result": result
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

@app.post("/concepts/extract")
def extract_concepts():

    try:
        chunks_path = STORAGE_DIR / "chunks.json"
        index_path = STORAGE_DIR / "faiss_index.index"

        if not chunks_path.exists() or not index_path.exists():
            raise HTTPException(
                status_code=400,
                detail="Please upload a PDF first."
            )

        result = extract_important_concepts()

        return {
            "message": "Important concepts extracted successfully!",
            "result": result
        }

    except HTTPException:
        raise

    except (ValueError, FileNotFoundError) as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Concept extraction failed: {str(error)}"
        )
