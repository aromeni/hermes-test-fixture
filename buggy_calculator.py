def safe_divide(a, b):
    # BUG: Forgot to handle the case where b is 0
    return a / b

def get_second_element(items):
    # BUG: Off-by-one error, tries to access index 2 instead of 1
    return items[2]
