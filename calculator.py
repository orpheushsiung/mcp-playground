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
    if b == 0:
        raise ValueError("除數不可為 0")
    result = a / b
    history.append(result)
    return result


def average(numbers):
    if not numbers:
        raise ValueError("無法計算空序列的平均值")
    return sum(numbers) / len(numbers)


def get_history():
    return history


if __name__ == "__main__":
    print(add(1, 2))
    print(divide(10, 2))
    print(average([1, 2, 3]))
    print(get_history())
