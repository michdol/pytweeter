# [TW-103] SQLAlchemy ORM & FastAPI Web API

**Status:** To Do

## What & Why
You have working services and a raw SQL database. Now you will:
1. Replace handwritten SQL strings with **SQLAlchemy ORM** (mapping Python classes directly to database tables).
2. Expose your services over HTTP using **FastAPI**, **APIRouter**, **Pydantic**, and FastAPI's **`Depends`** dependency injection.

---

## Run Loop (Keep This Open)

From me: probably those will fail in the beginning, you need to add the FastAPI app first - I'll help you with that.
```bash
# Part A: Test SQLAlchemy storage
uv run pytest --db=sqlalchemy -x --tb=short

# Part B: Run your live web server
uv run fastapi dev src/tweeter/main.py
```

---

## Quick Vocabulary
* **ORM (Object-Relational Mapper):** Maps Python classes (`UserModel`) to database tables (`users`) so you read/write rows as Python objects instead of SQL strings.
* **Session (`with Session(self.engine) as session:`):** Manages database connections and transactions safely per operation.
* **Pydantic Schema (`BaseModel`):** Validates incoming JSON request bodies (`CreateTweetRequest`) and formats outgoing JSON responses (`TweetResponse`).
* **`APIRouter`:** Groups related endpoints (`/users`, `/tweets`) into modular files instead of dumping everything into `app.py`.
* **`Depends(...)` (FastAPI DI):** Injects `UserService` and `TweetService` into route functions automatically—and lets tests swap in an in-memory DB cleanly via `app.dependency_overrides`.

---

## Files You Will Touch
* `src/tweeter/database/sqlalchemy_db.py` *(Create this file)*
* `src/tweeter/api/schemas.py` *(Create this file)*
* `src/tweeter/api/dependencies.py` *(Already exists)*
* `src/tweeter/api/routes.py` *(Create this file)*
* `src/tweeter/api/app.py` *(Already exists)*
* `src/tweeter/main.py` *(Export `app = create_app()`)* - when you do this, the `Part B` command should run correctly.

*(Do NOT touch `src/tweeter/service/` or `tests/test_service.py`.)*

---

## Checklist

From me: These could be difficult. If you can't proceed yourself, come for help.

### Part A: SQLAlchemy Storage (`src/tweeter/database/sqlalchemy_db.py`)
1. **Define ORM Models (`DeclarativeBase`):**
   - [ ] `UserModel` (`__tablename__ = "users"`): `id`, `username` (`unique=True`, `nullable=False`)
   - [ ] `TweetModel` (`__tablename__ = "tweets"`): `id`, `user_id` (`ForeignKey("users.id")`, `index=True`), `contents`, `created_at`
2. **Implement `SQLAlchemyDatabase` (`DatabaseProtocol`):**
   - [ ] Accept `db_url: str = "sqlite:///:memory:"` in `__init__`, create `self.engine`, and run `Base.metadata.create_all(self.engine)`
   - [ ] Implement `create_user`, `get_user`, `find_user`, `create_tweet`, `get_tweets_by_user` using `with Session(self.engine) as session:`
   - [ ] Convert ORM objects (`UserModel`, `TweetModel`) back into domain models (`User`, `Tweet`) before returning
   - [ ] Catch `sqlalchemy.exc.IntegrityError`, rollback, and raise `UserAlreadyExists` or `UserNotFound`
3. **Verify:**
   - [ ] `uv run pytest --db=all` passes 100% (`inmemory`, `rawsql`, and `sqlalchemy`)

---

### Part B: Pydantic Schemas (`src/tweeter/api/schemas.py`)
Create classes inheriting from `BaseModel` for JSON payloads:
- [ ] `CreateUserRequest` (`username: str`)
- [ ] `UserResponse` (`id: int`, `username: str`)
- [ ] `CreateTweetRequest` (`user_id: int`, `contents: str`)
- [ ] `TweetResponse` (`id: int`, `user_id: int`, `contents: str`, `created_at: datetime`)

---

### Part C: FastAPI App, Routers & Dependency Injection

1. **App Factory (`src/tweeter/api/app.py` & `src/tweeter/main.py`):**
   - [x] Paste `create_app()` into `src/tweeter/api/app.py` (already registers routers & global exception handlers)
   - [ ] In `src/tweeter/main.py`, export `app = create_app()`

1. **Dependencies (`src/tweeter/api/dependencies.py`):**
   - [ ] Implement `get_tweet_service` and `TweetServiceDep` in `src/tweeter/api/dependencies.py`

3. **Routers & Endpoints (`src/tweeter/api/routes.py`):**
   Create `users_router = APIRouter(prefix="/users", tags=["users"])` and `tweets_router = APIRouter(prefix="/tweets", tags=["tweets"])`:
   - [ ] `POST /users` -> accepts `CreateUserRequest`, uses `UserServiceDep`, returns `UserResponse` (`status_code=201`)
   - [ ] `GET /users/{user_id}` -> uses `UserServiceDep`, returns `UserResponse` (`status_code=200`)
   - [ ] `POST /tweets` -> accepts `CreateTweetRequest`, uses `TweetServiceDep`, returns `TweetResponse` (`status_code=201`)
   - [ ] `GET /users/{user_id}/tweets` -> uses `TweetServiceDep`, returns `list[TweetResponse]` (`status_code=200`)

---
### Part D: Test Your API Endpoints (`tests/test_api.py`)
Use FastAPI's `TestClient` and `app.dependency_overrides` to test your HTTP routes against a fast `InMemoryDatabase` (without touching `tweeter.db`):

From me: probably you will need my help with this.

```python
import pytest
from fastapi.testclient import TestClient

from tweeter.api.app import create_app
from tweeter.api.dependencies import get_db
from tweeter.database.in_memory import InMemoryDatabase


@pytest.fixture
def client():
    app = create_app()
    db = InMemoryDatabase()
    app.dependency_overrides[get_db] = lambda: db
    with TestClient(app) as c:
        yield c
```

- [ ] Create `tests/test_api.py` with the `client` fixture above
- [ ] Test `POST /users` (`201 Created`) and duplicate username (`409 Conflict`)
- [ ] Test `GET /users/{user_id}` (`200 OK`) and missing user (`404 Not Found`)
- [ ] Test `POST /tweets` (`201 Created`) and invalid/empty tweet (`400 Bad Request`)
- [ ] Test `GET /users/{user_id}/tweets` (`200 OK`)
- [ ] Run `uv run pytest tests/test_api.py` until all endpoint tests pass

---

## Playground: Test Your Live API in the Browser
1. Start the FastAPI dev server:
   ```bash
   uv run fastapi dev src/tweeter/main.py
   ```
2. Open **`http://127.0.0`** in your browser (interactive Swagger UI).
3. Try these requests:
   * `POST /users` with `{"username": "alice"}` -> expect **`201 Created`**
   * `POST /users` with `{"username": "alice"}` again -> expect **`409 Conflict`**
   * `POST /tweets` with `{"user_id": 1, "contents": "Hello FastAPI!"}` -> expect **`201 Created`**
   * `GET /users/1/tweets` -> expect **`200 OK`** with Alice's tweet
   * `GET /users/999` -> expect **`404 Not Found`**

---

## Definition of Done
- [ ] `uv run pytest --db=all` passes 100%
- [ ] Tested all 4 endpoints and error status codes (`201`, `400`, `404`, `409`) in `/docs`
- [ ] Changes committed and pushed to your branch
