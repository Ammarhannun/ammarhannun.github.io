#!/usr/bin/env python3
"""Builds the portfolio: index.html + projects/<slug>.html.

All site content lives in this file. Edit it, then run:  python3 build.py
Videos: set "video" to "assets/videos/<file>.mp4" or {"youtube": "<id>"}.
"""
from html import escape
from pathlib import Path
import hashlib

ROOT = Path(__file__).parent
# Cache-busting: changes whenever styles.css or site.js change, so browsers never mix old CSS with new HTML.
def vq(rel):
    """Add a content-hash query to a media file path so browsers never show a stale cached copy."""
    f = ROOT / rel
    return f"{rel}?v={hashlib.md5(f.read_bytes()).hexdigest()[:8]}" if f.exists() else rel


ASSET_V = hashlib.md5((ROOT / "styles.css").read_bytes() + (ROOT / "site.js").read_bytes()).hexdigest()[:8]

SITE = {
    "name": "Ammar Hannun",
    "intro": ("AI and software engineer with a UNSW Computer Science (AI) background. I build complete AI apps, "
              "from the model to the deployed product, and make their outputs dependable "
              "through validation and testing."),
    "meta": "<strong>UNSW Computer Science · AI specialisation</strong> · Sydney · Open to AI and software engineering roles",
    "kicker": "AI & software engineer · Sydney · Open to graduate roles",
    "statement": ("I build AI apps end to end, from the model to the product people actually use, "
                  "and I make them <em>dependable</em> with validation and testing. "
                  "Most of my projects start with a small <em>frustration</em> and end with something that fixes it."),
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
        "stats": [("86.7%", "accuracy on 15 held-out merchants"),
                  ("100%", "hit rate@2 on 15 retrieval probes"),
                  ("145", "regression cases; availability-dependent skips")],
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
  <li><strong>The coach sometimes made up numbers.</strong> Moving calculations into typed tools reduced that risk and made the figures testable.</li>
</ul>
<p class="callout">A simple model with clean data and good tests beats a fancy model on messy data.</p>

<h2>Built to be reliable</h2>
<p>Per-user database access rules and atomic writes, to enforce account isolation and commit each statement as a single database transaction. The coach's tool arguments are validated and its tool rounds are bounded. A 145-case regression suite with availability-dependent skips and an AI evaluation harness (categoriser accuracy, retrieval hit-rate, and an LLM judge for the coach, including prompt-injection probes) run in GitHub Actions, so a change that makes the AI worse fails instead of shipping.</p>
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
        "date": "2026 · Completed",
        "role": "Scrum Master",
        "lead": ("A mobile app that lets staff at a community organisation in regional NSW record "
                 "each program session, even with no internet connection. Built for planned use by Galuma-li Community Hub staff as part of a four-person team."),
        "links": [("GitHub", "https://github.com/Ammarhannun/galuma-li", True)],
        "video": "assets/videos/galumali.mp4",
        "poster": "assets/videos/galumali-poster.jpg",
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
  <li><strong>No duplicates:</strong> each record gets its ID on the phone, so if the network drops halfway through sending, the server can recognise retries and avoid inserting the same record twice.</li>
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
        "date": "2026 · Completed",
        "lead": ("Ask a question about a CSV in plain English and get a checked, reproducible answer, "
                 "with the AI running entirely on your own computer."),
        "links": [("GitHub", "https://github.com/Ammarhannun/SheetChat", True)],
        "video": "assets/videos/sheetchat.mp4",
        "poster": "assets/videos/sheetchat-poster.jpg",
        "stats": [("Local", "Qwen 2.5 3B through Ollama"),
                  ("Review", "confirm the calculation plan before execution"),
                  ("Replay", "saved calculations with source details")],
        "body": """
<h2>The problem</h2>
<p>Most people can't write spreadsheet formulas or prompt an AI well, and they don't want their data sent to someone else's server. Chatbots that do the maths themselves also have a habit of making numbers up.</p>

<h2>How it works</h2>
<ol>
  <li>You ask a question, like "what's the average price by region?"</li>
  <li>The AI proposes a <strong>plan</strong>, not an answer.</li>
  <li>SheetChat checks the plan: do those columns exist, and is the operation allowed?</li>
  <li>You review it and confirm.</li>
  <li>Fixed pandas code runs the calculation, and the run is saved so it can be replayed.</li>
</ol>
<p class="callout">The model proposes a plan; validated pandas operations calculate the result. Reviewing the plan still matters because a valid operation can answer the wrong question.</p>

<h2>My part</h2>
<p>I worked on the React interface (Simple and Advanced modes, follow-up questions, saved runs, charts and downloadable results, all designed for people who are new to data) and helped build the LLM planner and the validation that checks every plan before it runs.</p>

<h2>Private by design</h2>
<p>In the local configuration shown here, Qwen 2.5 3B runs through Ollama and calculations run on your computer. Local storage is not encrypted; use appropriate device access controls.</p>

<h2>How it is checked</h2>
<p>The public repository includes offline tests for plan validation, execution and saved results, plus a deterministic evaluation smoke suite. These checks verify the software pipeline; they do not establish the local model's general accuracy. The evaluation documentation distinguishes development cases from reference cases that have not been run against a model.</p>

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
        "video": "assets/videos/breast-cancer.mp4",
        "poster": "assets/videos/breast-cancer-poster.jpg",
        "gallery": [("assets/projects/breast-cancer/malignant.jpg", "A malignant scan: flagged at 100%, with the lesion outlined in red"),
                    ("assets/projects/breast-cancer/benign.jpg", "A benign scan: 86% benign, with the whole mass outlined")],
        "stats": [("84.6%", "test accuracy"),
                  ("81%", "malignant recall on held-out test images"),
                  ("0.67", "IoU on tumour outlines")],
        "body": """
<h2>What it does</h2>
<p>Two models run separately: a classifier predicts benign, malignant or normal, and a segmenter predicts a lesion mask. The mask is not an explanation of the classifier's decision. Results are from a held-out research dataset, not clinical validation.</p>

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
        "video": "assets/videos/ml-benchmarking.mp4",
        "poster": "assets/videos/ml-benchmarking-poster.jpg",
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
        "slug": "inaturalist",
        "size": "big",
        "title": "iNaturalist: 500-Species Image Classifier",
        "card": "Telling 500 species apart from a single photo",
        "card_tech": "OpenCV · scikit-image · scikit-learn · PyTorch",
        "status": None,
        "date": "Jun – Aug 2026",
        "lead": ("Telling 500 plant, animal and fungus species apart from one photo, with only 40 training "
                 "photos per species. I built the data pipeline, a full classical computer vision system, "
                 "and the evaluation that every model was scored through."),
        "links": [("GitHub", "https://github.com/Ammarhannun/iNaturalist-Species-Classifier", True)],
        "video": "assets/videos/inaturalist.mp4",
        "poster": "assets/videos/inaturalist-poster.jpg",
        "stats": [("500", "species, 40 training photos each"),
                  ("83.4%", "top-1 for the best model on 5,000 unseen photos"),
                  ("94.4%", "top-5 accuracy")],
        "body": """
<h2>The problem</h2>
<p>Fine-grained classification is hard because some species are near twins, while photos of the same species change a lot with pose, lighting and background. The data was a 500-species slice of iNaturalist 2021: 20,000 training photos, 5,000 for validation and 5,000 held back for the final test.</p>
<div class="figures">
  <figure><img src="../assets/projects/inaturalist/lookalike.jpg" alt="Two gull species side by side that look almost identical" loading="lazy"><figcaption>Two different gull species, both in the dataset</figcaption></figure>
</div>

<h2>The data pipeline</h2>
<p>I wrote the code that pulls a seeded 500-species subset out of the full iNaturalist archives, resizes it, and writes one shared manifest of exactly which photo belongs to which split. Every model reads that same manifest, and every notebook asserts that train, validation and test never overlap, so no result is inflated by leakage.</p>

<h2>A classical computer vision system</h2>
<p>Before any deep learning, I built a complete hand-crafted pipeline. Each photo becomes four descriptors: an HSV colour histogram, LBP texture, HOG shape, and a 300-word bag of visual words over dense SIFT (with RootSIFT normalisation). Each descriptor then goes to a linear SVM or a Random Forest.</p>
<div class="figures">
  <figure><img src="../assets/projects/inaturalist/descriptors.jpg" alt="A photo of a striped beetle next to its colour histogram, LBP texture map, HOG gradients and SIFT keypoints" loading="lazy"><figcaption>The four descriptors computed on one photo</figcaption></figure>
</div>
<p>I picked the descriptor and classifier using the validation set only. Colour with a Random Forest won and scored 9.6% top-1 and 23.1% top-5 on the test set. That is around 48 times better than random guessing, but it also shows clearly where hand-crafted features run out of road.</p>
<div class="figures">
  <figure><img src="../assets/projects/inaturalist/ablation.jpg" alt="Bar chart of validation accuracy for four descriptors with two classifiers each" loading="lazy"><figcaption>Every descriptor and classifier pairing, on validation</figcaption></figure>
</div>

<h2>One fair evaluation for every model</h2>
<p>I wrote the final evaluation: the only code that opens the test set, run once. It scores every method the same way (top-1, top-5, balanced accuracy, macro precision, recall and F1), draws the confusion matrices, finds which species get mixed up and whether they are related, shows real success and failure photos, and plots accuracy against compute.</p>
<div class="table-wrap"><table>
  <thead><tr><th>Model</th><th>Test top-1</th><th>Train time</th></tr></thead>
  <tbody>
    <tr><td>Classical: colour and Random Forest</td><td>9.6%</td><td>under a minute</td></tr>
    <tr><td>CNN trained from scratch</td><td>59.2%</td><td>4.6 h</td></tr>
    <tr><td>EfficientNet-B0, ImageNet pretrained</td><td>74.3%</td><td>0.9 h</td></tr>
    <tr><td>ConvNeXt-Tiny, ImageNet pretrained</td><td>80.5%</td><td>1.6 h</td></tr>
    <tr><td>ConvNeXt-Small, ImageNet pretrained</td><td>83.4%</td><td>2.5 h</td></tr>
  </tbody>
</table></div>

<h2>What I learned</h2>
<p>A fair comparison is mostly engineering: one split, one manifest, one test run. Building the classical system end to end showed me exactly what deep features buy you on fine-grained data, and why pretrained models dominate when each class only has a few dozen photos.</p>
""",
        "tech": ["Python", "OpenCV", "scikit-image", "scikit-learn", "NumPy", "pandas", "PyTorch"],
    },
]

