# AutoTrust: System Architecture & Workflow Diagrams

## Figure 1: Overall System Architecture

```mermaid
graph TB
    subgraph Client["Client Layer"]
        A1[Web Browser]
        A2[React Frontend<br/>User Dashboard]
        A3[React Admin<br/>Dashboard]
    end
    
    subgraph API["API Layer (Flask)"]
        B1[Authentication<br/>JWT]
        B2[Price Prediction<br/>Engine]
        B3[Risk Assessment<br/>Module]
        B4[Market Normalization]
        B5[Ownership Cost<br/>Calculator]
        B6[Admin Workflow]
    end
    
    subgraph ML["ML & Data Layer"]
        C1["ML Model<br/>(SimpleCarPriceModel<br/>or RandomForest)"]
        C2[Market Data<br/>Feed]
        C3[Feature<br/>Engineering]
    end
    
    subgraph Storage["Storage Layer"]
        D1[SQLite<br/>Database]
        D2[File Upload<br/>Vault<br/>Photos/Docs]
    end
    
    A1 --> A2
    A1 --> A3
    A2 -->|HTTP/JSON| B1
    A2 -->|HTTP/JSON| B2
    A2 -->|HTTP/JSON| B3
    A3 -->|HTTP/JSON| B6
    
    B1 --> D1
    B2 --> C1
    B2 --> C3
    B3 --> B4
    B4 --> C2
    B5 --> C2
    
    B2 --> D1
    B3 --> D1
    B6 --> D1
    D2 --> A2
    
    C1 --> B2
    
    style Client fill:#e1f5ff
    style API fill:#f3e5f5
    style ML fill:#e8f5e9
    style Storage fill:#fff3e0
```

**Figure 1 Explanation:**
This diagram shows AutoTrust's layered architecture. Users interact via web browsers with React-based frontend (user and admin dashboards). Requests flow through Flask API endpoints (authentication, price prediction, risk assessment, etc.). The ML layer loads a trained price model and accesses market data feeds. All predictions and user data persist in SQLite database; evidence (photos, documents) stored in file vault. The modular design enables independent scaling of each layer.

---

## Figure 2: Price Prediction Pipeline (Data Flow)

```mermaid
graph LR
    A["Vehicle Input<br/>year, km, brand<br/>fuel, transmission<br/>engine, power"]
    
    B["Load ML Model<br/>SimpleCarPriceModel"]
    
    C["Compute Base<br/>Prediction<br/>₹900k baseline"]
    
    D["Apply Feature<br/>Penalties/Bonuses<br/>Age: -55k/yr<br/>KM: -0.45/km<br/>Brand: +35k<br/>Fuel: +18k<br/>Transmission: +45k"]
    
    E["Get Inspection<br/>Score<br/>0-100"]
    
    F["Compute Condition<br/>Factor<br/>0.85 to 1.1"]
    
    G["Adjust Price<br/>Predicted ×<br/>Condition Factor"]
    
    H["Market<br/>Normalization<br/>City, Fuel<br/>Ownership<br/>Accident<br/>Service<br/>Insurance"]
    
    I["Calculate Gap %<br/>vs Market Price<br/>Low/Fair/High"]
    
    J["Output:<br/>Predicted Price<br/>Market Price<br/>Price Label"]
    
    A --> B
    B --> C
    C --> D
    D --> G
    E --> F
    F --> G
    G --> H
    H --> I
    I --> J
    
    style A fill:#bbdefb
    style B fill:#c8e6c9
    style C fill:#ffe0b2
    style D fill:#ffe0b2
    style E fill:#f8bbd0
    style F fill:#f8bbd0
    style G fill:#fff9c4
    style H fill:#e1bee7
    style I fill:#b2dfdb
    style J fill:#c5e1a5
```

**Figure 2 Explanation:**
This flowchart traces the complete price prediction pipeline from raw vehicle input through final market-normalized price. Each stage builds on previous: ML model predicts baseline, feature penalties/bonuses adjust for vehicle specifics, inspection score modifies for condition, market factors normalize to regional context. Final output includes predicted price, market price, and categorization (Low/Fair/High).

---

## Figure 3: Risk Assessment Framework (7-Point Scoring)

