from discount import apply_discount

def test_20_percent_off():
    # $100 item with 20% off should cost $80
    assert apply_discount(100, 20) == 80

def test_no_discount():
    assert apply_discount(50, 0) == 50
