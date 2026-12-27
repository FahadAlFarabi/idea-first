def total(items):
    """items: list of (price, quantity)"""
    return sum(price * quantity for price, quantity in items)


if __name__ == "__main__":
    print(total([(100, 2), (50, 1)]))
