#!/usr/bin/env python3
"""Builds the portfolio: index.html + projects/<slug>.html.

All site content lives in this file. Edit it, then run:  python3 build.py
Videos: set "video" to "assets/videos/<file>.mp4" or {"youtube": "<id>"}.
"""
from html import escape
from pathlib import Path

ROOT = Path(__file__).parent

SITE = {
    "name": "Ammar Hannun",
    "intro": ("AI engineer and UNSW Computer Science student. I build complete AI apps, "
              "from the model to the deployed product, and make their outputs dependable "
              "through validation and testing."),
    "meta": "<strong>AI &amp; Growth Intern at InsightWise</strong> · Sydney · Open to AI/ML roles",
    "email": "aahannun@gmail.com",
    "github": "https://github.com/Ammarhannun",
    "linkedin": "https://www.linkedin.com/in/ammarhannun",
    "resume": "assets/Ammar_Hannun_Resume.pdf",
}

# ---------------------------------------------------------------- projects
# size: "big" (card with thumbnail) or "small" (text-only card)
PROJECTS = [
    {
        "slug": "finio",
        "size": "big",
        "title": "Finio",
        "card": "AI personal finance app with a tool-calling coach",
        "card_tech": "FastAPI · OpenAI · RAG",
        "status": "live",
        "date": "May 2026 – now",
        "lead": ("Upload a bank statement and get a clear picture of your money, with an AI "
                 "coach that answers questions using your real numbers."),
        "links": [("Try it live", "https://joinfinio.com", True),
                  ("GitHub", "https://github.com/Ammarhannun/Finio", False)],
        "video": "assets/videos/finio.mp4",
        "poster": "assets/videos/finio-poster.jpg",
        "stats": [("86.7%", "accuracy on held-out merchants"),
                  ("100%", "retrieval hit rate"),
                  ("145", "offline regression checks")],
        "body": """
<h2>What it does</h2>
<ul>
  <li><strong>Reads real bank statements</strong> (CSV or PDF) and cleans messy merchant names, e.g. <code>ENGIE ENERGY AU</code> → <code>ENGIE</code>. Transfers and refunds are handled separately so totals stay honest.</li>
  <li><strong>An LLM categorises spending.</strong> When it isn't confident, it asks you a few quick questions instead of guessing, and your answers become training examples for the next upload.</li>
  <li><strong>Finds recurring bills and unusual charges</strong> statistically, and forecasts next month's spending.</li>
  <li><strong>An AI coach on every page</strong> uses tool-calling to compute on your actual transactions, retrieval (RAG) over a finance knowledge base for concept questions, and can propose fixes you apply in one click.</li>
</ul>

<h2>How it started: v1, built with Cursor</h2>
<p>The first version was a classic ML project. I used Cursor to scaffold a FastAPI backend and a plain HTML frontend, then built out the models:</p>
<div class="table-wrap"><table>
  <thead><tr><th>What I built in v1</th><th>What I learned</th></tr></thead>
  <tbody>
    <tr><td>Naive Bayes classifier on messy merchant names (<code>UBER* EATS AU 12345</code>)</td><td>Text preprocessing, TF-IDF features, training a scikit-learn classifier</td></tr>
    <tr><td>DBSCAN clustering to find recurring bills</td><td>Unsupervised learning and picking features for clustering</td></tr>
    <tr><td>Linear regression to forecast savings goals</td><td>Time-series basics, turning a model output into a yes/no answer</td></tr>
    <tr><td>FastAPI endpoints and Supabase login</td><td>REST API design, auth and a real Postgres database</td></tr>
    <tr><td>AI coach given a spending summary as context</td><td>Prompt engineering, and rule-based fallbacks with no API key</td></tr>
    <tr><td>Cursor as a pair programmer</td><td>Going from plan to working code fast, and learning to read and question AI-written code</td></tr>
  </tbody>
</table></div>

<h2>What v1 taught me</h2>
<p>Testing it on my own bank statement showed the gaps:</p>
<ul>
  <li><strong>65% of spending landed in "Other".</strong> The model wasn't the problem, the data was. Cleaning merchant names and adding a rules layer first took it to <strong>0%</strong>.</li>
  <li><strong>DBSCAN flagged 71 "bills".</strong> A simple statistical check (repeats regularly, similar amount) brought it down to the <strong>6 real ones</strong>.</li>
  <li><strong>The coach sometimes made up numbers.</strong> Moving to tool-calling, so it computes on real transactions, fixed that.</li>
</ul>
<p class="callout">A simple model with clean data and good tests beats a fancy model on messy data.</p>

<h2>Built to be reliable</h2>
<p>Per-user database access rules and atomic writes, so one person can never see another's data and a failed upload never leaves half a statement behind. The coach's tool arguments are validated and its tool rounds are bounded. A 145-check offline regression suite and an AI evaluation harness (categoriser accuracy, retrieval hit-rate, and an LLM judge for the coach, including prompt-injection probes) run in GitHub Actions, so a change that makes the AI worse fails instead of shipping.</p>
""",
        "tech": ["Python", "FastAPI", "scikit-learn", "pandas", "OpenAI", "Tool calling", "RAG",
                 "PostgreSQL", "Supabase", "Docker", "GitHub Actions"],
    },
    {
        "slug": "galumali",
        "size": "big",
        "title": "Galuma-li Community Hub",
        "card": "Offline-first app for recording community programs, built for a real client",
        "card_tech": "FastAPI · React · PostgreSQL",
        "status": "client",
        "date": "Oct 2026 – now",
        "role": "Scrum Master",
        "lead": ("A mobile app that lets staff at a community organisation in regional NSW record "
                 "each program session, even with no internet connection."),
        "links": [],
        "gallery": [("assets/projects/galumali/home.jpg", "Home: pick what you ran today, most-used programs first"),
                    ("assets/projects/galumali/form.jpg", "Recording a session: program, activity, times and place"),
                    ("assets/projects/galumali/attendance.jpg", "Attendance split by adults and children, totals worked out for you"),
                    ("assets/projects/galumali/records.jpg", "Submitted records and a one-click export in the client's spreadsheet layout")],
        "stats": [("7 of 8", "client requests delivered in sprint 2"),
                  ("Offline", "records save on the phone and sync later"),
                  ("199", "automated tests (backend + frontend)")],
        "body": """
<h2>The problem</h2>
<p>Staff run community programs in places where the internet is unreliable or missing. They needed a simple way to record each session on a phone, without losing anything when the connection drops, and without paperwork piling up to be typed in later.</p>

<h2>What I built</h2>
<ul>
  <li><strong>Login and permissions:</strong> JWT sign-in, bcrypt password hashing, and server-side access checks so staff and admins only see and change what they should.</li>
  <li><strong>Offline mode:</strong> records are saved to the phone (IndexedDB), the app shell is cached by a service worker, and everything syncs automatically when the connection comes back, with a clear status so staff know what's still pending.</li>
  <li><strong>No duplicates:</strong> each record gets its ID on the phone, so if the network drops halfway through sending, retrying can never create a second copy.</li>
</ul>

<h2>Running the team</h2>
<p>As Scrum Master I ran the sprints in Jira and the merge requests in GitLab, and turned the client's feedback after each demo into the next sprint's work. We delivered 7 of the client's 8 requests in the second sprint.</p>

<h2>What I learned</h2>
<ul>
  <li>Designing for bad internet first changes everything: IDs, conflict handling, and how you tell the user what's happening.</li>
  <li>A real client's priorities are rarely the ones you guess. Short demo-and-feedback loops beat long specs.</li>
  <li>Keeping a team moving is its own skill: clear tickets, small merge requests, and fast reviews.</li>
</ul>
""",
        "tech": ["FastAPI", "TypeScript", "React", "PostgreSQL", "Docker", "IndexedDB",
                 "Service Workers", "JWT"],
    },
    {
        "slug": "sheetchat",
        "size": "big",
        "title": "SheetChat",
        "card": "Ask questions about a spreadsheet in plain English, privately on your own computer",
        "card_tech": "React · Python · local LLM",
        "status": None,
        "date": "Sep 2026 – now",
        "lead": ("Ask a question about a CSV in plain English and get a checked, reproducible answer, "
                 "with the AI running entirely on your own computer."),
        "links": [],
        "video": "assets/videos/sheetchat.mp4",
        "poster": "assets/videos/sheetchat-poster.jpg",
        "stats": [("0", "wrong plans from the local AI on 16 test questions"),
                  ("~4.1 s", "median reply, running on a laptop"),
                  ("0", "rows of your data sent to the cloud")],
        "body": """
<h2>The problem</h2>
<p>Most people can't write spreadsheet formulas or prompt an AI well, and they don't want their data sent to someone else's server. Chatbots that do the maths themselves also have a habit of making numbers up. And for many teams cloud AI isn't even an option: 27% of organisations have banned generative AI at some point over privacy risks (Cisco, 2024).</p>

<h2>How it works</h2>
<ol>
  <li>You ask a question, like "what's the average price by region?"</li>
  <li>The AI proposes a <strong>plan</strong>, not an answer.</li>
  <li>SheetChat checks the plan: do those columns exist, and is the operation allowed?</li>
  <li>You review it and confirm.</li>
  <li>Fixed pandas code runs the calculation, and the run is saved so it can be replayed.</li>
</ol>
<p class="callout">The AI never touches the numbers directly, so it can't make them up.</p>

<h2>My part</h2>
<p>I worked on the React interface (Simple and Advanced modes, follow-up questions, saved runs, charts and downloadable results, all designed for people who are new to data) and helped build the LLM planner and the validation that checks every plan before it runs.</p>

<h2>Private by design</h2>
<p>It runs a small local model (Qwen 2.5 3B through Ollama), so your data never leaves your computer.</p>

<h2>Does it work?</h2>
<p>We tested it on 16 questions written in advance (8 direct, 8 follow-ups) against a rules-based baseline. The rules got 10 right and <strong>6 wrong</strong>. The local AI got 9 right, asked for clarification on the rest, and made <strong>zero wrong plans</strong>. For a tool people trust with their numbers, "I'm not sure" beats a confident wrong answer.</p>

<h2>What I learned</h2>
<p>How to make LLM output dependable by giving the model a narrow job and checking its work, and how much interface design matters for people who have never used a data tool.</p>
""",
        "tech": ["React", "Python", "pandas", "Pydantic", "Ollama", "Qwen 2.5"],
    },
    {
        "slug": "breast-cancer",
        "size": "big",
        "title": "Breast Cancer Ultrasound Analysis",
        "card": "Classifies ultrasound scans and outlines the tumour, running entirely in your browser",
        "card_tech": "PyTorch · ResNet-50 · U-Net",
        "status": "live",
        "date": "Jun 2025 – Nov 2026",
        "lead": ("Upload a breast ultrasound and get a benign, malignant or normal prediction with the "
                 "tumour outlined, computed in your browser so the image never leaves your device."),
        "links": [("Try it live", "https://huggingface.co/spaces/AmmarHannun/breast-ultrasound-analyser", True),
                  ("GitHub", "https://github.com/Ammarhannun/breast-cancer-classification-segmentation", False)],
        "gallery": [("assets/projects/breast-cancer/malignant.jpg", "A malignant scan: flagged at 100%, with the lesion outlined in red"),
                    ("assets/projects/breast-cancer/benign.jpg", "A benign scan: 86% benign, with the whole mass outlined")],
        "stats": [("84.6%", "test accuracy"),
                  ("81%", "of cancers caught (malignant recall)"),
                  ("0.67", "IoU on tumour outlines")],
        "body": """
<h2>What it does</h2>
<p>Two models work together: one sorts the scan into benign, malignant or normal, and the other draws the tumour's outline so you can see what the prediction is based on.</p>

<h2>How</h2>
<ul>
  <li><strong>Classifier:</strong> ResNet-50 fine-tuned from ImageNet weights.</li>
  <li><strong>Segmentation:</strong> U-Net with a ResNet-34 encoder.</li>
  <li><strong>Training:</strong> augmentation with Albumentations, dropout, early stopping and learning-rate scheduling, which matter a lot on a small medical dataset.</li>
</ul>

<h2>Making it live</h2>
<p>Free hosting stopped supporting this kind of Python app, so I exported both models to <strong>ONNX</strong> and run them in the browser with onnxruntime-web. Nothing is uploaded to a server, which is the right default for medical images anyway.</p>

<h2>What I learned</h2>
<ul>
  <li>Transfer learning is what makes a small medical dataset workable.</li>
  <li>For cancer, recall matters more than accuracy: missing a malignant case is far worse than a false alarm.</li>
  <li>Always check the labels. I found the original notebook's confusion matrix had its classes mislabelled, and fixed it in the rebuild.</li>
</ul>
""",
        "tech": ["PyTorch", "torchvision", "Albumentations", "ResNet-50", "U-Net", "ONNX",
                 "onnxruntime-web", "Hugging Face"],
    },
    {
        "slug": "ml-benchmarking",
        "size": "big",
        "title": "ML Benchmarking: xRFM vs XGBoost vs Random Forest",
        "card": "Does a new kernel method beat tree models on real tabular data?",
        "card_tech": "scikit-learn · XGBoost · xRFM",
        "status": None,
        "date": "Mar – May 2026",
        "lead": ("xRFM is a newer feature-learning kernel method. I tested whether it can compete with "
                 "the go-to tree models on five real tabular datasets."),
        "links": [("GitHub", "https://github.com/Ammarhannun/Machine-Learning-Benchmarking-Project", True)],
        "thumb": "assets/projects/ml-benchmarking/chart2.png",
        "image": ("assets/projects/ml-benchmarking/chart2.png", "Test AUC as the training set grows (e-commerce)"),
        "stats": [("3 × 5", "models × datasets"),
                  ("4", "feature-importance methods compared"),
                  ("36×", "faster training for xRFM on one dataset")],
        "body": """
<h2>Setup</h2>
<p>Three models (Random Forest, XGBoost and xRFM) on five datasets: airline satisfaction and e-commerce delivery (classification), and real estate prices, student scores and superconductor temperatures (regression). Each model was tuned on a validation split and then scored once on held-out test data, measuring accuracy, AUC, RMSE, training time and inference time per sample.</p>

<h2>Results</h2>
<p>There was no single winner, and that's the interesting part.</p>
<div class="table-wrap"><table>
  <thead><tr><th>Dataset</th><th>Best on test data</th><th>Worth noting</th></tr></thead>
  <tbody>
    <tr><td>Student scores</td><td>xRFM, RMSE 6.50</td><td>Beat XGBoost (6.74) and Random Forest (7.01)</td></tr>
    <tr><td>Airline</td><td>XGBoost, 96.4% accuracy</td><td>xRFM close at 95.8%, but much slower to train</td></tr>
    <tr><td>E-commerce</td><td>XGBoost, 67.2% accuracy</td><td>A hard, noisy problem for every model</td></tr>
    <tr><td>Superconductors</td><td>Random Forest, RMSE 9.22</td><td>xRFM trained 36× faster (9s vs 315s)</td></tr>
    <tr><td>Real estate</td><td>Random Forest</td><td>Tree models handled the skewed prices best</td></tr>
  </tbody>
</table></div>

<h2>Interpretability and scale</h2>
<p>On the e-commerce data I compared four ways of ranking features (PCA, mutual information, permutation importance, and xRFM's AGOP diagonal) to see whether the models agree on what matters. I also ran learning curves from 1,000 to 7,700 training rows to see how accuracy and training time scale.</p>
<div class="figures">
  <figure><img src="../assets/projects/ml-benchmarking/chart4.png" alt="Bar chart comparing four feature importance methods on the e-commerce dataset" loading="lazy"><figcaption>Four feature-importance methods on the same data</figcaption></figure>
  <figure><img src="../assets/projects/ml-benchmarking/chart3.png" alt="Line chart of training time against training set size for the three models" loading="lazy"><figcaption>Training time as the training set grows</figcaption></figure>
</div>

<h2>What I learned</h2>
<p>Headline accuracy is only part of the story. Training cost, inference speed and whether you can explain the model often decide which one you'd actually ship, and the answer changes from dataset to dataset.</p>
""",
        "tech": ["Python", "scikit-learn", "XGBoost", "xRFM", "pandas", "matplotlib"],
    },
    {
        "slug": "llm-find-replace",
        "size": "small",
        "title": "LLM Find & Replace",
        "card": "Describe a pattern in plain English and replace it across a million rows",
        "card_tech": "Django · Celery · PySpark",
        "status": "live",
        "date": "2026",
        "lead": ("Upload a spreadsheet, type what you want to find in plain English, and replace every "
                 "match, even across a million rows."),
        "links": [("Try it live", "https://rhombus-two.vercel.app", True),
                  ("GitHub", "https://github.com/Ammarhannun/rhombus", False)],
        "video": {"youtube": "HKKAMtLz8cQ"},
        "stats": [("1M rows", "processed in about 10 seconds"),
                  ("8", "Spark partitions in parallel")],
        "body": """
<h2>How it works</h2>
<ol>
  <li>You type something like "find email addresses" and a replacement such as "REDACTED".</li>
  <li>An LLM writes the regex, which is checked to make sure it compiles and can't freeze the server with catastrophic backtracking.</li>
  <li>The API returns a job ID straight away, and a Celery worker runs the replacement in the background with Spark while the page shows live progress.</li>
  <li>Results come back in pages, so the browser never has to load the whole file.</li>
</ol>

<h2>Design choices</h2>
<ul>
  <li><strong>Celery and Redis:</strong> a big file can take a while, and a browser shouldn't sit waiting on one request. Redis is the job queue, the result store, and a cache so the same request never pays for a second LLM call.</li>
  <li><strong>Spark:</strong> replacing text in one row doesn't depend on any other row, so the work splits cleanly across every core with no shuffling.</li>
  <li><strong>Two Django apps:</strong> one for HTTP (uploads, status, results), one for processing (the task, the LLM call, the Spark engine), containerised with Docker Compose.</li>
</ul>
""",
        "tech": ["Django", "Celery", "Redis", "PySpark", "OpenAI", "React", "Docker"],
    },
    {
        "slug": "mimic",
        "size": "small",
        "title": "Mimic",
        "card": "A face-controlled rehab game where an on-screen creature copies your face",
        "card_tech": "Next.js · MediaPipe · Claude",
        "status": "live",
        "date": "Jul 2026",
        "lead": ("A hands-free facial rehab companion, built in a weekend at a hackathon with an "
                 "accessibility theme."),
        "links": [("Try it live", "https://mimic-steel.vercel.app", True)],
        "video": None,
        "stats": [],
        "body": """
<h2>What it does</h2>
<ul>
  <li>A friendly creature mirrors your facial expressions, tracked with <strong>MediaPipe</strong> on your own device.</li>
  <li><strong>Claude</strong> plans each round of exercises and writes a progress report a therapist can read.</li>
  <li>Every choice is confirmed with a <strong>blink</strong>, so it never needs a mouse or keyboard.</li>
</ul>

<h2>Why</h2>
<p>It's built for people who can't easily use their hands, and for facial rehab exercises that are repetitive and easy to give up on. Turning them into a game makes them something you want to come back to.</p>
""",
        "tech": ["TypeScript", "Next.js", "MediaPipe", "Claude", "Vercel AI SDK"],
    },
]

