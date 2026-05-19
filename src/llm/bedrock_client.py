"""AWS Bedrock LLM client."""

import json
import logging
from typing import Optional

import boto3
from botocore.config import Config

logger = logging.getLogger(__name__)


class BedrockClient:
    """AWS Bedrock LLM client."""

    def __init__(
        self,
        region_name: str = "us-east-1",
        model_id: str = "anthropic.claude-3-sonnet-20240229-v1:0",
    ):
        """Initialize Bedrock client.

        Args:
            region_name: AWS region.
            model_id: Model ID to use.
        """
        self.region_name = region_name
        self.model_id = model_id
        self.config = Config(retries={"max_attempts": 3, "mode": "adaptive"})
        self.client = boto3.client(
            "bedrock-runtime",
            region_name=region_name,
            config=self.config,
        )
        logger.info(f"Initialized Bedrock client with model: {model_id}")

    def invoke(self, prompt: str, max_tokens: int = 2000) -> str:
        """Invoke Bedrock model.

        Args:
            prompt: Prompt text.
            max_tokens: Maximum tokens in response.

        Returns:
            Model response.
        """
        try:
            logger.info(f"Invoking Bedrock model: {self.model_id}")

            body = {
                "anthropic_version": "bedrock-2023-06-01",
                "max_tokens": max_tokens,
                "messages": [
                    {
                        "role": "user",
                        "content": prompt,
                    }
                ],
            }

            response = self.client.invoke_model(
                modelId=self.model_id,
                body=json.dumps(body),
            )

            result = json.loads(response["body"].read())
            content = result["content"][0]["text"]
            logger.info(f"Received response from Bedrock")
            return content

        except Exception as e:
            logger.error(f"Error invoking Bedrock model: {str(e)}")
            raise

    def invoke_with_system_prompt(
        self,
        user_message: str,
        system_prompt: str,
        max_tokens: int = 2000,
    ) -> str:
        """Invoke Bedrock model with system prompt.

        Args:
            user_message: User message.
            system_prompt: System prompt.
            max_tokens: Maximum tokens in response.

        Returns:
            Model response.
        """
        try:
            logger.info("Invoking Bedrock model with system prompt")

            body = {
                "anthropic_version": "bedrock-2023-06-01",
                "max_tokens": max_tokens,
                "system": system_prompt,
                "messages": [
                    {
                        "role": "user",
                        "content": user_message,
                    }
                ],
            }

            response = self.client.invoke_model(
                modelId=self.model_id,
                body=json.dumps(body),
            )

            result = json.loads(response["body"].read())
            content = result["content"][0]["text"]
            return content

        except Exception as e:
            logger.error(f"Error invoking Bedrock model: {str(e)}")
            raise
