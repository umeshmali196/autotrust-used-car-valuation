from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.style import WD_STYLE_TYPE

OUT = "AutoTrust_MCA_Project_Documentation.docx"

def shade(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr(); shd = OxmlElement('w:shd'); shd.set(qn('w:fill'), fill); tcPr.append(shd)

def set_cell_text(cell, text, bold=False):
    cell.text = ""
    p = cell.paragraphs[0]; r = p.add_run(str(text)); r.bold = bold; r.font.name = 'Times New Roman'; r._element.rPr.rFonts.set(qn('w:eastAsia'), 'Times New Roman'); r.font.size = Pt(10)
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER

def set_repeat_table_header(row):
    trPr = row._tr.get_or_add_trPr(); tblHeader = OxmlElement('w:tblHeader'); tblHeader.set(qn('w:val'), 'true'); trPr.append(tblHeader)

def add_page_number(paragraph):
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = paragraph.add_run('Page ')
    fld = OxmlElement('w:fldSimple'); fld.set(qn('w:instr'), 'PAGE'); run._r.addnext(fld)

def add_field(paragraph, code):
    fld = OxmlElement('w:fldSimple'); fld.set(qn('w:instr'), code); paragraph._p.append(fld)

def table(doc, headers, rows, widths=None):
    t = doc.add_table(rows=1, cols=len(headers)); t.style = 'Table Grid'; t.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr = t.rows[0]
    for i, h in enumerate(headers):
        set_cell_text(hdr.cells[i], h, True); shade(hdr.cells[i], 'D9EAF7')
    set_repeat_table_header(hdr)
    for row in rows:
        cells = t.add_row().cells
        for i, value in enumerate(row): set_cell_text(cells[i], value)
    if widths:
        for row in t.rows:
            for i,w in enumerate(widths): row.cells[i].width = Inches(w)
    doc.add_paragraph()
    return t

def bullet(doc, text):
    p=doc.add_paragraph(style='List Bullet'); p.add_run(text); return p

def number(doc, text):
    p=doc.add_paragraph(style='List Number'); p.add_run(text); return p

def para(doc, text, boldlead=None):
    p=doc.add_paragraph()
    if boldlead and text.startswith(boldlead):
        p.add_run(boldlead).bold=True; p.add_run(text[len(boldlead):])
    else: p.add_run(text)
    return p

doc = Document()
sec = doc.sections[0]
sec.top_margin=Inches(.8); sec.bottom_margin=Inches(.75); sec.left_margin=Inches(.9); sec.right_margin=Inches(.75)
styles=doc.styles
styles['Normal'].font.name='Times New Roman'; styles['Normal']._element.rPr.rFonts.set(qn('w:eastAsia'),'Times New Roman'); styles['Normal'].font.size=Pt(12)
styles['Normal'].paragraph_format.space_after=Pt(6); styles['Normal'].paragraph_format.line_spacing=1.15
for name,size,color in [('Title',20,'17365D'),('Heading 1',15,'17365D'),('Heading 2',13,'1F4E79'),('Heading 3',12,'1F4E79')]:
    s=styles[name]; s.font.name='Times New Roman'; s._element.rPr.rFonts.set(qn('w:eastAsia'),'Times New Roman'); s.font.size=Pt(size); s.font.bold=True; s.font.color.rgb=RGBColor.from_string(color)
    s.paragraph_format.space_before=Pt(12); s.paragraph_format.space_after=Pt(6)
footer=sec.footer.paragraphs[0]; footer.text='AutoTrust — MCA Project Documentation'; add_page_number(footer)

# Cover
for _ in range(4): doc.add_paragraph()
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; r=p.add_run('PROJECT DOCUMENTATION'); r.bold=True; r.font.size=Pt(20); r.font.name='Times New Roman'
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; r=p.add_run('AUTOTRUST'); r.bold=True; r.font.size=Pt(26); r.font.color.rgb=RGBColor(23,54,93)
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; r=p.add_run('An Interpretable Used-Car Valuation and\nPurchase-Decision Support Platform'); r.font.size=Pt(17); r.italic=True
for _ in range(3): doc.add_paragraph()
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.add_run('Submitted in partial fulfilment of the requirements for the\nMaster of Computer Applications (MCA)').bold=True
for _ in range(2): doc.add_paragraph()
for label,value in [('Submitted by','Mr. Umesh Mahajan\nPRN: MC25OB1061'),('Project Guide','Prof. Shraddha Murude'),('Department','Department of MCA'),('Institute','Indira College of Engineering & Management, Pune, India'),('Academic / Conference Year','2026')]:
    p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.add_run(label+': ').bold=True; p.add_run(value)
doc.add_page_break()

# Preliminary pages
doc.add_heading('Certificate', 1)
para(doc, 'This is to certify that the project documentation entitled “AutoTrust: An Interpretable Used-Car Valuation and Purchase-Decision Support Platform” is a bona fide record of project work carried out by Mr. Umesh Mahajan (PRN: MC25OB1061) under the guidance of Prof. Shraddha Murude in the Department of MCA, Indira College of Engineering & Management, Pune.')
doc.add_paragraph('\n\nProject Guide: ___________________________\t\tHead of Department: ___________________________')
doc.add_paragraph('Prof. Shraddha Murude\t\t\t\t\tDate: ___________________________')
doc.add_page_break()
doc.add_heading('Declaration',1)
para(doc, 'I, Mr. Umesh Mahajan (PRN: MC25OB1061), declare that this project documentation is an original account of the AutoTrust prototype and its documented design. Sources used in preparing this report have been acknowledged in the references. The report does not represent the prototype as a trained or empirically validated machine-learning model, or as a proven fraud-detection system.')
doc.add_paragraph('\n\nSignature of Student: ___________________________\nDate: ___________________________')
doc.add_page_break()
doc.add_heading('Acknowledgement',1)
para(doc, 'I express my sincere gratitude to Prof. Shraddha Murude for guidance, review, and encouragement throughout the development and documentation of this project. I also thank the Department of MCA, Indira College of Engineering & Management, Pune, for the academic support and facilities that enabled this work. Finally, I acknowledge all authors whose scholarly work informed the conceptual background of this report.')
doc.add_page_break()
doc.add_heading('Abstract',1)
para(doc, 'AutoTrust is a web-based decision-support prototype for the used-car purchase process. It combines a transparent preliminary valuation with an inspection-score adjustment, static market-context factors, risk prompts, ownership-cost estimation, negotiation guidance, vehicle comparison, valuation history, marketplace listings, evidence metadata, and administrative controls. The implementation uses a React/Vite frontend, a Flask REST API, and SQLite persistence. Its valuation component is a deterministic Python SimpleCarPriceModel and related hand-authored rules. It is therefore not a trained, validated machine-learning model, a live market-price feed, a vehicle-verification service, or a proven fraud detector. This documentation records the problem context, research design, system architecture, algorithms, implementation scope, privacy and security considerations, results status, limitations, and planned evaluation. The intended contribution is an auditable workflow that helps users organise supplied vehicle information and due-diligence questions before a purchase decision.')
p=doc.add_paragraph(); p.add_run('Keywords: ').bold=True; p.add_run('used-car valuation; decision support; interpretable rules; marketplace; vehicle inspection; risk communication')
doc.add_page_break()
doc.add_heading('Index',1)
table(doc,['Sr. No.','Particulars','Page No.'],[
('1','Introduction; Problem Statement; Aim; Objectives; Literature Review; Research Questions; Scope','Update fields in Word'),
('2','Research Methodology / Research Design','Update fields in Word'),
('3','Proposed System; Significance; System Architecture and Implementation','Update fields in Word'),
('4','Results and Discussion; Findings and Suggestions','Update fields in Word'),
('5','Future Scope and Limitations of the Study','Update fields in Word'),
('6','References / Bibliography','Update fields in Word'),
('7','Plagiarism Report','To be attached after institutional similarity check'),
('8','Publication Details','Update fields in Word')])
para(doc,'Note: This index follows the supplied MCA Semester III Research Project Index. Insert or update the institutional page-number fields after final editing and printing.')
doc.add_page_break()

doc.add_heading('1. Introduction',1)
para(doc,'The used-car market requires buyers and sellers to make decisions with uneven access to information. A seller may know more about a vehicle’s maintenance history, accident record, actual mileage, and condition than a prospective buyer. At the same time, a vehicle’s apparent price depends on many characteristics, including age, kilometres travelled, make, fuel type, transmission, ownership history, mechanical condition, and locality. A buyer consequently needs more than a single price figure: the buyer needs a structured way to record inputs, identify uncertainty, compare alternatives, and plan verification.')
para(doc,'AutoTrust is designed as a consumer-facing, interpretability-first prototype. It converts supplied vehicle details into a decision report containing a preliminary valuation, a visible condition score, a static contextual benchmark, risk flags, an illustrative ownership-cost scenario, and negotiation guidance. Users can preserve a valuation in history, export that history, create or browse listings, compare vehicles, and attach evidence metadata. Administrators can inspect summary data and manage selected user and listing statuses.')
doc.add_heading('1.1 Problem Statement',2)
para(doc,'A typical used-car buyer must decide whether an asking price appears reasonable and whether stated vehicle details require further verification. Existing listings may show details but do not necessarily connect price, condition, future ownership cost, and caution prompts in one traceable workflow. The problem addressed by AutoTrust is the absence of a transparent prototype that consolidates these early-stage decision inputs while clearly separating user-supplied facts from developer-defined assumptions.')
doc.add_heading('1.2 Aim of the Study',2)
para(doc,'The aim is to design and document an interpretable used-car valuation and purchase-decision support platform that presents its calculation inputs and limitations clearly, rather than presenting an opaque or unverified automated decision.')
doc.add_heading('1.3 Objectives of the Study',2)
for x in ['Implement a transparent preliminary valuation from routinely supplied vehicle features.','Connect the valuation with inspection inputs, fixed market-context factors, ownership-cost estimation, and negotiation guidance.','Provide buyer, seller, and administrator workflows with protected history, listings, comparison, evidence metadata, and administrative controls.','Document the system’s scope honestly and define a future evaluation plan without inventing experimental performance results.'] : number(doc,x)
doc.add_heading('1.4 Literature Review',2)
para(doc,'Akerlof’s “market for lemons” explains the adverse effect of hidden quality information on exchange markets. Rosen’s hedonic-price framework provides the conceptual basis for viewing a vehicle price as a function of observed attributes. Random forests demonstrate one route to data-driven prediction, while LIME and SHAP establish the importance of interpretable explanations for predictive systems. Hlaváček studies suspicious odometer patterns in used-car data, and Goldstein and Uchida compare anomaly-detection techniques. These sources inform the future research direction, but AutoTrust does not implement a validated random forest, SHAP/LIME explanations, or a learned anomaly detector.')
doc.add_heading('1.5 Research Questions',2)
for x in ['How can a consumer-facing prototype combine preliminary valuation, condition inputs, market context, ownership cost, and risk cues in one interpretable report?','Which rules, persistence paths, and access controls make the buyer/seller/admin workflow traceable?','How should the prototype be evaluated before claims are made about market accuracy, risk-detection performance, or user benefit?'] : number(doc,'RQ'+str(len([p for p in doc.paragraphs if p.text.startswith('RQ')])+1)+'. '+x)
doc.add_heading('1.6 Scope of Study',2)
para(doc,'The scope is limited to a React/Vite + Flask + SQLite prototype. The base valuation is generated by a deterministic SimpleCarPriceModel with hand-authored adjustments. Static market factors and rule-based flags are prototype assumptions. No labelled evaluation dataset, completed sale-price benchmark, model-error study, fraud ground truth, user study, latency study, external vehicle-history integration, or live market API is documented. Therefore, its outputs are preliminary decision aids and not certified valuations, financial advice, inspection results, or fraud findings.')

doc.add_heading('2. Research Methodology / Research Design',1)
doc.add_heading('2.1 Research Design',2)
para(doc,'This work follows a design-and-build research approach centred on software-artifact analysis. The system’s frontend, API routes, persistence schema, model file path, rules, and user workflows were reviewed to distinguish implemented capabilities from proposed enhancements. The unit of analysis is the application artifact rather than a set of real vehicle transactions or participants.')
doc.add_heading('2.2 Execution Process',2)
table(doc,['Phase','Activity','Output'],[
('Problem analysis','Identify information asymmetry and early purchase-decision needs.','Problem definition and scope.'),
('Artifact analysis','Review React/Vite client, Flask API, SQLite data handling, and rule/model components.','Traceable feature inventory.'),
('System design','Define decision-report layers, role paths, data persistence, and safeguards.','Architecture and workflow.'),
('Implementation','Develop valuation, inspection, market, risk, cost, listing, comparison, and admin paths.','Working prototype.'),
('Verification planning','Specify functional cases and future empirical measures.','Evaluation plan; results pending.')])
doc.add_heading('2.3 Research Outcome',2)
para(doc,'The immediate outcome is an auditable working prototype and this documentation. The research outcome is not an accuracy claim. The next-stage outcome should be a reproducible empirical evaluation using lawful, representative, time-aware transaction data and independently adjudicated risk evidence.')
doc.add_heading('2.4 Evaluation Plan',2)
table(doc,['Evaluation dimension','Dataset / procedure','Metric','Results'],[
('Valuation quality','Time-separated labelled completed-sale records.','MAE, RMSE, MAPE, R²','To be populated after experimentation'),
('Condition validity','Expert and user checklist ratings for the same vehicles.','Agreement and correlation','To be populated after experimentation'),
('Risk utility','Independently adjudicated red-flag cases.','Precision, recall, F1, false-alarm rate','To be populated after experimentation'),
('Usability','Consent-based task study with buyers/sellers.','Task completion, comprehension, SUS','To be populated after experimentation'),
('API performance','Scripted authenticated requests in a defined test environment.','Median/p95 latency; error rate','To be populated after experimentation')])

doc.add_heading('3. Proposed System',1)
doc.add_heading('3.1 Significance of the Study',2)
para(doc,'The system’s value lies in combining multiple preliminary decision aids while keeping their boundaries explicit. Instead of a single universal “trust” label, the report separates preliminary price, condition-derived adjustment, static benchmark, caution flags, ownership-cost scenario, and offer guidance. This helps a user identify which output comes from self-reported input and which comes from a fixed prototype assumption.')
doc.add_heading('3.2 System Architecture and Implementation',2)
table(doc,['Layer','Technology','Responsibilities'],[
('Client','React, Vite, React Router, Axios, Tailwind CSS, Recharts','Authentication views, forms, report display, history, listings, comparison, and dashboard views.'),
('Service','Python, Flask, Flask-CORS','REST endpoints, validation, authentication/role checks, business rules, and report composition.'),
('Valuation core','Python SimpleCarPriceModel stored through pickle','Deterministic preliminary value from supplied vehicle attributes.'),
('Persistence','SQLite','Users, predictions/history, listings, and vehicle-evidence metadata.'),
('Local evidence store','Local upload directory','Stores permitted uploaded files; metadata retained in database.')])
doc.add_paragraph('Figure 1. High-level implementation architecture',style='Heading 3')
table(doc,['User / Role','Interaction','System response'],[
('Buyer / seller','Enter vehicle and condition details.','Validation, preliminary valuation, report layers, optional history record.'),
('Buyer / seller','Browse listings, compare candidates, export history, add permitted evidence.','Filtered/listed data, comparison heuristic, CSV export, metadata storage.'),
('Administrator','Review summary, manage selected user/listing status.','Role-protected dashboard and status controls.')])
doc.add_heading('3.3 Core Functional Modules',2)
for x in ['Authentication and role separation for normal users and administrators.','Vehicle valuation using year, kilometres, make, fuel, transmission, ownership, mileage, engine, and power attributes.','Inspection-score adjustment using engine condition, tyre condition, document confirmation, accident signs, and service-record availability.','Static context benchmark and Low/Fair/High price label.','Rule-based caution flags, ownership-cost estimation, negotiation guidance, and comparison of candidate vehicles.','History, CSV export, marketplace listings, locally stored evidence metadata, and administrator summary/status functions.'] : bullet(doc,x)

doc.add_heading('4. System Design and Algorithms',1)
doc.add_heading('4.1 Decision-Report Flow',2)
para(doc,'The user enters vehicle attributes, asking price when available, and self-reported condition inputs. The API validates applicable fields, produces a deterministic base value, applies an inspection adjustment, computes a static context benchmark, evaluates fixed caution rules, estimates selected ownership costs, and returns the component outputs for display and persistence. The system does not infer hidden facts from external sources.')
doc.add_heading('4.2 Prototype Formulae and Assumptions',2)
para(doc,'All factors below are prototype assumptions for explainable demonstration; they are not empirically calibrated findings.')
for lead,text in [('Base value: ','B = max(50,000, 900,000 − 25,000A − 0.35K + M + F + T + O + 600m + 80e + 250p). Here A is vehicle age, K is kilometres travelled, and M, F, T, O are fixed category adjustments; m, e, and p represent supplied mileage, engine, and power terms.'),('Condition adjustment: ','Pₐ = B × (Sᵢ / 100), where Sᵢ is the inspection score bounded from 25 to 100.'),('Context benchmark: ','Pₘ = Pₐ × Ccity × Cfuel × Cowner × Caccident × Cservice × Cinsurance. Each C is a hand-authored static multiplier, not a live market observation.'),('EMI scenario: ','EMI = Lr(1+r)ⁿ / ((1+r)ⁿ − 1), where L is the financed amount, r is monthly interest, and n is number of instalments. The prototype illustration uses an 80% financing assumption, 10.5% annual interest, and 60 months; individual lending terms can differ.')]: para(doc,text,lead)
doc.add_heading('4.3 Inspection, Risk, and Comparison Logic',2)
para(doc,'The inspection score begins at 100 and applies fixed deductions for the five checklist items, then bounds the result. The risk layer adds points when configured triggers occur, such as unusually low kilometres for age, an asking price below a configured proportion of the benchmark, unverified documents, expired insurance, missing service history, accident declarations, low inspection score, or multiple seller listings. The result is a due-diligence prompt, not proof of fraud. Comparison ranks up to four candidates using a prototype heuristic that combines inspection, inverse risk, and total commitment; it is not a learned recommendation.')
table(doc,['Output','Input basis','Appropriate interpretation'],[
('Preliminary value','Supplied features and fixed deterministic rule.','Starting point for further due diligence.'),
('Inspection score','Self-reported checklist.','Summary of supplied observations; not a professional inspection.'),
('Market benchmark / label','Static context multipliers.','Prototype context estimate; not a live quote.'),
('Risk assessment','Configured trigger rules.','Verification prompts; not a fraud determination.'),
('Ownership cost','Price, use assumptions, and fixed finance/fuel assumptions.','Illustrative budget scenario.'),
('Negotiation guidance','Report outputs and risk level.','Discussion aid, subject to independent inspection and records.')])

doc.add_heading('5. Results and Discussion',1)
doc.add_heading('5.1 Implementation Status',2)
para(doc,'The codebase documents user and administrator authentication, protected routes, prediction/history storage, CSV export, listings, filtering, evidence upload, comparison, and summary/status operations. The report composes a preliminary value, 10% value range, inspection score, static benchmark and label, risk object, ownership-cost object, and negotiation object. These are implementation-status observations, not measured effectiveness results.')
doc.add_heading('5.2 Findings',2)
for x in ['The prototype provides traceable outputs because its calculation layers and flags are explicit.','A valuation history and listing workflow can preserve the context of earlier decision reports.','Static assumptions make the system demonstrable but limit generalisation across cities, makes, fuel types, and changing market conditions.','Evidence upload records files and metadata but does not establish document authenticity.','Role separation and local persistence demonstrate application structure but require hardening before public deployment.'] : bullet(doc,x)
doc.add_heading('5.3 Discussion and Suggestions',2)
para(doc,'The central design choice is transparency over unsupported precision. A user can see that a condition declaration changes a score or that a missing record creates a caution flag. However, self-reported inputs can be incomplete or inaccurate, and fixed coefficients cannot substitute for observed sale data. The report should always display its preliminary status and recommend independent mechanical inspection, record verification through authorised sources, and review of ownership-transfer requirements before payment.')
para(doc,'Suggested next steps are to collect consented, lawful completed-sale data; establish expert labels for condition and risk-related cases; compare a transparent hedonic baseline with a trained model under a frozen protocol; version all parameters; and retain an audit trail for report generation and administrator changes.')

doc.add_heading('6. Ethical, Privacy, and Security Considerations',1)
table(doc,['Area','Current implication','Required direction before deployment'],[
('Personal data','Accounts, valuation history, and uploaded records can identify people.','Purpose-specific consent, minimisation, retention/deletion policy, and access control.'),
('Evidence files','Local storage and metadata do not verify authenticity.','Private object storage, owner/reviewer authorization, malware scanning, and audit logging.'),
('Decision communication','Scores can be misunderstood as guarantees or accusations.','Prominent uncertainty notices; no “fraud confirmed” language; encourage independent verification.'),
('Authentication','Prototype token and role checks demonstrate basic separation.','Secret management, expiry/revocation strategy, rate limiting, hardened deployment configuration.'),
('Model governance','Hand-authored values can change outcomes.','Versioned parameter sets, evaluation reports, approval workflow, and rollback plan.')])
para(doc,'The project must not publish sensitive registration, insurance, or service documents as general listing assets. A low risk score means only that no configured high-severity warning was triggered by supplied input; it does not confirm vehicle safety or seller honesty. Similarly, a high risk score should prompt verification and must not be communicated as a legal or factual accusation.')

doc.add_heading('7. Future Scope and Limitations of the Study',1)
doc.add_heading('7.1 Limitations',2)
for x in ['The valuation is a deterministic SimpleCarPriceModel, not a trained or validated machine-learning model.','Category mappings and static city/fuel factors are narrow and may not reflect actual local market behaviour.','There is no completed-sale ground truth, measured error, calibrated uncertainty, fraud-label dataset, or user-study result.','Inputs and inspection checks are self-reported; uploaded files are not authenticated or automatically analysed.','The current local SQLite and file-storage approach is appropriate for development, not for a public multi-user deployment.','No external VIN, registration, insurer, workshop, or live-market API integration is implemented.'] : bullet(doc,x)
doc.add_heading('7.2 Future Scope',2)
for x in ['Create a lawful data-governance process and collect consented completed-sale records with clear provenance.','Train and evaluate transparent and higher-capacity models using time-aware splits, group-level error reporting, and confidence intervals.','Add independent expert inspection and adjudication protocols for condition and risk-related evidence.','Integrate authorised vehicle-history or document-verification services only after appropriate legal, contractual, and security review.','Replace local prototype storage with private managed storage, strict authorization, monitoring, file scanning, and retention controls.','Introduce a pending-review listing state and audited administrator workflow before public marketplace publication.'] : bullet(doc,x)

doc.add_heading('8. Conclusion',1)
para(doc,'AutoTrust demonstrates an integrated early-stage used-car decision-support workflow. Its React/Vite client, Flask service, SQLite persistence, deterministic SimpleCarPriceModel, and hand-authored rules produce an explainable preliminary report that connects valuation, condition, static context, caution flags, ownership costs, negotiation, comparison, listings, evidence metadata, and administrative functions. The project’s contribution is its transparent integration and documented validation plan. It does not establish prediction accuracy, fraud detection, document verification, live market intelligence, or production readiness. These claims require representative data, independent ground truth, reproducible experiments, and security hardening.')

doc.add_heading('9. References / Bibliography',1)
refs=[
'G. A. Akerlof, “The market for ‘lemons’: Quality uncertainty and the market mechanism,” The Quarterly Journal of Economics, vol. 84, no. 3, pp. 488–500, 1970. doi: 10.2307/1879431.',
'S. Rosen, “Hedonic prices and implicit markets: Product differentiation in pure competition,” Journal of Political Economy, vol. 82, no. 1, pp. 34–55, 1974. doi: 10.1086/260169.',
'L. Breiman, “Random forests,” Machine Learning, vol. 45, pp. 5–32, 2001. doi: 10.1023/A:1010933404324.',
'M. T. Ribeiro, S. Singh, and C. Guestrin, “Why should I trust you?: Explaining the predictions of any classifier,” Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining, pp. 1135–1144, 2016. doi: 10.1145/2939672.2939778.',
'S. M. Lundberg and S.-I. Lee, “A unified approach to interpreting model predictions,” Advances in Neural Information Processing Systems 30, pp. 4765–4774, 2017.',
'J. V. Hlaváček, “Identifying odometer fraud in used car market data,” Transport Policy, vol. 60, pp. 84–92, 2017. doi: 10.1016/j.tranpol.2017.07.018.',
'M. Goldstein and S. Uchida, “A comparative evaluation of unsupervised anomaly detection algorithms for multivariate data,” PLOS ONE, vol. 11, no. 4, e0152173, 2016. doi: 10.1371/journal.pone.0152173.' ]
for i,r in enumerate(refs,1): para(doc,f'[{i}] {r}')

doc.add_heading('10. Plagiarism Report',1)
para(doc,'Attach the official similarity / plagiarism report generated through the institution-approved system after the final document is reviewed. This page is intentionally reserved because no authenticated report was supplied with the project materials.')
doc.add_paragraph('\n\nAttachment status: _______________________________________\nSimilarity percentage (if applicable): _______________________\nVerified by: ______________________________________________')

doc.add_heading('11. Publication Details',1)
para(doc,'The supplied email screenshot records an acceptance communication for oral presentation. The following entry is a documentary summary of that communication and should be verified against the official conference portal or organiser before final printing.')
table(doc,['Field','Publication / presentation detail'],[
('Conference','International Conference on Sustainable Developments in Engineering, Technology and Management (ICSDETM 2026).'),
('Conference dates','2–3 November 2026 (hybrid / online-offline, as stated in the supplied email screenshot).'),
('Venue stated in email','Indira College of Engineering and Management, Pune, Maharashtra, India.'),
('Manuscript title','AutoTrust: An Interpretable Used-Car Valuation and Purchase-Decision Support Platform.'),
('Authors','Mr. Umesh Mahajan and Prof. Shraddha Murude.'),
('Paper ID / Track','Paper ID 157; Track 05 (as stated in the supplied email screenshot).'),
('Status','Accepted for oral presentation, subject to registration and the conference requirements stated in the communication.'),
('Copyright document','A blank “Declaration and Copyright Transfer Form” was supplied. It requires author completion and signature; it is not evidence that a signed transfer has been completed.'),
('Publication status','No final proceedings citation, DOI, volume, issue, or publication date was supplied. Do not state that the paper has been published until official proceedings details are available.')])
doc.add_heading('Appendix A. Conference Submission and Copyright Checklist',1)
para(doc,'The supplied Declaration and Copyright Transfer Form must be completed by the authors themselves. This checklist reproduces its practical requirements in summary form; it is not a substitute for the official form.')
for x in ['Confirm that the manuscript is not under consideration for publication elsewhere.','Confirm that it has not already been published in whole or in part, except as an abstract if applicable.','Confirm consent for publication in the conference media and copyright assignment if publication occurs.','Confirm that the manuscript does not knowingly violate third-party intellectual-property rights.','Declare any financial or other conflict of interest, if applicable.','Confirm that each listed author made a significant contribution and that significant contributors are appropriately acknowledged.','Enter the corresponding author’s name, address, email address, phone number, place, date, and required signatures on the official form.'] : bullet(doc,x)
para(doc,'Important timing note: the supplied email states a registration deadline of 3 October 2026. The current date is 26 October 2026, so the author should contact the conference organising committee immediately to confirm whether registration, copyright, and presentation formalities can still be completed. This report does not confirm registration or publication.')
doc.add_heading('Appendix B. Functional Test Cases',1)
table(doc,['Test area','Controlled case','Expected prototype property'],[
('Input validation','Missing year or negative kilometres.','API rejects invalid input with a clear response.'),
('Inspection','Poor engine/tyres and unverified documents.','Score is reduced and bounded from 25 to 100.'),
('Context','Change only the city declaration.','Benchmark follows configured static factor.'),
('Risk','Older vehicle with unusually low kilometres.','Caution flag and risk level are returned.'),
('Ownership cost','Petrol and diesel with identical use inputs.','Fuel component follows configured assumptions.'),
('Comparison','Two to four candidate records.','Candidates are ordered by the configured heuristic.'),
('Access control','Blocked user or non-administrator request.','Protected route denies access.'),
('Evidence upload','Unsupported file extension.','File is rejected safely.')])

doc.core_properties.title='AutoTrust MCA Project Documentation'; doc.core_properties.author='Umesh Mahajan'; doc.core_properties.subject='MCA project documentation'
doc.save(OUT)
print(OUT)
