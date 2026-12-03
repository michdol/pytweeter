from functools import lru_cache
from typing import Annotated

from fastapi import Depends

from tweeter.database.protocol import DatabaseProtocol
from tweeter.database.sqlalchemy_db import SQLAlchemyDatabase
from tweeter.service.user import UserService


@lru_cache
def get_db() -> DatabaseProtocol:
    """Creates and caches a single database instance for the app."""
    return SQLAlchemyDatabase("sqlite:///./tweeter.db")


def get_user_service(
    db: Annotated[DatabaseProtocol, Depends(get_db)],
) -> UserService:
    return UserService(db)


# Reusable type aliases for clean route signatures in routes.py
UserServiceDep = Annotated[UserService, Depends(get_user_service)]
