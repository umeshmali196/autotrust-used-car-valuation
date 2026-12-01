$ErrorActionPreference = 'Stop'

$outFile = Join-Path $PSScriptRoot 'Review_1_Project_Proposal_Used_Car_Valuation_and_Marketplace.docx'
$workDir = Join-Path $env:TEMP ('review1-proposal-' + [guid]::NewGuid().ToString())
New-Item -ItemType Directory -Path $workDir | Out-Null

function Escape-Xml([string]$value) {
    [System.Security.SecurityElement]::Escape($value)
}

function P([string]$text = '', [string]$style = 'Normal', [switch]$Bold, [string]$align = 'left', [int]$size = 0, [switch]$pageBreakBefore) {
    $safe = Escape-Xml $text
    $boldXml = if ($Bold) { '<w:b/>' } else { '' }
    $sizeXml = if ($size -gt 0) { "<w:sz w:val=\"$size\"/><w:szCs w:val=\"$size\"/>" } else { '' }
    $breakXml = if ($pageBreakBefore) { '<w:pageBreakBefore/>' } else { '' }
    "<w:p><w:pPr><w:pStyle w:val=\"$style\"/><w:jc w:val=\"$align\"/>$breakXml</w:pPr><w:r><w:rPr>$boldXml$sizeXml</w:rPr><w:t xml:space=\"preserve\">$safe</w:t></w:r></w:p>"
}

function Bullet([string]$text) {
    $safe = Escape-Xml $text
    "<w:p><w:pPr><w:pStyle w:val=\"Bullet\"/></w:pPr><w:r><w:t xml:space=\"preserve\">$safe</w:t></w:r></w:p>"
}

function Table([string[][]]$rows) {
    $result = '<w:tbl><w:tblPr><w:tblW w:w="0" w:type="auto"/><w:tblBorders><w:top w:val="single" w:sz="8"/><w:left w:val="single" w:sz="8"/><w:bottom w:val="single" w:sz="8"/><w:right w:val="single" w:sz="8"/><w:insideH w:val="single" w:sz="4"/><w:insideV w:val="single" w:sz="4"/></w:tblBorders></w:tblPr>'
    foreach ($row in $rows) {
        $result += '<w:tr>'
        foreach ($cell in $row) {
            $safe = Escape-Xml $cell
            $result += "<w:tc><w:tcPr><w:tcW w:w=\"4500\" w:type=\"dxa\"/></w:tcPr><w:p><w:r><w:t xml:space=\"preserve\">$safe</w:t></w:r></w:p></w:tc>"
        }
        $result += '</w:tr>'
    }
    $result + '</w:tbl>'
}

$body = @()
$body += P '' 'Normal'
$body += P 'PROJECT SYNOPSIS / PROJECT PROPOSAL' 'Title' -Bold -align center
$body += P 'REVIEW 1' 'Subtitle' -Bold -align center
$body += P '' 'Normal'
$body += P 'USED CAR VALUATION AND MARKETPLACE PLATFORM' 'Title' -Bold -align center
$body += P '' 'Normal'
$body += P 'Submitted in partial fulfilment of the requirements for the award of' 'Normal' -align center
$body += P '[Degree / Programme Name]' 'Normal' -Bold -align center
$body += P '' 'Normal'
$body += P 'Submitted by' 'Normal' -align center
$body += P '[Student Name]' 'Normal' -Bold -align center
$body += P '[Roll Number / Enrollment Number]' 'Normal' -align center
$body += P '' 'Normal'
$body += P 'Under the guidance of' 'Normal' -align center
$body += P '[Guide Name]' 'Normal' -Bold -align center
$body += P '' 'Normal'
$body += P '[Department Name]' 'Normal' -align center
$body += P '[College / Institute Name]' 'Normal' -align center
$body += P '[University Name]' 'Normal' -align center
$body += P 'Academic Year 2026–27' 'Normal' -align center

$body += P 'Certificate / Declaration' 'Heading1' -Bold -pageBreakBefore
$body += P 'This project synopsis is submitted as a proposal for the development of the Used Car Valuation and Marketplace Platform. The work described in this document is proposed for academic purposes under the guidance of the assigned project guide. Student, guide, department and institute details should be completed before submission.' 'Normal'

$body += P 'Table of Contents' 'Heading1' -Bold -pageBreakBefore
$body += Table @(
    @('Sr. No.', 'Section'),
    @('1', 'Introduction'),
    @('1.1', 'Existing System and Need for the System'),
    @('1.2', 'Scope of Work'),
    @('1.3', 'Operating Environment – Hardware and Software'),
    @('1.4', 'Technology Used'),
    @('2', 'Proposed System'),
    @('2.1', 'Introduction'),
    @('2.2', 'Statement of the Problem'),
    @('2.3', 'Objectives of the System / Research'),
    @('2.4', 'User Requirements'),
    @('2.5', 'Research Objectives'),
    @('3', 'Methodology and Expected Outcome'),
    @('4', 'References')
)

