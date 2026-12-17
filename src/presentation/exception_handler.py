from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse

from src.application.exceptions import HouseNotEmptyError, InvalidGenerateError, NotFoundError, UniqueError
from src.domain.exceptions import DomainError


def exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(NotFoundError)
    async def not_found(request: Request, exc: NotFoundError) -> JSONResponse:
        return JSONResponse(status_code=status.HTTP_404_NOT_FOUND, content={"detail": exc.detail})

    @app.exception_handler(HouseNotEmptyError)
    async def not_empty(request: Request, exc: HouseNotEmptyError) -> JSONResponse:
        return JSONResponse(status_code=status.HTTP_409_CONFLICT, content={"detail": exc.detail})

    @app.exception_handler(UniqueError)
    async def unique_error(request: Request, exc: UniqueError) -> JSONResponse:
        return JSONResponse(status_code=status.HTTP_409_CONFLICT, content={"detail": exc.detail})

    @app.exception_handler(DomainError)
    async def domain_error(request: Request, exc: DomainError) -> JSONResponse:
        return JSONResponse(status_code=status.HTTP_409_CONFLICT, content={"detail": exc.detail})

    @app.exception_handler(InvalidGenerateError)
    async def generate_error(request: Request, exc: DomainError) -> JSONResponse:
        return JSONResponse(status_code=status.HTTP_409_CONFLICT, content={"detail": exc.detail})
