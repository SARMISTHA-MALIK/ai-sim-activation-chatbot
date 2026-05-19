"""RAG retriever implementation."""

import logging
from typing import List

from langchain.schema import Document

from .document_loader import DocumentLoader
from .vector_store import VectorStore

logger = logging.getLogger(__name__)


class RAGRetriever:
    """Retrieve relevant documents for RAG."""

    def __init__(
        self,
        vector_store_type: str = "faiss",
        embedding_model: str = "sentence-transformers/all-MiniLM-L6-v2",
        chunk_size: int = 500,
        chunk_overlap: int = 50,
    ):
        """Initialize RAG retriever.

        Args:
            vector_store_type: Type of vector store.
            embedding_model: Embedding model name.
            chunk_size: Size of document chunks.
            chunk_overlap: Overlap between chunks.
        """
        self.document_loader = DocumentLoader(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
        )
        self.vector_store = VectorStore(
            store_type=vector_store_type,
            embedding_model=embedding_model,
        )

    def ingest_documents(self, file_path: str) -> int:
        """Ingest documents into the vector store.

        Args:
            file_path: Path to document file.

        Returns:
            Number of documents ingested.
        """
        documents = self.document_loader.load_and_split(file_path)
        self.vector_store.add_documents(documents)
        logger.info(f"Ingested {len(documents)} documents")
        return len(documents)

    def retrieve(
        self,
        query: str,
        k: int = 4,
    ) -> List[Document]:
        """Retrieve relevant documents for a query.

        Args:
            query: Search query.
            k: Number of documents to retrieve.

        Returns:
            List of relevant documents.
        """
        if self.vector_store.store is None:
            self.vector_store.load_store()

        documents = self.vector_store.search(query, k=k)
        logger.info(f"Retrieved {len(documents)} documents for query: {query}")
        return documents

    def retrieve_with_scores(
        self,
        query: str,
        k: int = 4,
    ) -> List[tuple[Document, float]]:
        """Retrieve relevant documents with relevance scores.

        Args:
            query: Search query.
            k: Number of documents to retrieve.

        Returns:
            List of tuples (document, score).
        """
        if self.vector_store.store is None:
            self.vector_store.load_store()

        results = self.vector_store.search_with_scores(query, k=k)
        return results