$body += P '1. INTRODUCTION' 'Heading1' -Bold -pageBreakBefore
$body += P 'The used-car market is large and fast moving, yet the resale price of a vehicle is often decided through personal judgement, incomplete information, or dealer negotiation. Buyers and sellers may not know the fair value of a vehicle after considering its age, kilometres driven, brand, fuel type, transmission, ownership, maintenance record, insurance status, accident history and local market conditions. This can result in underpricing, overpricing and low trust during a transaction.' 'Normal'
$body += P 'The proposed Used Car Valuation and Marketplace Platform is a web-based system that estimates a fair used-car price from vehicle and inspection details. It also provides market comparison, a low/fair/high price label, a condition-based inspection score, valuation history and a marketplace where users can create and browse listings. The system includes secure user access and an administrative dashboard for platform oversight.' 'Normal'

$body += P '1.1 Existing System and Need for the System' 'Heading2' -Bold
$body += P 'In the existing approach, a used-car seller generally asks dealers, checks a few advertisements or selects an amount without a structured valuation method. Online portals provide listings, but many do not explain how a price is derived or consistently account for the actual condition, maintenance history and supporting documents of a particular vehicle. Manual comparisons are time-consuming and can be biased.' 'Normal'
$body += P 'The system is needed because it provides a single, transparent workflow for valuation and sale discovery. It helps sellers set a more realistic price, helps buyers identify potentially overpriced vehicles, and gives administrators controls to supervise user accounts and listings. Combining valuation, condition checks, historical records and marketplace features in one platform improves clarity and supports informed decisions.' 'Normal'

$body += P 'Limitations of the Existing System' 'Heading3' -Bold
$body += Bullet 'Prices are often based on guesswork, informal dealer quotes or a small set of advertisements.'
$body += Bullet 'Vehicle condition, accident history, insurance and service records may not be considered systematically.'
$body += Bullet 'Buyers cannot easily compare an asking price with an estimated fair value.'
$body += Bullet 'There is no unified mechanism for valuation history, printable reports and listing moderation.'
$body += Bullet 'Manual checking is slow and does not give administrators consolidated platform analytics.'

$body += P '1.2 Scope of Work' 'Heading2' -Bold
$body += P 'The scope of the proposed work is the design and development of a responsive web application for used-car valuation and marketplace management. The system will accept structured vehicle information, calculate an estimated value using a Python-based prediction model, adjust the result using inspection and market context, and present an understandable outcome to the user.' 'Normal'
$body += Bullet 'User registration, login and protected dashboard access.'
$body += Bullet 'Price prediction using vehicle age, kilometres driven, brand, fuel, transmission, ownership, mileage, engine, power and related details.'
$body += Bullet 'Condition and document checks to generate an inspection score and value adjustment.'
$body += Bullet 'Market comparison with Low, Fair and High price labels.'
$body += Bullet 'Storage of personal valuation history and CSV export / printable valuation report.'
$body += Bullet 'Creation, browsing, filtering and saving of marketplace listings.'
$body += Bullet 'Administrative analytics and controls to manage users and approve or block listings.'
$body += P 'The initial academic version uses a local prediction model and SQLite database. Large-scale real-time market feeds, online payments, image/document storage, and production deployment are outside the current scope and may be added in future work.' 'Normal'

$body += P '1.3 Operating Environment – Hardware and Software' 'Heading2' -Bold
$body += Table @(
    @('Category', 'Requirement / Specification'),
    @('Client hardware', 'Desktop or laptop computer; minimum 4 GB RAM; modern web browser; stable internet or local network connection.'),
    @('Server / development hardware', 'Dual-core processor or above; minimum 4 GB RAM; 1 GB free storage for source code, virtual environment and local database.'),
    @('Operating system', 'Windows 10/11, Linux or macOS.'),
    @('Frontend environment', 'Node.js 18 or newer, npm, React, Vite, React Router, Axios and Recharts.'),
    @('Backend environment', 'Python 3.10 or newer, Flask, Flask-CORS and Werkzeug.'),
    @('Database', 'SQLite for local storage of users, predictions and marketplace listings.'),
    @('Development tools', 'Visual Studio Code, web browser developer tools and Git (optional).')
)

$body += P '1.4 Detail Description of Technology Used' 'Heading2' -Bold
$body += Table @(
    @('Technology', 'Use in the Proposed System'),
    @('React', 'Builds reusable, responsive user interface components for authentication, dashboard, valuation, history and marketplace views.'),
    @('Vite', 'Provides a fast frontend development and production build environment.'),
    @('Flask', 'Implements REST API endpoints for authentication, prediction, history, listing and administration functions.'),
    @('Python', 'Processes input data and executes the local car-price prediction and inspection scoring logic.'),
    @('SQLite', 'Stores application data locally in a lightweight relational database.'),
    @('Werkzeug password hashing', 'Protects stored user passwords through hashing rather than plain-text storage.'),
    @('Axios', 'Connects the React frontend to the Flask API.'),
    @('Recharts', 'Displays dashboard analytics such as user, listing, brand, fuel and city-wise information.')
)