# Smaller projects: each gets a small box on the homepage and its own page (no video).
MINI_PROJECTS = [
    {
        "slug": "aura", "size": "mini", "icon": "trophy", "status": None,
        "title": "AURA",
        "card": "Campus social app, 3rd place at a hackathon",
        "card_tech": "A1Zap · LLM prompting",
        "date": "2026",
        "lead": "A campus social app built at the Debugged Hackathon, where it placed 3rd.",
        "links": [], "stats": [("3rd", "place, Debugged Hackathon"), ("4", "people on the team")],
        "body": """
<h2>What it is</h2>
<p>AURA is a campus social app. We took it from an idea to a working demo within the hackathon.</p>

<h2>How we built it</h2>
<p>We used A1Zap and iterative prompting to go from a rough idea to a working product quickly, testing each version, tightening the prompts, and cutting anything that didn't make the demo better.</p>

<h2>What I learned</h2>
<p>How to scope ruthlessly under a deadline, split work across a small team, and pitch a product clearly to judges.</p>
""",
        "tech": ["A1Zap", "Prompt engineering", "Rapid prototyping"],
    },
    {
        "slug": "2know", "size": "mini", "icon": "people", "status": None,
        "title": "2Know",
        "card": "Shared money app for older couples. Know together, worry less",
        "card_tech": "React · TypeScript · Tailwind",
        "date": "2026",
        "lead": ("A venture concept and working prototype that helps older couples both understand their household "
                 "finances, so nothing is lost if one partner can't manage them anymore."),
        "links": [], "stats": [("3 of 3", "couples we interviewed had one partner running all the money")],
        "body": """
<h2>The problem</h2>
<p>In many older households one partner handles all the money and the other has little visibility. That becomes a crisis if the first partner gets sick or passes away, and it makes scams easier to miss.</p>

<h2>The idea</h2>
<p>2Know isn't a budgeting app. Every bill, account and document gets a "both know" status, which adds up to a <strong>Together Score</strong>: how much of the household's finances both partners understand. It also builds a handover pack. It never stores passwords or PINs, only where to find things, so handover works by knowledge rather than access.</p>

<h2>My part</h2>
<p>I was the tech lead: I built the clickable prototype in React and TypeScript with plain-language screens designed for people aged 65 to 74.</p>
""",
        "tech": ["React", "TypeScript", "Vite", "Tailwind CSS", "Product design"],
    },
    {
        "slug": "hidden-units", "size": "mini", "icon": "neuron", "status": None,
        "title": "Characters & Hidden Unit Dynamics",
        "card": "What do different neural networks actually learn?",
        "card_tech": "PyTorch · CNN · LSTM",
        "date": "2025",
        "lead": ("Five neural network architectures built in PyTorch, compared on character recognition and "
                 "sequence prediction, looking inside at what their hidden units learn."),
        "links": [], "stats": [("5", "architectures: Linear, MLP, CNN, SRN, LSTM")],
        "body": """
<h2>What I built</h2>
<ul>
  <li><strong>Character recognition:</strong> a linear model, a multi-layer perceptron and a CNN, compared on accuracy and parameter count.</li>
  <li><strong>Sequence prediction:</strong> a simple recurrent network (SRN) and an LSTM learning to predict the next symbol in a sequence.</li>
</ul>

<h2>Looking inside the models</h2>
<p>Beyond accuracy, I visualised hidden-unit activations to see how each network represents what it has learned, for example how a recurrent network's hidden state tracks its position in a sequence.</p>

<h2>What I learned</h2>
<p>That architecture choices show up directly in what a model can represent, and that looking at hidden states is one of the best ways to understand why a model succeeds or fails.</p>
""",
        "tech": ["Python", "PyTorch", "CNN", "SRN", "LSTM", "matplotlib"],
    },
    {
        "slug": "toohak", "size": "mini", "icon": "quiz", "status": None,
        "title": "Toohak",
        "card": "Backend for a live multiplayer quiz game",
        "card_tech": "TypeScript · Node.js · REST",
        "date": "Sep – Nov 2024",
        "lead": "The backend for a live, Kahoot-style quiz platform: accounts, quizzes, game sessions and player tracking.",
        "links": [("GitHub", "https://github.com/Ammarhannun/toohak-backend", True)], "stats": [],
        "body": """
<h2>What it does</h2>
<ul>
  <li><strong>Accounts and sessions:</strong> registration, login and token-based sessions.</li>
  <li><strong>Quiz management:</strong> create, edit and organise quizzes and questions through a REST API.</li>
  <li><strong>Live games:</strong> start a session, let players join and track their answers and scores.</li>
  <li><strong>Clear errors:</strong> consistent error responses and status codes for every endpoint.</li>
</ul>

<h2>How it was built</h2>
<p>A modular TypeScript and Node.js service with persistent storage and unit tests for the core functionality, built in a team using Git branches and merge requests.</p>
""",
        "tech": ["TypeScript", "Node.js", "REST APIs", "Unit testing"],
    },
    {
        "slug": "dungeonmania", "size": "mini", "icon": "sword", "status": None,
        "title": "DungeonMania",
        "card": "Dungeon-crawler game engine, refactored with design patterns",
        "card_tech": "Java · OOP · JUnit",
        "date": "Jul – Aug 2025",
        "lead": ("A Java dungeon-crawler engine with movement, enemies, battles, crafting and goals, refactored to "
                 "follow SOLID principles and design patterns."),
        "links": [("GitHub", "https://github.com/Ammarhannun/dnd-campaign-toolkit", True)], "stats": [],
        "body": """
<h2>What it does</h2>
<p>Players move through a dungeon, fight enemies, pick up and craft items (swords, shields, potions) and complete goals. Enemies each have their own movement behaviour.</p>

<h2>Design patterns in practice</h2>
<ul>
  <li><strong>Strategy</strong> for enemy movement, so new behaviours plug in without touching the enemies.</li>
  <li><strong>Factory</strong> for creating every entity in the dungeon.</li>
  <li><strong>Composite</strong> for goals, so "collect treasure AND reach the exit" is just goals made of goals.</li>
</ul>
<p>I also designed a new slime enemy system (blue, green and red slimes) with thorough JUnit tests.</p>
""",
        "tech": ["Java", "OOP", "SOLID", "Design patterns", "JUnit"],
    },
    {
        "slug": "train-simulator", "size": "mini", "icon": "train", "status": None,
        "title": "Train Network Simulator",
        "card": "Passengers, cargo and perishable goods on a rail network",
        "card_tech": "Java · OOP · JUnit",
        "date": "Jun – Jul 2025",
        "lead": "A Java simulation of trains moving passengers and cargo across a network of stations and tracks.",
        "links": [("GitHub", "https://github.com/Ammarhannun/train-network-simulator", True)], "stats": [],
        "body": """
<h2>What it models</h2>
<ul>
  <li><strong>Trains:</strong> passenger, cargo and bullet trains, with speed that drops as cargo weight goes up.</li>
  <li><strong>Cargo:</strong> including perishable goods that must arrive before they expire.</li>
  <li><strong>Stations and tracks:</strong> central, cargo, depot and passenger stations joined by configurable tracks.</li>
  <li><strong>Routes:</strong> invalid routes are detected and rejected with clear exceptions.</li>
</ul>

<h2>How it was built</h2>
<p>Object-oriented design with a single controller managing the simulation, response objects for querying state, and JUnit tests throughout.</p>
""",
        "tech": ["Java", "OOP", "Inheritance", "Exceptions", "JUnit"],
    },
    {
        "slug": "huffman", "size": "mini", "icon": "zip", "status": None,
        "title": "Huffman Compression",
        "card": "Lossless file compression, built from scratch in C",
        "card_tech": "C · Trees · Priority queue",
        "date": "2025",
        "lead": "A lossless compressor written in C that shrinks files by giving common characters shorter codes.",
        "links": [], "stats": [],
        "body": """
<h2>How it works</h2>
<ol>
  <li>Count how often each character appears.</li>
  <li>Build a Huffman tree with a priority queue, always merging the two rarest nodes.</li>
  <li>Walk the tree to give every character a binary code: frequent characters get short codes.</li>
  <li>Write the encoded bits to the output, and reverse the process to decode.</li>
</ol>

<h2>What I learned</h2>
<p>Working at the level of individual bits, managing memory by hand in C, and why a greedy algorithm happens to give the optimal prefix code here.</p>
""",
        "tech": ["C", "Binary trees", "Priority queue", "Bit manipulation"],
    },
    {
        "slug": "route-planning", "size": "mini", "icon": "route", "status": None,
        "title": "Graph Route Planning",
        "card": "Finding routes through a network with graph search",
        "card_tech": "C · Graphs · Graph search",
        "date": "2025",
        "lead": "A route planner that models places and connections as a graph and searches it to find the best way between two points.",
        "links": [], "stats": [],
        "body": """
<h2>How it works</h2>
<p>Locations become vertices and the links between them become edges. Graph search then finds a route between any two points.</p>

<h2>What I learned</h2>
<p>How to represent a real network as a graph, and how graph search algorithms explore it efficiently.</p>
""",
        "tech": ["C", "Graphs", "Graph search", "Algorithms"],
    },
]