MORE = [
    ("iNaturalist species classifier", None),
    ("Toohak", "https://github.com/Ammarhannun/toohak-backend"),
    ("DungeonMania", "https://github.com/Ammarhannun/dnd-campaign-toolkit"),
    ("Train network simulator", "https://github.com/Ammarhannun/train-network-simulator"),
    ("Huffman compression in C", None),
]

EXPERIENCE = [
    ("AI &amp; Growth Intern · InsightWise",
     "Product and workflow decisions for an AI-powered request-for-proposal (RFP) platform, including the design of a reference master proposal feature.",
     "Sep 2026 – now"),
    ("AI Automation Intern · EDGO",
     "Power Automate workflows across SharePoint, Outlook and Excel, a Power Apps sign-up platform, and document extraction with AI Builder. Amman, Jordan.",
     "Jan – Feb 2026"),
    ("Peer Mentor · UNSW College",
     "Helped new students settle into university with study strategies and support.",
     "Sep 2025 – Jan 2026"),
    ("Consultant · International Group for Educational Consultancy",
     "Guided students through university applications. Saudi Arabia.",
     "Oct – Nov 2023"),
]

EDUCATION = [
    ("UNSW Sydney", "Bachelor of Computer Science, AI specialisation · WAM 78", "2025 – Mar 2027"),
    ("UNSW College", "Diploma in Computer Science", "2024"),
]