```mermaid
graph TD
    A["Vehicle for<br/>Valuation"]
    
    B1["Check 1:<br/>Odometer Anomaly<br/>KM < Age × 4500?"]
    B2["Check 2:<br/>Price Anomaly<br/>Asking < Market × 0.72?"]
    B3["Check 3:<br/>Document Gap<br/>RC Verified?"]
    B4["Check 4:<br/>Insurance<br/>Status Expired?"]
    B5["Check 5:<br/>Service<br/>History Missing?"]
    B6["Check 6:<br/>Accident<br/>History?"]
    B7["Check 7:<br/>Inspection Score<br/>< 65?"]
    
    C1["+ 25 points"]
    C2["+ 25 points"]
    C3["+ 20 points"]
    C4["+ 10 points"]
    C5["+ 15 points"]
    C6["+ 15 points"]
    C7["+ 12 points"]
    
    D["Aggregate Score<br/>0-100<br/>min(100, sum)"]
    
    E1["Score < 25:<br/>LOW Risk"]
    E2["Score 25-49:<br/>MEDIUM Risk"]
    E3["Score >= 50:<br/>HIGH Risk"]
    
    F["Generate Flags<br/>for User"]
    
    A --> B1 & B2 & B3 & B4 & B5 & B6 & B7
    
    B1 -->|Yes| C1
    B1 -->|No| C1
    B2 -->|Yes| C2
    B2 -->|No| C2
    B3 -->|Yes| C3
    B3 -->|No| C3
    B4 -->|Yes| C4
    B4 -->|No| C4
    B5 -->|Yes| C5
    B5 -->|No| C5
    B6 -->|Yes| C6
    B6 -->|No| C6
    B7 -->|Yes| C7
    B7 -->|No| C7
    
    C1 & C2 & C3 & C4 & C5 & C6 & C7 --> D
    
    D --> E1 & E2 & E3
    E1 & E2 & E3 --> F
    
    style A fill:#ffcccc
    style B1 fill:#ffe0e0
    style B2 fill:#ffe0e0
    style B3 fill:#ffe0e0
    style B4 fill:#ffe0e0
    style B5 fill:#ffe0e0
    style B6 fill:#ffe0e0
    style B7 fill:#ffe0e0
    style C1 fill:#ffcccc
    style C2 fill:#ffcccc
    style C3 fill:#ffcccc
    style C4 fill:#ffcccc
    style C5 fill:#ffcccc
    style C6 fill:#ffcccc
    style C7 fill:#ffcccc
    style D fill:#ff9999
    style E1 fill:#99ff99
    style E2 fill:#ffff99
    style E3 fill:#ff9999
    style F fill:#ccccff
```

**Figure 3 Explanation:**
Risk assessment runs 7 independent checks on the vehicle. Each check triggers if a risk indicator is present (e.g., unusually low odometer reading, heavily discounted price, missing documents). Points accumulate; final score determines risk level (Low/Medium/High). Each flag generates a human-readable explanation to help buyer understand the concern.

---

## Figure 4: Market Context Normalization Model

```mermaid
graph LR
    A["Adjusted<br/>Price<br/>from<br/>Inspection"]
    
    B1["City<br/>Factor<br/>Delhi: 1.03<br/>Mumbai: 1.06<br/>Bengaluru: 1.08"]
    
    B2["Fuel<br/>Factor<br/>Petrol: 1.00<br/>Diesel: 1.03<br/>CNG: 0.96<br/>Electric: 1.12"]
    
    B3["Ownership<br/>Penalty<br/>-3.5% per<br/>additional owner"]
    
    B4["Accident<br/>Penalty<br/>Major: -8%<br/>Minor: -3.5%"]
    
    B5["Service<br/>Bonus<br/>Complete: +4%<br/>Missing: -2.5%"]
    
    B6["Insurance<br/>Bonus<br/>Active: +2.5%<br/>Expired: -4%"]
    
    C["Calculate<br/>Combined<br/>Adjustment<br/>Factor"]
    
    D["Market Price =<br/>Adjusted Price ×<br/>All Factors"]
    
    E["Calculate<br/>Gap %<br/>(Predicted vs<br/>Market)"]
    
    F["Assign<br/>Label<br/>Low / Fair / High"]
    
    A --> B1 & B2 & B3 & B4 & B5 & B6
    B1 & B2 & B3 & B4 & B5 & B6 --> C
    C --> D
    D --> E
    E --> F
    
    style A fill:#c8e6c9
    style B1 fill:#e3f2fd
    style B2 fill:#e3f2fd
    style B3 fill:#fff3e0
    style B4 fill:#fff3e0
    style B5 fill:#f3e5f5
    style B6 fill:#f3e5f5
    style C fill:#ffe0b2
    style D fill:#c8e6c9
    style E fill:#b2dfdb
    style F fill:#c5e1a5
```

