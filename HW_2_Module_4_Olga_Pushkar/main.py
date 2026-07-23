"""
Головна точка входу для запуску візуалізації сніжинки Коха.
"""

import sys
import turtle
from koch_snowflake import draw_koch_snowflake, get_recursion_order


def main() -> None:
    """
    Головна функція програми.
    """
    order: int = get_recursion_order()
    try:
        draw_koch_snowflake(order=order)
    except turtle.Terminator:
        print("[ІНФО] Вікно Turtle було закрито.")
    except Exception as e:
        print(f"[ПОМИЛКА] Виникла помилка під час побудови: {e}", file=sys.stderr)


if __name__ == "__main__":
    main()
