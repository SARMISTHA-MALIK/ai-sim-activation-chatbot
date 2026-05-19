#!/usr/bin/env python3
"""Test AWS Bedrock connection."""

import sys

from src.config import get_settings
from src.llm.bedrock_client import BedrockClient


def main():
    """Test Bedrock connection."""
    print("Testing AWS Bedrock Connection...")

    try:
        settings = get_settings()
        client = BedrockClient(
            region_name=settings.AWS_REGION,
            model_id=settings.AWS_BEDROCK_MODEL_ID,
        )

        print(f"✓ Bedrock client initialized")
        print(f"  Region: {settings.AWS_REGION}")
        print(f"  Model: {settings.AWS_BEDROCK_MODEL_ID}")

        # Test invocation
        response = client.invoke(
            prompt="Say 'Hello from Bedrock' and nothing else.",
            max_tokens=100,
        )

        print(f"✓ Model invocation successful")
        print(f"  Response: {response}")
        print("\n✓ All tests passed!")
        return 0

    except Exception as e:
        print(f"✗ Error: {str(e)}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
