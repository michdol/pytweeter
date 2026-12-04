from tweeter.database.protocol import DatabaseProtocol
from tweeter.service.domain_models import Tweet


class TweetService:
    """
    Service for creating, updating, getting and deleting tweets.
    """

    def __init__(self, db: DatabaseProtocol):
        self.db = db

    def create_tweet(self, user_id, contents: str) -> Tweet:
        # VALIDATION
        return self.db.create_tweet(user_id, contents)

    def get_tweets_by_user(self, user_id) -> list[Tweet]:
        return self.db.get_tweets_by_user(user_id)