MORE = [
    ("iNaturalist species classifier", None),
    ("Toohak", "https://github.com/Ammarhannun/toohak-backend"),
    ("DungeonMania", "https://github.com/Ammarhannun/dnd-campaign-toolkit"),
    ("Train network simulator", "https://github.com/Ammarhannun/train-network-simulator"),
]

EXPERIENCE = [
    ("AI &amp; Growth Intern · InsightWise",
     "Built a code-push-triggered AI agent that identifies new features, updates a structured feature catalogue and generates demonstration videos and directory descriptions. Contributed to designing a proposal-generation pipeline using a reference master proposal.",
     "Sep – Nov 2026"),
    ("AI Automation Intern · EDGO",
     "Connected AI Builder invoice extraction to Power Automate and SharePoint Lists, creating a structured record for each invoice. Built approval and notification workflows and a Power Apps employee-registration application. Amman, Jordan.",
     "Jan – Feb 2026"),
    ("Peer Mentor · UNSW College",
     "Helped new students settle into university with study strategies and support.",
     "Sep 2025 – Jan 2026"),
    ("Consultant · International Group for Educational Consultancy",
     "Guided students through university applications. Saudi Arabia.",
     "Oct – Nov 2023"),
]

EDUCATION = [
    ("UNSW Sydney", "Bachelor of Computer Science, AI specialisation · WAM 79", "Coursework completed Nov 2026 · Graduating Mar 2027"),
    ("UNSW College", "Diploma in Computer Science", "2024"),
]

