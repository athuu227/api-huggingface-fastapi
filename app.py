from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from transformers import pipeline

app = FastAPI()

classifier = pipeline(
    "sentiment-analysis",
    model="distilbert-base-uncased-finetuned-sst-2-english"
)

class TextInput(BaseModel):
    text: str

@app.get("/")
def home():
    return {
        "project": "Sentiment Analysis API",
        "description": "Analyze user sentiment"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }

@app.post("/predict")
def predict(data: TextInput):
    try:
        if not data.text.strip():
            raise HTTPException(
                status_code=400,
                detail="Text cannot be empty"
            )

        result = classifier(data.text)

        return {
            "success": True,
            "input": data.text,
            "result": result
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )