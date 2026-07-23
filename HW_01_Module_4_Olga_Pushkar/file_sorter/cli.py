import argparse
from pathlib import Path


def parse_argv() -> argparse.Namespace:
    """
    Парсить аргументи командного рядка для копіювання та сортування файлів.

    Підтримує як позиційні аргументи, так і прапорці (-s/--source, -o/--output).

    Returns:
        argparse.Namespace: Об'єкт з атрибутами `source` (Path) та `output` (Path).
    """
    parser = argparse.ArgumentParser(
        description="Рекурсивне копіювання та сортування файлів за розширенням."
    )

    parser.add_argument(
        "source_pos",
        nargs="?",
        type=Path,
        default=None,
        help="Шлях до вихідної директорії (позиційний аргумент)",
    )
    parser.add_argument(
        "output_pos",
        nargs="?",
        type=Path,
        default=None,
        help="Шлях до директорії призначення (за замовчуванням: dist)",
    )
    parser.add_argument(
        "-s",
        "--source",
        type=Path,
        default=None,
        help="Шлях до вихідної директорії (прапорець)",
    )
    parser.add_argument(
        "-o",
        "--output",
        "-d",
        "--dest",
        type=Path,
        default=None,
        help="Шлях до директорії призначення (прапорець, за замовчуванням: dist)",
    )

    args = parser.parse_args()

    # Визначаємо джерело
    source: Path | None = args.source or args.source_pos
    if source is None:
        parser.error("Необхідно вказати вихідну директорію (source).")

    # Визначаємо директорію призначення (за замовчуванням 'dist')
    output: Path = args.output or args.output_pos or Path("dist")

    return argparse.Namespace(source=source, output=output)
