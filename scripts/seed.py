import random
from datetime import datetime, timedelta, timezone
from tweeter.database.raw_sql import RawSQLDatabase


def seed(
    db_path: str = "tweeter.db", num_users: int = 100, num_tweets: int = 50_000
) -> None:
    sample_texts = [
        "Just setting up my twttr",
        "Learning raw SQL today!",
        "Indexes make queries fly.",
        "Foreign keys keep data clean.",
        "Debugging in VS Code is nice.",
        "Coffee + Python = productivity.",
    ]

    with RawSQLDatabase(db_path) as db:
        users = [(f"user_{i}",) for i in range(1, num_users + 1)]

        base_time = datetime.now(timezone.utc)
        tweets = [
            (
                random.randint(1, num_users),
                f"{random.choice(sample_texts)} (#{i})",
                (base_time - timedelta(seconds=num_tweets - i)).isoformat(),
            )
            for i in range(1, num_tweets + 1)
        ]

        with db.conn:
            db.conn.executemany(
                "INSERT OR IGNORE INTO users (username) VALUES (?)",
                users,
            )
            db.conn.executemany(
                "INSERT INTO tweets (user_id, contents, created_at) VALUES (?, ?, ?)",
                tweets,
            )

    print(f"Seeded {num_users} users and {num_tweets} tweets into '{db_path}'.")


if __name__ == "__main__":
    seed()
