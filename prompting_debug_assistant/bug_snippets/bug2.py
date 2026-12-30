def calculate_discount(price, quantity):
    total = price * quantity

    if total >= 100:
        discount = total * 10
    else:
        discount = 0

    final_price = total - discount
    return final_price


def main():
    price = 20
    quantity = 5

    result = calculate_discount(price, quantity)

    print("Final price:", result)


main()