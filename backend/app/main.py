import uuid
import traceback
import pymupdf
from fastapi import FastAPI, File, HTTPException, UploadFile

from backend.app.services.contract_extractor import contract_extractor
from backend.app.services.risk_analyzer import risk_analyzer

app = FastAPI(
    title="ClauseIQ API",
    version="0.1.0",
)


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/contracts/analyze")
async def analyze_contract(file: UploadFile = File(...)):

    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported.",
        )

    pdf_bytes = await file.read()

    if not pdf_bytes:
        raise HTTPException(
            status_code=400,
            detail="Uploaded file is empty.",
        )

    try:
        pdf_document = pymupdf.open(
            stream=pdf_bytes,
            filetype="pdf",
        )

        pages = []

        for page_number, page in enumerate(pdf_document, start=1):
            pages.append(
                {
                    "page_number": page_number,
                    "text": page.get_text(),
                }
            )

        pdf_document.close()

    except Exception as e:
        traceback.print_exc()

        raise HTTPException(
            status_code=500,
            detail=f"Contract analysis failed: {str(e)}",
        )

    if not any(page["text"].strip() for page in pages):
        raise HTTPException(
            status_code=400,
            detail="No readable text found in this PDF.",
        )

    document_id = str(uuid.uuid4())

    try:
        result = contract_extractor.extract(
            document_id=document_id,
            document_name=file.filename,
            pages=pages,
        )

        return result.model_dump(mode="json")

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Contract analysis failed: {str(e)}",
        )


@app.post("/contracts/analyze-risks")
async def analyze_contract_risks(file: UploadFile = File(...)):

    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported.",
        )

    pdf_bytes = await file.read()

    if not pdf_bytes:
        raise HTTPException(
            status_code=400,
            detail="Uploaded file is empty.",
        )

    try:
        pdf_document = pymupdf.open(
            stream=pdf_bytes,
            filetype="pdf",
        )

        pages = []

        for page_number, page in enumerate(pdf_document, start=1):
            pages.append(
                {
                    "page_number": page_number,
                    "text": page.get_text(),
                }
            )

        pdf_document.close()

    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Unable to read the uploaded PDF.",
        )

    if not any(page["text"].strip() for page in pages):
        raise HTTPException(
            status_code=400,
            detail="No readable text found in this PDF.",
        )

    document_id = str(uuid.uuid4())

    try:
        result = risk_analyzer.analyze(
            document_id=document_id,
            pages=pages,
        )

        return result.model_dump(mode="json")

    except Exception as e:
        traceback.print_exc()

        raise HTTPException(
            status_code=500,
            detail=f"Risk analysis failed: {str(e)}",
        )