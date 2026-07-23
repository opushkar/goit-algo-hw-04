import shutil
from pathlib import Path


def recursive_copy(source: Path, destination: Path) -> None:
    """
    Рекурсивно перебирає директорію source, копіює всі файли до destination
    та сортує їх у піддиректорії на основі розширення файлу.

    Args:
        source (Path): Шлях до вихідної директорії.
        destination (Path): Шлях до директорії призначення.
    """
    if not source.exists():
        print(f"Помилка: Вихідна директорія '{source}' не існує.")
        return

    if not source.is_dir():
        print(f"Помилка: Шлях '{source}' не є директорією.")
        return

    try:
        entries = list(source.iterdir())
    except PermissionError:
        print(f"Помилка доступу: Немає прав на читання директорії '{source}'.")
        return
    except OSError as err:
        print(f"Помилка читання директорії '{source}': {err}")
        return

    for item in entries:
        try:
            if item.is_dir():
                # Рекурсивний виклик для піддиректорії
                recursive_copy(item, destination)
            elif item.is_file():
                # Визначаємо розширення файлу (без крапки), або 'no_extension' якщо немає
                ext = item.suffix.lstrip(".").lower()
                if not ext:
                    ext = "no_extension"

                target_dir = destination / ext

                # Створюємо піддиректорію, якщо вона не існує
                target_dir.mkdir(parents=True, exist_ok=True)

                # Копіюємо файл у відповідну піддиректорію
                target_file = target_dir / item.name
                shutil.copy2(item, target_file)
                print(f"Скопійовано: {item} -> {target_file}")
        except PermissionError:
            print(f"Помилка доступу при обробці елемента '{item}'.")
        except OSError as err:
            print(f"Помилка при копіюванні '{item}': {err}")