**Figure 4 Explanation:**
Market normalization takes the inspection-adjusted predicted price and applies six multiplicative factors: geographic demand (city), fuel type preference, ownership history, accident status, service completeness, and insurance validity. The combined adjustment factor reflects how the market values the specific vehicle in its specific context. Final market price enables price-gap analysis to identify underpriced (Low), fairly-priced (Fair), or overpriced (High) listings.

---

## Figure 5: Ownership Cost Simulation (3-Year Breakdown)

```mermaid
graph LR
    A["Purchase<br/>Price<br/>₹800k"]
    
    B1["Loan<br/>Calculation<br/>80% LTV<br/>10.5% APR<br/>60-month term<br/>→ ₹13.6k/mo EMI"]
    
    B2["Fuel Cost<br/>Annual KM ÷<br/>Mileage<br/>× Price/Liter<br/>→ ₹63k/yr"]
    
    B3["Insurance<br/>Age-based %<br/>+Diesel premium<br/>→ ₹14.7k/yr"]
    
    B4["Maintenance<br/>Base + Age ×<br/>component wear<br/>→ ₹19.5k/yr"]
    
    B5["Repair<br/>Reserve<br/>1.2% + age<br/>scaling<br/>→ ₹9.6k/yr"]
    
    C["Annual Total<br/>Cost = B2 + B3<br/>+ B4 + B5<br/>= ₹107k/yr"]
    
    D["3-Year Cost<br/>= Annual × 3<br/>= ₹321k"]
    
    E["EMI Cost<br/>= ₹13.6k × 60<br/>= ₹816k"]
    
    F["Total<br/>Commitment<br/>Purchase + 3yr cost<br/>= ₹800k + ₹321k<br/>= ₹1,121k"]
    
    A --> B1 & B2 & B3 & B4 & B5
    B2 & B3 & B4 & B5 --> C
    C --> D
    B1 --> E
    A & D & E --> F
    
    style A fill:#ffcccc
    style B1 fill:#ffe0b2
    style B2 fill:#fff9c4
    style B3 fill:#c8e6c9
    style B4 fill:#b2dfdb
    style B5 fill:#f8bbd0
    style C fill:#e1bee7
    style D fill:#e1bee7
    style E fill:#ffe0b2
    style F fill:#ff9999
```

**Figure 5 Explanation:**
Ownership cost simulation projects total financial commitment over 3 years. Includes loan EMI (largest component), annual fuel/insurance/maintenance/repairs. Total commitment helps buyers realize true cost-of-ownership (often 30-50% above purchase price). This transparency prevents "cheap purchase → expensive ownership" trap.

---

## Figure 6: User Workflow (Buyer Journey)

```mermaid
graph TD
    A["User Sign Up<br/>& Login"]
    
    B["Step 1:<br/>Valuation Form<br/>Enter Year, KM,<br/>Brand, Fuel,<br/>Transmission,<br/>Engine, Power,<br/>Asking Price"]
    
    C["Step 2:<br/>Inspection<br/>Checklist<br/>Engine Condition<br/>Tyre Condition<br/>Documents<br/>Accidents<br/>Service History"]
    
    D["Step 3 (Optional):<br/>Upload Evidence<br/>Photos, RC,<br/>Insurance, Service<br/>Documents"]
    
    E["Step 4:<br/>AI Decision<br/>Report Generated<br/>- Predicted Price<br/>- Market Price<br/>- Risk Assessment<br/>- Ownership Cost<br/>- Negotiation Range"]
    
    F["Step 5:<br/>View Report &<br/>Make Decision<br/>Buy / Walk Away"]
    
    G["Step 6 (Optional):<br/>Publish to<br/>Marketplace<br/>List for Resale"]
    
    H["Step 7 (Optional):<br/>Compare & Compete<br/>Select 2-4 cars<br/>Get Recommendation"]
    
    I["Step 8:<br/>View History<br/>& Export CSV"]
    
    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F -->|Buy| H
    F -->|Resell| G
    G --> I
    H --> I
    F -->|Walk| A
    
    style A fill:#c8e6c9
    style B fill:#e3f2fd
    style C fill:#fff3e0
    style D fill:#f3e5f5
    style E fill:#ffcccc
    style F fill:#fff9c4
    style G fill:#b2dfdb
    style H fill:#c5e1a5
    style I fill:#f8bbd0
```

