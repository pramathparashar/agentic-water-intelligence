"""
Writer module for the Agentic Water Intelligence Assistant.

The writer takes the raw answer from the analyst along with the
context (currently unused) and formats it into a user-friendly
markdown response.  It also appends a simple citation note to
acknowledge the documents analysed.  In a full implementation, the
writer could provide rich citations with page numbers and external
links.
"""

from __future__ import annotations

from typing import Iterable


# replace Writer.write(...) body with this version
"""
Writer module for Agentic Water Intelligence Assistant
Formats and cleans answers for clear display in Streamlit.
"""

import re

class Writer:
    def write(self, answer: str, context) -> str:
        if not answer:
            return "_No relevant information found._"

        # --- Clean raw text ---
        text = re.sub(r'\.{2,}', '.', answer)                  # remove repeated dots
        text = re.sub(r'\s{2,}', ' ', text)                    # collapse multiple spaces
        text = re.sub(r'•\s*', '', text)                       # remove extra bullet artifacts
        text = text.replace("►", "").replace("–", "-")         # normalize symbols
        text = re.sub(r'(\s*-\s*)+', ' - ', text)              # clean broken dashes
        text = re.sub(r'\n+', '\n', text.strip())              # collapse newlines
        text = text.replace(" .", ".").replace(" ,", ",")      # minor punctuation fixes

        # --- Split into meaningful sentences ---
        sentences = re.split(r'(?<=[.!?])\s+', text)
        sentences = [s.strip() for s in sentences if len(s.strip()) > 3]

        # --- Format output nicely ---
        if len(sentences) <= 3:
            # short answer -> paragraph
            formatted = "\n\n".join(sentences)
        else:
            # long answer -> bullets
            bullets = [f"- {s}" for s in sentences]
            formatted = "\n".join(bullets)

        # --- Add clean header/footer ---
        header = "**Answer**\n\n"
        footer = "\n\n---\n\n**Source:** Extracted from your uploaded PDF(s)."
        return header + formatted + footer
