from auth import is_strong_password

def test_short_password_is_weak():
    # "ab1" is only 3 chars — must NOT count as strong
    assert is_strong_password("ab1") is False

def test_long_mixed_password_is_strong():
    assert is_strong_password("longpassword1") is True
