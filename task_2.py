import math
import turtle


def draw_tree(t, length, angle, level):
    """Рекурсивно малює дерево Піфагора."""
    if level == 0:
        return

    t.forward(length)

    pos = t.position()
    heading = t.heading()

    t.left(angle)
    draw_tree(t, length * math.cos(math.radians(angle)), angle, level - 1)

    t.setposition(pos)
    t.setheading(heading)

    t.right(angle)
    draw_tree(t, length * math.sin(math.radians(angle)), angle, level - 1)

    t.setposition(pos)
    t.setheading(heading)


def main():
    try:
        level = int(input("Введіть рівень рекурсії (рекомендовано 5-10): "))
        if level < 1:
            print("Рівень має бути більше 0. Встановлено рівень 5.")
            level = 5
    except ValueError:
        print("Некоректне введення. Встановлено рівень 7.")
        level = 7

    screen = turtle.Screen()
    screen.title(f"Дерево Піфагора — рівень {level}")
    screen.bgcolor("white")
    screen.setup(width=800, height=800)

    t = turtle.Turtle()
    t.speed(0)
    t.color("darkred")
    t.penup()
    t.goto(0, -300)
    t.setheading(90)
    t.pendown()

    draw_tree(t, 120, 45, level)

    t.hideturtle()
    screen.mainloop()


if __name__ == "__main__":
    main()
