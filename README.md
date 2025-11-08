# Agentic Water Intelligence Assistant

A lightweight multi‑agent AI assistant designed to extract and summarise key information from environmental or infrastructure documents. Built for demonstration and educational purposes, it showcases how specialised "agents" can collaborate to ingest documents, retrieve relevant sections and produce concise answers.

## Features

- 📄 **Document ingestion** – Upload PDF files for indexing.
- 🔍 **Retriever Agent** – Scans documents and prepares a context for questions.
- 💡 **Analyst Agent** – Derives insights from the retrieved context.
- ✍️ **Writer Agent** – Generates a final response with simple citations.
- 🌐 **Streamlit UI** – Interactive web interface for uploading documents and asking questions.

## Quickstart

1. Ensure you have Python 3.11 installed.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the app:

```bash
streamlit run app.py
```

4. Upload one or more PDFs in the sidebar and click **Build Index**.  
5. Ask a question in the text box to see the assistant in action.

## Project structure

```
agentic-water-intelligence/
├── app.py               # Streamlit interface
├── agents/
│   ├── __init__.py
│   ├── retriever.py     # Retrieves document text
│   ├── analyst.py       # Answers questions based on context
│   └── writer.py        # Formats final output
├── data/
│   ├── pdfs/            # Place your PDF files here
│   └── csvs/            # Reserved for structured data (not yet used)
├── requirements.txt     # Python dependencies
└── README.md            # This file
```

## Licence

This project is provided for educational and portfolio purposes under the MIT licence.