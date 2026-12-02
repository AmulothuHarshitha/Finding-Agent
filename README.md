<div align="center">

# Finding Agent

### AI-Powered Internship Discovery & Recommendation Platform

*Match your academic profile and PDF resume against deterministic eligibility rules, simulate "What-If" scenarios in real time, scrape company career portals, and track applications in one unified workspace.*

<p>
  <a href="https://finding-agent.vercel.app"><img src="https://img.shields.io/badge/Live_Demo-Vercel-000000?style=for-the-badge&logo=vercel&logoColor=white" alt="Live Demo on Vercel" /></a>
  <a href="https://finding-agent-backend.onrender.com/api/health"><img src="https://img.shields.io/badge/Backend_API-Render-46E3B7?style=for-the-badge&logo=render&logoColor=0B1221" alt="Backend API on Render" /></a>
  <a href="https://finding-agent-backend.onrender.com/docs"><img src="https://img.shields.io/badge/API_Docs-Swagger_UI-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI Swagger Docs" /></a>
  <a href="https://github.com/AmulothuHarshitha/Finding-Agent"><img src="https://img.shields.io/badge/GitHub-Repository-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub Repository" /></a>
</p>

<p>
  <img src="https://img.shields.io/badge/React-19-61DAFB?style=flat-square&logo=react&logoColor=000000" alt="React 19" />
  <img src="https://img.shields.io/badge/Vite-8-646CFF?style=flat-square&logo=vite&logoColor=white" alt="Vite 8" />
  <img src="https://img.shields.io/badge/Python-3.8+-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.8+" />
  <img src="https://img.shields.io/badge/FastAPI-Backend-009688?style=flat-square&logo=fastapi&logoColor=white" alt="FastAPI" />
  <img src="https://img.shields.io/badge/Pydantic-v2-E92063?style=flat-square&logo=pydantic&logoColor=white" alt="Pydantic" />
  <img src="https://img.shields.io/badge/Groq-Optional_LLM-F55036?style=flat-square" alt="Groq API Optional" />
</p>

