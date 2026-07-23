import sys
from file_sorter import parse_argv, recursive_copy


def main() -> None:
    """
    Головна точка входу в програму.
    Парсить аргументи та запускає рекурсивне копіювання файлів.
    """
    try:
        args = parse_argv()
        print(f"Початок копіювання з '{args.source}' до '{args.output}'...")
        recursive_copy(args.source, args.output)
        print("Копіювання та сортування успішно завершено!")
    except Exception as err:
        print(f"Критична помилка виконання: {err}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
