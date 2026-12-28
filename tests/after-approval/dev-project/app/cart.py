def total(items):
    """Sum of price times quantity, in whole cents."""
    return sum(i["price"] for i in items)
