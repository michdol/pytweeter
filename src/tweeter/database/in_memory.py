from datetime import datetime
from tweeter.service.domain_models import User, Tweet
from tweeter.service.exceptions import UserAlreadyExists, UserNotFound


class InMemoryDatabase:
    def __init__(self):
        self.users = {}
        self.last_user_id = 0
        self.tweets = {}
        self.last_tweet_id = 0

    def create_user(self, username: str) -> User:
        """Creates a user with the given username.

        Args:
            username: Unique name of the user.

        Returns:
            Newly created User domain object.

        Raises:
            UserAlreadyExists: If a user with the provided name already exists.
        """
        if self.find_user(username):
            raise UserAlreadyExists(f"User {username} already exists")
        self.last_user_id += 1
        user = User(self.last_user_id, username)
        self.users[self.last_user_id] = username
        return user

    def get_user(self, user_id: int) -> User:
        """Retrieves a user by their unique ID.

        Args:
            user_id: Unique identifier of the user.

        Returns:
            The matching User domain object.

        Raises:
            UserNotFound: If no user exists with the given user_id.
        """
        try:
            username = self.users[user_id]
            return User(user_id, username)
        except KeyError:
            raise UserNotFound(f"User with id: {user_id} not found")

    def find_user(self, username: str) -> User | None:
        """Finds a user by their username.

        Args:
            username: Name of the user to look up.

        Returns:
            The matching User domain object, or None if not found.
        """
        for user_id, db_username in self.users.items():
            if username == db_username:
                return User(user_id, db_username)
        return None

    def create_tweet(self, user_id: int, contents: str) -> Tweet:
        """Creates and persists a new tweet for a user.

        Args:
            user_id: Unique identifier of the user authoring the tweet.
            contents: Text body of the tweet.

        Returns:
            Newly created Tweet domain object.

        Raises:
            UserNotFound: If no user exists with the given user_id.
        """
        user = self.get_user(user_id)
        tweet = Tweet(self.last_tweet_id, user.id, contents, datetime.now())
        self.last_tweet_id += 1
        self.tweets[self.last_tweet_id] = tweet
        return tweet

    def get_tweets_by_user(self, user_id: int) -> list[Tweet]:
        """Retrieves all tweets authored by a specific user.

        Args:
            user_id: Unique identifier of the user.

        Returns:
            A list of Tweet domain objects belonging to the user (empty if none).

        Raises:
            UserNotFound: If no user exists with the given user_id.
        """
        user = self.get_user(user_id)
        tweets = []
        for _, tweet in self.tweets.items():
            if tweet.user_id == user.id:
                tweets.append(tweet)
        return tweets
