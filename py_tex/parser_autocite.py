#!/usr/bin/env python3

import re
import sys, os
import json


def parse_autocite(file_path):
    """
    Читает TeX-файл, извлекает все \autocite{...} и строит структуры данных.
    Возвращает словарь с ключами:
        columns, generations, rows, row_columns, g_values, initial_perm, keys
    """
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()
    except FileNotFoundError:
        print(f"Ошибка: файл '{file_path}' не найден.")
        sys.exit(1)

    # Ищем все \autocite{...} (предполагаем, что внутри нет вложенных фигурных скобок)
    pattern = r"\\autocite\{([^}]*)\}"
    matches = re.findall(pattern, content)

    # Структуры для накопления данных
    key_to_index = {}  # ключ -> глобальный индекс
    ordered_keys = []  # ключи в порядке добавления (по индексу)
    key_gen = []  # поколение для каждого индекса
    rows = []  # номера команд (0..R-1)
    row_columns = []  # для каждой команды список индексов
    initial_perm_dict = {}  # поколение -> список индексов (в порядке появления)

    C = 0
    for row_num, keys_str in enumerate(matches):
        # Разделяем по запятым, удаляем пустые и лишние пробелы
        keys = [k.strip() for k in keys_str.split(",") if k.strip() != ""]
        indices = []
        for key in keys:
            if key not in key_to_index:
                # Новый ключ - присваиваем следующий индекс
                idx = C
                C += 1
                # cpkey = key
                # print(f"C = {C}, key ={int(cpkey.lstrip("A"))}")
                # if f"A{C}" != key:
                #     print(key)
                #     sys.exit(1)
                key_to_index[key] = idx
                ordered_keys.append(key)
                key_gen.append(row_num)  # поколение = номер текущей команды
                # Добавляем индекс в список для данного поколения
                initial_perm_dict.setdefault(row_num, []).append(idx)
                indices.append(idx)
            else:
                indices.append(key_to_index[key])
        rows.append(row_num)
        row_columns.append(indices)

    if C != len(ordered_keys):
        raise ValueError(f"Ошибка при подсчёте C")
    C = len(ordered_keys)  # общее количество уникальных ключей
    generations = key_gen  # уже готово
    # rows уже есть
    # row_columns уже есть
    g_values = [len(str(i + 1)) for i in range(C)]  # количество цифр в числе (i+1)

    # Упорядочиваем поколения по возрастанию номеров
    sorted_generations = sorted(initial_perm_dict.keys())
    initial_perm = [initial_perm_dict[gen] for gen in sorted_generations]

    return {
        "keys": ordered_keys,
        "generations": generations,
        "rows": rows,
        "row_columns": row_columns,
        "g_values": g_values,
        "initial_perm": initial_perm,
        "C": C,
        "best_score": 9999999,
        "best_perm": [],
    }


def save_to_json(data, json_path):
    """Сохраняет данные в JSON-файл."""
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def main():
    if len(sys.argv) < 2:
        print("Использование: python parser_autocite.py <файл.tex> [файл.json]")
        sys.exit(1)

    tex_file = sys.argv[1]
    if len(sys.argv) >= 3:
        json_file = sys.argv[2]
    else:
        # Если json не указан, создаём имя на основе tex-файла
        base, _ = os.path.splitext(tex_file)
        json_file = base + ".json"

    result = parse_autocite(tex_file)
    save_to_json(result, json_file)
    print(f"Данные сохранены в {json_file}")


if __name__ == "__main__":
    main()
