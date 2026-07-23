"""
Модуль рекурсивного обчислення та візуалізації фракталу Сніжинка Коха за допомогою Turtle.
"""

import turtle
from typing import Optional


def _draw_segment(
    t: turtle.Turtle,
    order: int,
    size: float,
    counter: list[int],
    update_interval: int,
    window: turtle._Screen,
) -> None:
    """
    Рекурсивно малює один сегмент сніжинки Коха та періодично оновлює екран для анімації малювання.

    :param t: Екземпляр черепахи Turtle
    :param order: Порядок (рівень) рекурсії (int >= 0)
    :param size: Довжина відрізка в пікселях
    :param counter: Лічильник промальованих сегментів [count]
    :param update_interval: Кількість кроків між оновленнями екрана
    :param window: Вікно turtle.Screen
    """
    if order == 0:
        t.forward(size)
        counter[0] += 1
        if counter[0] % update_interval == 0:
            window.update()
    else:
        segment: float = size / 3.0
        for angle in [60, -120, 60, 0]:
            _draw_segment(t, order - 1, segment, counter, update_interval, window)
            t.left(angle)


def draw_koch_snowflake(
    order: int,
    size: float = 300.0,
    title: Optional[str] = None,
    line_color: str = "#1E88E5",
    fill_color: str = "#E3F2FD",
) -> None:
    """
    Ініціалізує графічне вікно Turtle та будує сніжинку Коха з анімацією процесу побудови.

    :param order: Рівень рекурсії
    :param size: Довжина сторони початкового рівностороннього трикутника
    :param title: Заголовок вікна
    :param line_color: Колір лінії
    :param fill_color: Колір заливки
    """
    window: turtle._Screen = turtle.Screen()
    window.setup(width=800, height=800)
    window_title: str = title or f"Фрактал «Сніжинка Коха» (Рівень рекурсії: {order})"
    window.title(window_title)
    window.bgcolor("#F8F9FA")

    # Вимикаємо автоматичне перемалювання, щоб регулярно оновлювати вікно вручну без підвисань
    window.tracer(0, 0)

    t: turtle.Turtle = turtle.Turtle()
    t.shape("turtle")
    t.speed(0)
    t.color(line_color, fill_color)
    t.pensize(max(1, 4 - order // 2))

    # Центрування геометрії сніжинки в вікні
    height: float = (3**0.5 / 2.0) * size
    t.penup()
    t.goto(-size / 2.0, -height / 3.0)
    t.pendown()

    # Розраховуємо загальну кількість сегментів (3 * 4^order)
    total_segments: int = 3 * (4**order)
    # Оновлюємо екран ~120 разів за весь процес малювання, щоб було видно рух і малювання в реальному часі
    update_interval: int = max(1, total_segments // 120)

    counter: list[int] = [0]

    t.begin_fill()
    for _ in range(3):
        _draw_segment(t, order, size, counter, update_interval, window)
        t.right(120)
    t.end_fill()

    # Остаточне оновлення екрану та ховаємо черепаху по завершенню
    window.update()
    t.hideturtle()

    print(f"\n[УСПІХ] Побудову сніжинки Коха (рівень {order}) завершено!")
    print("Закрийте вікно Turtle або клацніть по ньому для виходу.")

    window.exitonclick()
