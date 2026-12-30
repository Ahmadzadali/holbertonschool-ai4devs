def calculate_total(prices):
    total = 0

    for number in prices:
        total += number

    return total


def calculate_average(prices):
    total = calculate_total(prices)
    return total / len(prices)


def main():
    prices = [10, 20, 30, 40]

    assert calculate_total(prices) == 100
    assert calculate_average(prices) == 25

    print("Bug 1 tests passed!")


main()