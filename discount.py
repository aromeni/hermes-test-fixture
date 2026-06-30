def apply_discount(price: float, percent_off: float) -> float:
    """Apply a percentage discount to a price.

    percent_off is a whole number, e.g. 20 means 20% off.
    """
    # BUG: percent_off should be divided by 100 before multiplying
    return price - price * percent_off