**Figure 6 Explanation:**
Buyer workflow progresses linearly from signup through valuation form, inspection checklist, optional evidence upload, and AI report generation. Decision point follows: if buying, compare with other cars; if reselling, publish to marketplace. At each stage, user can review history and export data for external analysis.

---

## Figure 7: Admin Approval Workflow

```mermaid
graph TD
    A["New Listing<br/>Published<br/>by User"]
    
    B["Listing Status:<br/>PENDING"]
    
    C["Admin Dashboard<br/>View:<br/>Title, Price,<br/>Risk Flags,<br/>Inspection Score"]
    
    D1["Risk Assessment<br/>Review<br/>Score < 25?"]
    
    D2["Inspection<br/>Score > 65?"]
    
    D3["Evidence<br/>Present?"]
    
    E1["All Checks<br/>Pass"]
    
    E2["Some Risk<br/>Detected"]
    
    E3["High Risk<br/>or Missing<br/>Evidence"]
    
    F1["Admin Action:<br/>APPROVE"]
    
    F2["Admin Action:<br/>BLOCK<br/>Review Seller<br/>Pattern"]
    
    F3["Admin Action:<br/>HOLD FOR<br/>REVIEW"]
    
    G1["Listing Status:<br/>APPROVED<br/>Visible to Buyers"]
    
    G2["Listing Status:<br/>BLOCKED<br/>User Notified"]
    
    G3["Listing Status:<br/>HOLD<br/>Pending Investigation"]
    
    A --> B
    B --> C
    C --> D1 & D2 & D3
    D1 & D2 & D3 --> E1 & E2 & E3
    E1 --> F1
    E2 --> F2 & F3
    E3 --> F2
    F1 --> G1
    F2 --> G2
    F3 --> G3
    
    style A fill:#ffcccc
    style B fill:#ffe0b2
    style C fill:#e3f2fd
    style D1 fill:#fff3e0
    style D2 fill:#fff3e0
    style D3 fill:#fff3e0
    style E1 fill:#c8e6c9
    style E2 fill:#fff9c4
    style E3 fill:#ffcccc
    style F1 fill:#c8e6c9
    style F2 fill:#ffcccc
    style F3 fill:#fff9c4
    style G1 fill:#c8e6c9
    style G2 fill:#ffcccc
    style G3 fill:#fff9c4
```

**Figure 7 Explanation:**
Admin approval workflow vets listings before marketplace visibility. Checks risk score, inspection score, and evidence completeness. If all checks pass, listing is approved and visible to buyers. If major risks detected, listing is blocked and user notified (fraud prevention). If mixed signals, listing goes on hold for manual investigation. This three-tier system balances fraud prevention with marketplace liquidity.

---

## Figure 8: Inspection Checklist Scoring Logic

```mermaid
graph TD
    A["Inspection<br/>Checklist<br/>Score<br/>Starts at 100"]
    
    B1["Engine<br/>Condition"]
    B2["Tyre<br/>Condition"]
    B3["Documents<br/>Verified"]
    B4["Accident<br/>Signs"]
    B5["Service<br/>Records"]
    
    C1["Good: -0<br/>Average: -12%<br/>Poor: -28%"]
    C2["Good: -0<br/>Average: -8%<br/>Poor: -18%"]
    C3["Yes: -0<br/>No: -18%"]
    C4["None: -0<br/>Minor: -10%<br/>Major: -28%"]
    C5["Available: -0<br/>Unavailable: -12%"]
    
    D["Sum All<br/>Deductions"]
    
    E["Final Score =<br/>max(25, min(100,<br/>100 - Deductions))"]
    
    F["Condition Factor =<br/>0.85 + (Score/100 × 0.25)<br/>Range: 0.85 to 1.1"]
    
    G["Adjusted Price =<br/>Predicted Price ×<br/>Condition Factor"]
    
    A --> B1 & B2 & B3 & B4 & B5
    B1 --> C1
    B2 --> C2
    B3 --> C3
    B4 --> C4
    B5 --> C5
    C1 & C2 & C3 & C4 & C5 --> D
    D --> E
    E --> F
    F --> G
    
    style A fill:#fff9c4
    style B1 fill:#ffe0b2
    style B2 fill:#ffe0b2
    style B3 fill:#ffe0b2
    style B4 fill:#ffe0b2
    style B5 fill:#ffe0b2
    style C1 fill:#fff3e0
    style C2 fill:#fff3e0
    style C3 fill:#fff3e0
    style C4 fill:#fff3e0
    style C5 fill:#fff3e0
    style D fill:#f8bbd0
    style E fill:#f8bbd0
    style F fill:#c8e6c9
    style G fill:#c8e6c9
```

