from buggy_calculator import safe_divide, get_second_element

def test_divide():
    assert safe_divide(10, 2) == 5.0

def test_divide_by_zero():
    try:
        safe_divide(10, 0)
        assert False, "Expected ZeroDivisionError"
    except ZeroDivisionError:
        pass

def test_get_second():
    assert get_second_element([1, 2, 3]) == 2
