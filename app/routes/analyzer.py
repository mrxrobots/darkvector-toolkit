from fastapi import APIRouter, Request, HTTPException
from slowapi import Limiter
from slowapi.util import get_remote_address
from app.models.schemas import ToolInput, ToolOutput
from app.services.ai_engine import query_claude
from app.services.prompts import ANALYZER_PROMPT

router = APIRouter(tags=["Analyzer"])
limiter = Limiter(key_func=get_remote_address)


@router.post("/analyzer", response_model=ToolOutput)
@limiter.limit("10/minute")
async def analyze_request(request: Request, data: ToolInput):
    """
    Burp Suite HTTP Request Analyzer
    Paste a raw HTTP request to scan for SQLi, IDOR, JWT issues, SSRF, and more.
    """
    try:
        result = query_claude(ANALYZER_PROMPT, data.input)
        return ToolOutput(result=result, module="analyzer")
    except RuntimeError as e:
        raise HTTPException(status_code=503, detail=str(e))
