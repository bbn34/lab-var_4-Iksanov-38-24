from math import sin, cos, tan
from pathlib import Path


def lab1_values(alpha):
    denominator = cos(alpha) - 2 * sin(alpha) * sin(2 * alpha)
    if abs(denominator) < 1e-12 or abs(cos(alpha)) < 1e-12:
        raise ValueError("Недопустимое значение альфа: деление на ноль.")
    z1 = (2 * cos(alpha) * sin(2 * alpha) - sin(alpha)) / denominator
    z2 = tan(alpha) ** 3
    return z1, z2


def process_lab1(input_name="lab1_input.txt",
                 output_name="lab1_output.txt"):
    values = []
    for line in Path(input_name).read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            values.append(float(line))

    with open(output_name, "w", encoding="utf-8") as output:
        output.write("Лабораторная работа №1, вариант 4\n")
        output.write("alpha(rad)\tz1\tz2\n")
        for alpha in values:
            try:
                z1, z2 = lab1_values(alpha)
                output.write(f"{alpha:.6f}\t{z1:.6f}\t{z2:.6f}\n")
            except ValueError as error:
                output.write(f"{alpha:.6f}\tОшибка: {error}\n")


def process_lab4(input_name="lab4_input.txt",
                 output_name="lab4_output.txt"):
    raw = Path(input_name).read_text(encoding="utf-8").split()
    numbers = [float(value) for value in raw]

    if not 2 <= len(numbers) <= 30:
        raise ValueError("В lab4_input.txt должно быть от 2 до 30 чисел.")

    odd_sum = sum(numbers[0::2])

    negative_positions = [i for i, value in enumerate(numbers) if value < 0]
    if len(negative_positions) >= 2:
        first = negative_positions[0]
        last = negative_positions[-1]
        between_sum = sum(numbers[first + 1:last])
    else:
        between_sum = 0.0

    compressed = [value for value in numbers if abs(value) > 1]
    compressed += [0.0] * (len(numbers) - len(compressed))

    with open(output_name, "w", encoding="utf-8") as output:
        output.write("Лабораторная работа №4, вариант 4\n")
        output.write(f"Исходный массив: {numbers}\n")
        output.write(f"Сумма элементов на нечётных местах: {odd_sum:.3f}\n")
        output.write("Сумма между первым и последним отрицательными: "
                     f"{between_sum:.3f}\n")
        output.write(f"Массив после сжатия: {compressed}\n")


def process_lab5(input_name="lab5_input.txt",
                 output_name="lab5_output.txt"):
    raw = Path(input_name).read_text(encoding="utf-8").split()
    values = [int(value) for value in raw]

    if len(values) < 2:
        raise ValueError("В файле должна быть квадратная матрица.")
    n = values[0]
    if n < 1 or len(values) != 1 + n * n:
        raise ValueError("После размера n должно быть ровно n*n чисел.")

    matrix = []
    pos = 1
    for i in range(n):
        matrix.append(values[pos:pos + n])
        pos += n

    product = 1
    found_row = False
    for row in matrix:
        if all(value >= 0 for value in row):
            found_row = True
            for value in row:
                product *= value

    diagonal_sums = []
    for offset in range(-(n - 1), n):
        total = 0
        for i in range(n):
            j = i + offset
            if 0 <= j < n:
                total += matrix[i][j]
        diagonal_sums.append((offset, total))

    maximum_sum = max(value for offset, value in diagonal_sums)

    with open(output_name, "w", encoding="utf-8") as output:
        output.write("Лабораторная работа №5, вариант 4\n")
        output.write("Исходная матрица:\n")
        for row in matrix:
            output.write(" ".join(map(str, row)) + "\n")
        if found_row:
            output.write(f"Произведение элементов строк без отрицательных: "
                         f"{product}\n")
        else:
            output.write("Строк без отрицательных элементов нет.\n")
        output.write(f"Суммы диагоналей: {diagonal_sums}\n")
        output.write(f"Максимальная сумма диагонали: {maximum_sum}\n")


def main():
    process_lab1()
    process_lab4()
    process_lab5()
    print("Готово. Результаты записаны в файлы lab1_output.txt, "
          "lab4_output.txt и lab5_output.txt.")


if __name__ == "__main__":
    main()
