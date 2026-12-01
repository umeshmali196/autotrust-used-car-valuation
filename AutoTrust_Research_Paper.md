**RESEARCH ARTICLE**

# AUTOTRUST – AI-POWERED USED-CAR VALUATION & BUYING DECISION PLATFORM

---

**Umesh Mahajan**  
*Department of MCA, Indira College of Engineering & Management, Pune*  
**PRN No.:** MC25OB1061 | **Roll No.:** SYMCA61

---

## Abstract

Used-car purchases are characterised by information asymmetry: a seller may know more than a prospective buyer about condition, history, and a reasonable asking price. This paper presents AutoTrust, a full-stack decision-support prototype for used-car valuation and marketplace use. The implemented system combines a deterministic, feature-based valuation model with an inspection checklist, context adjustment, transparent risk flags, ownership-cost estimation, negotiation guidance, comparison of up to four vehicles, and administrative moderation. Its purpose is not to certify a vehicle, detect fraud conclusively, or replace a licensed inspection; rather, it makes the assumptions used in a preliminary purchase decision explicit and actionable. A React/Vite client communicates with a Flask REST API; SQLite stores users, valuation history, listings, and locally uploaded evidence. The valuation core is a serialized Python `SimpleCarPriceModel`, not a trained machine-learning model. It uses age, distance travelled, encoded make, fuel, transmission, ownership category, mileage, engine displacement, and power; a five-item inspection score and a deterministic market-context layer modify the result. This paper documents the implementation, derives its decision rules, and specifies a reproducible evaluation protocol. No accuracy, fraud-detection, latency, or user-study results are claimed because the repository contains no labelled evaluation dataset or experiment logs. The contribution is therefore an auditable integration of early-stage valuation, condition, cost, and risk cues into one consumer-facing workflow, together with a clear empirical agenda for validating it.

**Keywords:** used-car valuation; decision support; interpretable rule systems; online marketplace; information asymmetry; vehicle inspection; risk communication

## 1. Introduction

The second-hand vehicle market is a classic setting of asymmetric information. Quality-relevant facts such as service records, accident damage, mileage integrity, ownership transfers, and the local demand for a vehicle may be incompletely observed by a buyer. Akerlof's analysis of markets with hidden quality explains why this asymmetry can reduce trust and impair efficient exchange [1]. A vehicle's value is also multi-attribute: model year, distance travelled, make, fuel, powertrain, ownership, and condition jointly influence the amount a buyer may reasonably consider. The hedonic-pricing view is useful here because it treats market price as a function of observable characteristics rather than as a single intrinsic quantity [2].

Existing online listings expose many attributes but leave buyers to consolidate them. A standalone estimator may return a number without recording the condition assumptions behind it; a checklist may identify concerns without relating them to price; a listing page may not offer a clear purchase-cost view. AutoTrust addresses this workflow gap through a local web application that converts supplied vehicle information into a structured decision report. The platform stores a user's valuations, allows a valuation to be turned into a listing, provides marketplace browsing and comparison, and gives an administrator visibility into users, listings, and aggregate valuation data.

The paper deliberately distinguishes implemented functionality from a research roadmap. The codebase contains a deterministic fallback model and hand-authored adjustment rules. Although the `/api/model-info` route describes a possible RandomForestRegressor path, the included training script only serializes `SimpleCarPriceModel`; no labelled training dataset, trained Random Forest, model-metrics file, or held-out evaluation is present. Accordingly, AutoTrust is best characterised as an interpretable rule-based prototype, not as a validated AI valuation engine.

## 2. Problem Statement and Study Scope

The operational problem is not merely to estimate a number for a used vehicle. A prospective buyer must decide under incomplete information whether an asking price appears plausible, what visible condition inputs imply, which questions need verification, how recurring ownership costs affect affordability, and how one candidate compares with another. A seller likewise needs a repeatable way to record vehicle attributes and publish a listing. The platform administrator needs a basic mechanism to observe activity and intervene when an account or listing requires action. Existing single-purpose tools often address only one of these decisions.

Let \(x\) denote vehicle features supplied by the user, \(q\) checklist-derived condition information, \(z\) market-context fields, and \(a\) the asking price, if given. AutoTrust maps these inputs to a decision report \(D = \{P_a, P_m, L, R, O, N\}\), where \(P_a\) is the adjusted preliminary price, \(P_m\) is the contextual benchmark, \(L\) is a Low/Fair/High label, \(R\) is a risk-warning object, \(O\) is an ownership-cost object, and \(N\) is negotiation guidance. The formulation describes software behaviour; it does not state that \(P_a\) equals an actual transaction price, that \(R\) identifies fraudulent conduct, or that \(N\) constitutes financial advice.

The study is scoped to source-code-grounded documentation of this prototype. It does not claim a causal effect on buyer outcomes, a market-wide estimate, a comparison with commercial providers, or a validation of vehicle condition. Such claims require data and study procedures not present in the repository. The focus is therefore the design rationale, traceable implementation, and evaluation plan for a transparent consumer decision-support workflow.

