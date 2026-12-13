from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse

from src.application.exceptions import HouseNotEmptyError, NotFoundError


def exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(HouseNotEmptyError)
    async def not_found(request: Request, exc: NotFoundError) -> JSONResponse:
        return JSONResponse(status_code=status.HTTP_404_NOT_FOUND, content={"detail": exc.detail})
    @app.exception_handler(HouseNotEmptyError)
    async def not_empty(request: Request, exc: HouseNotEmptyError) -> JSONResponse:
        return JSONResponse(status_code=status.HTTP_404_NOT_FOUND, content={"detail": exc.detail})
