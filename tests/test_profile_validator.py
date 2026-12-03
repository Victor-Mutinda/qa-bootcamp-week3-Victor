from profile_validator import is_notified
import pytest

def test_user_with_notifications_enabled():
    user = {"settings": {"notifications": True}}
    assert is_notified(user) is True


def test_user_without_settings():
    user = {}
    assert is_notified(user) is False


def test_user_without_notifications():
    user = {"settings": {}}
    assert is_notified(user) is False


def test_user_with_notifications_disabled():
    user = {"settings": {"notifications": False}}
    assert is_notified(user) is False

# 
@pytest.mark.parametrize("user, expected", [
    ({"settings": {"notifications": True}}, True),
    ({}, False),
    ({"settings": {}}, False),
    ({"settings": {"notifications": False}}, False)
])

def test_is_notified(user, expected):
    assert is_notified(user) == expected
