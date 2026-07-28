from pydantic import BaseModel

class PatientData(BaseModel):
    age: int
    time_in_hospital: int
    num_medications: int
    number_diagnoses: int
    number_inpatient: int
    number_emergency: int
    number_outpatient: int
    num_lab_procedures: int

class PredictionResponse(BaseModel):
    risk_score: float
    risk_tier: str
    prediction_id: str