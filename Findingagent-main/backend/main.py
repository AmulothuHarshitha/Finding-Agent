import json
import os
from typing import List, Optional
from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from models import StudentProfile, InternshipOpportunity, RecommendationResponse, EmailAlertRequest
from agent import get_recommendations

app = FastAPI(title="Campus Agent - Internship Opportunity Finder")


def get_allowed_origins() -> List[str]:
    """Build CORS allowed origins from environment variables with local dev fallbacks."""
    default_origins = [
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:4173",
        "http://127.0.0.1:4173",
    ]
    env_origins: List[str] = []
    for var_name in ("ALLOWED_ORIGINS", "FRONTEND_URL"):
        raw_val = os.environ.get(var_name, "")
        for origin in raw_val.split(","):
            cleaned = origin.strip().rstrip("/")
            if cleaned:
                env_origins.append(cleaned)

    if "*" in env_origins:
        return ["*"]
    if env_origins:
        return list(dict.fromkeys(env_origins + default_origins))
    return ["*"]


# Enable CORS for the frontend origin
allowed_origins = get_allowed_origins()
app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=allowed_origins != ["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load internships from the JSON data file
INTERNSHIPS_DATA: List[InternshipOpportunity] = []


def resolve_internships_json_path() -> str:
    base_dir = os.path.dirname(os.path.abspath(__file__))
    json_path = os.path.join(base_dir, "..", "data", "internships.json")
    if not os.path.exists(json_path):
        json_path = os.path.abspath(os.path.join("data", "internships.json"))
    return json_path


@app.on_event("startup")
def load_internships():
    global INTERNSHIPS_DATA
    json_path = resolve_internships_json_path()

    try:
        with open(json_path, "r", encoding="utf-8") as f:
            raw_data = json.load(f)
            INTERNSHIPS_DATA = [InternshipOpportunity(**item) for item in raw_data]
            print(f"Loaded {len(INTERNSHIPS_DATA)} internship opportunities successfully.")
    except Exception as e:
        print(f"Error loading internships data: {e}")
        raise RuntimeError(f"Could not load internships.json: {e}")


@app.get("/")
def root_health_check():
    return {
        "status": "ok",
        "service": "Campus Agent - Internship Opportunity Finder",
        "loaded_items": len(INTERNSHIPS_DATA),
    }


@app.post("/api/recommend", response_model=RecommendationResponse)
def recommend_internships(student: StudentProfile):
    if not INTERNSHIPS_DATA:
        raise HTTPException(status_code=500, detail="Internship opportunities data is not loaded.")

    try:
        response = get_recommendations(student, INTERNSHIPS_DATA)
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing recommendations: {str(e)}")


@app.get("/api/health")
def health_check():
    return {"status": "ok", "loaded_items": len(INTERNSHIPS_DATA)}

# List of common tech skills to detect in resume text
SKILL_KEYWORDS = [
    "Python", "Machine Learning", "Deep Learning", "PyTorch", "TensorFlow",
    "SQL", "HTML", "CSS", "JavaScript", "React", "Node.js", "Express",
    "AWS", "Linux", "Docker", "Kubernetes", "Git", "Java", "Kotlin", "Swift",
    "Figma", "Adobe XD", "PowerBI", "Tableau", "Excel", "C#", "C++", "Go",
    "MongoDB", "GraphQL", "Transformers", "NLP", "D3.js", "OpenCV",
    "Wireshark", "Network Security", "Cryptography", "Metasploit", "Product Strategy",
    "R", "Spark", "Hadoop", "Vue", "Angular", "Flutter", "Dart", "Terraform", "C"
]

@app.post("/api/parse-resume")
async def parse_resume(file: UploadFile = File(...)):
    from io import BytesIO
    from pypdf import PdfReader
    import re

    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF resumes are supported.")
    
    try:
        content = await file.read()
        reader = PdfReader(BytesIO(content))
        text = ""
        for page in reader.pages:
            text += page.extract_text() or ""
            
        text_lower = text.lower()
        
        extracted_skills = []
        for skill in SKILL_KEYWORDS:
            skill_lower = skill.lower()
            if skill_lower == "c":
                if re.search(r'\b[cC]\b', text):
                    extracted_skills.append(skill)
            elif skill_lower == "r":
                if re.search(r'\b[rR]\b', text):
                    extracted_skills.append(skill)
            elif skill_lower == "go":
                if re.search(r'\b[gG]o\b', text):
                    extracted_skills.append(skill)
            elif skill_lower in text_lower:
                extracted_skills.append(skill)
                
        return {"skills": extracted_skills, "parsed_text_length": len(text)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to parse PDF resume: {str(e)}")

@app.post("/api/alert")
def trigger_email_alert(payload: EmailAlertRequest):
    from alerts import send_deadline_alert
    try:
        res = send_deadline_alert(
            recipient_email=payload.email,
            job_title=payload.title,
            deadline=payload.deadline,
            organization=payload.organization
        )
        return res
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to trigger email alert: {str(e)}")

class ScrapeRequest(BaseModel):
    selected_companies: List[str]
    custom_url: Optional[str] = None
    student_skills: Optional[List[str]] = None
    api_key: Optional[str] = None


@app.post("/api/scrape")
def scrape_tech_companies(payload: ScrapeRequest):
    from scraper_agent import run_multi_agent_scrape
    try:
        res = run_multi_agent_scrape(
            selected_companies=payload.selected_companies,
            custom_url=payload.custom_url,
            student_skills=payload.student_skills,
            api_key_override=payload.api_key
        )
        return res
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to run multi-agent scrape: {str(e)}")


@app.post("/api/import-scraped")
def import_scraped_opportunities(payload: List[InternshipOpportunity]):
    json_path = resolve_internships_json_path()
    try:
        existing_keys = {
            f"{item.title}-{item.organization or ''}" for item in INTERNSHIPS_DATA
        }

        existing_data = []
        if os.path.exists(json_path):
            with open(json_path, "r", encoding="utf-8") as f:
                existing_data = json.load(f)
            for item in existing_data:
                existing_keys.add(f"{item['title']}-{item.get('organization', '')}")
        else:
            existing_data = [
                item.model_dump() if hasattr(item, "model_dump") else item.dict()
                for item in INTERNSHIPS_DATA
            ]

        imported_count = 0
        for item in payload:
            key = f"{item.title}-{item.organization or ''}"
            if key not in existing_keys:
                item_dict = item.model_dump() if hasattr(item, "model_dump") else item.dict()
                existing_data.append(item_dict)
                INTERNSHIPS_DATA.append(item)
                existing_keys.add(key)
                imported_count += 1

        persisted_to_disk = False
        try:
            os.makedirs(os.path.dirname(json_path), exist_ok=True)
            with open(json_path, "w", encoding="utf-8") as f:
                json.dump(existing_data, f, indent=2)
            persisted_to_disk = True
        except OSError as disk_err:
            # Cloud hosts may use temporary/read-only filesystems; keep in-memory sync active
            print(f"Warning: could not persist imported opportunities to disk: {disk_err}")

        return {
            "status": "success",
            "imported_count": imported_count,
            "total_loaded": len(INTERNSHIPS_DATA),
            "persisted_to_disk": persisted_to_disk,
            "message": f"Successfully imported {imported_count} new scraped opportunities into the finder pool!"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to import opportunities: {str(e)}")
