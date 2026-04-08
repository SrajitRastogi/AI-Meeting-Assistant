from fastapi import APIRouter, UploadFile, File
from app.routes.upload import upload_transcript  # reuse your existing pipeline
import io

router = APIRouter()


def extract_text_from_pdf(file_bytes: bytes) -> str:
    # lightweight PDF extraction
    from PyPDF2 import PdfReader

    reader = PdfReader(io.BytesIO(file_bytes))
    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""
    return text


@router.post("/upload_file")
async def upload_file(file: UploadFile = File(...)):
    try:
        content = await file.read()

        if file.filename.endswith(".txt"):
            text = content.decode("utf-8")

        elif file.filename.endswith(".pdf"):
            text = extract_text_from_pdf(content)

        else:
            return {"error": "Only .txt and .pdf supported"}

        if not text.strip():
            return {"error": "Empty file"}

        # 🔥 Reuse your existing ingestion pipeline
        upload_transcript(text)

        return {"status": "File uploaded successfully"}

    except Exception as e:
        return {"error": str(e)}