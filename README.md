# Tweeter Backend — Learning Roadmap

Build a Twitter-style backend in Python from the ground up. You will start with pure Python classes and in-memory storage, then progressively swap in raw SQL (`sqlite3`), an ORM (`SQLAlchemy`), and a REST API (`FastAPI`)—without rewriting your core business logic.

---

## Quickstart (Windows + VS Code)

## We'll do this together

1. **Install `uv` & Git** (run once in PowerShell, then restart VS Code):
   ```powershell
   winget install --id=astral-sh.uv -e
   winget install --id=Git.Git -e --source winget
   ```
2. **Clone & open the repo** in VS Code (`Ctrl + Shift + G` -> **Clone Repository**).
3. **Install dependencies & package** (in VS Code terminal):
   ```bash
   uv sync
   ```
4. **Run tests:**
   ```bash
   uv run pytest
   ```

---

## Stages & Guides

Work through one stage at a time on its own Git branch:

1. **[Stage 1: Core Services & In-Memory Storage](STAGE_1.md)** ([Key Concepts](STAGE_1_CONCEPTS.md))
2. **[Stage 2: Raw SQL & SQLite](STAGE_2.md)** ([Key Concepts](STAGE_2_CONCEPTS.md))
3. **[Stage 3: SQLAlchemy ORM & FastAPI](STAGE_3.md)**

---

## Project Structure

Your core package layout stays consistent across all stages. You will only add new files as you progress:

```text
├── pyproject.toml
├── README.md
├── STAGE_1.md
├── STAGE_1_CONCEPTS.md
├── STAGE_2.md
├── STAGE_2_CONCEPTS.md
├── STAGE_3.md
├── uv.lock
├── scripts/
│   └── seed.py                     # Stage 2: Seeds 50k tweets for index benchmarks
├── tests/
│   ├── conftest.py                 # Pytest fixtures & --db CLI flag
│   ├── test_user_service.py        # Stage 1–3: UserService contract tests
│   ├── test_tweet_service.py       # Stage 1–3: TweetService contract tests
│   └── test_api.py                 # Stage 3: FastAPI endpoint tests
└── src/
    └── tweeter/
        ├── __init__.py
        ├── main.py                 # Entrypoint (CLI playground -> FastAPI app in Stage 3)
        ├── database/
        │   ├── __init__.py
        │   ├── in_memory.py        # Stage 1: dict-based storage
        │   ├── raw_sql.py          # Stage 2: sqlite3 + handwritten SQL
        │   └── sqlalchemy_db.py    # Stage 3: SQLAlchemy ORM storage
        ├── service/
        │   ├── __init__.py
        │   ├── domain_models.py    # User, Tweet dataclasses
        │   ├── exceptions.py       # Domain errors (UserNotFound, UserAlreadyExists, etc.)
        │   ├── protocol.py         # DatabaseProtocol interface
        │   ├── tweet.py            # TweetService
        │   └── user.py             # UserService
        └── api/                    # Stage 3: Web layer
            ├── __init__.py
            ├── app.py              # FastAPI app factory & global exception handlers
            ├── dependencies.py     # FastAPI Depends() providers
            ├── schemas.py          # Pydantic request/response models
            └── routes.py           # APIRouter endpoints
```

---

## Useful Commands

```bash
uv run pytest -x --tb=short         # Run tests, stop on first failure
uv run pytest --db=inmemory         # Stage 1 backend (default)
uv run pytest --db=rawsql           # Stage 2 backend
uv run pytest --db=sqlalchemy       # Stage 3 backend
uv run pytest --db=all              # Run all tests against all 3 databases
uv run fastapi dev src/tweeter/main.py  # Start Stage 3 web server (/docs)
```
