import pytest
from tweeter.database.in_memory import InMemoryDatabase
from tweeter.service.user import UserService
from tweeter.service.tweet import TweetService

ALL_DBS = ("inmemory", "rawsql", "sqlalchemy")


def pytest_addoption(parser: pytest.Parser) -> None:
    parser.addoption(
        "--db",
        action="store",
        default="inmemory",
        choices=(*ALL_DBS, "all"),
        help="Database backend to test: inmemory, rawsql, sqlalchemy, or all (default: inmemory)",
    )


def pytest_generate_tests(metafunc: pytest.Metafunc) -> None:
    if "db" in metafunc.fixturenames:
        selected = metafunc.config.getoption("--db")
        backends = ALL_DBS if selected == "all" else (selected,)
        metafunc.parametrize("db", backends, indirect=True)


@pytest.fixture
def db(request: pytest.FixtureRequest):
    """Provides a fresh database instance and closes it after the test."""
    backend = request.param

    if backend == "inmemory":
        yield InMemoryDatabase()

    elif backend == "rawsql":
        from tweeter.database.raw_sql import RawSQLDatabase

        with RawSQLDatabase(":memory:") as database:
            yield database

    elif backend == "sqlalchemy":
        from tweeter.database.sqlalchemy_db import SQLAlchemyDatabase

        database = SQLAlchemyDatabase("sqlite:///:memory:")
        yield database
        database.engine.dispose()

    else:
        raise ValueError(f"Unknown db backend: {backend}")


@pytest.fixture
def user_service(db) -> UserService:
    return UserService(db)


@pytest.fixture
def tweet_service(db) -> TweetService:
    return TweetService(db)
