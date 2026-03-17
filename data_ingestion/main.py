from fastapi import FastAPI
from data_ingestion.data_cleaner import generate_clean_data

app = FastAPI(
    title="ResilioX Data Engine",
    description="AI-powered real-time data ingestion system for smart city disaster management",
    version="1.0",
    contact={
        "name": "ResilioX Team",
    }
)

@app.get("/")
def home():
    return {"message": "ResilioX Data Engine Running"}

@app.get("/data/current")
def get_current_data():
    return generate_clean_data()

@app.get("/data/live")
def get_live_data():
    return generate_clean_data()

@app.get("/data/risk-input")
def get_risk_input():
    return generate_clean_data()

@app.get("/health")
def health():
    return {"status": "running"}