## 3. Objectives and Research Questions

The study has four objectives: (i) implement a transparent initial valuation from routinely available vehicle attributes; (ii) connect valuation with condition, local context, cost, and risk cues; (iii) support a complete buyer/seller/admin workflow while retaining a valuation history; and (iv) define an empirical protocol to assess value and safety claims before deployment.

The research questions are:

**RQ1.** How can a consumer-facing prototype combine preliminary valuation, inspection inputs, market context, and ownership costs in one interpretable report?

**RQ2.** Which rules, data flows, and access controls are necessary to make the resulting workflow traceable to a user and an administrator?

**RQ3.** How should the current prototype be evaluated without representing unmeasured accuracy or fraud-detection performance as fact?

## 4. Related Work and Research Gap

Hedonic models formalise the idea that differentiated goods can be valued through their attributes [2]. Modern regression methods can model nonlinear effects and interactions, while random forests aggregate randomized decision trees to improve predictive performance [3]. Recent used-car work likewise argues for transparent feature effects in price prediction and reports age, make, and engine capacity as influential attributes [4]. These studies motivate an eventual data-driven valuation model, but they do not validate the particular coefficients used by AutoTrust.

Explainability research cautions that prediction alone is insufficient when a user must act on a recommendation. Local, interpretable explanations can expose the basis of a prediction [5], and additive feature-attribution methods have made such explanations practical for complex models [6]. AutoTrust takes the more modest approach of exposing its actual fixed calculations and flags. This is auditable but does not establish that the rules are calibrated or complete.

Fraud and quality uncertainty remain material in used-car transactions. A study of used-car advertisements developed a statistical approach to identifying suspicious odometer patterns and noted seller-level applicability [7]. General anomaly-detection research also shows the diversity of unsupervised detection methods [8]. AutoTrust does not implement those statistical or learned methods. Its risk score is a rule-based warning mechanism triggered by conditions such as unusually low mileage for age, a very low asking price, missing document confirmation, missing service history, accident declarations, low inspection score, and multiple listings by one seller. Its output must therefore be read as a prompt for verification, not evidence of fraud.

The gap addressed is integration and traceability at prototype level. Prior valuation studies commonly optimise a price predictor; marketplace systems commonly organise listings. The implemented AutoTrust workflow joins an explainable preliminary valuation, user-entered inspection conditions, a deterministic contextual benchmark, cost estimation, comparison, history, and moderation. Its research contribution is not a novel trained predictor or proven fraud detector; it is an auditable system design that makes the scope and limits of these consumer decision aids explicit.

## 5. Research Methodology

This work follows a design-and-build methodology centred on artifact analysis. The repository was inspected across the frontend, Flask service, persistence schema, dependency manifests, model scripts, serialized model path, routes, and client/API interactions. An implementation trace was produced for every substantive claim. A claim is designated **implemented** only where a source-code path executes it; it is **proposed** where the repository mentions a future model or external integration but does not implement it. The resulting architecture and rules were then translated into the system model and evaluation protocol.

The unit of analysis is the application artifact, not a survey respondent or a sale transaction. Evidence for capabilities comes from route implementations, database definitions, and component behaviour. For example, the prediction route stores a user-owned valuation and returns a structured decision object; the comparison route accepts at least two and at most four candidates; and the client renders returned risk, cost, and negotiation fields. No repository data establishes prediction error, true-positive fraud rate, or user satisfaction. This distinction prevents implementation testing from being misrepresented as empirical effectiveness.

The artifact-analysis criteria were functional traceability, interpretability, scope clarity, persistence of key decision data, and access control. Functional traceability asks whether a reported feature has a concrete API or client path. Interpretability asks whether a user can identify factors affecting an output. Scope clarity asks whether interface language matches the system's evidence. Persistence asks whether a decision can be revisited through history or listing records. Access control asks whether user/admin paths are separated and blocked users are denied. These criteria are appropriate for an early prototype and provide a basis for later empirical validation.

## 6. Proposed System

### 6.1 Architecture

Figure 1 depicts the implemented deployment. The browser client authenticates with a locally stored bearer token. The API uses HMAC-SHA256 signed JWT-like tokens, password hashes generated through Werkzeug, and route decorators for authenticated and administrator-only operations. SQLite persists application records. Evidence files are saved in a local upload directory after extension checks; the current upload-serving route is public, so production deployment requires stronger authorization and object storage controls.

```mermaid
flowchart LR
  U[Buyer / seller / administrator] --> R[React 19 + Vite client]
  R -->|Axios + Bearer token| F[Flask REST API]
  F --> A[Authentication and role checks]
  F --> V[Rule-based valuation and decision functions]
  F --> S[(SQLite: users, predictions, listings, vehicle_evidence)]
  F --> E[Local uploads directory]
  V --> M[Pickled SimpleCarPriceModel]
```

**Figure 1. Implemented AutoTrust architecture.** The model, decision rules, API, and database are deployed together as a Flask application; this is a monolithic prototype rather than a microservice system.