$body += P '2. PROPOSED SYSTEM' 'Heading1' -Bold -pageBreakBefore
$body += P '2.1 Introduction' 'Heading2' -Bold
$body += P 'The proposed system is an integrated Used Car Valuation and Marketplace Platform. It converts vehicle specifications and condition inputs into an estimated resale value and clear market interpretation. Rather than providing only a single number, it gives users contextual information including inspection score, price classification and valuation history. A user can then use the result to create a marketplace listing.' 'Normal'
$body += P 'The system follows a client-server model. The React frontend collects user input and presents results. A Flask backend validates requests, applies prediction and scoring logic, and stores data in SQLite. Role-based access separates normal user features from administrative controls.' 'Normal'

$body += P '2.2 Proposed System / Statement of the Problem' 'Heading2' -Bold
$body += P 'Problem Statement: The absence of a transparent, structured and accessible method for used-car valuation creates uncertainty for buyers and sellers. Vehicle prices are frequently decided without analysing key technical, ownership, condition and market factors. This leads to unfair pricing, reduced buyer confidence and difficulty in managing online listings.' 'Normal'
$body += P 'Proposed Solution: Develop a web platform that accepts relevant vehicle and condition data, calculates an estimated used-car price, compares it with market context, and labels the price as Low, Fair or High. The system will retain valuation records, support controlled marketplace listings, and provide an administrator with analytical and moderation tools.' 'Normal'

$body += P 'Functional Modules' 'Heading3' -Bold
$body += Table @(
    @('Module', 'Main Functions'),
    @('Authentication', 'User/admin signup and login; protected routes; password hashing.'),
    @('Car valuation', 'Accept vehicle, ownership, location, history and inspection inputs; estimate resale value.'),
    @('Inspection and market context', 'Calculate inspection score; apply city, fuel, insurance, service and accident factors; show Low/Fair/High label.'),
    @('History and reports', 'Save valuation results; view/delete history; export CSV; provide printable report.'),
    @('Marketplace', 'Create listings from a valuation; browse and filter listings by brand, city, fuel and price; save favourites locally.'),
    @('Administration', 'View summary analytics; manage user status; approve or block listings.')
)

$body += P '2.3 Objectives of the System / Research' 'Heading2' -Bold
$body += Bullet 'To provide an accessible and systematic method for estimating the resale price of a used car.'
$body += Bullet 'To improve price transparency by comparing predicted and market-context prices.'
$body += Bullet 'To include vehicle condition, service history, accident history, insurance and document checks in the valuation process.'
$body += Bullet 'To support buyers and sellers through a managed marketplace linked to valuation results.'
$body += Bullet 'To maintain user valuation history and generate downloadable or printable records.'
$body += Bullet 'To provide an administrator with controls and analytics for safer platform operation.'
$body += Bullet 'To demonstrate the practical use of full-stack web development and machine-learning-oriented decision support in an automotive use case.'

$body += P '2.4 User Requirements' 'Heading2' -Bold
$body += P 'The primary users of the platform are used-car sellers, used-car buyers and system administrators. Their requirements are listed below.' 'Normal'
$body += Table @(
    @('User Type', 'Requirements'),
    @('Seller', 'Register/login; enter car and inspection details; obtain a fair valuation; view price label; download report; create a listing.'),
    @('Buyer', 'Browse approved listings; filter by brand, city, fuel and price; compare listed price with valuation context; save favourites.'),
    @('Administrator', 'Login securely; view dashboard metrics; monitor predictions/listings; block or unblock users; approve or block listings.'),
    @('System', 'Validate input; protect credentials; persist data; return results quickly; display responsive and clear interfaces.')
)

$body += P '2.5 Objectives of the Research' 'Heading2' -Bold
$body += Bullet 'To study the main factors that influence used-car resale value, including age, distance travelled, brand, fuel, transmission, ownership and condition.'
$body += Bullet 'To examine how inspection outcomes and maintenance-related information can be represented as understandable valuation adjustments.'
$body += Bullet 'To evaluate the usefulness of a Low/Fair/High classification for improving user understanding of asking prices.'
$body += Bullet 'To design a usable workflow that joins estimation, record keeping and marketplace discovery.'
$body += Bullet 'To identify future improvements through real market datasets, model evaluation metrics and expanded verification features.'

