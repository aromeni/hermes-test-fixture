def is_strong_password(password: str) -> bool:
    """A password is strong only if it is at least 8 characters
    AND contains both a letter and a digit.
    """
    has_letter = any(c.isalpha() for c in password)
    has_digit = any(c.isdigit() for c in password)
    # BUG: uses `or` instead of `and`, so short passwords with both
    # a letter and a digit are wrongly accepted as strong
    return len(password) >= 8 or (has_letter and has_digit)