ACHIEVEMENTS = [
    ("3rd place, Debugged Hackathon", "Built AURA, a campus social app, in a four-person team", "2026"),
    ("Leadership Foundations", "UNSW", "Aug 2026"),
    ("Data Analytics Job Simulation", "Deloitte Australia · Forage", "Jul 2026"),
    ("Fundamentals of MCP", "Hugging Face", "Jul 2026"),
    ("Career Essentials in Generative AI", "Microsoft and LinkedIn", "Feb 2026"),
]

ABOUT = [
    "I'm most interested in AI agents that do real work, computer vision for healthcare, and "
    "understanding what models actually learn, not just how well they score.",
    "I speak English and Arabic.",
]

# ---------------------------------------------------------------- icons
GITHUB_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 .5C5.65.5.5 5.65.5 12c0 5.08 3.29 9.39 7.86 10.91.58.1.79-.25.79-.56v-1.96c-3.2.7-3.87-1.54-3.87-1.54-.52-1.32-1.27-1.67-1.27-1.67-1.04-.71.08-.7.08-.7 1.15.08 1.76 1.18 1.76 1.18 1.02 1.75 2.69 1.25 3.35.96.1-.74.4-1.25.72-1.54-2.56-.29-5.25-1.28-5.25-5.7 0-1.26.45-2.29 1.18-3.1-.12-.3-.51-1.47.11-3.07 0 0 .97-.31 3.17 1.18a11 11 0 0 1 5.78 0c2.2-1.49 3.17-1.18 3.17-1.18.62 1.6.23 2.77.11 3.07.74.81 1.18 1.84 1.18 3.1 0 4.43-2.69 5.41-5.26 5.69.41.36.78 1.06.78 2.14v3.16c0 .31.21.67.8.56C20.21 21.39 23.5 17.07 23.5 12 23.5 5.65 18.35.5 12 .5z"/></svg>'
LINKEDIN_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M20.45 20.45h-3.55v-5.57c0-1.33-.03-3.04-1.85-3.04-1.86 0-2.14 1.45-2.14 2.95v5.66H9.36V9h3.41v1.56h.05c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.46v6.28zM5.34 7.43a2.06 2.06 0 1 1 0-4.12 2.06 2.06 0 0 1 0 4.12zM7.12 20.45H3.56V9h3.56v11.45zM22.22 0H1.77C.79 0 0 .77 0 1.72v20.56C0 23.23.79 24 1.77 24h20.45c.99 0 1.78-.77 1.78-1.72V1.72C24 .77 23.21 0 22.22 0z"/></svg>'
MAIL_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 6-10 7L2 6"/></svg>'
ARROW_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9"/></svg>'
PLAY_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6 4l15 8-15 8z"/></svg>'

FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E"
           "%3Crect width='100' height='100' rx='22' fill='%2318181b'/%3E%3Ctext x='50' y='67' "
           "font-family='Inter,Arial,sans-serif' font-size='50' font-weight='700' text-anchor='middle' "
           "fill='white'%3EA%3C/text%3E%3C/svg%3E")


def head(title, description, prefix=""):
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(title)}</title>
  <meta name="description" content="{escape(description)}">
  <meta property="og:title" content="{escape(title)}">
  <meta property="og:description" content="{escape(description)}">
  <meta property="og:type" content="website">
  <meta name="color-scheme" content="light dark">
  <link rel="icon" href="{FAVICON}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{prefix}styles.css">
  <script>document.documentElement.classList.add('js')</script>
</head>
<body>
"""


def nav(prefix=""):
    home = prefix or "./"
    return f"""<header class="nav">
  <div class="wrap">
    <a class="nav-name" href="{home}">{SITE["name"]}</a>
    <nav class="nav-links" aria-label="Main">
      <a href="{home}#projects">Projects</a>
      <a class="hide-sm" href="{home}#experience">Experience</a>
      <a class="hide-sm" href="{home}#about">About</a>
      <a class="btn btn-sm" href="{prefix}{SITE["resume"]}" target="_blank" rel="noopener">Resume</a>
    </nav>
  </div>
