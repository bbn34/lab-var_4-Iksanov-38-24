import math
import turtle


EPSILON = 1e-3


def taylor_ln1p(x, epsilon=EPSILON):
    """Вычисляет ln(1+x) по ряду Тейлора с заданной точностью."""
    if not -1 < x <= 1:
        raise ValueError("Для варианта 4 требуется -1 < x <= 1.")

    total = 0.0
    n = 0
    while n < 100000:
        term = ((-1) ** n) * (x ** (n + 1)) / (n + 1)
        total += term
        if abs(term) < epsilon:
            break
        n += 1
    return total


def main():
    x_min = -0.9
    x_max = 1.0
    points = 500

    screen = turtle.Screen()
    screen.setup(width=1000, height=700)
    screen.setworldcoordinates(-1.1, -3.5, 1.2, 1.2)
    screen.title("Лабораторная работа №7. Задание 3, вариант 4")

    pen = turtle.Turtle(visible=False)
    pen.speed(0)

    # Координатные оси
    pen.color("black")
    pen.pensize(2)
    pen.penup()
    pen.goto(-1.05, 0)
    pen.pendown()
    pen.goto(1.1, 0)
    pen.penup()
    pen.goto(0, -3.3)
    pen.pendown()
    pen.goto(0, 1.0)
    pen.penup()
    pen.goto(1.02, 0.12)
    pen.write("X", font=("Arial", 12, "bold"))
    pen.goto(0.05, 0.92)
    pen.write("Y", font=("Arial", 12, "bold"))

    # График суммы ряда
    pen.color("blue")
    pen.pensize(3)
    for i in range(points + 1):
        x = x_min + (x_max - x_min) * i / points
        y = taylor_ln1p(x)
        if i == 0:
            pen.penup()
            pen.goto(x, y)
            pen.pendown()
        else:
            pen.goto(x, y)

    pen.penup()
    pen.goto(-1.02, 1.02)
    pen.color("black")
    pen.write("ln(1+x) по ряду Тейлора, точность 0.001",
              font=("Arial", 14, "bold"))

    screen.mainloop()


if __name__ == "__main__":
    main()
