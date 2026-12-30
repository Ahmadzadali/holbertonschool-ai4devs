def calculate_discount(price, quantity):
    total = price * quantity

    if total >= 100:
        discount = total * 0.10
    else:
        discount = 0

    final_price = total - discount
    return final_price


def main():
    assert calculate_discount(20, 5) == 90
    assert calculate_discount(10, 5) == 50

    print("Bug 2 tests passed!")


main()