ACHIEVEMENTS = [
    ("3rd place, Debugged Hackathon", "Built AURA, a campus social app, in a four-person team", "2026"),
    ("Leadership Foundations", "UNSW", "Aug 2026"),
    ("Data Analytics Job Simulation", "Deloitte Australia · Forage", "Jul 2026"),
    ("Fundamentals of MCP", "Hugging Face", "Jul 2026"),
    ("Career Essentials in Generative AI", "Microsoft and LinkedIn", "Feb 2026"),
]

ABOUT = {
    "big": ("I'm Ammar, based in Sydney. I've completed my UNSW Computer Science coursework, specialising in AI, and graduate in March 2027. "
            "I like building things people <em>actually use</em>, and making them look and feel good while I'm at it."),
    "paras": [
        "Most of my projects start with a small frustration. A bank statement I couldn't make sense of became Finio. "
        "A spreadsheet nobody could question in plain English became SheetChat. I enjoy the whole journey: the model, "
        "the backend, the interface, and the testing that makes it trustworthy.",
        "Right now I'm most interested in AI agents that do real work, computer vision for healthcare, and understanding "
        "what models actually learn rather than just how well they score.",
        "I speak English and Arabic, I've lived and worked across Sydney, Amman and Saudi Arabia, and I'm happiest in "
        "teams where people are honest, curious and kind.",
        "Away from the keyboard I'm usually painting, cooking, running or at the gym, with music on and a book nearby. "
        "Mostly, I just love appreciating life.",
    ],
    "traits": [
        ("art", "I'm a painter",
         "I mostly paint, with some drawing and digital art on the side: landscapes, people and abstract pieces. "
         "It's a big part of why I care how the things I build look and feel."),
        ("cook", "I'm a good cook",
         "I'll cook anything, but day to day it's high-protein, low-calorie meals for myself. When I cook for family, "
         "the macros go out the window and it's all about making it taste amazing."),
        ("run", "I run every day",
         "A run every day and plenty of time at the gym. It's where I clear my head and reset."),
        ("music", "Music and books",
         "There's almost always music playing, and I love reading. Small things, but they make the day."),
    ],
}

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


