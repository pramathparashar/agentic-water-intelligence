"""
Retriever module for the Agentic Water Intelligence Assistant.

Improved version: fixes spacing and broken word issues commonly seen
with raw PDF text extraction. Still keeps things lightweight and fully
offline. Text is split into ~800-character chunks for simple retrieval.
"""

from __future__ import annotations

import re
from typing import Iterable, List
from pypdf import PdfReader


def _normalize_pdf_text(text: str) -> str:
    """
    Normalize PDF-extracted text so it reads like normal paragraphs.

    - Remove hyphenation at line breaks: "19.7-\nmillion" -> "19.7 million"
    - Collapse multiple whitespace/newlines into single spaces
    - Preserve paragraph breaks loosely by converting blank lines to single '\n\n'
    """
    if not text:
        return ""

    # Unwrap soft hyphenation at line ends: "word-\nnext" -> "wordnext"
    text = re.sub(r"-\s*\n\s*", "", text)

    # Convert hard line breaks to spaces (temporarily)
    text = text.replace("\r", "")
    # Mark paragraph breaks (two or more newlines) to restore later
    text = re.sub(r"\n{2,}", " <PARA> ", text)
    # Collapse remaining single newlines and tabs to spaces
    text = re.sub(r"[ \t]*\n[ \t]*", " ", text)

    # Collapse runs of whitespace to a single space
    text = re.sub(r"\s+", " ", text).strip()

    # Restore paragraph breaks
    text = text.replace(" <PARA> ", "\n\n")

    return text


class Retriever:
    """Ingests PDF documents and provides cleaned text chunks."""

    def __init__(self) -> None:
        # List of uploaded document names (for possible future citations)
        self.documents: List[str] = []
        # Stored text chunks from all documents
        self.chunks: List[str] = []

    def ingest_documents(self, files: Iterable) -> None:
        """Read and store the text from uploaded PDF file-like objects.

        Parameters
        ----------
        files: Iterable
            A collection of file-like objects returned from Streamlit's uploader.
        """
        # Reset any previous state
        self.documents.clear()
        self.chunks.clear()

        for file in files:
            try:
                reader = PdfReader(file)
            except Exception:
                # Skip unreadable PDFs
                continue

            name = getattr(file, "name", "uploaded.pdf")
            self.documents.append(name)

            raw_text_pages = []
            for page in reader.pages:
                try:
                    page_text = page.extract_text() or ""
                except Exception:
                    page_text = ""
                # Normalize each page before joining
                page_text = _normalize_pdf_text(page_text)
                if page_text:
                    raw_text_pages.append(page_text)

            # Join pages with a clear paragraph break between them
            full_text = ("\n\n").join(raw_text_pages)

            # Split into manageable chunks (~800 characters) on sentence-ish boundaries where possible
            if full_text:
                # Prefer splitting on paragraph breaks first
                paragraphs = full_text.split("\n\n")
                buffer = ""
                for para in paragraphs:
                    if len(buffer) + len(para) + 2 <= 800:
                        buffer = (buffer + "\n\n" + para).strip() if buffer else para
                    else:
                        if buffer:
                            self.chunks.append(buffer.strip())
                        # If a single paragraph is longer than 800, hard-split it
                        for start in range(0, len(para), 800):
                            self.chunks.append(para[start:start + 800].strip())
                        buffer = ""
                if buffer:
                    self.chunks.append(buffer.strip())

    def get_context(self, question: str) -> List[str]:
        """Return the stored text chunks as context.

        Parameters
        ----------
        question: str
            The question posed by the user. Currently unused but retained
            for compatibility with more advanced retrieval methods.

        Returns
        -------
        List[str]
            A list of cleaned text segments extracted from uploaded documents.
        """
        return self.chunks
