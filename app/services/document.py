"""Document ingestion and text chunking."""
from dataclasses import dataclass
from io import BytesIO
from pathlib import Path
import csv
import re
import zipfile

MAX_FILE = 8 * 1024 * 1024
MAX_CHARS = 130_000
ALLOWED = {".pdf", ".docx", ".txt", ".md", ".csv"}

class DocumentError(ValueError):
    pass

@dataclass(frozen=True)
class Chunk:
    source: str
    index: int
    text: str

def extract(name: str, data: bytes) -> str:
    if len(data) > MAX_FILE:
        raise DocumentError("File exceeds 8 MB.")
    ext = Path(name).suffix.lower()
    if ext not in ALLOWED:
        raise DocumentError("Supported files: PDF, DOCX, TXT, MD and CSV.")
    try:
        if ext == ".pdf":
            from pypdf import PdfReader
            reader = PdfReader(BytesIO(data))
            if reader.is_encrypted:
                raise DocumentError("Encrypted PDFs are not supported.")
            text = "\n".join(p.extract_text() or "" for p in reader.pages[:80])
        elif ext == ".docx":
            from docx import Document
            with zipfile.ZipFile(BytesIO(data)) as z:
                if len(z.infolist()) > 4000 or sum(f.file_size for f in z.infolist()) > 40 * 1024 * 1024:
                    raise DocumentError("DOCX archive is too large.")
            doc = Document(BytesIO(data))
            parts = [p.text for p in doc.paragraphs]
            parts += [" | ".join(c.text for c in row.cells) for t in doc.tables for row in t.rows]
            text = "\n".join(parts)
        else:
            text = data.decode("utf-8-sig", errors="replace")
            if ext == ".csv":
                text = "\n".join(" | ".join(row) for row in csv.reader(text.splitlines()))
    except DocumentError:
        raise
    except Exception as exc:
        raise DocumentError("Could not extract text from this document.") from exc
    text = re.sub(r"[ \t]+", " ", text).strip()
    if not text:
        raise DocumentError("No readable text. Scanned PDFs need OCR first.")
    return text[:MAX_CHARS]

def chunk_text(source: str, text: str, size: int = 150, overlap: int = 30):
    words = text.split()
    if not words:
        return []
    out = []
    start = 0
    while start < len(words):
        end = min(start + size, len(words))
        out.append(Chunk(source, len(out)+1, " ".join(words[start:end])))
        if end == len(words):
            break
        start = end - overlap
    return out
