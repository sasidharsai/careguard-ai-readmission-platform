from fastapi import FastAPI, HTTPException
from schemas import PatientData, PredictionResponse
import joblib
import pandas as pd
import numpy as np
import uuid
import os

# Load the trained model and feature list
MODEL_PATH = os.getenv("MODEL_PATH", "readmission_model.pkl")
FEATURES_PATH = os.getenv("FEATURES_PATH", "feature_names.pkl")

model = joblib.load(MODEL_PATH)
feature_names = joblib.load(FEATURES_PATH)

# Create the FastAPI app
app = FastAPI(
    title="CareGuard AI - Readmission Risk API",
    description="Predicts 30-day hospital readmission risk for diabetic patients",
    version="1.0.0"
)

# Health check endpoint
@app.get("/")
def home():
    return {"message": "CareGuard AI API is running", "status": "healthy"}

@app.get("/health")
def health_check():
    return {"status": "healthy", "model_loaded": True}

@app.get("/model-info")
def model_info():
    return {
        "model_type": "LightGBM",
        "features_count": len(feature_names),
        "version": "1.0.0"
    }

# Main prediction endpoint
@app.post("/predict", response_model=PredictionResponse)
def predict(patient: PatientData):
    try:
        # Build a feature vector with all zeros for missing features
        input_data = {name: 0 for name in feature_names}
        
        # Fill in the values from the incoming request
        input_data['time_in_hospital'] = patient.time_in_hospital
        input_data['num_medications'] = patient.num_medications
        input_data['number_diagnoses'] = patient.number_diagnoses
        input_data['number_inpatient'] = patient.number_inpatient
        input_data['number_emergency'] = patient.number_emergency
        input_data['number_outpatient'] = patient.number_outpatient
        input_data['num_lab_procedures'] = patient.num_lab_procedures
        
        # Convert to DataFrame
        df_input = pd.DataFrame([input_data])
        df_input = df_input[feature_names]  # Match feature order
        
        # Make prediction
        risk_score = float(model.predict_proba(df_input)[0][1])
        
        # Categorize risk
        if risk_score < 0.20:
            risk_tier = "Low"
        elif risk_score < 0.40:
            risk_tier = "Moderate"
        elif risk_score < 0.65:
            risk_tier = "High"
        else:
            risk_tier = "Very High"
        
        return PredictionResponse(
            risk_score=round(risk_score, 4),
            risk_tier=risk_tier,
            prediction_id=str(uuid.uuid4())
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))