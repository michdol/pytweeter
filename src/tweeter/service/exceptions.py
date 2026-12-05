class TweeterError(Exception):
    """Base exception for all Tweeter domain errors."""


class UnexpectedError(Exception):
    """Raised when unxepected error occured, should be handled by caller."""


class UserAlreadyExists(TweeterError):
    """Raised when attempting to create a user with a taken username."""


class UserNotFound(TweeterError):
    """Raised when a user cannot be found."""


class InvalidUsername(TweeterError):
    """Raised when creating a user with invalid username."""
