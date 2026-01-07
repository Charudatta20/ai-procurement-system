from fastapi import FastAPI, HTTPException
from services.vendor_service import rank_vendors
from services.bid_service import evaluate_bids
from services.fraud_service import detect_invoice_fraud
from services.negotiation_service import negotiation_suggestions
from services.predictive_service import predict_project_risk

app = FastAPI(title="AI Procurement Backend")

@app.get("/")
def home():
    return {"message": "Backend running"}

@app.get("/vendors/rank")
def vendor_rank():
    try:
        return rank_vendors()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/rfq/bids/evaluate")
def bid_eval():
    return evaluate_bids()

@app.get("/fraud/invoices")
def fraud():
    return detect_invoice_fraud()

@app.get("/negotiation/suggestions")
def negotiation():
    return negotiation_suggestions()

@app.get("/predict/project-risk")
def risk():
    return predict_project_risk()
