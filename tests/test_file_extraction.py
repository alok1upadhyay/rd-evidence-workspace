import pytest
from io import BytesIO
from fastapi import HTTPException, UploadFile

from rd_evidence_workspace.services.file_extraction_service import extract_text


@pytest.mark.asyncio
async def test_extract_txt_file():
    content = b"Hello, this is a test document."

    file = UploadFile(
        filename="test.txt",
        file=BytesIO(content),
    )

    result = await extract_text(file)

    assert result == "Hello, this is a test document."


@pytest.mark.asyncio
async def test_extract_unsupported_file():
    file = UploadFile(
        filename="test.docx",
        file=BytesIO(b"sample"),
    )

    with pytest.raises(HTTPException) as exc:
        await extract_text(file)

    assert exc.value.status_code == 400
    assert exc.value.detail == "Only PDF and TXT files are supported"

@pytest.mark.asyncio
async def test_extract_invalid_utf8_file():
    file = UploadFile(
        filename="invalid.txt",
        file=BytesIO(b"\xff\xfe\xfa"),
    )

    with pytest.raises(HTTPException) as exc:
        await extract_text(file)

    assert exc.value.status_code == 400
    assert exc.value.detail == "Invalid UTF-8 text file"