Table 1 summarises the confirmed technologies.

| Layer | Implemented technology | Function |
|---|---|---|
| Client | React 19, Vite, React Router, Axios, Recharts | forms, reports, views, charts |
| Service | Python Flask, Flask-CORS | REST endpoints and decision rules |
| Persistence | SQLite | users, predictions, listings, evidence metadata |
| Authentication | Werkzeug hashes; custom HMAC token | sign-up, login, protected routes |
| Valuation | Python `SimpleCarPriceModel`, pickle | deterministic preliminary price |

### 6.2 Workflow

The user enters year, kilometres, make, model description, city, fuel, transmission, ownership category, mileage, engine, power, asking price, and condition inputs. The API validates year and kilometres; defaults are supplied for omitted optional attributes. It calculates an inspection score, predicts a base value, adjusts it by inspection condition, derives a context benchmark and label, computes risk, cost, and negotiation data, and writes the valuation to `predictions`. The client displays the decision report. A user may upload evidence, publish a listing, compare two to four saved valuations/listings, or export history. Administrators can examine aggregated summaries and block users or change listing status.

```mermaid
sequenceDiagram
  participant C as Client
  participant A as Flask API
  participant M as Valuation rules
  participant D as SQLite
  C->>A: POST /api/predict (authenticated inputs)
  A->>M: inspection -> base price -> context -> risk/cost/advice
  M-->>A: decision report
  A->>D: save prediction
  A-->>C: price, range, flags, costs, guidance
  C->>A: optional listing, comparison, export, or evidence request
```

**Figure 2. Valuation-to-decision workflow.** Uploaded evidence is recorded separately and is not analysed by the valuation model.

### 6.3 Data Design

The `users` table holds identity, password hash, administrator flag, status, and creation time. `predictions` captures both the base input features and decision-relevant fields including inspection score, market price, and price label. `listings` stores seller-owned marketplace data and status. `vehicle_evidence` stores metadata for locally uploaded photo or document files. Foreign keys express user ownership; application code, rather than database constraints, currently enforces much of the authorization logic.

## 7. System Design, Methodology, and Algorithms

### 7.1 Base valuation and condition adjustment

For a row of encoded vehicle features, the included model calculates

$$P_b = 900000 - 55000a - 0.45k + 35000c + 18000f + 45000t - 30000o + 8000(m-15) + 70(e-1000) + 2500(p-70),$$

where (a) is age in years; (k) is kilometres; (c,f,t,o) are encoded make, fuel, transmission, and owner category; and (m,e,p) are mileage, engine displacement, and power. The result is floored at INR 50,000. The source code maps only Maruti, Hyundai, Honda; Petrol, Diesel, CNG; Manual, Automatic; and First through Fourth+ ownership into this model. Values outside those mappings fall back to zero. Thus interface choices such as Tata, Mahindra, Toyota, Kia, and Electric are accepted by the UI but are not separately represented in the base model—a limitation that must be corrected before empirical use.

The inspection score starts at 100 and deducts fixed amounts for engine condition, tyre condition, document confirmation, accident signs, and service-record availability, bounded to [25,100]. The adjusted valuation is

$$P_a = \max(50000, P_b(0.85 + 0.25S/100)),$$

where (S) is the inspection score. This calculation makes condition influence visible, but it has not been calibrated against expert assessment or transaction data.

### 7.2 Context benchmark and price label

The system then constructs a benchmark using city and fuel factors plus ownership, accident, service, and insurance modifiers:

$$P_m=P_a C_{city}C_{fuel}(1-P_{owner}-P_{accident}+B_{service}+B_{insurance}).$$

Seven city multipliers and four fuel options are embedded in the code. A gap below -7% labels the preliminary price Low; a gap above 7% labels it High; otherwise it labels it Fair. These factors are developer-authored constants, not a live market feed. The displayed fuel-price/demand snapshot is explicitly labelled a non-live demo feed.

### 7.3 Risk, cost, negotiation, and comparison

Risk is the capped sum of triggered flags. The engine adds points for low kilometres relative to age, asking price below 72% of the benchmark, unverified documents, expired insurance, missing service history, accident information, low inspection score, and three or more seller listings. Scores below 25 are Low, 25–49 Medium, and 50 or above High. The score indicates the number and severity of coded signals; it does not classify confirmed fraud.

For up to three selected ownership years, the service estimates fuel/charging, insurance, maintenance, repair reserve, a 60-month EMI at 10.5% annual interest and 80% financing, plus total commitment. Its monthly instalment uses the standard annuity equation (EMI=Lr(1+r)^n/((1+r)^n-1)). Negotiation advice bounds a recommended offer using preliminary value, benchmark, and risk score. Comparison ranks at most four user-provided candidates using inspection, inverse risk, and total-commitment terms, and sets resale to 88% of input price. These are decision heuristics, not learned recommendations.

### 7.4 Decision-report composition

