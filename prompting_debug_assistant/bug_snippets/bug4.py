def print_numbers(n):
    print("Numbers from 1 to", n)

    for number in range(1, n):
        print(number)


def calculate_sum(n):
    total = 0

    for number in range(1, n):
        total += number

    return total


def main():
    print_numbers(5)

    result = calculate_sum(5)
    print("Sum:", result)


main()