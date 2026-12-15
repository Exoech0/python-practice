"""Журнал оцінок."""
from src.records import parse_record, show_records
from src.storage import load, save


def main():
    """Запустити журнал і зберігати кожне додавання."""
    try:
        records = load()
    except (OSError, ValueError) as error:
        print("Не вдалося прочитати records.json:", error)
        print("Виправте файл і повторіть запуск. Початкові дані збережено.")
        return
    while True:
        print("\n1. Додати оцінку\n2. Показати журнал\n0. Вийти")
        try:
            choice = input("Ваш вибір: ").strip()
            if choice == "0":
                break
            if choice == "1":
                record = parse_record(input("Дисципліна: "), input("Оцінка: "))
                save(records + [record])
                records.append(record)
                print("Оцінку збережено.")
            elif choice == "2":
                show_records(records)
            else:
                print("Оберіть 0, 1 або 2.")
        except (ValueError, OSError) as error:
            print("Помилка:", error)
        except EOFError:
            break


if __name__ == "__main__":
    main()
