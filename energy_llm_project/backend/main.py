from fastapi import FastAPI, HTTPException, Query

from services.vendor_service import rank_vendors
from services.bid_service import evaluate_bids
from services.negotiation_service import negotiation_suggestions
from services.fraud_service import detect_invoice_fraud
from services.predictive_service import predict_project_risk

app = FastAPI(
    title="AI Procurement Backend",
    description="AI-powered Procurement & Risk Analytics Backend",
    version="1.0.0"
)

# ---------------- Root ----------------
@app.get("/")
def home():
    return {"message": "Backend running successfully"}

# ---------------- Vendor Ranking (WITH INTENT) ----------------
@app.get("/vendors/rank")
def vendor_rank(
    user_query: str = Query(default="")
):
    try:
        return rank_vendors(user_query)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# ---------------- RFQ Bid Evaluation ----------------
@app.get("/rfq/bids/evaluate")
def bid_evaluation():
    try:
        return evaluate_bids()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# ---------------- Negotiation ----------------
@app.get("/negotiation/suggestions")
def negotiation():
    try:
        return negotiation_suggestions()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# ---------------- Fraud Detection (WITH INTENT) ----------------
@app.get("/fraud/invoices")
def fraud_detection(
    user_query: str = Query(default="")
):
    try:
        return detect_invoice_fraud(user_query)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# ---------------- Predictive Analytics ----------------
@app.get("/predict/project-risk")
def project_risk(
    user_query: str = Query(default="")
):
    try:
        return predict_project_risk(user_query)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
