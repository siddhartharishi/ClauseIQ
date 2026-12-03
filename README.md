# ClauseIQ — AI Document Intelligence

Initial scaffold for the ClauseIQ backend and document evaluation workspace.

## Project layout

- `backend/`: FastAPI application and tests
- `data/raw/`: source PDFs (kept out of Git)
- `data/processed/`: extracted/normalized document content
- `data/ground_truth/`: manually verified evaluation labels
- `docs/`: product and architecture documentation

## Development environment

Create the virtual environment in the project root as `.venv`.
Install backend dependencies from `backend/requirements.txt`.
Run the API from the project root with:

```bash
uvicorn backend.app.main:app --reload
```
