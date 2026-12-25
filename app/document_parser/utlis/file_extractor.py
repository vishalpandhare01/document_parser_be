from pypdf import PdfReader
from docx import Document
from io import BytesIO


def extract_text(file_bytes, filename):
    filename = filename.lower()

    if filename.endswith(".pdf"):
        pdf = PdfReader(BytesIO(file_bytes))
        return "\n".join(
            page.extract_text() or ""
            for page in pdf.pages
        )

    elif filename.endswith(".docx"):
        doc = Document(BytesIO(file_bytes))
        return "\n".join(
            paragraph.text
            for paragraph in doc.paragraphs
        )

    elif filename.endswith(".txt"):
        return file_bytes.decode("utf-8")

    else:
        raise ValueError("Unsupported file format")


