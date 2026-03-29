from pydantic import BaseModel, Field, field_validator
import bleach
import re


BLOCKED_PATTERNS = [
    r"<script.*?>.*?</script>",
    r"javascript:",
    r"on\w+\s*=",
    r"eval\(",
    r"exec\(",
    r"__import__",
    r"subprocess",
    r"os\.system",
]


def sanitize_input(value: str) -> str:
    """Strip HTML tags and block dangerous patterns."""
    # Remove HTML tags
    cleaned = bleach.clean(value, tags=[], strip=True)

    # Block dangerous patterns
    for pattern in BLOCKED_PATTERNS:
        if re.search(pattern, cleaned, re.IGNORECASE | re.DOTALL):
            raise ValueError(
                f"Input contains blocked pattern: {pattern}"
            )
    return cleaned.strip()


class ToolInput(BaseModel):
    input: str = Field(
        ...,
        min_length=10,
        max_length=5000,
        description="User input for the security tool module",
    )

    @field_validator("input")
    @classmethod
    def validate_and_sanitize(cls, v):
        return sanitize_input(v)


class ToolOutput(BaseModel):
    result: str
    module: str
    status: str = "success"


class ErrorResponse(BaseModel):
    detail: str
    status: str = "error"
