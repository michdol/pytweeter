# [TW-102] Raw SQL & Relational Databases (`sqlite3`)

**Status:** To Do

## What & Why
Right now, `InMemoryDatabase` stores data in Python dictionaries—when the program stops, everything vanishes.  
In this task, you will build `RawSQLDatabase` using SQLite so data persists safely on disk with database-enforced rules—**without changing a single line of `UserService` or `TweetService`.**

---

## Run Loop (Keep This Open)
```bash
uv run pytest --db=rawsql -x --tb=short
```
*Fix one red test at a time. When green, verify both backends with `uv run pytest --db=all`.*

---

## Quick Vocabulary
* **Table / Row / Column:** Like a spreadsheet—a **table** (`users`) holds **rows** (each user) with typed **columns** (`id`, `username`).
* **Primary Key (`PRIMARY KEY`):** A unique ID (`1, 2, 3...`) that identifies a single row in a table.
* **Foreign Key (`REFERENCES`):** A column (`tweets.user_id`) pointing to a Primary Key in another table (`users.id`) so tweets can't belong to fake users.
* **Constraint (`UNIQUE`, `NOT NULL`, `CHECK`):** Rules enforced directly by the database to block bad data.
* **Index (`CREATE INDEX`):** A fast lookup structure (like a book's index) so searching by `user_id` doesn't scan every single row.
* **Parameterized Query (`?`):** Safely injecting variables into SQL (`WHERE id = ?`) so user input can never hijack your query (**SQL Injection**).
* **Transaction (`with self.conn:`):** Groups writes so they either all succeed (`COMMIT`) or all undo on error (`ROLLBACK`).

---

## File You Will Touch
* `src/tweeter/database/raw_sql.py` *(Create this file)*

Add any file you feel is needed. <whisper>tests...</whisper>

*(Do NOT touch `src/tweeter/service/`.)*

---

## Checklist

### 1. Connecting & Lifecycle (`src/tweeter/database/raw_sql.py`)
Paste this starter class into `src/tweeter/database/raw_sql.py`:

```python
import sqlite3
from typing import Self


class RawSQLDatabase:
    def __init__(self, db_path: str = ":memory:"):
        self.conn = sqlite3.connect(db_path)
        self.conn.row_factory = sqlite3.Row  # Access columns by name: row["username"]
        self.conn.execute("PRAGMA foreign_keys = ON;")
        self._create_tables()

    def _create_tables(self) -> None:
        with self.conn:
            self.conn.executescript(
                """
                -- TODO: Write your CREATE TABLE SQL statements here!
                """
            )

    def close(self) -> None:
        self.conn.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(self, exc_type, exc_val, exc_tb) -> None:
        self.close()
```

- [ ] Paste the starter class above into `src/tweeter/database/raw_sql.py`

---

### 2. Define Table Schemas (`_create_tables` in `raw_sql.py`)
Inside `_create_tables`, replace the `-- TODO` comment inside `self.conn.executescript(""" ... """)` with SQL to create two tables (**do not add any index yet**).

#### Table 1: `users` (`CREATE TABLE IF NOT EXISTS users (...)`)

| Column Name | SQLite Type | Constraints |
| :--- | :--- | :--- |
| `id` | `INTEGER` | `PRIMARY KEY AUTOINCREMENT` |
| `username` | `TEXT` | `NOT NULL UNIQUE CHECK(length(username) BETWEEN 3 AND 20)` |

#### Table 2: `tweets` (`CREATE TABLE IF NOT EXISTS tweets (...)`)

| Column Name | SQLite Type | Constraints |
| :--- | :--- | :--- |
| `id` | `INTEGER` | `PRIMARY KEY AUTOINCREMENT` |
| `user_id` | `INTEGER` | `NOT NULL REFERENCES users(id)` |
| `contents` | `TEXT` | `NOT NULL CHECK(length(contents) BETWEEN 1 AND 280)` |
| `created_at` | `TEXT` | `NOT NULL` |

- [ ] Create `users` table with the exact columns & constraints above
- [ ] Create `tweets` table with the exact columns & constraints above

---

### 3. Implement `DatabaseProtocol` Queries (`raw_sql.py`)
Write methods on `RawSQLDatabase` using `?` placeholders (never f-strings):
- [ ] `create_user(username: str) -> User` -> `INSERT INTO users ...`, return `User(id=cursor.lastrowid, username=username)`
- [ ] `get_user(user_id: int) -> User` -> `SELECT ... WHERE id = ?`, return `User` or raise `UserNotFound`
- [ ] `find_user(username: str) -> User | None` -> `SELECT ... WHERE username = ?`, return `User` or `None`
- [ ] `create_tweet(user_id: int, contents: str) -> Tweet` -> `INSERT INTO tweets ...` (store `created_at` as ISO string), return `Tweet`
- [ ] `get_tweets_by_user(user_id: int) -> list[Tweet]` -> verify user exists (`self.get_user(user_id)`), then `SELECT ... WHERE user_id = ? ORDER BY id`

---

### 4. Error Translation (`raw_sql.py`)
Wrap `INSERT` queries in `try ... except sqlite3.IntegrityError:`:
- [ ] Duplicate username (`"UNIQUE constraint failed: users.username"` in error) -> raise `UserAlreadyExists`
- [ ] Missing `user_id` (`"FOREIGN KEY constraint failed"` in error) -> raise `UserNotFound`

---

### 5. Performance & Indexes (`EXPLAIN QUERY PLAN`)
Your `get_tweets_by_user` query filters by `WHERE user_id = ?`. Let's create a `tweeter.db` database in VS Code, seed 50,000 tweets, and compare `EXPLAIN QUERY PLAN` **before** and **after** adding an index!

1. **Create the tables in `playground.sql`:**  
   Create a `playground.sql` file in VS Code, paste these queries, right-click -> **Run Query**, and pick/create `tweeter.db`:
   ```sql
   PRAGMA foreign_keys = ON;

   CREATE TABLE IF NOT EXISTS users (
       id INTEGER PRIMARY KEY AUTOINCREMENT,
       username TEXT NOT NULL UNIQUE CHECK(length(username) BETWEEN 3 AND 20)
   );

   CREATE TABLE IF NOT EXISTS tweets (
       id INTEGER PRIMARY KEY AUTOINCREMENT,
       user_id INTEGER NOT NULL REFERENCES users(id),
       contents TEXT NOT NULL CHECK(length(contents) BETWEEN 1 AND 280),
       created_at TEXT NOT NULL
   );
   ```

2. **Seed 50,000 tweets:** Run the seed script in your terminal:
   ```bash
   uv run python scripts/seed.py
   ```

3. **Check query plan BEFORE adding the index:** Run this in `playground.sql` against `tweeter.db`:
   ```sql
   EXPLAIN QUERY PLAN
   SELECT * FROM tweets WHERE user_id = 42;
   ```
   Notice the output says **`SCAN tweets`** — SQLite reads all 50,000 rows from top to bottom!

4. **Create the index & re-check:** Run these two queries in `playground.sql`:
   ```sql
   CREATE INDEX IF NOT EXISTS idx_tweets_user_id ON tweets(user_id);

   EXPLAIN QUERY PLAN
   SELECT * FROM tweets WHERE user_id = 42;
   ```
   Now the output says **`SEARCH tweets USING INDEX idx_tweets_user_id (user_id=?)`** — instant lookup without scanning!

5. **Save it in your Python schema:** Add `CREATE INDEX IF NOT EXISTS idx_tweets_user_id ON tweets(user_id);` into `_create_tables()` in `src/tweeter/database/raw_sql.py` so every new database gets it automatically.

- [ ] Created `users` and `tweets` tables in `tweeter.db` via `playground.sql`
- [ ] Seeded `tweeter.db` with `uv run python scripts/seed.py`
- [ ] Saw `SCAN tweets` before adding the index
- [ ] Saw `SEARCH tweets USING INDEX` after adding the index
- [ ] Added `CREATE INDEX IF NOT EXISTS idx_tweets_user_id ON tweets(user_id);` to `_create_tables()` in `raw_sql.py`

---

## Definition of Done
- [ ] `uv run pytest --db=all` passes 100% (`inmemory` and `rawsql`)
- [ ] Saw `SCAN` -> `SEARCH USING INDEX` with `EXPLAIN QUERY PLAN`
- [ ] Opened `tweeter.db` in VS Code and verified tables & rows
- [ ] Changes committed and pushed to your branch
