
from io import BytesIO

from fastapi import HTTPException, UploadFile, status
from pypdf import PdfReader


async def extract_text(file: UploadFile) -> str:
    filename = file.filename or ""
    extension = filename.lower().rsplit(".", 1)[-1]

    if extension == "txt":
        content = await file.read()

        try:
            return content.decode("utf-8")
        except UnicodeDecodeError:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid UTF-8 text file",
            )

    if extension == "pdf":
        content = await file.read()

        try:
            reader = PdfReader(BytesIO(content))

            extracted_text = "\n".join(
                page.extract_text() or ""
                for page in reader.pages
            )

            if not extracted_text.strip():
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="No extractable text found in PDF",
                )

            return extracted_text

        except HTTPException:
            raise
        except Exception:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Unable to read PDF file",
            )

    raise HTTPException(
        status_code=status.HTTP_400_BAD_REQUEST,
        detail="Only PDF and TXT files are supported",
    )