The report deliberately keeps its decision layers separate. The first layer is a preliminary value and a 10% interval around that value. The second is the condition-dependent inspection score. The third is the static market benchmark and Low/Fair/High label. The fourth communicates triggered risk checks in natural language. The final layers estimate commitment and formulate offer bounds. Keeping these layers separate is preferable to a single opaque trust score because they have different sources and uncertainty: mileage and model year are supplied values, inspection items are self-reported observations, city factors are fixed constants, and finance values are assumptions.

The architecture also separates the decision report from marketplace publication. A report may exist without a listing, and a listing may store its own asking price, status, and descriptive data. The client permits publication from a report, while the server retains the listing record and an administrator can later update its status. This separation allows a later version to add evidence review between report creation and public visibility. In the current version new listings are stored as approved, so that review state is a required redesign rather than a present safeguard.

### 7.5 Data-flow and persistence rationale

Persisting valuation inputs with outputs serves reproducibility. A history record contains vehicle year, kilometres, categorical fields, numeric specifications, context declarations, inspection score, preliminary price, benchmark, and price label. It allows the owner to export a CSV history and supports aggregate counts and mean-price charts in the administration view. It is not a model-training dataset by default: records may contain defaults, self-reported declarations, repeated valuations, or prices never realised in a sale. Any future training corpus must include provenance, deduplication, consent, actual sale outcomes, and a frozen schema version.

Evidence upload is separated from prediction. The system accepts JPG, JPEG, PNG, WEBP, and PDF files, limits each request to five files, creates a timestamped stored filename, and records original name, stored name, user, document type, and creation time. It neither extracts text nor checks authenticity. This can support later human review, but it must not be described as document verification in the present implementation.

## 8. Implementation and Results Status

The prototype implements sign-up/login for users and administrators, protected valuation/history/listing/compare APIs, CSV history export, local evidence upload, marketplace filtering, and an administrative analytics view. The database inspected for this draft contains user, prediction, and listing records; these records are application data, not a labelled experimental dataset. No test suite, benchmark protocol, performance log, expert labels, actual sale prices, or user-study instrument is included.

**Figure 3. Development database snapshot.** The accompanying chart reports only the local SQLite record counts available when this manuscript was generated. It is included to document the populated development database and must not be interpreted as a deployment, market, or experimental sample.

**Figure 4. Recorded valuation entries by fuel field.** The accompanying chart illustrates the fuel values stored in the development database, including incomplete legacy entries. It demonstrates the need for a curated, representative data-collection protocol before any model evaluation.

Therefore Table 2 intentionally contains no fabricated outcome values.

| Evaluation question | Dataset / procedure | Metric | Current status |
|---|---|---|---|
| Valuation quality | Time-separated labelled sale records | MAE, RMSE, MAPE, R² | To be populated after experimentation |
| Condition validity | Expert and user checklist ratings for same vehicles | weighted agreement, Spearman correlation | To be populated |
| Risk utility | Independently adjudicated red-flag cases | precision, recall, F1, false-alarm rate | To be populated |
| User usefulness | task-based buyer/seller study | completion, decision time, SUS/qualitative feedback | To be populated |
| API performance | scripted authenticated requests | median/p95 latency, error rate | To be populated |

### 8.1 API and access-control design

The public API surface contains health and authentication routes. User routes require a bearer token and provide model information, prediction, history retrieval/deletion/export, marketplace retrieval and creation, evidence upload, market-demo retrieval, and vehicle comparison. Administrator routes provide a dashboard summary and status updates for users and listings. The request guard verifies the token signature and expiry, retrieves the user record, and denies blocked users. The administrator wrapper then accepts a database administrator flag or an email present in the configured administrator-email list. This design is sufficient to demonstrate role separation in a prototype, but it should be reviewed before deployment because an environment-controlled email list is an authorization policy rather than a full administrative governance model.

The prediction endpoint is the principal integration point. It accepts JSON and returns the persisted prediction identifier plus all intermediate decision outputs needed by the dashboard: adjusted price, 10% price range, benchmark, label, snapshot, inspection score, risk assessment, ownership-cost object, and negotiation object. This response contract allows the front end to render a report without repeating business calculations. It also permits a later evaluation service to record both input and output versions, provided that model version, coefficient set, and data provenance are additionally persisted.

### 8.2 Feature and rule traceability

Table 3 links the prominent decision outputs directly to inputs and implementation logic. This traceability is important because the visible user interface permits more categories than the base predictor encodes. A future data-driven model should replace integer category maps with fitted preprocessing artifacts and should report unknown-category behaviour explicitly.

| Output | Inputs used | Implemented logic | Interpretation boundary |
|---|---|---|---|
| Base price | year, km, encoded make/fuel/transmission/owner, mileage, engine, power | fixed linear additions and deductions | preliminary estimate only |
| Inspection score | engine, tyres, documents, accident signs, service records | deductions from 100; clipped to 25–100 | self-reported checklist score |
| Market benchmark | adjusted price, city, fuel, ownership, accident, service, insurance | static multiplicative factors | not a live price feed |
| Risk score | mileage pattern, asking price, inputs, seller listing count | capped weighted flags | warning, not fraud finding |
| Ownership cost | price, fuel, mileage, city snapshot, age, annual km | cost assumptions and EMI formula | illustrative budget estimate |
| Value score | inspection, risk, total commitment | fixed comparison formula | relative heuristic only |

