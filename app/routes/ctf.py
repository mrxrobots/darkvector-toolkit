from fastapi import APIRouter, Request, HTTPException
from slowapi import Limiter
from slowapi.util import get_remote_address
from app.models.schemas import ToolInput, ToolOutput
from app.services.ai_engine import query_claude
from app.services.prompts import CTF_PROMPT

router = APIRouter(tags=["CTF"])
limiter = Limiter(key_func=get_remote_address)


@router.post("/ctf", response_model=ToolOutput)
@limiter.limit("10/minute")
async def ctf_solver(request: Request, data: ToolInput):
    """
    CTF Web Challenge Solver
    Paste a challenge description to get structured hints and methodology.
    """
    try:
        result = query_claude(CTF_PROMPT, data.input)
        return ToolOutput(result=result, module="ctf")
    except RuntimeError as e:
        raise HTTPException(status_code=503, detail=str(e))
