"""Error handling middleware."""

import logging
from typing import Any, Callable

from fastapi import Request, Response
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from src.models.response_models import ErrorResponse

logger = logging.getLogger(__name__)


class ErrorHandlingMiddleware:
    """Error handling middleware."""

    @staticmethod
    async def validation_exception_handler(
        request: Request,
        exc: RequestValidationError,
    ) -> JSONResponse:
        """Handle validation errors.

        Args:
            request: HTTP request.
            exc: Validation error.

        Returns:
            JSON error response.
        """
        logger.error(f"Validation error: {exc}")

        error = ErrorResponse(
            error="Validation Error",
            code="VALIDATION_ERROR",
            details={"errors": exc.errors()},
        )

        return JSONResponse(
            status_code=400,
            content=error.dict(),
        )
