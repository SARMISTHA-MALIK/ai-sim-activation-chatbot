#!/usr/bin/env python3
"""Ingest documents into vector store."""

import argparse
import logging
import sys
from pathlib import Path

from src.config import get_settings
from src.rag.retriever import RAGRetriever
from src.utils.logger import setup_logging

setup_logging()
logger = logging.getLogger(__name__)


def main():
    """Ingest documents."""
    parser = argparse.ArgumentParser(
        description="Ingest documents into vector store",
    )
    parser.add_argument(
        "--input",
        type=str,
        required=True,
        help="Input directory or file path",
    )
    parser.add_argument(
        "--index-name",
        type=str,
        default="sim-chatbot",
        help="Vector store index name",
    )
    parser.add_argument(
        "--chunk-size",
        type=int,
        default=500,
        help="Chunk size for document splitting",
    )
    parser.add_argument(
        "--overlap",
        type=int,
        default=50,
        help="Chunk overlap",
    )

    args = parser.parse_args()
    settings = get_settings()

    try:
        logger.info(f"Starting document ingestion from {args.input}")

        retriever = RAGRetriever(
            vector_store_type=settings.VECTOR_STORE_TYPE,
            embedding_model=settings.EMBEDDING_MODEL,
            chunk_size=args.chunk_size,
            chunk_overlap=args.overlap,
        )

        input_path = Path(args.input)

        if input_path.is_file():
            count = retriever.ingest_documents(str(input_path))
            logger.info(f"✓ Ingested {count} documents")
        elif input_path.is_dir():
            total_count = 0
            for file_path in input_path.glob("**/*"):
                if file_path.is_file() and file_path.suffix.lower() in [".pdf", ".txt", ".md"]:
                    try:
                        count = retriever.ingest_documents(str(file_path))
                        total_count += count
                        logger.info(f"✓ Ingested {count} documents from {file_path.name}")
                    except Exception as e:
                        logger.error(f"Error ingesting {file_path.name}: {str(e)}")
            logger.info(f"✓ Total documents ingested: {total_count}")
        else:
            logger.error(f"Invalid path: {args.input}")
            return 1

        return 0

    except Exception as e:
        logger.error(f"Error during ingestion: {str(e)}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