**Figure 8 Explanation:**
Inspection scoring follows a standardized algorithm: start with 100 points, deduct for each condition issue found. Final score floors at 25 (even poor vehicles have residual value) and caps at 100. Score directly influences purchase price through condition factor: excellent condition (88-100 score) adds 5-10% premium; poor condition (25-40 score) applies 15-20% discount.

---

## Figure 9: System Database Schema (ER Diagram)

```mermaid
graph LR
    U["USERS<br/>----------<br/>id: PK<br/>name<br/>email: UNIQUE<br/>password_hash<br/>is_admin<br/>status<br/>created_at"]
    
    P["PREDICTIONS<br/>----------<br/>id: PK<br/>user_id: FK<br/>year, km<br/>company, fuel<br/>transmission<br/>owner_type<br/>location, mileage<br/>engine, power<br/>predicted_price<br/>inspection_score<br/>market_price<br/>price_label<br/>created_at"]
    
    L["LISTINGS<br/>----------<br/>id: PK<br/>user_id: FK<br/>title, brand<br/>model_name<br/>year, km<br/>fuel, transmission<br/>city, price<br/>predicted_price<br/>inspection_score<br/>status<br/>created_at"]
    
    E["VEHICLE_EVIDENCE<br/>----------<br/>id: PK<br/>user_id: FK<br/>file_name<br/>stored_name<br/>document_type<br/>created_at"]
    
    U -->|1:N| P
    U -->|1:N| L
    U -->|1:N| E
    
    style U fill:#e3f2fd
    style P fill:#f3e5f5
    style L fill:#e8f5e9
    style E fill:#fff3e0
```

**Figure 9 Explanation:**
Three core tables: Users (credentials, admin flag, status), Predictions (valuation history with full vehicle specs and scores), Listings (marketplace cars published from predictions), Vehicle_Evidence (photo/document uploads linked to users). Relationships: one user has many predictions, many listings, many evidence files. This schema supports all platform operations from signup through marketplace transactions.

---

## Figure 10: Price Prediction Example (Specific Car)

