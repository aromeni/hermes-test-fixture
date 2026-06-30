from buggy_calculator import safe_divide, get_second_element

def test_divide():
    assert safe_divide(10, 2) == 5.0

def test_divide_by_zero():
    # safe_divide should return None when dividing by zero, not crash
    result = safe_divide(10, 0)
    assert result is None, f"Expected None for division by zero, got {result}"

def test_get_second():
    assert get_second_element([1, 2, 3]) == 2
