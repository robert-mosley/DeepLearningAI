from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import json

from eval import evaluate

app = FastAPI(
    title="DeepLearningIO API",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "DeepLearningIO FastAPI backend is running"}

@app.post("/evaluate")
async def evaluate_file(data_file: UploadFile = File(...)):
    if data_file.content_type not in ("application/json", "application/octet-stream", "text/plain"):
        raise HTTPException(status_code=400, detail="Expected a JSON file upload")

    content = await data_file.read()
    try:
        payload = json.loads(content.decode("utf-8"))
    except Exception as exc:
        raise HTTPException(status_code=400, detail=f"Invalid JSON file: {exc}")

    if not isinstance(payload, list):
        raise HTTPException(status_code=400, detail="Uploaded JSON must be a list of items")
    if len(payload) == 0:
        raise HTTPException(status_code=400, detail="Uploaded JSON list must not be empty")

    for index, item in enumerate(payload):
        if not isinstance(item, dict):
            raise HTTPException(status_code=400, detail=f"Item at index {index} must be an object")
        if "prediction" not in item or "label" not in item:
            raise HTTPException(
                status_code=400,
                detail=f"Item at index {index} must include 'prediction' and 'label' keys",
            )

    try:
        results = evaluate(payload)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Evaluation failed: {exc}")

    return {"results": results}