</header>
"""


def footer(prefix=""):
    return f"""<footer class="footer">
  <div class="wrap">
    <span>© 2026 {SITE["name"]} · Sydney</span>
    <span><a href="mailto:{SITE["email"]}">{SITE["email"]}</a> · <a href="{SITE["github"]}" target="_blank" rel="noopener">GitHub</a> · <a href="{SITE["linkedin"]}" target="_blank" rel="noopener">LinkedIn</a></span>
  </div>
</footer>
<script src="{prefix}site.js" defer></script>
</body>
</html>
"""


def status_tag(p):
    if p["status"] == "live":
        return '<span class="tag tag-live">Live</span>'
    if p["status"] == "client":
        return '<span class="tag">Client project</span>'
    return ""


def youtube_id(p):
    v = p.get("video")
    return v.get("youtube") if isinstance(v, dict) else None


def thumb_src(p):
    if p.get("thumb"):
        return p["thumb"]
    if p.get("poster"):
        return p["poster"]
    if p.get("gallery"):
        return p["gallery"][0][0]
    yt = youtube_id(p)
    if yt:
        return f"https://img.youtube.com/vi/{yt}/hqdefault.jpg"
    return None


def card(p, featured=False, delay=0):
    url = f"projects/{p['slug']}.html"
    arrow = f'<span class="arrow">{ARROW_SVG}</span>'
    body = f"""<div class="card-body">
          {'<div>' + status_tag(p) + '</div>' if p["size"] == "small" and p["status"] else ''}
          <span class="card-title">{escape(p["title"])}{arrow}</span>
          <span class="card-desc">{escape(p["card"])}</span>
          <span class="card-tech">{escape(p["card_tech"])}</span>
        </div>"""
    if p["size"] == "small":
        return f'      <a class="card card-small reveal" style="--d:{delay}s" href="{url}">\n        {body}\n      </a>'
    src = thumb_src(p)
    media = (f'<img src="{src}" alt="" loading="lazy">' if src else
             f'<div class="thumb" aria-hidden="true"><span class="circle">{PLAY_SVG}</span>Demo coming soon</div>')
    play = f'<span class="play" aria-hidden="true">{PLAY_SVG}</span>' if p.get("video") else ""
    cls = "card card-big card-featured" if featured else "card card-big"
    return f"""      <a class="{cls} reveal" style="--d:{delay}s" href="{url}">
        <div class="card-media">{media}{status_tag(p)}{play}</div>
        {body}
      </a>"""


def rows(items):
    return "\n".join(
        f"""        <div class="row">
          <div><div class="row-title">{title}</div><div class="row-sub">{sub}</div></div>
          <div class="row-date">{date}</div>
        </div>""" for title, sub, date in items)


def timeline(items):
    out = []
    for i, (title, desc, date) in enumerate(items):
        role, _, org = title.partition(" · ")
        out.append(f"""      <div class="t-item reveal" style="--d:{i * 0.06:.2f}s">
        <div class="t-date">{date}</div>
        <div><div class="t-title">{role} <span class="t-org">· {org}</span></div><p class="t-desc">{desc}</p></div>
      </div>""")
    return "\n".join(out)


def build_index():
    bigs = [p for p in PROJECTS if p["size"] == "big"]
    big = "\n".join(card(p, featured=(i == 0), delay=(0 if i == 0 else (i - 1) % 2 * 0.08)) for i, p in enumerate(bigs))
    small = "\n".join(card(p, delay=i * 0.08) for i, p in enumerate(p for p in PROJECTS if p["size"] == "small"))
    more = " · ".join(
        f'<a href="{u}" target="_blank" rel="noopener">{escape(t)}</a>' if u else escape(t)
        for t, u in MORE)
    about = "\n".join(f'    <p class="about reveal">{escape(a)}</p>' for a in ABOUT)
    html = head(f'{SITE["name"]} · AI Engineer',
                "Ammar Hannun builds complete AI apps, from the model to the deployed product.")
    html += nav()
    html += f"""<main>