NEXT_SVG = '<svg viewBox="0 0 80 40" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M0 20h76M58 2l18 18-18 18"/></svg>'

DOODLE = ('<svg class="doodle" viewBox="0 0 760 520" aria-hidden="true"><path d="M30 330 C 110 120, 250 70, 330 190 '
          'S 420 450, 530 330 S 660 70, 710 170 S 640 450, 500 410 S 300 230, 390 130 S 640 120, 735 270"/></svg>')

ICON_ART = '<svg class="draw" viewBox="0 0 64 64" aria-hidden="true"><path d="M32 6C17 6 6 17 6 31c0 12 9 21 19 21 5 0 6-3 6-6 0-4 3-6 7-6h6c7 0 14-6 14-14C58 15 46 6 32 6Z"/><circle cx="20" cy="26" r="3.5"/><circle cx="31" cy="18" r="3.5"/><circle cx="43" cy="23" r="3.5"/></svg>'
ICON_COOK = '<svg class="draw" viewBox="0 0 64 64" aria-hidden="true"><path d="M8 30h40v8c0 9-7 16-16 16h-8C15 54 8 47 8 38v-8Z"/><path d="M48 34h10"/><path d="M20 22c0-4 4-4 4-8M30 22c0-4 4-4 4-8M40 22c0-4 4-4 4-8"/></svg>'
ICON_RUN = '<svg class="draw" viewBox="0 0 64 64" aria-hidden="true"><circle cx="40" cy="10" r="5"/><path d="M22 26l10-6 8 6 6 8 8 2"/><path d="M32 20l-4 16 10 8-2 14"/><path d="M28 36l-8 10H8"/></svg>'
ICON_MUSIC = '<svg class="draw" viewBox="0 0 64 64" aria-hidden="true"><path d="M24 48V12l30-6v36"/><ellipse cx="17" cy="48" rx="7" ry="6"/><ellipse cx="47" cy="42" rx="7" ry="6"/></svg>'
ICON_TALK = '<svg class="draw" viewBox="0 0 64 64" aria-hidden="true"><path d="M8 14h34a6 6 0 0 1 6 6v14a6 6 0 0 1-6 6H24l-10 9v-9H8a6 6 0 0 1-6-6V20a6 6 0 0 1 6-6Z"/><path d="M48 24h8a6 6 0 0 1 6 6v12a6 6 0 0 1-6 6h-2v7l-9-7H36"/></svg>'


def split_word(word, offset, dot=False):
    chars = "".join(f'<span class="ch" style="--c:{offset + k}">{ch}</span>' for k, ch in enumerate(word))
    if dot:
        chars += f'<span class="ch accent-dot" style="--c:{offset + len(word)}">.</span>'
    return f'<span class="line" aria-hidden="true">{chars}</span>'


MARQUEE = ["Python", "PyTorch", "LLM agents", "Tool calling", "RAG", "Computer vision", "FastAPI",
           "React", "TypeScript", "PostgreSQL", "scikit-learn", "Docker", "Evaluation harnesses"]


