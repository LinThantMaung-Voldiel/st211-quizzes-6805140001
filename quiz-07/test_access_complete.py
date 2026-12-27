
from access import check_access


def test_admin_active():
    assert check_access("admin", True) == "granted"


def test_admin_inactive():
    assert check_access("admin", False) == "denied"


def test_user_active():
    assert check_access("user", True) == "denied"


def test_user_inactive():
    assert check_access("user", False) == "denied"
