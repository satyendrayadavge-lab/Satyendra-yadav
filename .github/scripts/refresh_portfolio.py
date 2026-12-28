from pathlib import Path
import re

page = Path("index.html")
html = page.read_text(encoding="utf-8")
bt = chr(96)
dollar = "$"

replacements = [
('<meta content="Detailed professional portfolio of Satyendra Yadav, AI/ML-focused AIPA–CTS trainee at NSTI Kanpur and BCA student at Dr. Rammanohar Lohia Avadh University, Ayodhya. Explore documented work, skills, official curriculum maps, projects and career roadmap." name="description"/>',
 '<meta content="Professional portfolio of Satyendra Yadav, an IT industry professional focused on data analytics, business intelligence, Python-based applications and applied AI. Explore documented projects, technical capabilities and verified achievements." name="description"/>', "SEO description"),
('<meta content="BCA student and AIPA–CTS trainee exploring data analytics, Python, BI and applied AI." name="twitter:description"/>',
 '<meta content="IT industry professional working across data analytics, business intelligence, Python and applied AI. Explore Satyendra Yadav’s projects and technical work." name="twitter:description"/>', "Social description"),
("<title>Satyendra Yadav | AI/ML Trainee at NSTI Kanpur · BCA · Detailed Portfolio</title>",
 "<title>Satyendra Yadav | IT Industry Professional · Data, Python &amp; Applied AI</title>", "Page title"),
("A LITTLE SPACE TO EXPLORE · LEARN · BUILD", "PROJECTS · DATA · TECHNOLOGY", "3D welcome subtitle"),
('<p class="hero-role">AI &amp; Machine Learning · AIPA–CTS · NSTI Kanpur</p>',
 '<p class="hero-role">IT Industry Professional · Data Analytics · Python · Applied AI</p>', "Hero headline"),
('<p class="hero-description">I’m glad you’re here. I’m Satyendra Yadav—an AI/ML-focused AIPA–CTS trainee at NSTI Kanpur and a BCA student at Dr. Rammanohar Lohia Avadh University, Ayodhya. This portfolio is a guided look at what I have learned, the work I have contributed to, the technical foundations I am developing and the problems I want to learn to solve next.</p>',
 '<p class="hero-description">I’m Satyendra Yadav. I work on practical IT projects across data analytics, business intelligence, Python-based applications and applied AI. This portfolio presents the dashboards and applications I have worked on, the implementation decisions behind each project, the tools used, and the outcomes and limitations documented in each case study.</p>', "Hero summary"),
('<p class="hero-signature">CURIOUS TO LEARN. COMMITTED TO BUILDING.</p>',
 '<p class="hero-signature">PRACTICAL THINKING. CLEAR DELIVERY. DOCUMENTED WORK.</p>', "Hero signature"),
('<span class="hero-tag">BCA · RMLAU AYODHYA · 2027</span>',
 '<span class="hero-tag">AI/ML SPECIALISATION · NSTI KANPUR</span>', "Hero tag"),
('<p class="lead-copy">I’m an AIPA–CTS trainee at National Skill Training Institute (NSTI), Kanpur, focusing on Artificial Intelligence and Machine Learning, alongside my BCA studies at Dr. Rammanohar Lohia Avadh University, Ayodhya.</p>',
 '<p class="lead-copy">I’m Satyendra Yadav, an IT industry professional focused on practical technology work across data analytics, business intelligence, Python-based applications and applied AI.</p>', "About lead"),
('<p>My primary technical training is the Artificial Intelligence Programming Assistant (AIPA) trade under the Craftsmen Training Scheme (CTS) at National Skill Training Institute (NSTI), Kanpur, with AI/ML as the main learning focus. The training period is 2026–2027, with expected completion in 2027. EduNet Foundation is also associated with the training arrangement. My interests include data analytics, business analysis, Python, MySQL, Power BI and applied AI.</p>',
 '<p>My technical specialisation includes the Artificial Intelligence Programming Assistant (AIPA) trade under the Craftsmen Training Scheme (CTS) at National Skill Training Institute (NSTI), Kanpur, with AI/ML as the main focus. The programme period is 2026–2027, with expected completion in 2027; EduNet Foundation is associated with the training arrangement. My academic background includes a Bachelor of Computer Applications (BCA) through Dr. Rammanohar Lohia Avadh University, Ayodhya (expected 2027). My work interests span analytics, business analysis, Python, MySQL, Power BI and applied AI.</p>', "About education"),
('<p>My documented work includes the Student Performance Analysis Excel workbook, the SKILLSHIFT 2030 and Smart City team dashboards, and Python coursework implementations including FreshSave India, a College Library membership checker and a Simple ATM flow-control program. I also keep building my foundations through Python, SQL and AIPA coursework. I explain what I worked on, what was completed as a team, and what I’m still learning.</p>',
 '<p>My documented work includes the Student Performance Analysis Excel workbook, the SKILLSHIFT 2030 and Smart City team dashboards, and Python implementations and prototypes such as FreshSave India, a College Library membership checker and a Simple ATM flow-control program. The case studies distinguish individual implementation, team contributions, prototype scope and dataset limitations. I document the work performed, the decisions made and the evidence available for each project.</p>', "About work summary"),
('<h3>A learner with a <em>builder’s mindset.</em></h3>',
 '<h3>A practical professional with a <em>builder’s mindset.</em></h3>', "About subheading"),
('<p>My story is a combination of formal computer-application studies, vocational AI/ML training, team-based dashboard work and practical coding exercises. I value a clear explanation of what was done, what was learned and what still needs to be built.</p>',
 '<p>My background combines computer-application studies, an AI/ML technical specialisation, team-based dashboard delivery and practical Python implementations. I value clear requirements, maintainable solutions, evidence-backed outcomes and honest documentation of project scope.</p>', "About deep dive"),
('<p>My recorded work includes a 15-record Excel student-performance workbook, the SKILLSHIFT 2030 and Smart City team dashboards, and Python coursework such as FreshSave India, College Library Desk and Simple ATM exercises. I distinguish individual coursework from team contributions.</p>',
 '<p>My documented work includes a 15-record Excel performance-analysis workbook, the SKILLSHIFT 2030 and Smart City team dashboards, and Python implementations such as FreshSave India, College Library Desk and Simple ATM. I distinguish individual contributions, collaborative delivery and prototype scope in each case study.</p>', "About evidence"),
('<p class="section-kicker">INDIAN ENTRY-LEVEL ROLE SNAPSHOT · DECEMBER 2026</p><h2 id="heading-career">Career Fit &amp; <em>Market Direction.</em></h2><p class="section-lead">This section connects my current BCA and AIPA learning areas with skills that appear in recent Indian entry-level job descriptions. It is a preparation roadmap—not a claim of job readiness or guaranteed selection.</p>',
 '<p class="section-kicker">IT INDUSTRY ROLE &amp; CAPABILITY ALIGNMENT · DECEMBER 2026</p><h2 id="heading-career">Industry Focus &amp; <em>Market Direction.</em></h2><p class="section-lead">This section maps my project work and technical specialisation to capabilities used across data, software, business analysis and applied AI teams. It highlights relevant tools, delivery practices and evidence represented in the portfolio.</p>', "Career intro"),
('Recent entry-level descriptions also show a practical Business Analyst pathway: requirement gathering, clear documentation, process flows, user stories, Excel, basic SQL, SDLC/Agile and UAT. Across all five pathways, demonstrable fundamentals matter more than a long list of tool names.',
 'Current role descriptions also highlight practical Business Analysis capabilities: requirement gathering, clear documentation, process flows, user stories, Excel, SQL, SDLC/Agile and UAT. Across all five pathways, demonstrable technical fundamentals and clear project evidence matter more than a long list of tool names.', "Career summary"),
('For a student targeting more than one entry-level pathway, a clear sequence is more useful than collecting many unrelated tools.',
 'For professionals working across connected technology areas, a clear sequence is more useful than collecting many unrelated tools.', "Career guidance"),
('<h3>Junior Data Analyst / BI Analyst</h3>', '<h3>Data Analyst / BI Analyst</h3>', "Role 1"),
('<h3>Junior Python Developer</h3>', '<h3>Python Developer / Automation</h3>', "Role 2"),
('<h3>Junior AI / Machine Learning</h3>', '<h3>Applied AI / Machine Learning</h3>', "Role 3"),
('<h3>Junior AI Application / GenAI Developer</h3>', '<h3>AI Application / GenAI Developer</h3>', "Role 4"),
('<h3>Junior Business Analyst / MIS Analyst</h3>', '<h3>Business Analyst / MIS Analyst</h3>', "Role 5"),
('Role requirements below are signals from selected public job descriptions—not a guarantee of eligibility. “Portfolio proof” describes evidence to build next, not work already completed.',
 'Role requirements below are signals from selected public job descriptions—not a guarantee of selection. “Portfolio proof” points to the project evidence and delivery practices that can be reviewed in this portfolio.', "Career note"),
('From learning to <em>work-ready evidence.</em>', 'From project capability to <em>delivery evidence.</em>', "Readiness heading"),
('A practical sequence designed around BCA + AIPA–CTS foundations and the five entry-level pathways above.',
 'A practical sequence connecting data, software, business analysis and AI capabilities across the five technology pathways above.', "Readiness intro"),
('WHAT ENTRY-LEVEL EMPLOYERS NEED TO SEE', 'WHAT IT TEAMS NEED TO SEE', "Recruiter heading"),
('Role descriptions differ, but recent junior data roles repeatedly ask for data cleaning, SQL, Excel/Power BI, basic statistics, Python exposure, validation, documentation and the ability to explain findings. These priorities are based on a limited, dated Indian role snapshot—not a promise that every employer asks for the same stack.',
 'Role descriptions differ, but data and technology teams repeatedly value data cleaning, SQL, Excel/Power BI, statistics, Python, validation, documentation and the ability to explain findings. These priorities are based on a limited, dated Indian role snapshot—not a promise that every employer asks for the same stack.', "Recruiter intro"),
('DreamOn Global — Python GenAI Developer (Fresher)', 'DreamOn Global — Python GenAI Developer role brief', "Market link 1"),
('Junior Python Developer — entry-level role description', 'Python Developer — role description', "Market link 2"),
('Shorajman Technologies — Trainee Business Analyst (Fresher)', 'Shorajman Technologies — Business Analyst role brief', "Market link 3"),
('India entry-level Business Analyst role examples', 'India Business Analyst role examples', "Market link 4"),
('Decabyte India — Junior Data Analyst (fresher; Excel, SQL, Python and dashboard exposure)', 'Decabyte India — Junior Data Analyst role (Excel, SQL, Python and dashboards)', "Market link 5"),
('ITECHSERVICES — Junior Data Analyst (student / fresher)', 'ITECHSERVICES — Junior Data Analyst role', "Market link 6"),
('Pragma Edge — Python Developer Trainee (fresher; 0–2 years)', 'Pragma Edge — Python Developer role', "Market link 7"),
('The institute’s actual allocation and completion record should be read from the trainee’s official documents.',
 'The institute’s actual allocation and completion record should be checked against the official programme documents.', "Programme record"),
("Final subject and exam status must be checked against the student's own Non-NEP records.",
 'Final subject and examination status must be checked against the official Non-NEP academic records.', "Education note"),
('<span class="section-kicker">CURRENT PROFILE SUMMARY</span><h3>Satyendra Yadav — BCA &amp; AIPA–CTS.</h3><p>A two-page résumé is included with the verified education status, documented workbook and team contributions, Python coursework implementations, technical skills and three Microsoft Learn achievements.</p>',
 '<span class="section-kicker">PROFESSIONAL PROFILE</span><h3>Satyendra Yadav — IT Industry Professional.</h3><p>A two-page Resume is included with verified education details, documented individual and team project contributions, selected Python implementations, technical capabilities and three Microsoft Learn achievements.</p>', "Resume summary"),
('"description": "BCA student at Dr. Rammanohar Lohia Avadh University, Ayodhya (expected 2027), undertaking AI/ML-focused AIPA–CTS training at National Skill Training Institute (NSTI), Kanpur.", "jobTitle": "AI/ML Trainee · Artificial Intelligence Programming Assistant (AIPA–CTS) · NSTI Kanpur"',
 '"description": "IT industry professional focused on data analytics, business intelligence, Python-based applications and applied AI. Academic background includes BCA at Dr. Rammanohar Lohia Avadh University, Ayodhya (expected 2027), and AI/ML specialisation through AIPA–CTS at NSTI Kanpur.", "jobTitle": "IT Industry Professional · Data Analytics · Business Intelligence · Python · Applied AI"', "Structured profile"),
('headline: "AI & Machine Learning Trainee · AIPA–CTS · NSTI Kanpur",',
 'headline: "IT Industry Professional · Data Analytics · Python · Applied AI",', "Site profile headline"),
('return [' + bt + 'Here are Satyendra’s documented work and coursework implementations:\\n\\n' + dollar + '{details}\\n\\nThe SKILLSHIFT KPI values are illustrative workbook figures, not verified global labour-market statistics.' + bt,
 'return [' + bt + 'Here are Satyendra’s documented projects and technical implementations:\\n\\n' + dollar + '{details}\\n\\nThe SKILLSHIFT KPI values are illustrative workbook figures, not verified global labour-market statistics.' + bt, "Chatbot work"),
("return ['The profile is aligned with five entry-level pathways: Data Analyst / BI Analyst, Junior Business Analyst / MIS Analyst, Junior Python Developer, Junior AI/ML and Junior AI Application / GenAI Developer. The two closest initial directions are Data/BI and Business Analysis. Build Excel, SQL, Power BI, requirement documentation, process mapping, user stories, UAT, Python and GitHub evidence progressively. Advanced AI should follow strong fundamentals.'",
 "return ['The profile spans five connected technology pathways: Data Analyst / BI Analyst, Business Analyst / MIS Analyst, Python Developer, Applied AI / Machine Learning and AI Application / GenAI Development. The strongest project themes are Data/BI and Business Analysis, supported by Excel, SQL, Power BI, requirement documentation, process mapping, user stories, UAT, Python and GitHub evidence. Advanced AI is supported by strong data and software fundamentals.'", "Chatbot career"),
('return [' + bt + 'Satyendra is undertaking the ' + dollar + '{profile.course} under the ' + dollar + '{profile.scheme}.\\nTraining provider: ' + dollar + '{profile.trainingProvider}.\\nTraining period: ' + dollar + '{profile.trainingPeriod}; expected completion: ' + dollar + '{profile.expectedCompletion}.\\nThe portfolio maps the course to nine learning outcomes, from computer fundamentals and Python through AI, NLP, computer vision and responsible Generative AI. The training location is NSTI Kanpur. EduNet Foundation is associated with the training arrangement as described in the supplied profile history.' + bt,
 'return [' + bt + 'Satyendra’s technical specialisation includes the ' + dollar + '{profile.course} under the ' + dollar + '{profile.scheme}.\\nInstitute: ' + dollar + '{profile.trainingProvider}.\\nProgramme period: ' + dollar + '{profile.trainingPeriod}; expected completion: ' + dollar + '{profile.expectedCompletion}.\\nThe portfolio maps this specialisation to nine learning outcomes, from computer fundamentals and Python through AI, NLP, computer vision and responsible Generative AI. The institute is NSTI Kanpur. EduNet Foundation is associated with the training arrangement as described in the supplied profile history.' + bt, "Chatbot specialisation"),
('return [' + bt + 'Satyendra completed Class XII in the Science stream with 65%. He is pursuing a Bachelor of Computer Applications (BCA) through ' + dollar + '{profile.university}, Ayodhya, with expected completion in ' + dollar + '{profile.expectedGraduation}. His BCA track is Non-NEP. Alongside this, his main technical training is the Artificial Intelligence Programming Assistant (AIPA) under the Craftsmen Training Scheme (CTS) at National Skill Training Institute (NSTI), Kanpur, with an AI/ML focus and expected completion in 2027.' + bt,
 'return [' + bt + 'Satyendra completed Class XII in the Science stream with 65%. His academic background includes a Bachelor of Computer Applications (BCA) through ' + dollar + '{profile.university}, Ayodhya, with expected completion in ' + dollar + '{profile.expectedGraduation}; the BCA track is Non-NEP. His technical specialisation is the Artificial Intelligence Programming Assistant (AIPA) under the Craftsmen Training Scheme (CTS) at National Skill Training Institute (NSTI), Kanpur, with an AI/ML focus and expected completion in 2027.' + bt, "Chatbot education"),
("if (has('about','who is','who are','satyendra','परिचय')) return [" + bt + dollar + "{profile.name} is a BCA student and AIPA–CTS trainee developing foundations in data analytics, Python, business intelligence and applied AI." + bt,
 "if (has('about','who is','who are','satyendra','परिचय')) return [" + bt + dollar + "{profile.name} is an IT industry professional focused on practical work across data analytics, business intelligence, Python-based applications and applied AI." + bt, "Chatbot about"),
('Foundation for junior ML, data science trainee and AI application roles; strong Python/data preparation remains prerequisite.',
 'Foundation for applied ML, data science and AI application roles; strong Python and data preparation remain prerequisites.', "ML capability description"),
('Foundation for computer-vision trainee, automation, inspection and multimodal AI development.',
 'Foundation for computer-vision engineering, automation, inspection and multimodal AI development.', "Vision capability description"),
('/* Fifth pathway: Business Analysis / MIS, aligned with the BCA profile and fresher market. */',
 '/* Fifth pathway: Business Analysis / MIS, aligned with the documented technical background. */', "Career code comment")
]

