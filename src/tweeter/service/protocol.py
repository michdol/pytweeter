from typing import Protocol
from tweeter.service.domain_models import User, Tweet


class DatabaseProtocol(Protocol):
    def create_user(self, username: str) -> User:
        """Creates a user with the given username.
        Assigns unique id: int to new users.

        Args:
            username: Unique name of the user.

        Returns:
            Newly created User domain object.

        Raises:
            UserAlreadyExists: If a user with the provided name already exists.
        """
        ...

    def get_user(self, user_id: int) -> User:
        """Retrieves a user by their unique ID.

        Args:
            user_id: Unique identifier of the user.

        Returns:
            The matching User domain object.

        Raises:
            UserNotFound: If no user exists with the given user_id.
        """
        ...

    def find_user(self, username: str) -> User | None:
        """Finds a user by their username.

        Args:
            username: Name of the user to look up.

        Returns:
            The matching User domain object, or None if not found.
        """
        ...

    def create_tweet(self, user_id: int, contents: str) -> Tweet:
        """Creates and persists a new tweet for a user.
        Assigns unique id: int to new tweets.

        Args:
            user_id: Unique identifier of the user authoring the tweet.
            contents: Text body of the tweet.

        Returns:
            Newly created Tweet domain object.

        Raises:
            UserNotFound: If no user exists with the given user_id.
        """
        ...

    def get_tweets_by_user(self, user_id: int) -> list[Tweet]:
        """Retrieves all tweets authored by a specific user.

        Args:
            user_id: Unique identifier of the user.

        Returns:
            A list of Tweet domain objects belonging to the user (empty if none).

        Raises:
            UserNotFound: If no user exists with the given user_id.
        """
        ...
