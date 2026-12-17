from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse

from src.application.exceptions import (
    HouseNotEmptyError,
    InvalidGenerateError,
    InvalidKeyError,
    NoPlacesError,
    NotFoundError,
    PlaceAlreadyOccupiedError,
    PlatformError,
    SettlementError,
    UniqueError,
    UserAlreadySettledError,
)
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
        return JSONResponse(status_code=status.HTTP_400_BAD_REQUEST, content={"detail": exc.detail})

    @app.exception_handler(InvalidGenerateError)
    async def generate_error(request: Request, exc: InvalidGenerateError) -> JSONResponse:
        return JSONResponse(status_code=status.HTTP_409_CONFLICT, content={"detail": exc.detail})

    @app.exception_handler(PlaceAlreadyOccupiedError)
    async def place_occupied(request: Request, exc: PlaceAlreadyOccupiedError) -> JSONResponse:
        return JSONResponse(status_code=status.HTTP_409_CONFLICT, content={"detail": exc.detail})

    @app.exception_handler(InvalidKeyError)
    async def invalid_key(request: Request, exc: InvalidKeyError) -> JSONResponse:
        return JSONResponse(status_code=status.HTTP_502_BAD_GATEWAY, content={"detail": exc.detail})

    @app.exception_handler(PlatformError)
    async def platform_error(request: Request, exc: PlatformError) -> JSONResponse:
        return JSONResponse(status_code=status.HTTP_502_BAD_GATEWAY, content={"detail": exc.detail})

    @app.exception_handler(SettlementError)
    async def settlement_error(request: Request, exc: SettlementError) -> JSONResponse:
        return JSONResponse(status_code=status.HTTP_400_BAD_REQUEST, content={"detail": exc.detail})
    @app.exception_handler(NoPlacesError)
    async def no_places_error(request: Request, exc: NoPlacesError) -> JSONResponse:
        return JSONResponse(status_code=status.HTTP_409_CONFLICT, content={"detail": exc.detail})
    @app.exception_handler(UserAlreadySettledError)
    async def user_already_settled_error(request: Request, exc: UserAlreadySettledError) -> JSONResponse:
        return JSONResponse(status_code=status.HTTP_409_CONFLICT, content={"detail": exc.detail})


