# LuxeTech AI Assistant

A RAG-based E-Commerce Chatbot that helps users find electronics and gadgets.

## Structure

- `frontend/`: Contains the HTML, CSS, and JS for the UI.
- `backend/`: Contains the FastAPI backend and RAG engine.

## Setup

1.  Create a virtual environment:
    ```bash
    python -m venv .venv
    source .venv/bin/activate
    ```
2.  Install dependencies:
    ```bash
    pip install -r backend/requirements.txt
    ```
3.  Run the backend:
    ```bash
    uvicorn backend.main:app --reload
    ```
4.  Open `frontend/index.html` in your browser.