$body += P '3. METHODOLOGY AND EXPECTED OUTCOME' 'Heading1' -Bold -pageBreakBefore
$body += P 'Methodology' 'Heading2' -Bold
$body += P 'The project will be developed through requirement analysis, interface design, database design, API implementation, valuation-model integration, testing and evaluation. Vehicle data entered by the user is validated by the frontend and backend. The backend price model estimates a base value. Market and inspection factors adjust the result, which is then stored with the user’s history. Marketplace listings are created from valuation information and remain subject to administrator status controls.' 'Normal'
$body += P 'Expected Outcome' 'Heading2' -Bold
$body += P 'The completed system is expected to provide a functional web application that gives users a transparent used-car valuation and a practical path to list or discover vehicles. It should reduce dependence on informal price estimates, make important condition and history factors visible, and give the administrator a consolidated view of activity. The academic prototype will also provide a foundation for future integration with trained models, verified data sources and cloud deployment.' 'Normal'

$body += P '4. REFERENCES' 'Heading1' -Bold -pageBreakBefore
$body += P '1. React Documentation. https://react.dev/' 'Normal'
$body += P '2. Flask Documentation. https://flask.palletsprojects.com/' 'Normal'
$body += P '3. SQLite Documentation. https://www.sqlite.org/docs.html' 'Normal'
$body += P '4. Vite Documentation. https://vite.dev/' 'Normal'
$body += P '5. Project source code and functional requirements: Used Car Price Prediction and Marketplace project repository.' 'Normal'

$documentXml = @"
<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body>
$($body -join "`n")
<w:sectPr><w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="1440" w:right="1440" w:bottom="1440" w:left="1440" w:header="708" w:footer="708" w:gutter="0"/></w:sectPr>
</w:body></w:document>
"@

$stylesXml = @"
<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
<w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman"/><w:sz w:val="24"/></w:rPr></w:rPrDefault></w:docDefaults>
<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/><w:pPr><w:spacing w:after="160" w:line="276" w:lineRule="auto"/><w:jc w:val="both"/></w:pPr></w:style>
<w:style w:type="paragraph" w:styleId="Title"><w:name w:val="Title"/><w:pPr><w:spacing w:after="280"/></w:pPr><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman"/><w:sz w:val="32"/><w:b/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="Subtitle"><w:name w:val="Subtitle"/><w:pPr><w:spacing w:after="240"/></w:pPr><w:rPr><w:sz w:val="28"/><w:b/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="Heading1"><w:name w:val="heading 1"/><w:pPr><w:keepNext/><w:spacing w:before="280" w:after="160"/></w:pPr><w:rPr><w:sz w:val="28"/><w:b/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="Heading2"><w:name w:val="heading 2"/><w:pPr><w:keepNext/><w:spacing w:before="220" w:after="120"/></w:pPr><w:rPr><w:sz w:val="26"/><w:b/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="Heading3"><w:name w:val="heading 3"/><w:pPr><w:keepNext/><w:spacing w:before="180" w:after="100"/></w:pPr><w:rPr><w:sz w:val="24"/><w:b/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="Bullet"><w:name w:val="Bullet"/><w:pPr><w:ind w:left="720" w:hanging="360"/><w:spacing w:after="100"/></w:pPr></w:style>
</w:styles>
"@

$files = @{
    '[Content_Types].xml' = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/><Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/><Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/><Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/></Types>'
    '_rels/.rels' = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/><Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/><Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/extended-properties" Target="docProps/app.xml"/></Relationships>'
    'word/document.xml' = $documentXml
    'word/styles.xml' = $stylesXml
    'word/_rels/document.xml.rels' = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/></Relationships>'
    'docProps/core.xml' = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"><dc:title>Review 1 Project Proposal – Used Car Valuation and Marketplace</dc:title><dc:creator>Project Student</dc:creator><dcterms:created xsi:type="dcterms:W3CDTF">2026-08-06T00:00:00Z</dcterms:created></cp:coreProperties>'
    'docProps/app.xml' = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties" xmlns:vt="http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes"><Application>Microsoft Office Word</Application></Properties>'
}

try {
    foreach ($entry in $files.GetEnumerator()) {
        $filePath = Join-Path $workDir $entry.Key
        $folder = Split-Path -Parent $filePath
        if (!(Test-Path $folder)) { New-Item -ItemType Directory -Path $folder -Force | Out-Null }
        [System.IO.File]::WriteAllText($filePath, $entry.Value, [System.Text.UTF8Encoding]::new($false))
    }
    Add-Type -AssemblyName System.IO.Compression.FileSystem
    if (Test-Path $outFile) { Remove-Item -LiteralPath $outFile -Force }
    [System.IO.Compression.ZipFile]::CreateFromDirectory($workDir, $outFile)
    Write-Output "Created: $outFile"
}
finally {
    if (Test-Path $workDir) { Remove-Item -LiteralPath $workDir -Recurse -Force }
}
