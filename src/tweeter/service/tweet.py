from tweeter.database.protocol import DatabaseProtocol


class TweetService:
    """
    Service for creating, updating, getting and deleting tweets.
    """

    def __init__(self, db: DatabaseProtocol):
        self.db = db
