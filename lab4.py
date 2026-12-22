import random


def sum_odd_positions(numbers):
    """Сумма элементов на нечётных местах."""
    total = 0.0
    for i in range(0, len(numbers), 2):
        total += numbers[i]
    return total


def sum_between_negative(numbers):
    """Сумма элементов между первым и последним отрицательными."""
    first = -1
    last = -1

    for i in range(len(numbers)):
        if numbers[i] < 0:
            if first == -1:
                first = i
            last = i

    if first == -1 or first == last:
        return 0.0

    total = 0.0
    for i in range(first + 1, last):
        total += numbers[i]
    return total


def compress_array(numbers):
    """Удаляет элементы с модулем <= 1, сохраняя порядок остальных."""
    result = []
    for value in numbers:
        if abs(value) > 1:
            result.append(value)

    while len(result) < len(numbers):
        result.append(0.0)
    return result


def main():
    n = int(input("Введите количество элементов (2..30): "))
    if not 2 <= n <= 30:
        print("Ошибка: количество элементов должно быть от 2 до 30.")
        return

    numbers = [round(random.uniform(-5.0, 5.0), 2) for _ in range(n)]

    print("Исходный массив:")
    print(numbers)

    odd_sum = sum_odd_positions(numbers)
    between_sum = sum_between_negative(numbers)
    compressed = compress_array(numbers)

    print("Сумма элементов на нечётных местах:", round(odd_sum, 3))
    print("Сумма между первым и последним отрицательными:",
          round(between_sum, 3))
    print("Массив после сжатия:")
    print(compressed)


if __name__ == "__main__":
    main()