for old, new, label in replacements:
    count = html.count(old)
    if count != 1:
        raise RuntimeError(f"{label}: expected one occurrence, found {count}")
    html = html.replace(old, new, 1)

html = re.sub(r"résumé", "Resume", html, flags=re.IGNORECASE)
html, pdf_count = re.subn(r'href="data:application/pdf;base64,[^"]+"', 'href="Resume.pdf"', html)
html, print_count = re.subn(r'href="data:text/html;base64,[^"]+"', 'href="Resume.html"', html)
if pdf_count != 1 or print_count != 1:
    raise RuntimeError(f"Resume links not found exactly once: PDF={pdf_count}, HTML={print_count}")

for stale in (
    "an AI/ML-focused AIPA–CTS trainee",
    "I’m an AIPA–CTS trainee at",
    '"jobTitle": "AI/ML Trainee',
    'headline: "AI & Machine Learning Trainee',
    "BCA student and AIPA–CTS trainee"
):
    if stale in html:
        raise RuntimeError("Old profile wording remains: " + stale)

page.write_text(html, encoding="utf-8")

resume_html = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Satyendra Yadav | Resume</title><style>
*{box-sizing:border-box}body{font:14px/1.55 Arial,sans-serif;color:#15243a;max-width:900px;margin:36px auto;padding:0 28px}h1{font-size:32px;margin:0 0 4px}h2{font-size:17px;color:#246bce;border-bottom:1px solid #d8e3f0;padding-bottom:5px;margin:23px 0 9px}h3{font-size:14px;margin:12px 0 3px}p,li{margin:4px 0}.top{background:#eef5ff;padding:22px;border-radius:16px}.muted{color:#52647d}.tag{font-weight:bold;color:#246bce}.project{margin:10px 0}.page-break{break-before:page}@media print{body{margin:12mm auto;padding:0}.page-break{break-before:page}a{color:inherit;text-decoration:none}}
</style></head><body><header class="top"><h1>Satyendra Yadav</h1><div class="tag">IT INDUSTRY PROFESSIONAL | DATA ANALYTICS | BUSINESS INTELLIGENCE | PYTHON | APPLIED AI</div><p class="muted">Kanpur, Uttar Pradesh, India | satyendrayadavge@gmail.com</p><p>LinkedIn: linkedin.com/in/satyendra-yadav-analyst | GitHub: github.com/satyendrayadavge-lab</p></header>
<h2>Professional Profile</h2><p>IT industry professional focused on practical technology work across data analytics, business intelligence, Python-based applications and applied AI. This portfolio documents individual implementations, collaborative project contributions and prototypes, with the scope and limitations of each project clearly identified.</p>
<h2>Selected Project Work</h2><div class="project"><h3>Student Performance Analysis | Excel</h3><p>15-record workbook with Student Data and Analysis sheets, formulas for totals and averages, Pass/Fail classification, conditional formatting, sorting, filtering and charts. Reported workbook outputs: 13 Pass, 2 Fail, class average 67.55/100 and 86.7% pass rate, based on the supplied exercise data.</p></div>
<div class="project"><h3>SKILLSHIFT 2030 | Team Dashboard</h3><p>Four-person team dashboard concept with KPI cards and filters for region, industry, role group, skill cluster and priority. Workbook KPI figures are illustrative and are not represented as verified global labour-market statistics.</p></div>
<div class="project"><h3>Smart City Citizen Experience Dashboard | Excel</h3><p>Dashboard built around a constructed 720-record dataset, with zone and month selectors, service KPIs and charts. The dataset is a project dataset, not a live municipal feed.</p></div>
<div class="project"><h3>FreshSave India | Python / Streamlit Prototype</h3><p>Food listing and NGO matching prototype with CSV-backed records, state transitions and automated tests. It is documented as a prototype, not a production deployment.</p></div>
<div class="project"><h3>College Library Desk and Simple ATM</h3><p>Python implementations demonstrating data types, conditions, validation, operators and formatted output.</p></div>
<h2>Core Technology</h2><p>Excel, Python, SQL, MySQL, Pandas, NumPy, Power BI, data cleaning, statistics, exploratory data analysis, Git, GitHub, VS Code, APIs, scikit-learn and applied AI concepts.</p>
<div class="page-break"></div><h2>Education and Technical Specialisation</h2><h3>Bachelor of Computer Applications (BCA)</h3><p>Dr. Rammanohar Lohia Avadh University, Ayodhya | Expected completion: 2027 | Non-NEP track.</p>
<h3>Artificial Intelligence Programming Assistant (AIPA) - CTS</h3><p>National Skill Training Institute (NSTI), Kanpur | AI/ML technical specialisation | Programme period: 2026-2027 | Expected completion: 2027. EduNet Foundation is associated with the training arrangement.</p>
<h2>Verified Achievements</h2><p>Three Microsoft Learn achievements documented in the portfolio, covering cybersecurity concepts, Microsoft Copilot and Microsoft Dataverse.</p>
<h2>Technical Focus Areas</h2><ul><li>Data analytics and business intelligence: Excel, SQL, Power BI, reporting and dashboard design.</li><li>Python development: programming fundamentals, OOP, data handling, validation and application prototypes.</li><li>Applied AI: machine learning foundations, NLP, computer vision and responsible Generative AI concepts.</li><li>Business analysis: requirements, process mapping, documentation and user acceptance testing concepts.</li></ul>
<h2>Project Documentation Principles</h2><p>Project descriptions distinguish individual implementation from team contributions, constructed datasets from live data, and prototypes from production systems. Metrics are attributed to their actual source and context.</p>
<h2>Contact</h2><p>Email: satyendrayadavge@gmail.com<br>LinkedIn: https://www.linkedin.com/in/satyendra-yadav-analyst<br>GitHub: https://github.com/satyendayadavge-lab</p></body></html>"""
Path("Resume.html").write_text(resume_html, encoding="utf-8")

def pdf_escape(text):
    return text.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")

page_one = [
("Satyendra Yadav",22,"B"),("IT INDUSTRY PROFESSIONAL | DATA ANALYTICS | BUSINESS INTELLIGENCE",10,"B"),
("PYTHON | APPLIED AI | KANPUR, UTTAR PRADESH, INDIA",9,"N"),
("Email: satyendrayadavge@gmail.com | LinkedIn: satyendra-yadav-analyst",8.5,"N"),("",4,"N"),
("PROFESSIONAL PROFILE",12,"B"),
("IT industry professional focused on practical technology work across data analytics,",9,"N"),
("business intelligence, Python-based applications and applied AI. This portfolio",9,"N"),
("documents individual implementations, team contributions and prototypes, while",9,"N"),
("clearly identifying project scope, evidence and limitations.",9,"N"),("",4,"N"),
("SELECTED PROJECT WORK",12,"B"),("Student Performance Analysis | Excel",10,"B"),
("15-record workbook with Student Data and Analysis sheets, totals and averages,",9,"N"),
("Pass/Fail classification, conditional formatting, sorting, filters and charts.",9,"N"),
("Reported workbook outputs: 13 Pass, 2 Fail, 67.55/100 class average and 86.7%",9,"N"),
("pass rate, based on the supplied exercise data.",9,"N"),("",4,"N"),
("SKILLSHIFT 2030 | Team Dashboard",10,"B"),
("Four-person team dashboard concept with KPI cards and filters for region, industry,",9,"N"),
("role group, skill cluster and priority. KPI figures are illustrative workbook values.",9,"N"),
("",4,"N"),("Smart City Citizen Experience Dashboard | Excel",10,"B"),
("Dashboard based on a constructed 720-record dataset, with zone/month selectors,",9,"N"),
("service KPIs and charts; it is not a live municipal data feed.",9,"N"),("",4,"N"),
("FreshSave India | Python / Streamlit Prototype",10,"B"),
("Food listing and NGO matching prototype with CSV-backed records and state changes.",9,"N"),
("Documented as a prototype, not a production deployment.",9,"N")
]
page_two = [
("Satyendra Yadav | Resume",18,"B"),("",4,"N"),("ADDITIONAL PROJECTS",12,"B"),
("College Library Desk and Simple ATM",10,"B"),
("Python implementations demonstrating data types, conditions, operators, validation",9,"N"),
("and formatted output.",9,"N"),("",4,"N"),("CORE TECHNOLOGY",12,"B"),
("Excel, Python, SQL, MySQL, Pandas, NumPy, Power BI, statistics, data cleaning,",9,"N"),
("exploratory data analysis, Git, GitHub, VS Code, APIs, scikit-learn and applied AI.",9,"N"),
("",4,"N"),("EDUCATION AND TECHNICAL SPECIALISATION",12,"B"),
("Bachelor of Computer Applications (BCA)",10,"B"),
("Dr. Rammanohar Lohia Avadh University, Ayodhya | Expected completion: 2027.",9,"N"),
("Non-NEP track.",9,"N"),("",4,"N"),
("Artificial Intelligence Programming Assistant (AIPA) - CTS",10,"B"),
("National Skill Training Institute (NSTI), Kanpur | AI/ML technical specialisation.",9,"N"),
("Programme period: 2026-2027 | Expected completion: 2027.",9,"N"),
("EduNet Foundation is associated with the training arrangement.",9,"N"),("",4,"N"),
("VERIFIED ACHIEVEMENTS",12,"B"),
("Three Microsoft Learn achievements documented in the portfolio, covering",9,"N"),
("cybersecurity concepts, Microsoft Copilot and Microsoft Dataverse.",9,"N"),("",4,"N"),
("PROJECT DOCUMENTATION PRINCIPLES",12,"B"),
("Project descriptions distinguish individual implementation from team contributions,",9,"N"),
("constructed datasets from live data, and prototypes from production systems.",9,"N"),
("Metrics are attributed to their actual source and context.",9,"N"),("",4,"N"),
("CONTACT",12,"B"),("Email: satyendrayadavge@gmail.com",9,"N"),
("LinkedIn: linkedin.com/in/satyendra-yadav-analyst",9,"N"),
("GitHub: github.com/satyendayadavge-lab",9,"N")
]

def make_stream(items):
    y = 750
    commands = []
    for text, size, face in items:
        if not text:
            y -= 7
            continue
        font = "F2" if face == "B" else "F1"
        commands.append(f"BT /{font} {size} Tf 52 {y} Td ({pdf_escape(text)}) Tj ET")
        y -= 29 if size >= 18 else 22 if size >= 12 else 15
    return ("\n".join(commands) + "\n").encode("ascii")

streams = [make_stream(page_one), make_stream(page_two)]
objects = [
    b"<< /Type /Catalog /Pages 2 0 R >>",
    b"<< /Type /Pages /Kids [3 0 R 5 0 R] /Count 2 >>",
    b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Resources << /Font << /F1 7 0 R /F2 8 0 R >> >> /Contents 4 0 R >>",
    b"<< /Length " + str(len(streams[0])).encode("ascii") + b" >>\nstream\n" + streams[0] + b"endstream",
    b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Resources << /Font << /F1 7 0 R /F2 8 0 R >> >> /Contents 6 0 R >>",
    b"<< /Length " + str(len(streams[1])).encode("ascii") + b" >>\nstream\n" + streams[1] + b"endstream",
    b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
    b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold >>"
]
pdf = bytearray(b"%PDF-1.4\n")
offsets = [0]
for number, body in enumerate(objects, start=1):
    offsets.append(len(pdf))
    pdf.extend(f"{number} 0 obj\n".encode("ascii"))
    pdf.extend(body)
    pdf.extend(b"\nendobj\n")
xref_offset = len(pdf)
pdf.extend(b"xref\n0 9\n0000000000 65535 f \n")
for offset in offsets[1:]:
    pdf.extend(f"{offset:010d} 00000 n \n".encode("ascii"))
pdf.extend(f"trailer\n<< /Size 9 /Root 1 0 R >>\nstartxref\n{xref_offset}\n%%EOF".encode("ascii"))
Path("Resume.pdf").write_bytes(pdf)
print("Updated index.html and created matching two-page Resume.pdf / Resume.html")
