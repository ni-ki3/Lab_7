import locale
import os
import sys
from datetime import datetime


def show_help():
    script_name = os.path.basename(sys.argv[0])

    print(f"""ОПИС: аналіз папки та всіх її підпапок.
Програма підраховує кількість підпапок, файлів
та їхній сумарний розмір.

Використання: python {script_name} <шлях_до_папки>
Довідка: --help, /?, -h

Приклади:
python {script_name} .
python {script_name} --help""")


def main():
    # Крок 1. Аргументи командного рядка
    help_flags = ("--help", "/?", "-h")

    if len(sys.argv) < 2 or sys.argv[1] in help_flags:
        show_help()
        sys.exit(0)

    dir_path = sys.argv[1]

    # Крок 2. Перевірка існування папки
    if not os.path.exists(dir_path) or not os.path.isdir(dir_path):
        print(f"Помилка: папку '{dir_path}' не знайдено!",
              file=sys.stderr)
        sys.exit(1)

    # Крок 3. Варіант А — загальна статистика
    total_folders = 0
    total_files = 0
    total_size = 0

    for root, dirs, files in os.walk(dir_path):
        total_folders += len(dirs)
        total_files += len(files)

        for file_name in files:
            full_path = os.path.join(root, file_name)
            total_size += os.path.getsize(full_path)

    # Крок 4. Дата та форматування результатів
    locale.setlocale(locale.LC_ALL, "")

    report_date = datetime.now().strftime("%d.%m.%Y %H:%M")

    formatted_size = locale.format_string(
        "%d", total_size, grouping=True
    )

    separator = locale.localeconv()["thousands_sep"]

    if separator:
        formatted_size = formatted_size.replace(separator, " ")

    if formatted_size == str(total_size):
        formatted_size = f"{total_size:,}".replace(",", " ")

    print("=" * 50)
    print("Статистика каталогу:", os.path.abspath(dir_path))
    print("Дата звіту:", report_date)
    print("=" * 50)
    print("Кількість підпапок:", total_folders)
    print("Кількість файлів:", total_files)
    print("Загальний розмір:", formatted_size, "байт")


if __name__ == "__main__":
    main()