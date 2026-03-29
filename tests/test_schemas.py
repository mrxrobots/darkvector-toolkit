import pytest
from app.models.schemas import ToolInput, sanitize_input
from pydantic import ValidationError


def test_valid_input():
    data = ToolInput(input="Test domain target.com for recon analysis")
    assert data.input == "Test domain target.com for recon analysis"


def test_input_too_short():
    with pytest.raises(ValidationError):
        ToolInput(input="short")


def test_input_too_long():
    with pytest.raises(ValidationError):
        ToolInput(input="a" * 5001)


def test_blocks_script_tag():
    with pytest.raises(ValueError):
        sanitize_input("<script>alert(1)</script>")


def test_blocks_eval():
    with pytest.raises(ValueError):
        sanitize_input("eval(malicious_code())")


def test_blocks_os_system():
    with pytest.raises(ValueError):
        sanitize_input("os.system('rm -rf /')")


def test_strips_html():
    result = sanitize_input("<b>test domain target.com</b> check this")
    assert "<b>" not in result
    assert "test domain target.com" in result
