from tweeter.database.protocol import DatabaseProtocol
from tweeter.service.domain_models import User


class UserService:
    """Service for creating, retrieving, updating, and deleting users."""

    def __init__(self, db: DatabaseProtocol):
        self.db = db

    def create_user(self, username: str) -> User:
        """Validates the username and creates a new user.

        Args:
            username: Desired unique username (3–20 alphanumeric characters).

        Returns:
            The newly created User domain object.

        Raises:
            InvalidUsername: If username is empty, wrong length, or not alphanumeric.
            UserAlreadyExists: If the username is already taken.
        """
        raise NotImplementedError

    def get_user(self, user_id: int) -> User:
        """Retrieves a user by ID.

        Raises:
            UserNotFound: If no user exists with the given user_id.
        """
        raise NotImplementedError

    def find_user(self, username: str) -> User | None:
        """Finds a user by username, or returns None if not found."""
        raise NotImplementedError
