import sqlite3

from typing import Self

from tweeter.service.domain_models import User
from tweeter.service.exceptions import (
    UserAlreadyExists,
    InvalidUsername,
    UnexpectedError,
    UserNotFound,
)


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
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT NOT NULL UNIQUE CHECK(length(username) BETWEEN 3 AND 20)
                );
                CREATE TABLE IF NOT EXISTS tweets (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL,
                    contents TEXT NOT NULL CHECK(length(contents) BETWEEN 1 AND 280),
                    created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ', 'now')),
                    FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE
                );
                """
            )

    def close(self) -> None:
        self.conn.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(self, exc_type, exc_val, exc_tb) -> None:
        self.close()

    def create_user(self, username: str) -> User:
        try:
            with self.conn:
                cur = self.conn.cursor()
                user_id = cur.execute(
                    "INSERT INTO users (username) VALUES (?)", (username,)
                ).lastrowid
                return User(id=user_id, username=username)
        except sqlite3.IntegrityError as e:
            msg = ""
            if e.sqlite_errorname == "SQLITE_CONSTRAINT_UNIQUE":
                msg = f"User {username} already exists"
                raise UserAlreadyExists(msg)
            elif e.sqlite_errorname == "SQLITE_CONSTRAINT_CHECK":
                msg = "Username must be between 3 and 20 characters."
                raise InvalidUsername(msg)
            elif e.sqlite_errorname == "SQLITE_CONSTRAINT_NOTNULL":
                raise InvalidUsername(msg)
            else:
                msg = f"Integrity error {e.sqlite_errorname}"
                raise InvalidUsername(msg)
        except sqlite3.Error as e:
            raise UnexpectedError(e)

    def get_user(self, user_id: int) -> User:
        try:
            with self.conn:
                row = (
                    self.conn.cursor()
                    .execute("SELECT id, username FROM users WHERE id = ?", (user_id,))
                    .fetchone()
                )
                if row:
                    return User(row["id"], row["username"])
                else:
                    raise UserNotFound(f"User with id {user_id} was not found")
        except sqlite3.Error as e:
            raise UnexpectedError(e.sqlite_errorname)

    def find_user(self, username: str) -> User | None:
        try:
            with self.conn:
                row = (
                    self.conn.cursor()
                    .execute(
                        "SELECT id, username FROM users WHERE username = ?", (username,)
                    )
                    .fetchone()
                )
                if row:
                    return User(row["id"], row["username"])
                else:
                    return None
        except sqlite3.Error as e:
            raise UnexpectedError(e.sqlite_errorname)
