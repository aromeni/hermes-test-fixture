from utils import multiply_by_two

def add(a, b):
    # BUG: We mean multiply a by 2 and add b, but we multiply (a - b) by 2
    return multiply_by_two(a - b)