def marquee():
    items = "".join(f"<span>{m}</span><i>✦</i>" for m in MARQUEE)
    return f'<div class="marquee" aria-hidden="true"><div class="marquee-track">{items}{items}</div></div>'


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
  <meta property="og:image" content="https://ammarhannun.github.io/assets/og-image.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:image" content="https://ammarhannun.github.io/assets/og-image.jpg">
  <meta name="color-scheme" content="light dark">
  <link rel="icon" href="{FAVICON}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{prefix}styles.css?v={ASSET_V}">
  <script>document.documentElement.classList.add('js');try{{var t=localStorage.getItem('theme');if(t)document.documentElement.setAttribute('data-theme',t)}}catch(e){{}}</script>
</head>
<body>
<div class="curtain" aria-hidden="true"></div>
<div class="grain" aria-hidden="true"></div>
<div class="cursor-ring" aria-hidden="true"><span>View</span></div>
<div class="progress" aria-hidden="true"></div>
"""


def nav(prefix=""):
    home = prefix or "./"
    return f"""<header class="nav">
  <div class="wrap">
    <a class="logo" href="{home}">Ammar<span>.</span></a>
    <nav class="nav-links" aria-label="Main">
      <a href="{home}#work">Work</a>
      <a class="hide-sm" href="{home}#experience">Experience</a>
      <a class="hide-sm" href="{home}#about">About</a>
      <a class="pill" href="{prefix}{SITE["resume"]}" target="_blank" rel="noopener">Resume</a>
      <button class="theme-btn" type="button" aria-label="Toggle light and dark mode"><svg class="sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg><svg class="moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg></button>
    </nav>
  </div>
</header>
"""


def footer(prefix=""):
    return f"""<footer class="cta" id="contact">
  <div class="wrap">
    <p class="cta-kicker r">Got a role, a project or an idea?</p>
    <h2 class="r"><a href="mailto:{SITE["email"]}">Let's <em>talk</em>.</a></h2>
    <div class="btns r">
      <a class="btn btn-ink" href="mailto:{SITE["email"]}">{MAIL_SVG} {SITE["email"]}</a>
      <a class="btn btn-line" href="{SITE["linkedin"]}" target="_blank" rel="noopener">{LINKEDIN_SVG} LinkedIn</a>
      <a class="btn btn-line" href="{SITE["github"]}" target="_blank" rel="noopener">{GITHUB_SVG} GitHub</a>
    </div>
    <div class="foot"><span>© 2026 {SITE["name"]}</span><span>Sydney, Australia</span></div>
  </div>