<section class="hero">
  <div class="wrap">
    <span class="hero-eyebrow reveal"><span class="dot"></span>{SITE["meta"]}</span>
    <h1 class="reveal" style="--d:.08s">Hi, I'm <span class="grad">{SITE["name"].split()[0]}</span>.<br>I build AI that ships.</h1>
    <p class="hero-lead reveal" style="--d:.16s">{escape(SITE["intro"])}</p>
    <div class="btns reveal" style="--d:.24s">
      <a class="btn btn-primary" href="mailto:{SITE["email"]}">{MAIL_SVG} Email me</a>
      <a class="btn" href="{SITE["github"]}" target="_blank" rel="noopener">{GITHUB_SVG} GitHub</a>
      <a class="btn" href="{SITE["linkedin"]}" target="_blank" rel="noopener">{LINKEDIN_SVG} LinkedIn</a>
    </div>
  </div>
</section>

<section class="section" id="projects">
  <div class="wrap">
    <div class="section-head reveal"><h2 class="section-title">Projects</h2><span class="section-note">Click any project for the full story</span></div>
    <div class="cards">
{big}
    </div>
    <div class="cards cards-small">
{small}
    </div>
    <p class="more reveal"><span>Also built:</span> {more}</p>
  </div>
</section>

<section class="section" id="experience">
  <div class="wrap">
    <div class="section-head reveal"><h2 class="section-title">Experience</h2></div>
    <div class="timeline">
{timeline(EXPERIENCE)}
    </div>
  </div>
