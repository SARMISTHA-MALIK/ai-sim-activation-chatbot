"""Vector store management for embeddings."""

import logging
from typing import List, Optional

from langchain.embeddings import HuggingFaceEmbeddings
from langchain.schema import Document
from langchain.vectorstores import FAISS, Chroma

logger = logging.getLogger(__name__)


class VectorStore:
    """Manage vector embeddings and storage."""

    def __init__(
        self,
        store_type: str = "faiss",
        embedding_model: str = "sentence-transformers/all-MiniLM-L6-v2",
        faiss_index_path: str = "./data/vectors/faiss_index",
        chroma_persist_dir: str = "./data/vectors/chroma",
    ):
        """Initialize vector store.

        Args:
            store_type: Type of vector store (faiss, chroma).
            embedding_model: Embedding model name.
            faiss_index_path: Path to FAISS index.
            chroma_persist_dir: Directory for Chroma persistence.
        """
        self.store_type = store_type
        self.embedding_model = embedding_model
        self.faiss_index_path = faiss_index_path
        self.chroma_persist_dir = chroma_persist_dir
        self.embeddings = HuggingFaceEmbeddings(model_name=embedding_model)
        self.store = None

    def add_documents(self, documents: List[Document]) -> None:
        """Add documents to vector store.

        Args:
            documents: List of documents to add.
        """
        if not documents:
            logger.warning("No documents to add")
            return

        logger.info(f"Adding {len(documents)} documents to {self.store_type} vector store")

        if self.store_type == "faiss":
            self.store = FAISS.from_documents(documents, self.embeddings)
            self.store.save_local(self.faiss_index_path)
        elif self.store_type == "chroma":
            self.store = Chroma.from_documents(
                documents,
                self.embeddings,
                persist_directory=self.chroma_persist_dir,
            )
            self.store.persist()
        else:
            raise ValueError(f"Unsupported vector store type: {self.store_type}")

    def load_store(self) -> None:
        """Load existing vector store."""
        logger.info(f"Loading {self.store_type} vector store")

        if self.store_type == "faiss":
            self.store = FAISS.load_local(self.faiss_index_path, self.embeddings)
        elif self.store_type == "chroma":
            self.store = Chroma(
                persist_directory=self.chroma_persist_dir,
                embedding_function=self.embeddings,
            )
        else:
            raise ValueError(f"Unsupported vector store type: {self.store_type}")

    def search(self, query: str, k: int = 4) -> List[Document]:
        """Search for similar documents.

        Args:
            query: Search query.
            k: Number of results to return.

        Returns:
            List of similar documents.
        """
        if self.store is None:
            raise ValueError("Vector store not loaded")

        logger.info(f"Searching for: {query}")
        results = self.store.similarity_search(query, k=k)
        logger.info(f"Found {len(results)} similar documents")
        return results

    def search_with_scores(
        self,
        query: str,
        k: int = 4,
    ) -> List[tuple[Document, float]]:
        """Search for similar documents with scores.

        Args:
            query: Search query.
            k: Number of results to return.

        Returns:
            List of tuples (document, similarity_score).
        """
        if self.store is None:
            raise ValueError("Vector store not loaded")

        logger.info(f"Searching with scores for: {query}")
        results = self.store.similarity_search_with_score(query, k=k)
        return results
