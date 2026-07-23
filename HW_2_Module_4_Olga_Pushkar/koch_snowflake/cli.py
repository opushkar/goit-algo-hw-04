"""
Модуль обробки аргументів командного рядка та інтерактивного введення користувача.
"""

import sys
import argparse
from typing import Optional


def parse_cli_args() -> Optional[int]:
    """
    Парсить аргументи командного рядка для визначення рівня рекурсії.

    :return: Рівень рекурсії або None, якщо аргументи не було передано
    """
    parser = argparse.ArgumentParser(
        description="Побудова фракталу «Сніжинка Коха» за допомогою рекурсії."
    )
    parser.add_argument(
        "order_pos",
        nargs="?",
        type=int,
        default=None,
        help="Рівень рекурсії (ціле число >= 0)"
    )
    parser.add_argument(
        "-o", "--order",
        type=int,
        default=None,
        help="Рівень рекурсії (ціле число >= 0)"
    )

    args, _ = parser.parse_known_args()

    order: Optional[int] = args.order if args.order is not None else args.order_pos
    if order is not None:
        if order < 0:
            print("[ПОМИЛКА] Рівень рекурсії не може бути від'ємним.")
            sys.exit(1)
        return order
    return None


def get_recursion_order() -> int:
    """
    Отримує рівень рекурсії з CLI або через інтерактивний запит користувача.

    :return: Валідне ціле число >= 0
    """
    order: Optional[int] = parse_cli_args()
    if order is not None:
        return order

    print("=" * 60)
    print("  Побудова фракталу «Сніжинка Коха» (Koch Snowflake)")
    print("=" * 60)

    while True:
        try:
            user_input: str = input("Введіть рівень рекурсії (ціле число >= 0, рекомендується 0-6): ").strip()
            val: int = int(user_input)
            if val < 0:
                print("⚠️  Рівень рекурсії не може бути від'ємним. Спробуйте ще раз.\n")
                continue
            if val > 7:
                print("⚠️  Увага: високі рівні (> 7) можуть потребувати значного часу для побудови.")
            return val
        except ValueError:
            print("⚠️  Будь ласка, введіть коректне ціле число (наприклад, 3).\n")
        except (KeyboardInterrupt, EOFError):
            print("\n[ІНФО] Завершення роботи користувачем.")
            sys.exit(0)
