import math
import random
import turtle


def inside_figure(x, y, radius):
    upper_semicircle = (y >= 0 and x * x + y * y <= radius * radius)
    lower_triangle = (-radius <= x <= 0 and
                      -radius <= y <= 0 and y <= x)
    return upper_semicircle or lower_triangle


def main():
    radius = float(input("Введите радиус R (больше 0): "))
    trials = int(input("Введите количество испытаний (1..10000): "))

    if radius <= 0 or not 1 <= trials <= 10000:
        print("Ошибка: R должен быть положительным, испытаний от 1 до 10000.")
        return

    screen = turtle.Screen()
    screen.setup(width=900, height=750)
    limit = radius * 1.25
    screen.setworldcoordinates(-limit, -limit, limit, limit)
    screen.title("Лабораторная работа №7. Задание 2, вариант 4")

    pen = turtle.Turtle(visible=False)
    pen.speed(0)
    screen.tracer(0, 0)

    # Оси координат
    pen.color("black")
    pen.pensize(2)
    pen.penup()
    pen.goto(-limit, 0)
    pen.pendown()
    pen.goto(limit, 0)
    pen.penup()
    pen.goto(0, -limit)
    pen.pendown()
    pen.goto(0, limit)
    pen.penup()

    # Метод Монте-Карло: точки равномерно распределяются по квадрату.
    inside_count = 0
    for i in range(trials):
        x = random.uniform(-radius, radius)
        y = random.uniform(-radius, radius)
        if inside_figure(x, y, radius):
            inside_count += 1
            pen.color("blue")
        else:
            pen.color("lightgray")
        pen.goto(x, y)
        pen.dot(3)

        if i % 250 == 0:
            screen.update()

    screen.update()

    # Контур верхней полуокружности
    pen.color("red")
    pen.pensize(3)
    pen.penup()
    pen.goto(-radius, 0)
    pen.pendown()
    for i in range(201):
        x = -radius + 2 * radius * i / 200
        y = math.sqrt(max(0.0, radius * radius - x * x))
        pen.goto(x, y)

    # Контур треугольника с вершинами (-R,-R), (0,-R), (0,0)
    pen.penup()
    pen.goto(-radius, -radius)
    pen.pendown()
    pen.goto(0, -radius)
    pen.goto(0, 0)
    pen.goto(-radius, -radius)
    pen.penup()

    estimated_area = (inside_count / trials) * (4 * radius * radius)
    real_area = (math.pi + 1) * radius * radius / 2
    error_percent = abs(estimated_area - real_area) / real_area * 100

    pen.goto(-radius, limit * 0.88)
    pen.color("black")
    pen.write(f"Испытаний: {trials}; оценка площади: {estimated_area:.3f}",
              font=("Arial", 11, "bold"))
    pen.goto(-radius, limit * 0.78)
    pen.write(f"Реальная площадь: {real_area:.3f}; ошибка: "
              f"{error_percent:.2f}%",
              font=("Arial", 11, "bold"))

    screen.mainloop()


if __name__ == "__main__":
    main()