### 8.3 Evaluation protocol

For valuation, collect licensed or consented records containing vehicle features and completed transaction price. Deduplicate records, document exclusions, reserve a temporally later test split, and compare the current rule system with a transparent linear/hedonic baseline and a properly trained tree ensemble. Report MAE, RMSE, MAPE, R², confidence intervals across resampling, and error slices by city, fuel, make, age band, and price band. Any model must be trained only on the training partition, including encoders and imputation.

For risk flags, create a ground-truth protocol instead of treating flags as fraud labels. Independent inspectors or document reviewers should classify each case and specify which evidence is sufficient. Report false positives separately because a high-stakes buyer warning can impose real costs. For usability, recruit representative users, define comparable purchasing tasks, log completion time and report comprehension of each output, then obtain informed consent. Security testing should include token expiration, cross-user data access, upload authorization, malformed input, and blocked-user checks.

For a numerical valuation test set of (N) completed sales with actual prices (y_i) and estimates \(\hat{y_i}\), mean absolute error is (MAE=N^{-1}\sum_i|y_i-\hat{y_i}|), root mean squared error is (RMSE=\sqrt{N^{-1}\sum_i(y_i-\hat{y_i})^2}), and MAPE is (100N^{-1}\sum_i |(y_i-\hat{y_i})/y_i|). Metrics should be accompanied by the median absolute error because price distributions can be skewed. For binary risk labels, precision, recall, and F1 must be reported with class prevalence and confidence intervals; a high F1 alone can conceal unacceptable false warnings or missed cases.

### 8.4 Data-collection and governance plan

A credible valuation study requires records that correspond to completed transactions rather than advertised prices alone. The proposed data record therefore contains a vehicle identifier that is pseudonymised for research, manufacture year, kilometres, make, model, fuel, transmission, owner count, mileage, engine, power, city, inspection observations, listing date, sale date, and completed transaction price. Optional fields such as accident declarations, service-record availability, insurance status, and asking price should retain an explicit missing-value code instead of being silently converted to a favourable default. This distinction is particularly important for used-car data, because missing evidence is itself relevant to a buyer's decision.

Data may be acquired only from licensed public datasets, partner marketplaces with written permission, or participants who give informed consent. Before modelling, duplicate listings, impossible years, negative distances, incompatible fuel/engine combinations, and repeated reposts must be identified. The data owner, collection date, geographic coverage, licence, field definitions, and all removal rules should be written into a data card. A separate model card should identify the intended use, excluded uses, feature list, preprocessing version, training period, test period, known failure modes, and performance by relevant market segment. These records enable another student or evaluator to reproduce the study and distinguish data limitations from model limitations.

| Data-management stage | Required action | Reason for the study |
|---|---|---|
| Acquisition | Record source, permission/licence, collection date, and coverage | Establishes lawful provenance and representativeness |
| Cleaning | Preserve raw data; log duplicates, exclusions, and corrections | Prevents hidden changes to the evaluation set |
| Splitting | Hold out a later time period and prevent duplicate vehicles across partitions | Reduces leakage from repeated listings |
| Training | Fit encoders, imputers, and model parameters only on the training partition | Makes performance estimates meaningful |
| Evaluation | Report aggregate and subgroup error with uncertainty | Shows whether results generalise across vehicle segments |
| Retention | Remove direct identifiers and define deletion/retention periods | Reduces privacy risk for sellers and buyers |

The local SQLite history is not a substitute for this corpus. Its valuations may use default values, records may be repeated by the same user, and the stored predicted value is not a verified sale target. It can help test database persistence, export, and interface behaviour, but it should not be reused as a training or accuracy-evaluation dataset without the additional outcome, provenance, and consent fields described above.

### 8.5 Prototype test-case specification

Before field evaluation, the application can be tested through deterministic functional cases. Such testing does not demonstrate market accuracy; it confirms that expected inputs lead to consistent outputs and that warnings appear at the intended decision boundaries. Each test should state the input payload, expected output property, observed output, software version, tester, and date. The test suite should run after changes to mapping tables, inspection deductions, risk thresholds, finance assumptions, authentication logic, or database migrations.