</footer>
<script src="{prefix}site.js?v={ASSET_V}" defer></script>
</body>
</html>
"""


def badge(p):
    if p["status"] == "live":
        return '<span class="badge live">Live</span>'
    if p["status"] == "client":
        return '<span class="badge">Client project</span>'
    return ""


def youtube_id(p):
    v = p.get("video")
    return v.get("youtube") if isinstance(v, dict) else None


def thumb_src(p):
    for key in ("thumb", "poster"):
        if p.get(key):
            return p[key]
    if p.get("gallery"):
        return p["gallery"][0][0]
    yt = youtube_id(p)
    return f"https://img.youtube.com/vi/{yt}/hqdefault.jpg" if yt else None


def stack_card(i, p):
    src = thumb_src(p)
    if isinstance(p.get("video"), str):
        # short, faster 720p "card cut" made for the homepage loop, if one exists
        cut = f'assets/videos/cards/{p["slug"]}.mp4'
        has_cut = (ROOT / cut).exists()
        vsrc = cut if has_cut else p["video"]
        poster = f'assets/videos/cards/{p["slug"]}-poster.jpg' if has_cut else src
        media = (f'<img src="{vq(poster)}" alt="" decoding="async">'
                 f'<video class="card-video" data-src="{vq(vsrc)}" muted loop playsinline preload="none" aria-hidden="true"></video>')
    else:
        media = f'<img src="{src}" alt="" decoding="async">' if src else '<span class="soon">Demo coming soon</span>'
    return f"""      <div class="stack-item" style="--i:{i}">
        <a class="pcard" href="projects/{p['slug']}.html">
          <div class="pcard-text">
            <div class="pcard-top"><span>{p["date"]}</span>{badge(p)}</div>
            <h3>{escape(p["title"].split(":")[0])}</h3>
            <p>{escape(p["card"])}</p>
            <span class="tech">{escape(p["card_tech"])}</span>
            <span class="go"><span class="circle">{ARROW_SVG}</span> View project</span>
          </div>
          <div class="pcard-media">{media}</div>
        </a>
      </div>"""


def li_rows(items):
    return "\n".join(f"""        <div class="li r"><div><div class="li-t">{t}</div><div class="li-s">{s}</div></div><div class="li-d">{d}</div></div>"""
                     for t, s, d in items)

MINI_ICONS = {
    "leaf": '<path d="M5 19c0-8 5-14 15-15 0 10-6 15-14 15"/><path d="M5 19c3-4 6-7 10-9"/>',
    "trophy": '<path d="M8 4h8v5a4 4 0 0 1-8 0V4Z"/><path d="M8 6H5a3 3 0 0 0 3 4M16 6h3a3 3 0 0 1-3 4M12 13v4M8 20h8M10 17h4"/>',
    "people": '<circle cx="9" cy="8" r="3"/><circle cx="17" cy="9" r="2.5"/><path d="M3 20c0-3.5 2.7-6 6-6s6 2.5 6 6M15 14.5c3 0 5.5 2 5.5 5"/>',
    "neuron": '<circle cx="5" cy="6" r="2"/><circle cx="5" cy="18" r="2"/><circle cx="19" cy="12" r="2"/><circle cx="12" cy="12" r="2"/><path d="M7 6.8l3.3 4.2M7 17.2l3.3-4.2M14 12h3"/>',
    "quiz": '<rect x="4" y="4" width="16" height="16" rx="3"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.7.3-1 1-1 1.7M12 16.5v.1"/>',
    "sword": '<path d="M14 4h6v6L9 21l-3-3L17 7"/><path d="M5 14l5 5M3 21l3-3"/>',
    "train": '<rect x="5" y="3" width="14" height="13" rx="3"/><path d="M5 10h14M9 13.5v.1M15 13.5v.1M8 16l-2 4M16 16l2 4"/>',
    "zip": '<path d="M6 3h9l4 4v14H6z"/><path d="M11 6h1M11 9h1M11 12h1M10.5 15h2v3h-2z"/>',
    "route": '<circle cx="6" cy="18" r="2.5"/><circle cx="18" cy="6" r="2.5"/><path d="M8.5 18H15a3 3 0 0 0 0-6H9a3 3 0 0 1 0-6h6.5"/>',
}


def mini_art(p, icon):
    light = ROOT / "assets/projects/minis" / f'{p["slug"]}-light.jpg'
    if not light.exists():
        return f'<span class="mini-icon"><svg viewBox="0 0 24 24" aria-hidden="true">{icon}</svg></span>'
    l, d = vq(f'assets/projects/minis/{p["slug"]}-light.jpg'), vq(f'assets/projects/minis/{p["slug"]}-dark.jpg')
    return (f'<span class="mini-art"><img class="art-light" src="{l}" alt="" loading="lazy" decoding="async">'
            f'<img class="art-dark" src="{d}" alt="" loading="lazy" decoding="async"></span>')


def mini_card(i, p):
    icon = MINI_ICONS.get(p.get("icon"), MINI_ICONS["leaf"])
    return f"""      <a class="mini r" style="--d:{(i % 3) * 0.08:.2f}s" href="projects/{p['slug']}.html">
        {mini_art(p, icon)}
        <span class="mini-title">{escape(p["title"])}</span>
        <span class="mini-desc">{escape(p["card"])}</span>
        <span class="mini-foot"><span>{escape(p["card_tech"])}</span><span class="mini-go">{ARROW_SVG}</span></span>
      </a>"""


def build_index():
    bigs = [p for p in PROJECTS if p["size"] == "big"]
    smalls = [p for p in PROJECTS if p["size"] == "small"]
    stack = "\n".join(stack_card(i, p) for i, p in enumerate(bigs))
    lst = "\n".join(
        f'      <a class="r" href="projects/{p["slug"]}.html"><span class="n">{len(bigs) + i + 1:02d}</span><span class="t">{escape(p["title"])}</span><span class="d">{escape(p["card"])}</span></a>'
        for i, p in enumerate(smalls))
    minis = "\n".join(mini_card(i, p) for i, p in enumerate(MINI_PROJECTS))
    more = " · ".join(f'<a href="{u}" target="_blank" rel="noopener">{escape(t)}</a>' if u else escape(t) for t, u in MORE)
    tl = "\n".join(
        f"""      <div class="tl-item"><div class="tl-date">{d}</div><div><div class="tl-role">{t.partition(" · ")[0]} <span class="tl-org">at {t.partition(" · ")[2]}</span></div><p class="tl-desc">{desc}</p></div></div>"""
        for t, desc, d in EXPERIENCE)
    cols = "\n".join(f"      <p>{x}</p>" for x in ABOUT["paras"])
    icons = {"art": ICON_ART, "cook": ICON_COOK, "talk": ICON_TALK, "run": ICON_RUN, "music": ICON_MUSIC}
    traits = "\n".join(
        f'      <div class="trait r" style="--d:{k * 0.1:.1f}s">{icons[ic]}<h3>{escape(h)}</h3><p>{escape(tx)}</p></div>'
        for k, (ic, h, tx) in enumerate(ABOUT["traits"]))

    html = head(f'{SITE["name"]} · AI Engineer', "Ammar Hannun builds complete AI apps, from the model to the deployed product.")
    html += nav()
    html += f"""<main>
<section class="hero">
  <canvas class="field" aria-hidden="true"></canvas>
  <div class="wrap">
    <p class="hero-kicker"><span class="dot"></span>{SITE["kicker"]}</p>
    <h1 aria-label="Ammar Hannun">{split_word("Ammar", 0)}{split_word("Hannun", 5, dot=True)}</h1>
    <div class="hero-sub">
      <p>{escape(SITE["intro"])}</p>
      <div class="btns">
        <a class="btn btn-ink" href="#work">See my work {ARROW_SVG}</a>
        <a class="btn btn-line" href="mailto:{SITE["email"]}">Get in touch</a>
      </div>
    </div>
  </div>
  <div class="scroll-cue" aria-hidden="true">scroll<i></i></div>
</section>

<section class="statement" aria-label="What I do">
  <div class="sticky"><div class="wrap"><p>{SITE["statement"]}</p></div></div>
</section>

{marquee()}

<section class="sec" id="work">
  <div class="wrap">
    <div class="sec-head r"><h2>Selected <em>work</em></h2><div class="meta">{len(PROJECTS) + len(MINI_PROJECTS)} projects<br>click any for the full story</div></div>
    <div class="stack">
{stack}
    </div>
    <div class="minis-head r"><h3>More projects</h3><span>{len(MINI_PROJECTS)} more, each with its own page</span></div>
    <div class="minis">
{minis}
    </div>
  </div>
