def print_numbers(n):
    print("Numbers from 1 to", n)

    for number in range(1, n + 1):
        print(number)


def calculate_sum(n):
    total = 0

    for number in range(1, n + 1):
        total += number

    return total


def main():
    assert calculate_sum(5) == 15
    assert calculate_sum(3) == 6

    print_numbers(5)
    print("Sum:", calculate_sum(5))
    print("Bug 4 tests passed!")


main()