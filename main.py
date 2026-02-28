import os
import re


def new_name(filename):
    name, ext = os.path.splitext(filename)

    # Заменить _ и . на пробелы
    name = name.replace("_", " ").replace(".", " ")

    # Убрать множественные пробелы
    name = re.sub(r" {2,}", " ", name).strip()

    # Убрать нумерацию в начале: "01 ", "01.", "1.", "1 -", "02 - " и т.д.
    name = re.sub(r"^\d+[\s._-]+", "", name).strip()

    # Найти год формата (19xx)/(20xx) или просто 19xx/20xx
    m = re.search(r"\(?(19|20)\d{2}\)?", name)
    if m:
        year = re.search(r"(19|20)\d{2}", m.group()).group()
        name = name[: m.start()].strip() + " (" + year + ")" + ext
    else:
        name = name + ext

    # Убрать лишние пробелы/тире перед скобкой с годом
    name = re.sub(r"[\s_-]+\(", " (", name)

    return name.strip()


def main():
    root_dir = input("Введите путь до папки: ").strip()

    if not os.path.isdir(root_dir):
        print("Ошибка: папка не найдена!")
        return

    count = 0
    for dirpath, dirnames, filenames in os.walk(root_dir, topdown=False):
        for filename in filenames:
            renamed = new_name(filename)
            if renamed != filename:
                old_path = os.path.join(dirpath, filename)
                new_path = os.path.join(dirpath, renamed)
                if os.path.exists(new_path):
                    print(f"SKIP (exists): {old_path} → {renamed}")
                    continue
                print(f"RENAME: {filename} → {renamed}")
                os.rename(old_path, new_path)
                count += 1

    print(f"\nГотово! Переименовано файлов: {count}")


if __name__ == "__main__":
    main()
