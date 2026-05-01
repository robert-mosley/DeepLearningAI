# DeepLearningIO

This repository now includes a FastAPI backend and a Node.js frontend for uploading evaluation data.

## Backend

The FastAPI backend is in `app.py`.

### Install and run

```bash
python3 -m pip install -r requirements.txt
./venv/bin/python -m uvicorn app:app --reload --host 0.0.0.0 --port 8000
```

The backend exposes:

- `GET /` - health check
- `POST /evaluate` - accepts `data_file` upload, returns evaluation results

The uploaded JSON should be a list of objects with `prediction` and `label` keys.

Example:

```json
[
  {"prediction": "cat", "label": "cat"},
  {"prediction": "dog", "label": "cat"}
]
```

## Frontend

The Node.js frontend lives in `frontend/` and serves a simple upload page.

### Install and run

```bash
cd frontend
npm install
npm run start
```

Then open `http://localhost:3000`.

## Usage

1. Start backend: `uvicorn app:app --reload --port 8000`
2. Start frontend: `cd frontend && npm run start`
3. Open `http://localhost:3000`
4. Upload a JSON file and view the result
