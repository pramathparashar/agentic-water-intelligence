"""
Streamlit app for the Agentic Water Intelligence Assistant.

This simple web interface demonstrates how multiple specialised
components (or "agents") can work together to ingest PDF documents,
extract relevant text and produce a concise answer to user
questions.  It is intentionally lightweight and runs entirely
offline for ease of setup.

To run the app locally install the dependencies and execute

    streamlit run app.py
"""

import streamlit as st

# Import agents from the local package
from agents.retriever import Retriever
from agents.analyst import Analyst
from agents.writer import Writer


def main() -> None:
    """Entry point for the Streamlit application."""
    st.set_page_config(page_title="Agentic Water Intelligence Assistant")
    st.title("💧 Agentic Water Intelligence Assistant")

    # Sidebar elements
    st.sidebar.header("Document Upload")
    uploaded_files = st.sidebar.file_uploader(
        "Upload PDF files", type=["pdf"], accept_multiple_files=True
    )
    build_index_clicked = st.sidebar.button("Build Index")

    # Persist agents in session state to avoid losing the index between reruns
    # Initialize the retriever, analyst, and writer only once and store them
    # in st.session_state. This prevents the index from being reset on each
    # interaction.
    if 'retriever' not in st.session_state:
        st.session_state.retriever = Retriever()
    if 'analyst' not in st.session_state:
        st.session_state.analyst = Analyst()
    if 'writer' not in st.session_state:
        st.session_state.writer = Writer()

    # Retrieve agents from session state
    retriever: Retriever = st.session_state.retriever
    analyst: Analyst = st.session_state.analyst
    writer: Writer = st.session_state.writer

    if build_index_clicked:
        if uploaded_files:
            retriever.ingest_documents(uploaded_files)
            st.sidebar.success(f"Ingested {len(uploaded_files)} document(s).")
        else:
            st.sidebar.warning("Please upload one or more PDF files before building the index.")

    # Main input for question
    st.write(
        "Upload your documents on the left, then ask a question about the content."
    )
    question = st.text_input(
        "Ask a question about your documents:",
        help="For example: 'What are the arsenic limits in drinking water?'",
    )
    ask_button = st.button("Ask")

    if ask_button:
        if not retriever.chunks:
            st.warning("No documents have been indexed yet. Please build the index first.")
            return
        if not question.strip():
            st.warning("Please enter a question.")
            return
        # Retrieve context, analyse and write response
        context = retriever.get_context(question)
        answer = analyst.answer(question, context)
        response = writer.write(answer, context)
        # Display response in markdown
        st.markdown(response)


if __name__ == "__main__":
    main()