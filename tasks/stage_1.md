# [TW-101] Implement Core Services & In-Memory Database

**Status:** To Do  
**Goal:** Make all tests in `tests/test_user_service.py` pass using in-memory storage.

---

## Run Loop (Keep This Open)
```bash
uv run pytest
# or
uv run pytest -x --tb=short
```
*Fix one red (failing) test at a time. Repeat until green.*

---

## Files You Will Touch
* `src/tweeter/service/exceptions.py`
* `src/tweeter/database/in_memory.py`
* `src/tweeter/service/user.py`
* `src/tweeter/service/tweet.py`

*When implementing UserService in `src/tweeter/service/user.py` - do not edit `protocol.py` or `tests/`.*
*Add your own tests if you find them necessary.*
*Hint: test each component in a dedicated test file.*
*When implementing TweetService in `src/tweeter/service/tweet.py` - create tests/test_tweet_service.py and write your own tests there.*

---

## Checklist

### 1. Exceptions (`src/tweeter/service/exceptions.py`)
- [ ] `UserAlreadyExists`
- [ ] `UserNotFound`
- [ ] `InvalidUsername`
- [ ] `InvalidTweet`

### 2. Storage (`src/tweeter/database/in_memory.py`)
Implement `DatabaseProtocol` using Python `dict`s:
- [ ] `create_user(username)` -> raise `UserAlreadyExists` if username is a duplicate
- [ ] `get_user(user_id)` -> raise `UserNotFound` if missing in the database
- [ ] `find_user(username)` -> return `User | None`
- [ ] `create_tweet(user_id, contents)` -> raise `UserNotFound` if user missing in the database
- [ ] `get_tweets_by_user(user_id)` -> raise `UserNotFound` if user missing in the database

*Hint: Read docstrings in protocol.DatabaseProtocol. They describe required behavior.*

### 3. Services (`src/tweeter/service/user.py` & `tweet.py`)
- [ ] **Username rules:** 3–20 chars, alphanumeric only -> else raise `InvalidUsername`
- [ ] **Tweet rules:** strip whitespace, 1–280 chars -> else raise `InvalidTweet`
- [ ] Wire `UserService` and `TweetService` to `self.db`

---

## Definition of Done
- [ ] `uv run pytest` passes 100% (0 failures)
- [ ] `src/tweeter/main.py` runs without errors (`uv run python -m tweeter.main`)
- [ ] Changes committed and pushed to your branch
- [ ] Pull request master <- {YOUR_BRANCH_NAME} created
