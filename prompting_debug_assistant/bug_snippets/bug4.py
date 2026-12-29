def find_maximum(numbers):
    maximum = 0

    for number in numbers:
        if number < maximum:
            maximum = number

    return maximum

print(find_maximum([-5, -2, -9]))