| Test area | Example controlled case | Expected property, not a research result |
|---|---|---|
| Input validation | Missing year, negative kilometres, or invalid year range | API rejects invalid payload with an explanatory response |
| Inspection | Poor engine, poor tyres, unverified documents, major accident signs | Score is reduced but remains within the 25–100 bound |
| Market context | Same vehicle with changed city/service/insurance declarations | Static context benchmark changes according to configured rules |
| Risk warning | Old vehicle with unusually low kilometres and unverified documents | Relevant caution flags are returned and risk level is recalculated |
| Ownership cost | Petrol and diesel vehicles with identical usage inputs | Fuel component reflects configured fuel-price assumptions |
| Comparison | Two to four candidate vehicles | Candidates are sorted by the implemented value-score calculation |
| Access control | Blocked user or non-administrator request | Protected data/action is rejected by the relevant route |
| Evidence upload | Allowed and disallowed file extensions | Allowed local files are recorded; unsupported files are rejected |

The test report should distinguish a pass/fail software check from an empirical outcome. For example, verifying that an old vehicle with low declared mileage triggers a warning proves only that the rule executes. It does not establish that the vehicle has an altered odometer. Likewise, a stable output after changing a feature confirms deterministic code behaviour but does not prove that the corresponding price adjustment matches a local sale. This distinction is central to responsible reporting of the AutoTrust prototype.

### 8.6 Buyer-facing verification protocol

AutoTrust is most useful when its report is paired with a structured verification process. The buyer should first enter vehicle details and preserve the source of each declaration: listing, registration certificate, service invoice, insurer record, or physical observation. The resulting preliminary price and range should be used to frame questions, not to accept an asking price automatically. Before payment, the buyer should arrange an independent mechanical inspection, compare chassis and engine identifiers where legally appropriate, verify ownership-transfer requirements with authorised sources, and review insurance/service documentation through the relevant issuer or workshop. The application should make clear that uploaded evidence is not verified by the prototype.

The five implemented checklist fields provide a practical minimum: engine condition, tyre condition, document confirmation, accident signs, and service-record availability. A buyer can supplement these with a road test, brake and suspension examination, tyre-age check, battery check, emissions/registration compliance check, and a written account of any repair estimate. High-risk warnings should trigger a pause and further verification; they should not be interpreted as a legal accusation. Conversely, a low score means that no major automated signal was triggered by the entered data, not that the vehicle is guaranteed safe.

This protocol gives the negotiation output an appropriate role. A recommended offer or safe maximum is an illustrative boundary derived from the code's assumptions about price, market context, and risk. It should be revised when a qualified inspection discovers work that was not represented in the input data. By documenting the sequence from user input to independent verification, the paper positions AutoTrust as decision support for a buyer's due diligence rather than as a substitute for an engineer, insurer, regulator, or legal authority.

### 8.7 Explainability and decision communication

The usefulness of a consumer decision tool depends on whether a buyer can distinguish a measured fact from an assumption. AutoTrust therefore presents several separate outputs rather than one universal trust label: a preliminary value, a price interval, an inspection score, a market-context benchmark, risk flags, an ownership-cost estimate, and negotiation guidance. This separation makes the report easier to question. For example, a user who disputes an inspection item can correct that item and recalculate; a user who lacks a service record can see that the missing information affects a warning rather than being hidden inside an opaque price.

Each user-facing output should explain its evidence source. Vehicle year and kilometres are entered claims unless verified against a record. Inspection observations are user or inspector assessments. City and fuel modifiers are configured prototype constants. Fuel prices in the market snapshot are explicitly a demo feed. Ownership cost is a scenario derived from annual kilometres, fuel economy, vehicle age, and finance assumptions. A risk flag is a request for further checking. Showing this provenance beside the result is preferable to presenting an artificial certainty score, particularly because errors in price or risk information can cause a buyer to spend money unnecessarily or overlook a genuine concern.

| Decision element | What the user should see | Appropriate interpretation |
|---|---|---|
| Preliminary value | Estimated amount and 10% range | Starting point for comparison, not a guaranteed sale price |
| Inspection score | Checklist items and deductions | Summary of supplied observations, not a certified inspection |
| Price label | Low, Fair, or High against configured context | Prototype benchmark, not a live marketplace quotation |
| Risk assessment | Score, level, and individual warning flags | Due-diligence prompts, not proof of fraud |
| Ownership cost | Itemised fuel, insurance, maintenance, repairs, and finance | Scenario budget, sensitive to assumptions |
| Negotiation advice | Offer range and reasons | Discussion aid, to be revised after independent inspection |

The client can support this communication through plain-language tooltips, visible defaults, and explicit warnings before evidence upload or listing publication. A future study should test whether users understand each label and whether the report changes their ability to identify missing information. Until then, interface clarity is a design objective rather than a demonstrated behavioural effect.

### 8.8 Deployment, maintenance, and operational readiness

The present application is appropriate for local academic demonstration, not unattended public deployment. It persists data in a local SQLite file, serves uploaded files from a local directory, and uses development-oriented configuration. A production version would require a managed database, private object storage, server-side access checks for every evidence file, encrypted transport, environment-managed secrets, backup and restore procedures, monitoring, and a written incident-response process. The default JWT secret must never be retained in a deployed environment, and administrator creation should be limited to an authorised institutional workflow rather than a public sign-up route.

