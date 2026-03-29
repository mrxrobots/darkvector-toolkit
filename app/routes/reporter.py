from fastapi import APIRouter, Request, HTTPException
from slowapi import Limiter
from slowapi.util import get_remote_address
from app.models.schemas import ToolInput, ToolOutput
from app.services.ai_engine import query_claude
from app.services.prompts import REPORTER_PROMPT

router = APIRouter(tags=["Reporter"])
limiter = Limiter(key_func=get_remote_address)


@router.post("/reporter", response_model=ToolOutput)
@limiter.limit("10/minute")
async def generate_report(request: Request, data: ToolInput):
    """
    Bug Report Writer
    Paste raw findings to generate a HackerOne/Bugcrowd-ready report.
    """
    try:
        result = query_claude(REPORTER_PROMPT, data.input)
        return ToolOutput(result=result, module="reporter")
    except RuntimeError as e:
        raise HTTPException(status_code=503, detail=str(e))
