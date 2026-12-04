
# Tests turned into a parametrized

import pytest
from profile_validator import is_notified
# 

@pytest.mark.parametrize(
    "user, expected",
    [
        ({"id": 1, "username": "JohnDoe", "settings": {"notifications": True}}, True),
        ({"id": 2, "username": "JaneDoe", "settings": {"notifications": False}}, False),
        ({"id": 3, "username": "SamSmith"}, False),
        ({"id": 4, "username": "AnnLee", "settings": {}}, False),
    ],
    ids=["enabled", "disabled", "missing_setting", "empty_setting"],
)
def test_is_notified(user, expected):
    assert is_notified(user) is expected
