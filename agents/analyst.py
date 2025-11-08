"""
Analyst module for the Agentic Water Intelligence Assistant.

The analyst receives a user question and a list of context chunks
from the retriever.  It attempts to identify segments of text
containing keywords from the question.  If no such matches are
found it falls back to returning the first available chunk.  In a
production system this component would perform language
understanding, reasoning and summarisation – potentially using a
local or hosted large language model.
"""

from __future__ import annotations

from typing import Iterable, List


class Analyst:
    """Simple analyst that returns text matching question keywords."""

    def answer(self, question: str, context: Iterable[str]) -> str:
        """Generate an answer from the provided context.

        Parameters
        ----------
        question: str
            The user's question.
        context: Iterable[str]
            A list of text segments retrieved from documents.

        Returns
        -------
        str
            An extracted answer based on simple keyword matching.
        """
        # Normalize question into a set of keywords
        question_words = [w.strip(".?!,:;()[]{}'\" ").lower() for w in question.split()]
        keywords = [w for w in question_words if w]

        # Convert context to list to allow multiple passes
        context_list: List[str] = list(context)
        if not context_list:
            return "I couldn't find any information because no documents have been indexed."

        # Look for chunks containing any of the keywords
        matches: List[str] = []
        for chunk in context_list:
            chunk_lower = chunk.lower()
            if any(k in chunk_lower for k in keywords):
                matches.append(chunk.strip())
                if len(matches) >= 3:
                    break

        # If no keyword matches, fallback to the first chunk
        if not matches:
            matches.append(context_list[0].strip())

        # Combine matches separated by blank lines for readability
        return "\n\n".join(matches)