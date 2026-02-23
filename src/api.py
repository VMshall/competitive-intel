from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from src.intel import analyze_competitor
import traceback

app = FastAPI(title="Competitive Intel")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])


class IntelRequest(BaseModel):
    company_name: str
    content: str
    your_company: str = ""


@app.post("/analyze")
async def analyze(req: IntelRequest):
    if not req.company_name.strip() or not req.content.strip():
        raise HTTPException(400, "Company name and content required")
    try:
        return analyze_competitor(req.company_name, req.content, req.your_company)
    except Exception as e:
        traceback.print_exc()
        raise HTTPException(500, str(e))


@app.get("/health")
def health():
    return {"status": "ok"}


app.mount("/", StaticFiles(directory="frontend", html=True), name="static")
