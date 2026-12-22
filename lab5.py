import random


def create_matrix(rows, cols):
    """Создаёт целочисленную матрицу со значениями от -10 до 10."""
    matrix = []
    for i in range(rows):
        row = []
        for j in range(cols):
            row.append(random.randint(-10, 10))
        matrix.append(row)
    return matrix


def product_nonnegative_rows(matrix):
    """Перемножает элементы строк, в которых нет отрицательных чисел."""
    product = 1
    found = False

    for row in matrix:
        has_negative = False
        for value in row:
            if value < 0:
                has_negative = True
                break

        if not has_negative:
            found = True
            for value in row:
                product *= value

    if not found:
        return None
    return product


def parallel_diagonal_sums(matrix):
    """Возвращает суммы всех диагоналей, параллельных главной."""
    n = len(matrix)
    result = []

    # offset = столбец - строка
    for offset in range(-(n - 1), n):
        total = 0
        for i in range(n):
            j = i + offset
            if 0 <= j < n:
                total += matrix[i][j]
        result.append((offset, total))

    return result


def print_matrix(matrix):
    for row in matrix:
        print(" ".join("{:4d}".format(value) for value in row))


def main():
    n = int(input("Введите порядок квадратной матрицы (2..10): "))
    if not 2 <= n <= 10:
        print("Ошибка: размер матрицы должен быть от 2 до 10.")
        return

    matrix = create_matrix(n, n)

    print("Исходная матрица:")
    print_matrix(matrix)

    product = product_nonnegative_rows(matrix)
    diagonal_sums = parallel_diagonal_sums(matrix)
    maximum_sum = diagonal_sums[0][1]
    for offset, value in diagonal_sums:
        if value > maximum_sum:
            maximum_sum = value

    if product is None:
        print("Строк без отрицательных элементов нет.")
    else:
        print("Произведение элементов подходящих строк:", product)

    print("Суммы диагоналей (смещение, сумма):")
    print(diagonal_sums)
    print("Максимум среди сумм диагоналей:", maximum_sum)


if __name__ == "__main__":
    main()