</section>

<section class="section" id="education">
  <div class="wrap">
    <div class="split">
      <div class="panel reveal">
        <h3>Education</h3>
{rows(EDUCATION)}
      </div>
      <div class="panel reveal" style="--d:.08s">
        <h3>Achievements and certificates</h3>
{rows(ACHIEVEMENTS)}
      </div>
    </div>
  </div>
</section>

<section class="section" id="about">
  <div class="wrap">
    <div class="section-head reveal"><h2 class="section-title">About</h2></div>
{about}
  </div>
</section>
</main>
"""
    html += footer()
    (ROOT / "index.html").write_text(html)


def media_block(p):
    yt = youtube_id(p)
    if yt:
        return (f'<div class="media reveal"><iframe src="https://www.youtube-nocookie.com/embed/{yt}?rel=0" '
                f'title="{escape(p["title"])} demo video" loading="lazy" allowfullscreen '
                f'allow="encrypted-media; picture-in-picture"></iframe></div>')
    if isinstance(p.get("video"), str):
        poster = f' poster="../{p["poster"]}"' if p.get("poster") else ""
        return (f'<div class="media reveal"><video src="../{p["video"]}"{poster} controls playsinline '
                f'preload="none" aria-label="{escape(p["title"])} demo video"></video></div>')
    if p.get("gallery"):
        shots = p["gallery"]
        cols = " cols-1" if len(shots) == 1 else ""
        figs = "\n".join(
            f'      <figure class="shot reveal" style="--d:{i % 2 * 0.08}s"><img src="../{src}" alt="{escape(cap)}" loading="lazy"><figcaption>{escape(cap)}</figcaption></figure>'
            for i, (src, cap) in enumerate(shots))
        return f'<div class="gallery{cols}">\n{figs}\n    </div>'
    if p.get("image"):
        src, alt = p["image"]
        return f'<div class="media media-img reveal"><img src="../{src}" alt="{escape(alt)}"></div>'
    return (f'<div class="media media-soon reveal"><span class="circle">{PLAY_SVG}</span>'
            f'Demo video coming soon</div>')


def build_project(i, p):
    tags = status_tag(p)
    if p.get("role"):
        tags += f'<span class="tag">{escape(p["role"])}</span>'
    links = "".join(
        f'<a class="btn{" btn-primary" if primary else ""}" href="{href}" target="_blank" rel="noopener">'
        f'{GITHUB_SVG if "github.com" in href else ""}{escape(label)}{"" if "github.com" in href else " " + ARROW_SVG}</a>'
        for label, href, primary in p["links"])
    stats = "".join(
        f'<div class="stat reveal" style="--d:{k * 0.06:.2f}s"><div class="stat-value">{escape(v)}</div><div class="stat-label">{escape(l)}</div></div>'
        for k, (v, l) in enumerate(p["stats"]))
    tech = "".join(f'<span class="chip">{escape(t)}</span>' for t in p["tech"])
    prev_p, next_p = PROJECTS[i - 1], PROJECTS[(i + 1) % len(PROJECTS)]

    html = head(f'{p["title"]} · {SITE["name"]}', p["lead"], prefix="../")
    html += nav(prefix="../")
    html += f"""<main class="wrap">
  <a class="back" href="../#projects">← All projects</a>
  <article>
    <header class="p-head">
      <div class="tags reveal">{tags}<span class="date">{escape(p["date"])}</span></div>
      <h1 class="reveal" style="--d:.06s">{escape(p["title"])}</h1>
      <p class="p-lead reveal" style="--d:.12s">{escape(p["lead"])}</p>
      {f'<div class="btns reveal" style="--d:.18s">{links}</div>' if links else ''}
    </header>
    {media_block(p)}
    {f'<div class="stats">{stats}</div>' if stats else ''}
    <div class="prose reveal">
{p["body"].strip()}
      <h2>Tech stack</h2>
      <div class="chips">{tech}</div>
    </div>
  </article>
  <nav class="p-next" aria-label="More projects">
    <a href="{prev_p['slug']}.html"><span class="label">← Previous</span>{escape(prev_p["title"])}</a>
    <a href="{next_p['slug']}.html"><span class="label">Next →</span>{escape(next_p["title"])}</a>
  </nav>
</main>
"""
    html += footer(prefix="../")
    (ROOT / "projects").mkdir(exist_ok=True)
    (ROOT / "projects" / f'{p["slug"]}.html').write_text(html)


if __name__ == "__main__":
    build_index()
    for i, p in enumerate(PROJECTS):
        build_project(i, p)
    print(f"Built index.html + {len(PROJECTS)} project pages")
