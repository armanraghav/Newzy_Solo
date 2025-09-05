from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
import joblib

# Allowed origins for CORS (your React frontend)
origins = [
    "http://localhost:3000",
]

# Load model, vectorizer, and target names once at startup
model = joblib.load('model.joblib')
vectorizer = joblib.load('vectorizer.joblib')
target_names = joblib.load('target_names.joblib')

class TextIn(BaseModel):
    text: str

app = FastAPI(title="News Category Classifier API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,          # Allow only your frontend origin(s)
    allow_credentials=True,         # Allow cookies, authorization headers, etc.
    allow_methods=["*"],            # Allow all HTTP methods (GET, POST, etc.)
    allow_headers=["*"],            # Allow all headers
)

@app.get("/")
async def read_root():
    """Root endpoint to check API status."""
    return {"message": "News Category Classifier API is running."}

@app.get("/favicon.ico")
async def favicon():
    """Serve favicon.ico file."""
    return FileResponse("favicon.ico")

@app.post("/predict")
async def predict(data: TextIn):
    """
    Predict the news category for the given text.

    Args:
        data (TextIn): Input text to classify.

    Returns:
        dict: Predicted category name.
    """
    try:
        # Vectorize input text
        X = vectorizer.transform([data.text])

        # Predict category index
        pred_idx = model.predict(X)[0]

        # Map index to category name
        category = target_names[pred_idx]

        return {"category": category}
    except Exception as e:
        # Log error and return HTTP 500
        print(f"Prediction error: {e}")
        raise HTTPException(status_code=500, detail="Prediction failed")

# To run the server, use this command in your terminal:
# uvicorn your_script_name:app --host 0.0.0.0 --port 8000 --reload
# Replace 'your_script_name' with the actual Python filename without .py