"""Tests for LLM module."""

import pytest

from src.llm.bedrock_client import BedrockClient
from src.llm.prompt_templates import get_prompt_template


@pytest.fixture
def bedrock_client():
    """Bedrock client fixture."""
    return BedrockClient()


def test_bedrock_client_init(bedrock_client):
    """Test Bedrock client initialization."""
    assert bedrock_client.model_id == "anthropic.claude-3-sonnet-20240229-v1:0"
    assert bedrock_client.region_name == "us-east-1"


def test_prompt_templates():
    """Test prompt template selection."""
    template = get_prompt_template("sim_activation")
    assert template is not None
    assert "SIM" in template.template or "sim" in template.template

    template = get_prompt_template("ekyc")
    assert template is not None

    template = get_prompt_template("invalid")
    assert template is not None  # Should return generic template
