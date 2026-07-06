from fastapi import HTTPException, status
from pydantic import BaseModel


class ErrorDetail(BaseModel):
    detail: str
    code: str


class AppError(Exception):
    """Base application error with status code and error code."""

    def __init__(self, detail: str, code: str = "INTERNAL_ERROR", status_code: int = 500):
        self.detail = detail
        self.code = code
        self.status_code = status_code
        super().__init__(detail)


class DownloadError(AppError):
    def __init__(self, detail: str):
        super().__init__(detail, code="DOWNLOAD_ERROR", status_code=400)


class TranscriptionError(AppError):
    def __init__(self, detail: str):
        super().__init__(detail, code="TRANSCRIPTION_ERROR", status_code=502)


class AudioSplitError(AppError):
    def __init__(self, detail: str):
        super().__init__(detail, code="AUDIO_SPLIT_ERROR", status_code=500)


class NotFoundError(AppError):
    def __init__(self, detail: str = "Resource not found"):
        super().__init__(detail, code="NOT_FOUND", status_code=404)


def register_error_handlers(app):
    """Register exception handlers on a FastAPI app."""

    @app.exception_handler(AppError)
    async def app_error_handler(request, exc: AppError):
        raise HTTPException(
            status_code=exc.status_code,
            detail=ErrorDetail(detail=exc.detail, code=exc.code).model_dump(),
        )

    @app.exception_handler(Exception)
    async def unhandled_error_handler(request, exc: Exception):
        raise HTTPException(
            status_code=500,
            detail=ErrorDetail(
                detail=str(exc) if exc.args else "Unexpected server error",
                code="INTERNAL_ERROR",
            ).model_dump(),
        )
