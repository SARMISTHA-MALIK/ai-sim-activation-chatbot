"""Document loading and processing utilities."""

import logging
from pathlib import Path
from typing import List

from langchain.document_loaders import PyPDFLoader, TextLoader
from langchain.schema import Document
from langchain.text_splitter import RecursiveCharacterTextSplitter

logger = logging.getLogger(__name__)


class DocumentLoader:
    """Load and process documents for RAG."""

    def __init__(self, chunk_size: int = 500, chunk_overlap: int = 50):
        """Initialize document loader.

        Args:
            chunk_size: Size of text chunks.
            chunk_overlap: Overlap between chunks.
        """
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
        )

    def load_documents(self, file_path: str) -> List[Document]:
        """Load documents from file.

        Args:
            file_path: Path to document file.

        Returns:
            List of loaded documents.
        """
        path = Path(file_path)
        logger.info(f"Loading document from {file_path}")

        if not path.exists():
            raise FileNotFoundError(f"Document not found: {file_path}")

        if path.suffix.lower() == ".pdf":
            loader = PyPDFLoader(file_path)
        elif path.suffix.lower() in [".txt", ".md"]:
            loader = TextLoader(file_path)
        else:
            raise ValueError(f"Unsupported file type: {path.suffix}")

        documents = loader.load()
        logger.info(f"Loaded {len(documents)} documents")
        return documents

    def split_documents(self, documents: List[Document]) -> List[Document]:
        """Split documents into chunks.

        Args:
            documents: List of documents to split.

        Returns:
            List of split documents.
        """
        split_docs = self.text_splitter.split_documents(documents)
        logger.info(f"Split into {len(split_docs)} chunks")
        return split_docs

    def load_and_split(self, file_path: str) -> List[Document]:
        """Load and split documents.

        Args:
            file_path: Path to document file.

        Returns:
            List of split documents.
        """
        documents = self.load_documents(file_path)
        return self.split_documents(documents)
