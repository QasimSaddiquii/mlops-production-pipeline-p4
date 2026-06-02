import pickle
import pandas as pd
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(
    title="MLOps Production Prediction System",
    description="Automated real-time analytics server configured under SAP ID 70145793",
    version="1.0.0"
)

class MarketFeatures(BaseModel):
    volume_indicator: float
    volatility_index: float
    liquidity_score: float

try:
    with open('src/model.pkl', 'rb') as f:
        production_model = pickle.load(f)
except Exception as err:
    raise RuntimeError(f"Critical error loading production ML system artifacts: {str(err)}")

@app.get("/")
def read_root():
    return {
        "developer": "Hafiz Muhammad Qasim",
        "sap_id": "70145793",
        "status": "Operational",
        "pipeline": "Project 4"
    }

@app.post("/predict")
def predict_trends(payload: MarketFeatures):
    try:
        # Creating DataFrame to match trained feature names and eliminate warnings
        input_df = pd.DataFrame([{
            'volume_indicator': payload.volume_indicator,
            'volatility_index': payload.volatility_index,
            'liquidity_score': payload.liquidity_score
        }])
        
        prediction_class = int(production_model.predict(input_df)[0])
        probabilities = production_model.predict_proba(input_df)[0].tolist()
        
        return {
            "prediction_class": prediction_class,
            "prediction_label": "UP TREND" if prediction_class == 1 else "DOWN TREND",
            "confidence_metrics": {
                "down_trend_prob": probabilities[0],
                "up_trend_prob": probabilities[1]
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Inference execution fault: {str(e)}")
