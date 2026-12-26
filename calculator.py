history = []


def add(a, b):
    result = a + b
    history.append(result)
    return result


def subtract(a, b):
    result = a - b
    history.append(result)
    return result


def multiply(a, b):
    result = a * b
    history.append(result)
    return result


def divide(a, b):
    result = a / b
    history.append(result)
    return result


def average(numbers):
    return sum(numbers) / len(numbers)


def get_history():
    return history


if __name__ == "__main__":
    print(add(1, 2))
    print(divide(10, 2))
    print(average([1, 2, 3]))
    print(get_history())
