# AutoTrust Project Audit

**Scope:** source-code and local-artifact audit performed on 19 August 2026. This is an implementation assessment, not a performance evaluation or security certification.

## Executive assessment

AutoTrust is a functional full-stack academic prototype for used-car valuation and buying decision support. It has a React/Vite user interface, Flask API, SQLite persistence, sign-up/login, valuation history, listing creation, a marketplace, comparison, evidence upload, and an administrator view. The decision report combines a price estimate, an inspection score, a static market-context calculation, rule-based risk flags, ownership-cost estimates, and negotiation guidance.

The prototype has a solid feature scope for the approved proposal. Its main research limitation is evidence: there is no labelled valuation dataset in the workspace, no completed Random Forest model, no saved model metrics, no ground-truth fraud labels, and no user study. It should be described as a **rule-based prototype with a planned ML training path**, not as a validated AI model.

## What is implemented

| Proposal capability | Audit result | Evidence |
|---|---|---|
| Used-car valuation | Implemented | `POST /api/predict` uses the serialized `SimpleCarPriceModel`, then applies an inspection adjustment. |
| ML training path | Partially implemented | `backend/train_model.py` can train `RandomForestRegressor`, but requires `backend/car_data.csv`, which is absent. |
| Inspection scoring | Implemented | Five inputs—engine, tyres, documents, accident signs, and service records—produce a bounded 25–100 score. |
| Fraud-risk analysis | Implemented as rules | Seven warning conditions yield Low/Medium/High risk; it is not a trained or validated fraud classifier. |
| Document/photo support | Implemented as upload/storage | Evidence files are stored locally and listed for a user; no OCR, image analysis, or legal document verification occurs. |
| Ownership cost | Implemented as heuristic | Calculates fuel, insurance, maintenance, repair reserve, EMI, and total commitment using fixed assumptions. |
| Negotiation guidance | Implemented as heuristic | Offer and safe-maximum calculations use predicted/market values and risk score. |
| Multi-car comparison | Implemented | Compares two to four vehicles and ranks a deterministic value score. |
| Marketplace and administration | Implemented | Users can create listings; administrators can view summaries and change user/listing status. |

## Architecture

```text
React + Vite client
        |
        | Axios / bearer token
        v
Flask REST API ──> rule-based valuation, risk, cost and comparison functions
        |                              |
        v                              v
     SQLite database              model.pkl / local uploads
```

The code is a monolithic local-development application. The frontend uses React Router, Axios, Recharts, and Tailwind CSS; the backend uses Flask, Flask-CORS, SQLite, Werkzeug password hashing, and pickle serialization.

## Valuation and decision logic

The deployed `SimpleCarPriceModel` is deterministic. Its price derives from a base amount plus/minus year, kilometre, encoded company, fuel, transmission, ownership, mileage, engine, and power terms. The prediction route then applies:

1. A five-item inspection deduction score.
2. A condition multiplier based on that score.
3. Developer-authored city/fuel/context multipliers.
4. Risk flags for low mileage relative to age, unusually low asking price, missing document/service information, accident declarations, expired insurance, low inspection score, and multiple seller listings.
5. Cost and negotiation calculations based on fixed defaults, including 10.5% annual interest, 80% finance, and a 60-month loan term.

These outputs are useful prompts for a buyer; they are not verified market values, mechanical inspections, fraud findings, legal checks, or financial advice.

## Evidence available in the workspace

- The approved proposal specifies secondary data, convenience sampling, three used-car listing records, and system-generated test cases.
- The local database contains saved prototype activity (23 valuation-history rows, four listings, and seven uploaded evidence records at audit time). These are application records, not a labelled research dataset; several early valuations lack the later feature fields.
- `backend/model.pkl` deserializes to the deterministic fallback model.
- `backend/car_data.csv` and `backend/model_metrics.json` are absent. Therefore MAE, RMSE, R², accuracy, precision, recall, F1, p-values, or hypothesis-test conclusions cannot be reported.

## Critical research-integrity finding

`GET /api/model-info` returns the demo values `R² = 0.89` and `MAE = ₹48,500` when no metrics file exists. The response itself labels them as demo values, but they are still unmeasured and should not be displayed as model performance in a research report, screenshot, presentation, or final deployment. The final paper correctly treats model performance as pending evaluation.

## High-priority implementation gaps

1. **Validation data and reproducibility.** Add a documented, lawful dataset with a true sale-price target; retain its source, date, licence, preprocessing steps, split strategy, and a held-out test set. Generate `model_metrics.json` only from that process.
2. **Feature encoding coverage.** The UI accepts more brands/fuel types than the deterministic maps represent. Unknown values collapse to zero, so they may be treated like the default category.
3. **Model/API compatibility.** The Random Forest script uses `km_driven`, while the API feature name is `km`; a trained model needs an explicit preprocessing pipeline shared by training and inference.
4. **Evidence verification.** Uploading a photo/PDF does not validate its content. OCR, metadata checks, reviewer workflow, and authorized source verification would be future work.
5. **Authentication and privacy.** The admin sign-up endpoint grants administrator status to anyone who calls it, and uploaded files are served from a public route without an ownership check. Restrict admin provisioning and authorize evidence downloads before any real deployment.
6. **Secrets and deployment.** The default JWT secret is unsafe for deployment. Set a strong environment secret, restrict CORS, add rate limiting, use TLS, and store uploads outside a public local folder/object store.
7. **Marketplace workflow.** New listings are inserted as `approved`, so the administrator’s approval role is bypassed for newly created listings. Default new listings to `pending` if pre-publication review is intended.

## Verification performed

- Python source compilation passed for `backend/app.py`, model files, and training scripts.
- The frontend build/lint was not completed in this audit because the initial command was executed from the repository root rather than the `frontend` directory; no frontend source modification was made.
- No external data source, live vehicle record, image-analysis service, RTO service, or real-time market-price provider is present in the repository.

## Recommended research position

The defensible contribution is an integrated, transparent, web-based decision-support prototype. Its evaluation section should report only system implementation and the proposed evaluation protocol until a real dataset and ground truth are available. Retain the project title approved in the proposal, while stating plainly that the current implementation uses deterministic heuristics and a future Random Forest training path.
