from datetime import datetime
from dataclasses import dataclass


@dataclass
class User:
    id: int
    username: str


@dataclass
class Tweet:
    id: int
    user_id: int
    contents: str
    created_at: datetime
