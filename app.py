from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from predictor import DiamondPredictor
import shutil
import os
from s3_service import *

model_path = "models/diamond_model_complete.pth"

if not os.path.exists(model_path):
    download_file(
        f"models/diamond_model_complete.pth",
        model_path
    )

app = FastAPI(
    title="Diamond Grading API",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create uploads folder if it doesn't exist
os.makedirs("uploads", exist_ok=True)
os.makedirs("reports", exist_ok=True)

# Load model ONCE when server starts
predictor = DiamondPredictor(
    "models/diamond_model_complete.pth"
)


@app.get("/")
def home():

    return {
        "message": "Diamond Grading API is running!"
    }


@app.post("/predict")
async def predict(file: UploadFile = File(...)):

    # Save uploaded image
    file_path = os.path.join(
        "uploads",
        file.filename
    )

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(
            file.file,
            buffer
        )

    s3_key =  f"uploads/{file.filename}"
    upload_image(
        file_path,
        s3_key
    )



    # Predict
    result = predictor.predict(file_path)

    # Delete temporary image
    os.remove(file_path)

    result["s3_key"] = s3_key
    return result


@app.post("/upload_report")
async def upload_report(file: UploadFile = File(...)):

    file_path = os.path.join(
        "reports",
        file.filename
    )

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(
            file.file,
            buffer
        )

    s3_key = f"reports/{file.filename}"
    upload_image(
        file_path,
        s3_key
    )

    os.remove(file_path)

    return {
        "message": "Report uploaded successfully",
        "s3_key": s3_key
    }