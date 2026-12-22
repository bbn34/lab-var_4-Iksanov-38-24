import math
import turtle


def function(x):
    if x < -8:
        return -3.0
    if x < -3:
        return 3 * x / 5 + 9 / 5
    if x <= 3:
        return -math.sqrt(max(0.0, 9 - x * x))
    if x <= 5:
        return x - 3
    return 3.0


def draw_axes(pen):
    pen.color("black")
    pen.pensize(2)
    pen.penup()
    pen.goto(-10, 0)
    pen.pendown()
    pen.goto(8.5, 0)
    pen.penup()
    pen.goto(0, -4)
    pen.pendown()
    pen.goto(0, 4)
    pen.penup()

    for x in range(-10, 9):
        pen.goto(x, -0.08)
        pen.pendown()
        pen.goto(x, 0.08)
        pen.penup()
    for y in range(-3, 4):
        pen.goto(-0.08, y)
        pen.pendown()
        pen.goto(0.08, y)
        pen.penup()

    pen.goto(8.1, 0.25)
    pen.write("X", font=("Arial", 12, "bold"))
    pen.goto(0.2, 3.6)
    pen.write("Y", font=("Arial", 12, "bold"))


def draw_segment(pen, points, color="blue"):
    pen.color(color)
    pen.pensize(3)
    pen.penup()
    for index, (x, y) in enumerate(points):
        if index == 0:
            pen.goto(x, y)
            pen.pendown()
        else:
            pen.goto(x, y)
    pen.penup()


def main():
    screen = turtle.Screen()
    screen.setup(width=1000, height=700)
    screen.setworldcoordinates(-11, -4.5, 9, 4.5)
    screen.title("Лабораторная работа №7. Задание 1, вариант 2")

    pen = turtle.Turtle(visible=False)
    pen.speed(0)
    draw_axes(pen)

    draw_segment(pen, [(-10, -3), (-8, -3)])
    draw_segment(pen, [(-8 + i * 0.02, function(-8 + i * 0.02))
                       for i in range(251)])
    draw_segment(pen, [(-3 + i * 0.02, function(-3 + i * 0.02))
                       for i in range(301)])
    draw_segment(pen, [(3 + i * 0.02, function(3 + i * 0.02))
                       for i in range(101)])
    draw_segment(pen, [(5, 3), (8, 3)])

    pen.goto(-10.5, 4.0)
    pen.color("black")
    pen.write("График кусочной функции, вариант 2",
              font=("Arial", 14, "bold"))

    screen.mainloop()


if __name__ == "__main__":
    main()
