def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    return a / b


def average(numbers):
    return sum(numbers) / len(numbers)


if __name__ == "__main__":
    print(add(1, 2))
    print(divide(10, 2))
    print(average([1, 2, 3]))
