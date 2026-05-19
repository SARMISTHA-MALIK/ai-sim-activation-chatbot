"""Tests for RAG module."""

import pytest

from src.rag.document_loader import DocumentLoader
from src.rag.vector_store import VectorStore


@pytest.fixture
def document_loader():
    """Document loader fixture."""
    return DocumentLoader(chunk_size=500, chunk_overlap=50)


@pytest.fixture
def vector_store():
    """Vector store fixture."""
    return VectorStore(store_type="faiss")


def test_document_loader_init(document_loader):
    """Test document loader initialization."""
    assert document_loader.chunk_size == 500
    assert document_loader.chunk_overlap == 50


def test_vector_store_init(vector_store):
    """Test vector store initialization."""
    assert vector_store.store_type == "faiss"
    assert vector_store.embeddings is not None
