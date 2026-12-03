import pytest
from tweeter.service.exceptions import (
    # InvalidUsername, TODO: Add this exception in exceptions.py
    UserAlreadyExists,
    UserNotFound,
)


def test_create_user(user_service):
    user = user_service.create_user("alice")

    assert user.id is not None
    assert user.username == "alice"


def test_get_user(user_service):
    created = user_service.create_user("alice")
    fetched = user_service.get_user(created.id)

    assert fetched == created


def test_get_nonexistent_user_raises(user_service):
    with pytest.raises(UserNotFound):
        user_service.get_user(999)


def test_find_user_returns_user_when_exists(user_service):
    created = user_service.create_user("alice")
    found = user_service.find_user("alice")

    assert found == created


def test_find_user_returns_none_when_missing(user_service):
    assert user_service.find_user("nonexistent") is None


def test_create_duplicate_username_raises(user_service):
    user_service.create_user("alice")

    with pytest.raises(UserAlreadyExists):
        user_service.create_user("alice")


@pytest.mark.parametrize(
    "bad_username",
    [
        "",  # empty
        "   ",  # whitespace only
        "ab",  # too short (< 3 chars)
        "a" * 21,  # too long (> 20 chars)
        "alice!",  # invalid special character
        "alice smith",  # spaces not allowed
    ],
)
def test_create_user_invalid_username_raises(user_service, bad_username):
    # TODO: uncomment this test after implementing InvalidUsername exception
    pass
    # with pytest.raises(InvalidUsername):
    #     user_service.create_user(bad_username)