Operational maintenance also applies to decision rules and future models. City factors, fuel assumptions, repair reserves, and finance terms should be versioned with an effective date and source. A saved valuation should retain the rule version used to produce it so that a later change does not silently alter the historical report. When a trained model replaces the rule-based model, the application should record model version, feature schema, training-data period, evaluation summary, and approval date. New versions should be evaluated against a fixed holdout set before release and should retain a rollback path if errors or unfair segment performance are found.

| Operational area | Minimum prototype-to-production action | Reason |
|---|---|---|
| Identity and roles | Controlled administrator provisioning; stronger session lifecycle | Prevents unauthorised administrative action |
| Evidence storage | Private object storage and owner/reviewer authorization checks | Protects registration and insurance documents |
| Configuration | Environment variables, secret rotation, restrictive CORS | Reduces exposure of development defaults |
| Rules and assumptions | Version city/fuel/finance parameters with effective dates | Makes reports reproducible and auditable |
| Model updates | Store model card, evaluation report, and rollback version | Prevents unreviewed predictive changes |
| Monitoring | Log access, failed uploads, errors, and status changes | Supports troubleshooting and incident review |

These steps do not enlarge the research claims of the current prototype. They define the engineering controls necessary before AutoTrust could be tested with real users or sensitive vehicle documentation. Including them clarifies the boundary between a demonstrated academic artifact and a responsible operational service.

## 9. Ethical, Privacy, and Security Considerations

Vehicle and transaction data can be personal data when linked to an account, location, registration document, or seller contact details. The current system collects name, email, password hash, prediction history, and uploaded vehicle evidence. Its interface itself warns that files are stored locally for this development project. Deployment should obtain explicit consent for each purpose, minimise collected data, define a retention/deletion policy, restrict evidence access to the owner and authorised reviewers, and avoid publishing documents through a public upload route. Raw registration certificates, insurance records, and service invoices should not be treated as generic image assets.

Automated decision support can also create overreliance. The application should present prices, flags, and recommendations with uncertainty and clear calls to inspect the vehicle and verify independent records. A Low risk score should not be phrased as approval; a High score should not label a seller fraudulent. During a field study, researchers should monitor whether users understand this distinction and whether errors differ by vehicle price, region, make, fuel type, or seller category. These safeguards align the system's language with its actual evidentiary limits.

## 10. Discussion

AutoTrust's strongest property is traceability. A user can see that a score was affected by a declared condition or missing record and can inspect the report components rather than receiving an unexplained price. Persisted prediction history and an administrative dashboard also establish a practical feedback surface for later study. The system is appropriately useful as a pre-screening aid: it can organise questions to ask a seller and quantify assumptions consistently.

However, the rules are not evidence of an accurate market price or an authentic vehicle history. Inputs are self-reported; file upload does not verify documents; the API does not obtain a VIN, registration, insurer, service-provider, or third-party market record. The listing creation endpoint writes new listings as `approved`, despite the interface describing an approval workflow. Risk flags and value scores are susceptible to input manipulation. These issues rule out claims of fraud detection, vehicle verification, live market intelligence, or production readiness.

## 11. Limitations and Future Work

The current model is a hand-authored deterministic formula rather than a trained model. It has narrow categorical encodings, static city/fuel constants, no uncertainty interval, no image or document analysis, and no calibration to sale prices. Its financial assumptions are fixed and may not reflect a user's lender, fuel tariff, driving pattern, or maintenance condition. SQLite and local file storage suit development but not a multi-user production system. Authentication lacks refresh/revocation mechanisms, secure deployment defaults, rate limiting, and fine-grained evidence authorization.

Future work should first obtain lawful, representative transaction data and expert condition labels; train and compare models transparently; quantify uncertainty; and audit errors across market segments. Production development should add validated vehicle-history and document-verification integrations, private evidence access, server-side file scanning, audit logging, consent/data-retention controls, and a listing state machine that begins at pending. A field study should test whether transparent reports improve decision quality without creating unjustified confidence.

## 12. Conclusion

This paper analysed and documented AutoTrust as implemented. The system is a React/Flask/SQLite prototype that unifies an interpretable rule-based preliminary valuation with checklist-derived condition adjustment, static context factors, risk communication, cost estimation, negotiation guidance, comparison, marketplace functions, and role-based administration. The research contribution is a transparent end-to-end decision-support workflow and an honest validation plan. It is not a claim that the present repository contains a trained, accurate machine-learning model or a validated fraud detector. Establishing those stronger claims requires labelled data, reproducible experiments, independent ground truth, and security hardening.

## References

[1] G. A. Akerlof, “The market for ‘lemons’: Quality uncertainty and the market mechanism,” *The Quarterly Journal of Economics*, vol. 84, no. 3, pp. 488–500, 1970, doi: 10.2307/1879431.

[2] S. Rosen, “Hedonic prices and implicit markets: Product differentiation in pure competition,” *Journal of Political Economy*, vol. 82, no. 1, pp. 34–55, 1974, doi: 10.1086/260169.