**[Live Application](https://finding-agent.vercel.app)** · **[Backend Health Check](https://finding-agent-backend.onrender.com/api/health)** · **[Interactive API Docs (`/docs`)](https://finding-agent-backend.onrender.com/docs)** · **[Report an Issue](https://github.com/AmulothuHarshitha/Finding-Agent/issues)**

</div>

---

## Table of Contents

1. [Project Overview](#project-overview)
2. [Problem Statement](#problem-statement)
3. [Key Features](#key-features)
4. [Application Screenshots](#application-screenshots)
5. [Technology Stack](#technology-stack)
6. [System Architecture](#system-architecture)
7. [Repository Structure](#repository-structure)
8. [Installation and Local Setup](#installation-and-local-setup)
9. [Environment Variables](#environment-variables)
10. [API Documentation](#api-documentation)
11. [Live Deployment](#live-deployment)
12. [Testing and Verification](#testing-and-verification)
13. [Limitations and Important Notes](#limitations-and-important-notes)
14. [Future Enhancements](#future-enhancements)
15. [Developer](#developer)
16. [License](#license)

---

## Project Overview

**Finding Agent** (branded in the web interface as **Campus Agent**) is a full-stack internship discovery, eligibility verification, and career-intelligence platform built with **React + Vite** on the frontend and **Python + FastAPI** on the backend.

Manually browsing dozens of placement notices and company career pages to check academic criteria is slow and error-prone. Finding Agent automates this workflow by extracting skills directly from a student's PDF resume, evaluating each internship against deterministic hard constraints (programme, year of study, CGPA, duration, and start date), ranking eligible matches by skill and domain overlap, and providing multi-portal scraping, interactive "What-If" simulation, mock interview practice, and deadline alert previews.

---

## Problem Statement

Students applying for technical internships frequently face five core obstacles:

| Challenge | How Finding Agent Solves It |
|---|---|
| **Fragmented Discovery** | Centralizes campus/curated listings (`data/internships.json`) and adds a 20-company + custom URL portal scraper in one interface. |
| **Manual Eligibility Checking** | Automatically filters listings against programme, year of study, minimum CGPA, maximum duration, and availability start date. |
| **Unclear Skill Fit & Gaps** | Scores exact and partial skill matches, highlights missing preferred skills, and links directly to curated free learning resources. |
| **Tedious Profile Entry** | Parses uploaded PDF resumes using `pypdf` and automatically populates detected technical skills into the profile form. |
| **Tracking & Missed Deadlines** | Includes a browser-persisted Kanban application board (`Interested`, `Applied`, `Interviewing`, `Offers`) and deadline email alert previews. |

---

## Key Features

- **PDF Resume Upload & Automatic Skill Extraction**: Accepts `.pdf` uploads via `POST /api/parse-resume`, extracts text with `pypdf`, and matches against 49 technical skill keywords (with word-boundary handling for short names like `C`, `R`, and `Go`).
- **Deterministic Eligibility & Ranking Engine**:
  - Enforces hard constraints: internship open/closed status, academic programme, year (`I`–`IV`), minimum CGPA, maximum duration in weeks (converting weeks and months), and preferred start date.
  - Computes soft relevance scores (`+2` exact skill match, `+1` partial substring match, `+2` domain interest match) and classifies matches as **High**, **Medium**, or **Low** relevance.
- **Eligible vs. Ineligible Classification & Reassessment Table**: Displays a `#1 TOP MATCH ENGINE` card, ranked eligible opportunities, excluded opportunities with explicit disqualification reasons, and a **Shortlist Reassessment & Adaptability** table explaining removed and reconsidered roles.
- **Real-Time "What-If" Eligibility Simulator**: Interactive CGPA slider, year selector, and skills editor that debounce (`400ms`) API calls to preview how profile improvements affect eligibility.
- **Curated Learning Roadmaps & Practice Mock Interview**: Surfaces free learning links for missing skills and runs a 3-question skill-based mock interview with keyword evaluation scored out of 10.
- **Multi-Portal Career Scraper & Smart Mode Fallback**:
  - Supports 20 pre-configured tech companies (including live `amazon.jobs` JSON API querying for Amazon) as well as custom career URLs.
  - Uses the **Groq Cloud API** (`llama-3.1-8b-instant`) when `GROQ_API_KEY` is configured, and automatically falls back to **Smart Local NLP Mode** when no API key is present.
- **One-Click Opportunity Import**: Merges scraped opportunities into the active backend pool (`POST /api/import-scraped`), deduplicating by title and organization and syncing in-memory state immediately.
- **Email Alert Preview & Optional SMTP Delivery**: Sends real deadline alerts via `smtplib` (STARTTLS) when SMTP credentials are configured, or generates a simulated email preview (`email_preview`) without requiring SMTP credentials.
- **Application Kanban Tracker**: Client-side Kanban board persisted in `localStorage` for managing application stages (`Interested`, `Applied`, `Interviewing`, `Offers`).
- **REST API with Swagger Docs**: Clean JSON API documented interactively via FastAPI's `/docs` endpoint.

---

## Application Screenshots

> **Note:** Real application screenshots have not been added to the repository yet. To display screenshots cleanly on GitHub, capture images of the live site (`https://finding-agent.vercel.app`), save them in a `screenshots/` folder at the repository root, and uncomment the Markdown image tags below.

| View | Planned File Path | What to Capture |
|---|---|---|
| **Main Dashboard** | `screenshots/01-dashboard.png` | Hero section, navigation tabs, and AI Career Profile form |
| **Resume Upload & Skills** | `screenshots/02-resume-upload.png` | PDF resume upload box and auto-populated extracted skills |
| **Recommendation Results** | `screenshots/03-recommendations.png` | `#1 TOP MATCH ENGINE` card, ranked list, and ineligible positions |
| **AI Career Scraper** | `screenshots/04-scraper-results.png` | Company selector grid, scraped opportunity cards, and merge action |
| **Email Alert Preview** | `screenshots/05-email-alert.png` | Deadline email alert prompt and simulated/SMTP confirmation |
| **Application Tracker** | `screenshots/06-kanban-tracker.png` | 4-column Kanban board (`Interested`, `Applied`, `Interviewing`, `Offers`) |

<details>
<summary>Template Markdown snippet for adding screenshots once captured</summary>

```markdown
![Main Dashboard](screenshots/01-dashboard.png)
![Resume Upload & Extracted Skills](screenshots/02-resume-upload.png)
![Internship Recommendation Results](screenshots/03-recommendations.png)
![AI Scraper Results](screenshots/04-scraper-results.png)
![Email Alert Preview](screenshots/05-email-alert.png)
```

</details>

---

## Technology Stack

| Layer | Technologies |
|---|---|
| **Frontend** | ![React](https://img.shields.io/badge/React_19-20232A?style=flat-square&logo=react&logoColor=61DAFB) ![JavaScript](https://img.shields.io/badge/JavaScript-323330?style=flat-square&logo=javascript&logoColor=F7DF1E) ![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=flat-square&logo=html5&logoColor=white) ![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=flat-square&logo=css3&logoColor=white) ![Lucide](https://img.shields.io/badge/Lucide_React-Icons-18181B?style=flat-square) |
| **Build & Lint Tooling** | ![Vite](https://img.shields.io/badge/Vite_8-646CFF?style=flat-square&logo=vite&logoColor=white) ![Oxlint](https://img.shields.io/badge/Oxlint-Linter-0EA5E9?style=flat-square) |
| **Backend & API** | ![Python](https://img.shields.io/badge/Python_3.8+-3776AB?style=flat-square&logo=python&logoColor=white) ![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white) ![Uvicorn](https://img.shields.io/badge/Uvicorn-ASGI-499848?style=flat-square) ![Pydantic](https://img.shields.io/badge/Pydantic-v2-E92063?style=flat-square) |
| **PDF & Scraping** | ![PyPDF](https://img.shields.io/badge/PyPDF-PDF_Extraction-DC2626?style=flat-square) ![Requests](https://img.shields.io/badge/Requests_%26_urllib3-HTTP_Client-2563EB?style=flat-square) |
| **Optional AI & Email** | ![Groq](https://img.shields.io/badge/Groq_API-llama--3.1--8b--instant-F55036?style=flat-square) ![SMTP](https://img.shields.io/badge/Python_smtplib-Email_Alerts-475569?style=flat-square) |
| **Data Storage** | ![JSON](https://img.shields.io/badge/JSON-data%2Finternships.json-000000?style=flat-square&logo=json&logoColor=white) |
| **Deployment & VCS** | ![Vercel](https://img.shields.io/badge/Vercel-Frontend-000000?style=flat-square&logo=vercel&logoColor=white) ![Render](https://img.shields.io/badge/Render-Backend-46E3B7?style=flat-square&logo=render&logoColor=0B1221) ![Git](https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white) ![GitHub](https://img.shields.io/badge/GitHub-181717?style=flat-square&logo=github&logoColor=white) |

---

## System Architecture

```mermaid
flowchart TD
    U["Student / User Browser"] --> FE["React + Vite Frontend (Vercel) - src/api.js"]
    FE -- "HTTPS REST API (CORS Restricted)" --> BE["FastAPI Backend (Render) - backend/main.py"]

    BE --> RP["Resume Parser (pypdf + Keyword Extraction)"]
    BE --> ME["Deterministic Matching Engine (backend/agent.py)"]
    BE --> SA["Multi-Agent Scraper (backend/scraper_agent.py)"]
    BE --> AL["Email Alert Handler (backend/alerts.py)"]

    SA -- "Optional GROQ_API_KEY" --> GROQ["Groq Cloud API or Smart Local NLP Fallback"]
    SA -- "Amazon Jobs" --> AMZ["Amazon Jobs JSON API"]
    AL -- "Optional SMTP Credentials" --> SMTP["SMTP Server or Simulated Preview"]

    ME --> DS["Internship Dataset (data/internships.json + In-Memory Pool)"]
    SA --> DS
    DS --> OUT["Ranked Recommendations, Reassessment Table, and Alert Previews"]
    OUT --> FE
```

### Frontend-to-Backend Communication & CORS

- **API Client (`frontend/src/api.js`)**: Resolves `import.meta.env.VITE_API_URL` (falling back to `http://127.0.0.1:8000` in local development), strips trailing slashes, and appends `/api` once without duplication.
- **CORS Policy (`backend/main.py`)**: Reads `ALLOWED_ORIGINS` and `FRONTEND_URL` from environment variables (ignoring wildcard `*`), while keeping `https://finding-agent.vercel.app` and local Vite origins (`http://localhost:5173`, `http://127.0.0.1:5173`, `http://localhost:4173`, `http://127.0.0.1:4173`) enabled. Unauthorized origins are rejected with `400 Disallowed CORS origin`.

---

## Repository Structure

```text
Finding-Agent/
├── README.md                               # Repository root documentation
└── Findingagent-main/
    ├── .env.example                        # Environment variable template (GROQ_API_KEY)
    ├── .gitignore                          # Excludes .venv, node_modules, dist, .env, *.log, alert logs
    ├── README.md                           # Project-level documentation
    ├── backend/
    │   ├── agent.py                        # Deterministic eligibility filters, scoring & reassessment logic
    │   ├── alerts.py                       # Email alert preview & optional SMTP sender
    │   ├── demo_email_alert.py             # Standalone CLI script to test simulated email alerts
    │   ├── main.py                         # FastAPI app, CORS setup, startup loader & API routes
    │   ├── models.py                       # Pydantic v2 request and response schemas
    │   ├── requirements.txt                # Python backend dependencies
    │   ├── scraper_agent.py                # Portal crawler, Amazon Jobs API parser, Groq/Smart Mode NLP
    │   └── test_agent.py                   # Unit tests for recommendation and constraint logic
    ├── data/
    │   └── internships.json                # Seed dataset (14 internship opportunities)
    └── frontend/
        ├── .gitignore                      # Frontend ignore rules (node_modules, dist, *.local)
        ├── .oxlintrc.json                  # Oxlint configuration
        ├── README.md                       # Vite template reference notes
        ├── index.html                      # SPA entry HTML
        ├── package-lock.json               # Locked npm dependency tree
        ├── package.json                    # React, Vite, Lucide & npm scripts
        ├── vite.config.js                  # Vite configuration
        ├── public/
        │   ├── favicon.svg
        │   └── icons.svg
        └── src/
            ├── App.css
            ├── App.jsx                     # Tabs, What-If simulator, Kanban tracker & main layout
            ├── api.js                      # Fetch wrapper configured with VITE_API_URL
            ├── index.css                   # Responsive dark glassmorphic styling
            ├── main.jsx                    # React root mount
            ├── assets/
            │   ├── hero.png
            │   ├── react.svg
            │   └── vite.svg
            └── components/
                ├── BackgroundParticles.jsx # Interactive canvas particle backdrop
                ├── CareerScraper.jsx       # Multi-portal scraper & import UI
                ├── Hero3DVisual.jsx        # Interactive hero visual card stack
                ├── ResultsList.jsx         # Ranked cards, learning roadmaps, mock interview & alerts
                └── StudentForm.jsx         # Profile inputs, demo presets & PDF resume uploader
```

---

## Installation and Local Setup

### Prerequisites

- **Python** `3.8+`
- **Node.js** and **npm**
- **Git**
- **VS Code** *(optional)*

### Step 1: Clone the Repository

```bash
git clone https://github.com/AmulothuHarshitha/Finding-Agent.git
cd Finding-Agent/Findingagent-main
```

### Step 2: Backend Setup (Windows PowerShell)

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt

# Optional: run backend matching engine unit tests
python test_agent.py

# Start the FastAPI server
uvicorn main:app --reload
```

The backend API will run at `http://127.0.0.1:8000` (Swagger UI at `http://127.0.0.1:8000/docs`).

### Step 3: Frontend Setup (New Terminal)

From `Finding-Agent/Findingagent-main`:

```powershell
cd frontend
npm install
```

Create an optional `frontend/.env` file (or rely on the built-in `http://127.0.0.1:8000` fallback):

```env
VITE_API_URL=http://127.0.0.1:8000
```

Start the Vite development server:

```powershell
npm run dev
```

*(Note: If Windows PowerShell blocks `npm.ps1` due to script execution policy, run `npm.cmd install` and `npm.cmd run dev` instead.)*

Open the URL printed by Vite (typically `http://localhost:5173`) in your browser.

---

## Environment Variables

### Frontend (`Findingagent-main/frontend/.env` or Vercel Settings)

| Variable | Local Default | Production Value | Purpose |
|---|---|---|---|
| `VITE_API_URL` | `http://127.0.0.1:8000` | `https://finding-agent-backend.onrender.com` | Base backend URL used by `src/api.js` (appends `/api` automatically). |

### Backend (`Findingagent-main/.env` or Render Environment)

| Variable | Default | Required | Purpose |
|---|---|---|---|
| `FRONTEND_URL` | `https://finding-agent.vercel.app` (plus localhost defaults) | Recommended | Allowed production frontend origin for CORS. |
| `ALLOWED_ORIGINS` | *(empty)* | Optional | Comma-separated list of additional allowed CORS origins. |
| `GROQ_API_KEY` | *(empty)* | Optional | Enables Groq (`llama-3.1-8b-instant`) extraction in `/api/scrape`; falls back to Smart Local NLP Mode when unset. |
| `SMTP_SERVER` | `smtp.gmail.com` | Optional | SMTP host for live email alerts. |
| `SMTP_PORT` | `587` | Optional | SMTP STARTTLS port (defaults safely to `587` if blank or invalid). |
| `SMTP_USERNAME` | *(empty)* | Optional | Sender email address for live SMTP alerts. |
| `SMTP_PASSWORD` | *(empty)* | Optional | SMTP app password for live email delivery. |

> **Security Notes:**
> - Never commit `.env` files or real credentials to GitHub.
> - **Groq AI extraction** requires a valid `GROQ_API_KEY`. Without it, `/api/scrape` uses Smart Local NLP Mode (and live Amazon Jobs API queries for Amazon).
> - **Live SMTP email delivery** requires valid `SMTP_USERNAME` and `SMTP_PASSWORD`. Without them, `/api/alert` still works in **simulated preview mode**, returning `email_preview` in the API response.

---

## API Documentation

Interactive OpenAPI documentation is available at **`/docs`** (e.g., `https://finding-agent-backend.onrender.com/docs`).

| Method | Endpoint | Purpose | Request Body / Params |
|---|---|---|---|
| `GET` | `/` | Root service & dataset status check | None |
| `GET` | `/api/health` | Health check returning status and loaded internship count | None |
| `POST` | `/api/recommend` | Evaluate eligibility, score matches, rank internships, and build reassessment table | JSON: `StudentProfile` |
| `POST` | `/api/parse-resume` | Extract text from an uploaded PDF and detect matching technical skills | `multipart/form-data`: `file` (`.pdf`) |
| `POST` | `/api/alert` | Send a deadline email via SMTP (if configured) or return a simulated email preview | JSON: `EmailAlertRequest` |
| `POST` | `/api/scrape` | Run multi-portal internship scraping (Amazon live API, Groq, or Smart Local NLP) | JSON: `ScrapeRequest` |
| `POST` | `/api/import-scraped` | Merge deduplicated scraped opportunities into the active backend pool | JSON: `List[InternshipOpportunity]` |

<details>
<summary>View Request & Response Schemas (verified against backend/main.py and backend/models.py)</summary>

#### `GET /api/health`
```json
{
  "status": "ok",
  "loaded_items": 14
}
```

#### `POST /api/recommend`
**Request (`StudentProfile`):**
```json
{
  "skills": ["Python", "Machine Learning", "SQL", "Figma"],
  "interests": ["AI/ML", "Data Science", "UI/UX Design"],
  "programme": "B.Tech CSE",
  "year": "III",
  "cgpa": 8.2,
  "max_duration_weeks": 8,
  "preferred_start_date": "15 Sept"
}
```
**Response (`RecommendationResponse`):** Returns `ranked`, `not_eligible`, `top_recommendation`, `message`, `transition_table`, `eligible_remaining_count`, `original_top_recommendation_changed`, `opportunities_removed`, and `reasons_for_removal`.

#### `POST /api/parse-resume`
**Request:** `multipart/form-data` with field `file` (`.pdf` only; non-PDF returns `400`).

**Response:**
```json
{
  "skills": ["Python", "SQL", "React", "Docker"],
  "parsed_text_length": 44
}
```

#### `POST /api/alert`
**Request (`EmailAlertRequest`):**
```json
{
  "email": "student@example.edu",
  "title": "Python Developer Intern",
  "deadline": "29 Sept",
  "organization": "PyCode Solutions"
}
```
**Response:** Returns `status` (`"sent"`, `"failed_smtp"`, or `"simulated"`), `message`, `file_path`, `logged_to_file`, and `email_preview`.

#### `POST /api/scrape`
**Request (`ScrapeRequest`):**
```json
{
  "selected_companies": ["Google", "Microsoft", "Meta", "Amazon"],
  "custom_url": null,
  "student_skills": ["Python", "SQL"],
  "api_key": null
}
```
**Response:** Returns `logs` (step-by-step agent execution messages) and `opportunities` (structured internship objects with `matched_skills` and `preferred_skills`).

#### `POST /api/import-scraped`
**Request:** Array of `InternshipOpportunity` objects.

**Response:**
```json
{
  "status": "success",
  "imported_count": 13,
  "total_loaded": 27,
  "persisted_to_disk": true,
  "message": "Successfully imported 13 new scraped opportunities into the finder pool!"
}
```

</details>

---

## Live Deployment

| Service | Platform | Public URL | Configuration Notes |
|---|---|---|---|
| **Frontend** | **Vercel** | [https://finding-agent.vercel.app](https://finding-agent.vercel.app) | Root Directory: `Findingagent-main/frontend`, Build: `npm run build`, Output: `dist`, Env: `VITE_API_URL=https://finding-agent-backend.onrender.com` |
| **Backend** | **Render** | [https://finding-agent-backend.onrender.com](https://finding-agent-backend.onrender.com) | Root Directory: `Findingagent-main`, Build: `pip install -r backend/requirements.txt`, Start: `cd backend && uvicorn main:app --host 0.0.0.0 --port $PORT` |
| **Health Endpoint** | **Render** | [https://finding-agent-backend.onrender.com/api/health](https://finding-agent-backend.onrender.com/api/health) | Returns service readiness and loaded internship count |

- The React frontend communicates directly with the FastAPI backend over HTTPS REST endpoints.
- Production CORS on Render explicitly permits `https://finding-agent.vercel.app` (configured via `FRONTEND_URL`) alongside local development origins while rejecting unauthorized origins.
- Render free-tier services automatically spin down after inactivity; the very first request after idle periods may take ~50 seconds to wake up.

---

## Testing and Verification

All core workflows have been verified across local unit/ASGI checks and live browser testing on `https://finding-agent.vercel.app` connected to `https://finding-agent-backend.onrender.com`:

- **Backend Unit Tests (`backend/test_agent.py`)**: Verified deterministic eligibility filters, CGPA/duration/start-date constraints, ranking order, and transition table generation (`ALL TESTS PASSED SUCCESSFULLY!`).
- **Health & Dataset Loading**: Verified `GET /` and `GET /api/health` return `200 OK` with the 14 base records loaded from `data/internships.json`.
- **CORS Enforcement**: Verified `OPTIONS /api/recommend` allows `https://finding-agent.vercel.app` and `http://localhost:5173` / `http://127.0.0.1:5173`, and rejects unauthorized test origins with `400 Disallowed CORS origin`.
- **Resume PDF Upload & Skill Extraction**: Verified uploading a PDF resume via the live frontend extracts matching skills and populates the profile input (non-PDF files return HTTP `400`).
- **Recommendations & Ranking**: Verified `#1 TOP MATCH ENGINE`, ranked eligible opportunities, reassessment table, and ineligible reasons render in the live UI.
- **Scraping & Opportunity Import**: Verified scraping across default portals (live Amazon Jobs API + Smart Local NLP fallback) and merging scraped results into the active finder pool.
- **Email Alert Preview**: Verified `/api/alert` executes cleanly in **simulated preview mode** (distinct from live SMTP email transmission, which requires configured SMTP credentials).
- **Browser Diagnostics**: Verified zero console errors and zero failed network or CORS requests during live end-to-end execution.

---

## Limitations and Important Notes

- **Render Free-Tier Cold Starts**: Inactive backend instances spin down and introduce a ~50s wake-up delay on the next request.
- **Ephemeral Cloud Filesystem**: Render does not persist runtime file writes across restarts or redeploys. Opportunities added via `/api/import-scraped` remain active in memory while the instance stays running, then revert to the committed 14-item `data/internships.json` on restart.
- **Groq API Key Required for LLM Extraction**: Without `GROQ_API_KEY`, `/api/scrape` uses pre-seeded career text with Smart Local NLP fallback (except Amazon, which queries the public Amazon Jobs JSON API).
- **SMTP Credentials Required for Real Emails**: Without `SMTP_USERNAME` and `SMTP_PASSWORD`, `/api/alert` operates in simulated preview mode and does not send real emails.

---

## Future Enhancements

The following capabilities are planned for future iterations:

- Persistent cloud database (e.g., PostgreSQL) for storing user profiles and imported internships across restarts.
- User authentication and saved multi-device workspaces.
- Expanded live job-board and ATS integrations beyond Amazon Jobs and custom URL HTML crawling.
- Semantic/embedding-based skill matching alongside deterministic rule verification.
- Automated scheduled background alerts and real-time email notifications.
- Server-backed application tracking dashboards with deadline reminders.

---

## Developer

**Amulothu Harshitha**
- **Degree:** B.Tech – Computer Science and Engineering
- **Specialization:** Artificial Intelligence & Machine Learning
- **GitHub:** [https://github.com/AmulothuHarshitha](https://github.com/AmulothuHarshitha)

---

## License

No `LICENSE` file has been specified in this repository yet. All rights remain with the repository author unless a license is added.

---

<div align="center">

**Finding Agent** — *AI-Powered Internship Discovery & Recommendation Platform*

[Live Demo](https://finding-agent.vercel.app) · [GitHub Repository](https://github.com/AmulothuHarshitha/Finding-Agent) · [Backend API](https://finding-agent-backend.onrender.com)

If you found this project helpful, consider giving the repository a ⭐ on GitHub!

</div>
