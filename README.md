# Applied AI Portfolio Suite

A runnable, local-first Python/FastAPI portfolio containing three original applications.
Every project has a dedicated UI, an API endpoint, and its own service module.
A paid API is **not** required to try the included local demos.

## Résumé project index

| Project | Source | Status |
|---|---|---|
| Retail Sales & Customer Analytics | [Project and dashboard](retail-data-analytics/) | 1,195 clean synthetic orders, 8 SQL reports, Excel reporting; all eight tests passed again |
| HireLens — Resume & Job Description Analysis | [Service code](app/services/recruitment.py) · [Application](app/) | Existing runnable portfolio prototype |
| Explainable Medical Image Classification | [Documentation](MEDICAL_CLASSIFICATION.md) · [Download complete reference source](medical-image-classification.zip) | Newly created public PathMNIST reference; four heatmap tests passed, real training/UI not executed |
| Multi-stage chatbot scoring | [Documentation](CHATBOT_SCORING.md) · [Download complete reference source](chatbot-scoring-demo.zip) | Independent fictional workflow demo, not original company assignment; all five local tests passed |

Power BI: a [DAX and report build guide](POWER_BI_GUIDE.md) extends the retail analytics project. It is not a completed PBIX file.

For the two reference implementations, extract each ZIP and follow its README. These are new AI-assisted public portfolio examples, not employer-owned source or archived original academic code.

## 1. Run locally

Requires Python 3.10–3.12 (tested on 3.12).

```bash
python -m venv .venv
```

Activate on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Or macOS/Linux:

```bash
source .venv/bin/activate
```

Install and start:

```bash
pip install -r requirements.txt
python run.py
```

Open **http://127.0.0.1:8000**. Each project has a **Load sample** button.
REST API documentation: **http://127.0.0.1:8000/docs**.

### Optional Mistral LLM mode

Set your own Mistral API key in the server environment, then restart.

Windows PowerShell:

```powershell
$env:MISTRAL_API_KEY="YOUR_KEY"
$env:MISTRAL_MODEL="mistral-small-latest"
python run.py
```

Linux/macOS:

```bash
export MISTRAL_API_KEY="YOUR_KEY"
export MISTRAL_MODEL="mistral-small-latest"
python run.py
```

The key stays on the backend. In Mistral mode, the content provided to a request is sent to the external model provider. The UI asks for confirmation first. Never put real keys in GitHub. Your provider may charge for requests.

### Optional LlamaIndex + FAISS semantic retrieval

```bash
pip install -r requirements-semantic.txt
```

Select **LlamaIndex + FAISS** in KnowBase. This backend uses the BAAI/bge-small-en-v1.5 model via HuggingFaceEmbedding and a FAISS IndexFlatL2 store. The initial model download requires internet access and disk space. The embedding index is rebuilt for each query for simplicity. The semantic dependencies and external model/API calls are optional and were not live-tested in the packaged environment.

## 2. Projects

### KnowBase — Document Intelligence / RAG

- Upload PDF, DOCX, TXT, Markdown and CSV files, or paste text.
- Extract readable text, chunk with overlap, and rank evidence with TF-IDF cosine similarity.
- Show source filename, chunk number, retrieval score and supporting excerpt.
- Optional genuine semantic retrieval through LlamaIndex, Hugging Face embeddings and FAISS.
- Optional Mistral synthesis with numbered source citations. Local mode returns extractive passages rather than invented summaries.
- If lexical retrieval finds no evidence, returns a clear fallback.

Architecture:
```mermaid
flowchart LR
  A[Document upload] --> B[Text extraction]
  B --> C[Overlapping chunks]
  Q[User question] --> D[Retriever]
  C --> D
  D --> E[Top-ranked evidence]
  E --> F[Extractive output or Mistral synthesis]
  F --> G[Answer and source citations]
```

Code: `app/services/document.py`, `app/services/rag.py`.

### AgentFlow — Multi-Agent Workflow

- Four explicit stages: Planner → Researcher → Executor → Reviewer.
- Each stage returns its own output to the interface.
- Local deterministic mode ranks source notes and builds a structured deliverable.
- Mistral mode calls the model separately for each role, passing outputs between stages.
- The researcher uses provided notes only; no external browsing, task execution, or tool calls are claimed.
- Copy the final deliverable.

```mermaid
flowchart LR
  A[Task and notes] --> P[Planner]
  P --> R[Researcher]
  R --> E[Executor]
  E --> V[Reviewer]
  V --> O[Final deliverable]
```

Code: `app/services/agents.py`.

### HireLens — Resume & Job Description Analysis

- Extract or paste a resume and paste the job description.
- Detect recognized skill terms using an explicit synonym taxonomy.
- Identify matched skills, display source evidence, show missing skills and suggest interview questions.
- Keyword coverage = matched recognized job skills / recognized job skills. It is **not** a real employer ATS score, hiring prediction or eligibility determination.
- Optional Mistral coaching recommends truthful revisions rather than invented experience.

```mermaid
flowchart LR
  R[Resume] --> S[Skill extraction]
  J[Job description] --> T[Skill extraction]
  S --> C[Compare recognized skills]
  T --> C
  C --> M[Match coverage]
  C --> G[Skill gaps]
  C --> I[Interview practice]
```

Code: `app/services/recruitment.py`.

## 3. API routes

| Method | Path | Purpose |
|---|---|---|
| GET | /api/health | API status and Mistral configuration |
| POST | /api/extract | Document to text |
| POST | /api/rag | Ranked retrieval and response |
| POST | /api/agents | Four-stage workflow |
| POST | /api/hire | Resume/JD comparison |

## 4. Tests

```bash
python -m unittest discover -s tests -v
```

The packaged tests cover route loading, ingestion, unsupported files, chunk overlap, grounded retrieval, missing evidence, four-stage orchestration, resume matching, Java/JavaScript boundaries, empty taxonomy, validation, and a mocked Mistral response.

## 5. Structure

```text
app/
  main.py                FastAPI entry point and validation
  services/
    document.py          Document parsing and chunking
    rag.py               KnowBase retrieval
    agents.py            AgentFlow workflow
    recruitment.py       HireLens matching
    llm.py               Optional Mistral adapter
  static/
    index.html           Three application screens
    style.css            Responsive layout
    app.js               API interactions and rendering
docs/
  PORTFOLIO_GUIDE.md     Demo instructions and interview preparation
examples/                Sample text inputs
tests/                   Automated backend tests
run.py                   Local runner
requirements.txt
requirements-semantic.txt
```

## 6. Deployment and limitations

Use Docker if desired:

```bash
docker build -t applied-ai-suite .
docker run --rm -p 8000:8000 applied-ai-suite
```

This is a portfolio prototype, not a production system. It uses no persistent database or accounts; browser state resets on navigation and files are processed in memory. There is no OCR for scanned PDFs, rate limiting, auth, real-time progress streaming, external research, or independently verified LLM evaluations. Uploaded text is truncated to bounded lengths. Do not deploy publicly with sensitive documents or unrestricted paid API access without adding authentication, rate limits, privacy controls, storage policies and a security review.

The base backend and API tests were validated. Visual browser smoke testing was not completed because the installed browser executable was unavailable. Optional live Mistral/FAISS paths require API/model setup.

