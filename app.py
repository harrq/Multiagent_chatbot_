from pathlib import Path
import logging

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from pipeline import run_research_pipeline

app = FastAPI(title="Multi-Agent Research System")
BASE_DIR = Path(__file__).resolve().parent
app.mount("/static", StaticFiles(directory=BASE_DIR / "frontend"), name="static")
logger = logging.getLogger(__name__)


class ResearchRequest(BaseModel):
    topic: str = Field(min_length=1, max_length=2000)


@app.get("/")
def home():
    return FileResponse(BASE_DIR / "frontend" / "index.html")


@app.post("/api/research")
def research(request: ResearchRequest):
    topic = request.topic.strip()
    if not topic:
        raise HTTPException(status_code=400, detail="Enter a research topic.")
    try:
        return run_research_pipeline(topic)
    except Exception:
        logger.exception("Research pipeline failed")
        raise HTTPException(status_code=502, detail="Research failed. Check the terminal for API or agent errors.")
