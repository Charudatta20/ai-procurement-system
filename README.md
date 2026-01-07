

## Project Structure

# AI Procurement & Contract Intelligence System

An end-to-end AI-powered procurement analytics platform that helps organizations
evaluate vendors, detect invoice fraud, analyze project risk, and make
data-driven procurement decisions using natural language queries.

---

## Key Features

### Vendor Ranking (Intent-Aware)
- Rank vendors using delivery, quality, and compliance metrics
- Filter vendors using natural language:
  - `top 5 low risk vendors`
  - `high risk vendors`

### RFQ / Bid Evaluation
- Multi-criteria bid comparison
- AI-ready architecture for future optimization

### Negotiation Insights
- Suggests negotiation actions based on bid patterns

### Fraud Detection (Intent-Aware)
- Detect duplicate invoices
- Identify high-value anomalies
- Natural language queries:
  - `duplicate invoices`
  - `high anomaly`

### Predictive Analytics (Intent + Charts)
- Predict cost overrun and delay risk
- Risk classification: High / Medium / Low
- Visual insights:
  - Risk distribution bar chart
  - Cost vs delay scatter plot
- Example queries:
  - `high risk`
  - `summary`
  - `explain project risks`

---

## AI & Design Highlights

- Intent-based query parsing (rule-based, LLM-ready)
- Explainable risk logic
- Modular backend services
- Defensive data handling for real-world CSV issues
- Visual risk encoding (color-coded tables + charts)

---

## Tech Stack

| Layer | Technology |
|----|----|
Backend | FastAPI |
Frontend | Streamlit |
Data | CSV (Pandas) |
Visualization | Matplotlib |
AI Logic | Rule-based Intent Parsing |
Language | Python |

---

## Project Structure

User
 ↓
Streamlit Dashboard (UI)
 ↓
User enters natural language query
 ↓
FastAPI Backend
 ↓
Intent Parser (Vendor / Fraud / Predictive)
 ↓
Business Logic (Scoring, Risk, Fraud Rules)
 ↓
Data Layer (CSV via Pandas)
 ↓
Processed Results
 ↓
Visualization Layer (Tables + Charts)
 ↓
User


---

## How to Run Locally

### Clone Repository
```bash
git clone https://github.com/Charudatta20/ai-procurement-system.git
cd ai-procurement-system


---

## How to Run Locally

### Clone Repository
```bash
git clone https://github.com/Charudatta20/ai-procurement-system.git
cd ai-procurement-system

### Install Dependencies
pip install -r requirements.txt

### Run Backend
uvicorn main:app --reload

### Run Frontend
cd backend/data/frontend
streamlit run app.py


Open browser:

http://localhost:8501