[3] L. Breiman, “Random forests,” *Machine Learning*, vol. 45, pp. 5–32, 2001, doi: 10.1023/A:1010933404324.

[4] M. C.-K. Lai, H. C. W. Lau, and S. Zhao, “Explainable used car pricing: A machine learning framework with analysis of marginal effects,” *IEEE Transactions on Engineering Management*, vol. 73, pp. 305–321, 2025, doi: 10.1109/TEM.2025.3635464.

[5] M. T. Ribeiro, S. Singh, and C. Guestrin, “Why should I trust you?: Explaining the predictions of any classifier,” in *Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining*, 2016, pp. 1135–1144, doi: 10.1145/2939672.2939778.

[6] S. M. Lundberg and S.-I. Lee, “A unified approach to interpreting model predictions,” in *Advances in Neural Information Processing Systems 30*, 2017, pp. 4765–4774.

[7] J. V. Hlaváček, “Identifying odometer fraud in used car market data,” *Transport Policy*, vol. 60, pp. 84–92, 2017, doi: 10.1016/j.tranpol.2017.07.018.

[8] M. Goldstein and S. Uchida, “A comparative evaluation of unsupervised anomaly detection algorithms for multivariate data,” *PLOS ONE*, vol. 11, no. 4, e0152173, 2016, doi: 10.1371/journal.pone.0152173.

## Appendix A. Implemented decision-report field dictionary

This appendix documents the main fields exchanged by the implemented prediction route and rendered by the AutoTrust dashboard. It supports reproducibility of the prototype description: an evaluator can compare this field dictionary with the request sent to the API and with the report shown to a user. It is not a data-collection form or a claim that every field is independently verified. Unless a future integration adds an authorised external source, the vehicle details and condition declarations remain user-supplied inputs.

The required minimum inputs are manufacturing year and kilometres driven. The interface also accepts brand/company, model and variant description, fuel, transmission, owner type or count, city, mileage, engine, power, asking price, accident history, service-history declaration, insurance status, body type, colour, registration state, annual kilometres, and ownership period. Some fields have prototype defaults when omitted. A research deployment should avoid treating defaults as observed facts and should preserve a flag showing whether a value was entered, inferred, or unavailable.

| Input group | Principal fields | Role in the implemented prototype |
|---|---|---|
| Vehicle identity | year, brand/company, model name, variant, body type, colour, registration state | Describes the candidate vehicle; only a limited set of categories is encoded by the base rule model |
| Usage and specification | kilometres, mileage, engine, power, fuel, transmission, owner type/count | Provides inputs used by the deterministic price calculation and cost scenario |
| Market context | city, asking price, accident history, service history, insurance status | Applies configured benchmark factors and activates relevant warnings |
| Inspection checklist | engine condition, tyre condition, document confirmation, accident signs, service-record availability | Produces the bounded inspection score and contributes to risk flags |
| Budget assumptions | annual kilometres, ownership years, fuel type, purchase price | Produces illustrative fuel, insurance, maintenance, repair, and finance estimates |

The response separates a preliminary value from the associated decision aids. `predicted_price` is the condition-adjusted output of the deterministic rule model. `price_range` gives a fixed plus/minus ten-percent interval around that output. `market_price` is a static context-adjusted benchmark and `price_label` classifies the gap as Low, Fair, or High. None of these values is a transaction guarantee, because neither a completed sale nor a licensed real-time market feed is used by the active implementation.

| Report field | Source of calculation | Correct user-facing meaning |
|---|---|---|
| predicted price | base rule model plus inspection condition factor | Preliminary valuation estimate |
| price range | fixed 10% interval around preliminary value | Illustrative uncertainty band, not a statistical confidence interval |
| market price and label | configured city, fuel, ownership, accident, service, and insurance modifiers | Static comparison benchmark |
| inspection score | five checklist deductions, clipped to 25–100 | Summary of declared or observed checklist condition |
| risk assessment | configured warning rules and triggered flags | Request for additional verification, not a fraud conclusion |
| ownership cost | fuel, insurance, maintenance, repair reserve, and EMI assumptions | One-to-three-year affordability scenario |
| negotiation advice | preliminary value, benchmark, risk score, and cost output | Discussion aid; revise after inspection or verified records |
| comparison value score | inspection, risk, and ownership commitment terms | Relative ranking for selected candidates only |

The system persists the major valuation inputs and outputs in the `predictions` table, enabling a user to revisit or export history. A marketplace listing may be created from a valuation, but the listing's asking price and publication status are separate attributes. Evidence metadata is stored separately from the prediction and includes a file name, generated stored name, document type, user identifier, and creation time. The implementation does not parse or authenticate the content of an uploaded JPG, PNG, WEBP, or PDF file. This separation should be maintained in future work: a file's presence is evidence that a file was uploaded, not evidence that its contents are correct.

Future reports should retain a rule/model version, input-source flags, calculation time, and consent/provenance reference. These fields reproduce historical reports after factor or model changes and establish an audit trail for later data-driven models.