```
Car: 2020 Maruti Swift, Delhi, First Owner
Input: year=2020, km=45000, brand=Maruti, fuel=Petrol, transmission=Manual, 
        engine=1200, power=83, inspection_score=88, asking_price=550000

PREDICTION CALCULATION:
───────────────────────
Base Price:                           ₹900,000

Age Penalty (4 years × -55k):           -₹220,000
KM Penalty (45000 × -0.45):              -₹20,250
Brand Bonus (Maruti: 0):                 ₹0
Fuel Bonus (Petrol: 0):                  ₹0
Transmission Bonus (Manual: 0):          ₹0
Owner Penalty (First: 0):                ₹0
Mileage Bonus (21km/l: 6 × 8k):          +₹48,000
Engine Bonus (200 cc above 1000: 200×70): +₹14,000
Power Bonus (13 bhp above 70: 13×2.5k):  +₹32,500
───────────────────────
Predicted Price (before condition):   ₹754,250

Inspection Score: 88/100
Condition Factor = 0.85 + (88/100 × 0.25) = 1.07
───────────────────────
Adjusted Price = 754,250 × 1.07:      ₹807,047

MARKET NORMALIZATION:
───────────────────────
City Factor (Delhi 1.03)
Fuel Factor (Petrol 1.0)
Ownership Factor (First owner: 1.0)
Accident Factor (None: 1.0)
Service Factor (Complete: 1.04)
Insurance Factor (Active: 1.025)

Market Price = 807,047 × 1.03 × 1.0 × 1.0 × 1.0 × 1.04 × 1.025: ₹859,000

FINAL DECISION REPORT:
───────────────────────
Predicted Fair Price:        ₹807,000
Market Price:                ₹859,000
Seller Asking Price:         ₹550,000

Gap Analysis:
Asking vs Predicted: (550k - 807k) / 807k = -31.8% → UNDERPRICED (RED FLAG)
Asking vs Market:   (550k - 859k) / 859k = -36.0% → MAJOR DISCOUNT

Risk Assessment:
Odometer Anomaly:    ✗ (45k km for 4 years = 11.25k km/yr, normal)
Price Anomaly:       ✓ (31% below predicted) → +25 points
Document Gap:        ✗ (verified)
Insurance:           ✗ (active)
Service:             ✗ (complete)
Accident:            ✗ (none)
Inspection:          ✗ (88/100, excellent)
───────────────────────
Total Risk Score: 25 → MEDIUM Risk

Flags:
⚠ "Asking price is substantially below market; verify legitimacy and ownership."

Negotiation Guidance:
Recommended Offer:   ₹720,000
Safe Maximum:        ₹815,000
Fair Range:          ₹726,000 - ₹888,000

Ownership Cost (3 years):
Monthly EMI:         ₹12,300 (80% loan @ 10.5%)
Fuel Cost:           ₹176,000
Insurance:           ₹40,000
Maintenance:         ₹52,500
Repair Reserve:      ₹18,000
───────────────────────
Total 3-Year Cost:   ₹299,000
Total Commitment:    ₹807k + ₹299k = ₹1,106,000

RECOMMENDATION:
✓ Price significantly below market; investigate before commitment
✓ Inspect thoroughly; verify ownership documents
✓ If documents clear, negotiate up from ₹550k toward ₹720k
✓ 3-year ownership will cost ~₹1.1M total
```

---

## Figure 11: Risk Scoring Scenarios

### Scenario A: High-Risk (Score 97/100)

```
Vehicle: 2018 Hyundai i20, Mumbai, 2nd Owner
Asking Price: ₹420,000 | Predicted: ₹680,000 | Market: ₹660,000

Risk Checks:
✓ Odometer: 65,000 km (age 6 yrs, expected 27k km/yr) → ANOMALY +25
✓ Price Gap: (420k - 660k) / 660k = -36% → ANOMALY +25
✓ Documents: RC NOT verified → +20
✓ Insurance: EXPIRED → +10
✓ Service: MISSING → +15
✓ Accident: MAJOR accident reported → +15
✓ Inspection: 42/100 (poor) → +12
───────────────────────
Total: 97/100 → HIGH RISK ⛔

Flags Generated:
1. "Odometer unusually low; verify reading."
2. "Price 36% below market; verify ownership."
3. "Documents not verified; high-risk transaction."
4. "Insurance expired; renewal needed immediately."
5. "Service history missing; repairs unverified."
6. "Major accident requires independent inspection."
7. "Inspection score well below recommended threshold."

RECOMMENDATION: ❌ DO NOT PROCEED without major red-flag clearance.
```

### Scenario B: Low-Risk (Score 5/100)

```
Vehicle: 2022 Maruti Swift, Bengaluru, 1st Owner
Asking Price: ₹720,000 | Predicted: ₹730,000 | Market: ₹750,000

Risk Checks:
✗ Odometer: 18,000 km (age 2.5 yrs, expected 7.2k km/yr) → OK
✗ Price Gap: (720k - 750k) / 750k = -4% → FAIR
✗ Documents: RC verified → OK
✗ Insurance: ACTIVE → OK
✗ Service: COMPLETE (dealer records) → OK
✗ Accident: NONE → OK
✗ Inspection: 90/100 (excellent) → OK
───────────────────────
Total: 0/100 → LOW RISK ✅

Flags Generated:
1. "No major automated risk signals detected. Complete physical inspection before purchase."

RECOMMENDATION: ✅ LOW-RISK transaction. Proceed with confidence.
```

---

End of Architecture & Workflow Diagrams Document