</section>

<section class="sec" id="experience">
  <div class="wrap">
    <div class="sec-head r"><h2>Experience</h2><div class="meta">where I've worked</div></div>
    <div class="tl"><div class="tl-fill"></div>
{tl}
    </div>
  </div>
</section>

<section class="sec" id="about">
  <div class="wrap">
    <div class="sec-head r"><h2>About <em>me</em></h2><div class="meta">the person behind the code</div></div>
    <p class="about-big r">{ABOUT["big"]}</p>
    <div class="about-cols r">
{cols}
    </div>
    <div class="traits">
{traits}
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap two">
    <div>
      <h3 class="r">Education</h3>
{li_rows(EDUCATION)}
    </div>
    <div>
      <h3 class="r">Achievements and certificates</h3>
{li_rows(ACHIEVEMENTS)}
    </div>
  </div>
</section>
</main>
"""
    html += footer()
    (ROOT / "index.html").write_text(html)


def media_block(p):
    yt = youtube_id(p)
    if yt:
        return (f'<div class="media r"><iframe src="https://www.youtube-nocookie.com/embed/{yt}?rel=0" title="{escape(p["title"])} demo video" '
                f'loading="lazy" allowfullscreen allow="encrypted-media; picture-in-picture"></iframe></div>')
    if isinstance(p.get("video"), str):
        poster = f' poster="../{vq(p["poster"])}"' if p.get("poster") else ""
        vid = (f'<div class="media r" id="demo"><video src="../{vq(p["video"])}"{poster} controls playsinline preload="metadata" '
               f'aria-label="{escape(p["title"])} demo video"></video></div>')
        if p.get("gallery"):
            figs = "\n".join(f'      <figure class="shot r"><img src="../{s}" alt="{escape(c)}" loading="lazy"><figcaption>{escape(c)}</figcaption></figure>'
                             for s, c in p["gallery"])
            vid += f'\n    <div class="gallery">\n{figs}\n    </div>'
        return vid
    if p.get("gallery"):
        figs = "\n".join(f'      <figure class="shot r"><img src="../{s}" alt="{escape(c)}" loading="lazy"><figcaption>{escape(c)}</figcaption></figure>'
                         for s, c in p["gallery"])
        return f'<div class="gallery">\n{figs}\n    </div>'
    if p.get("image"):
        s, a = p["image"]
        return f'<div class="media media-img r"><img src="../{s}" alt="{escape(a)}"></div>'
    return '<div class="media media-soon r">Demo coming soon</div>'


def title_lines(title):
    head_, sep, rest = title.partition(": ")
    parts = [head_] + ([rest] if sep else [])
    return "".join(f'<span class="line"><span style="animation-delay:{k * .1:.1f}s">{escape(x)}</span></span>' for k, x in enumerate(parts))


def build_project(i, p):
    links = "".join(
        f'<a class="btn {"btn-ink" if primary else "btn-line"}" href="{href}" target="_blank" rel="noopener">'
        f'{GITHUB_SVG if "github.com" in href else ""}{escape(label)}{"" if "github.com" in href else " " + ARROW_SVG}</a>'
        for label, href, primary in p["links"])
    meta = badge(p) + (f'<span class="badge">{escape(p["role"])}</span>' if p.get("role") else "") + f'<span>{escape(p["date"])}</span>'
    stats = "".join(f'<div class="stat r" style="--d:{k * .08:.2f}s"><div class="stat-v">{escape(v)}</div><div class="stat-l">{escape(l)}</div></div>'
                    for k, (v, l) in enumerate(p["stats"]))
    tech = "".join(f'<span class="chip">{escape(t)}</span>' for t in p["tech"])
    ALL = PROJECTS + MINI_PROJECTS
    nxt = ALL[(i + 1) % len(ALL)]
    body = p["body"].strip().replace("<h2>", '<h2 class="r">')

    html = head(f'{p["title"]} · {SITE["name"]}', p["lead"], prefix="../")
    html += nav(prefix="../")
    html += f"""<main class="page">
  <div class="wrap">
    <a class="back" href="../#work">← All work</a>
    <header class="p-hero">
      <div class="p-meta">{meta}</div>
      <h1>{title_lines(p["title"])}</h1>
      <p class="p-lead">{escape(p["lead"])}</p>
      {f'<div class="btns">{links}</div>' if links else ''}
    </header>
    {'' if p["size"] == "mini" else media_block(p)}
    {f'<div class="stats">{stats}</div>' if stats else ''}
    <div class="prose">
{body}
      <h2 class="r">Tech stack</h2>
      <div class="chips r">{tech}</div>
    </div>
    <a class="next" href="{nxt['slug']}.html"><span class="k">Next project</span><span class="t">{escape(nxt["title"].split(":")[0])}{NEXT_SVG}</span></a>
  </div>
</main>
"""
    html += footer(prefix="../")
    (ROOT / "projects" / f'{p["slug"]}.html').write_text(html)


if __name__ == "__main__":
    (ROOT / "projects").mkdir(exist_ok=True)
    build_index()
    for i, p in enumerate(PROJECTS + MINI_PROJECTS):
        build_project(i, p)
    print(f"Built index.html + {len(PROJECTS) + len(MINI_PROJECTS)} project pages")
