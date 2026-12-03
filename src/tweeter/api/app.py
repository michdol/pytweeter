from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from tweeter.api.routes import tweets_router, users_router
from tweeter.service.exceptions import (
    InvalidTweet,
    InvalidUsername,
    UserAlreadyExists,
    UserNotFound,
)


def create_app() -> FastAPI:
    app = FastAPI(title="Tweeter API", version="0.1.0")

    # Register modular routers
    app.include_router(users_router)
    app.include_router(tweets_router)

    # Translate domain exceptions into clean HTTP status codes globally
    @app.exception_handler(UserNotFound)
    async def user_not_found_handler(
        request: Request, exc: UserNotFound
    ) -> JSONResponse:
        return JSONResponse(
            status_code=404, content={"detail": str(exc) or "User not found"}
        )

    @app.exception_handler(UserAlreadyExists)
    async def user_already_exists_handler(
        request: Request, exc: UserAlreadyExists
    ) -> JSONResponse:
        return JSONResponse(
            status_code=409, content={"detail": str(exc) or "User already exists"}
        )

    @app.exception_handler(InvalidUsername)
    @app.exception_handler(InvalidTweet)
    async def validation_error_handler(
        request: Request, exc: Exception
    ) -> JSONResponse:
        return JSONResponse(
            status_code=400, content={"detail": str(exc) or "Invalid input"}
        )

    return app
