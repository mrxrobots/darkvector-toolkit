from fastapi import APIRouter, Request, HTTPException
from slowapi import Limiter
from slowapi.util import get_remote_address
from app.models.schemas import ToolInput, ToolOutput
from app.services.ai_engine import query_claude
from app.services.prompts import RECON_PROMPT

router = APIRouter(tags=["Recon"])
limiter = Limiter(key_func=get_remote_address)


@router.post("/recon", response_model=ToolOutput)
@limiter.limit("10/minute")
async def recon_analysis(request: Request, data: ToolInput):
    """
    Recon & Attack Surface Analysis
    Paste a domain or target to get subdomains, endpoints, and top attack vectors.
    """
    try:
        result = query_claude(RECON_PROMPT, data.input)
        return ToolOutput(result=result, module="recon")
    except RuntimeError as e:
        raise HTTPException(status_code=503, detail=str(e))
