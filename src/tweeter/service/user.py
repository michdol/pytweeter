from tweeter.database.protocol import DatabaseProtocol
from tweeter.service.domain_models import User
from tweeter.service.exceptions import InvalidUsername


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

        self._validate_username(username)
        return self.db.create_user(username)

    _VALIDATORS = [
        lambda s: s.isalpha(),
        lambda s: 3 <= len(s) <= 20,
        lambda s: " " not in s,
    ]

    @staticmethod
    def _validate_username(username: str):
        for validator in UserService._VALIDATORS:
            if not validator(username):
                raise InvalidUsername("Username is invalid")

    def get_user(self, user_id: int) -> User:
        """Retrieves a user by ID.

        Raises:
            UserNotFound: If no user exists with the given user_id.
        """
        return self.db.get_user(user_id)

    def find_user(self, username: str) -> User | None:
        """Finds a user by username, or returns None if not found."""
        return self.db.find_user(username)
