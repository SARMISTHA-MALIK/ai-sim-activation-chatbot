"""LangChain chain builders."""

import logging
from typing import List

from langchain.chains import LLMChain, RetrievalQA
from langchain.chat_models import ChatBedrock
from langchain.schema import Document

from .prompt_templates import get_prompt_template

logger = logging.getLogger(__name__)


class ChainBuilder:
    """Build LangChain chains for conversation."""

    def __init__(
        self,
        region_name: str = "us-east-1",
        model_id: str = "anthropic.claude-3-sonnet-20240229-v1:0",
    ):
        """Initialize chain builder.

        Args:
            region_name: AWS region.
            model_id: Model ID to use.
        """
        self.region_name = region_name
        self.model_id = model_id
        self.llm = ChatBedrock(
            region_name=region_name,
            model_id=model_id,
        )

    def build_qa_chain(
        self,
        retriever,
        issue_type: str = "general",
    ) -> RetrievalQA:
        """Build retrieval QA chain.

        Args:
            retriever: Document retriever.
            issue_type: Type of issue.

        Returns:
            RetrievalQA chain.
        """
        prompt_template = get_prompt_template(issue_type)

        chain = RetrievalQA.from_chain_type(
            llm=self.llm,
            chain_type="stuff",
            retriever=retriever,
            prompt=prompt_template,
            return_source_documents=True,
        )

        logger.info(f"Built QA chain for issue type: {issue_type}")
        return chain

    def build_llm_chain(self, issue_type: str = "general") -> LLMChain:
        """Build LLM chain.

        Args:
            issue_type: Type of issue.

        Returns:
            LLMChain.
        """
        prompt_template = get_prompt_template(issue_type)
        chain = LLMChain(llm=self.llm, prompt=prompt_template)
        logger.info(f"Built LLM chain for issue type: {issue_type}")
        return chain
