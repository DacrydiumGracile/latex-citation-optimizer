import re
import sys
import json


def parse_autocite_keys(text):
    """Возвращает список всех ключей в порядке появления и словарь key->index."""
    pattern = r"\\autocite\{([^}]*)\}"
    matches = re.findall(pattern, text)
    key_to_index = {}
    ordered_keys = []
    for m in matches:
        keys = [k.strip() for k in m.split(",") if k.strip()]
        for k in keys:
            if k not in key_to_index:
                key_to_index[k] = len(ordered_keys)
                ordered_keys.append(k)
    return key_to_index, ordered_keys


def main():
    if len(sys.argv) < 3:
        print("Использование: python script.py <input.tex> <data.json> [output.tex]")
        sys.exit(1)
    input_file = sys.argv[1]
    json_file = sys.argv[2]
    output_file = sys.argv[3] if len(sys.argv) > 3 else None

    # Чтение TeX-файла
    with open(input_file, "r", encoding="utf-8") as f:
        tex = f.read()

    # Построение отображения ключей в исходные индексы
    key_to_index, ordered_keys = parse_autocite_keys(tex)
    num_keys = len(ordered_keys)

    # Чтение JSON
    with open(json_file, "r", encoding="utf-8") as f:
        data = json.load(f)

    if "best_perm" not in data:
        print("Ошибка: в JSON отсутствует поле 'best_perm'")
        sys.exit(1)

    best_perm = data["best_perm"]

    # Проверка структуры best_perm
    if not isinstance(best_perm, list) or not all(
        isinstance(gen, list) for gen in best_perm
    ):
        print("Ошибка: best_perm должен быть списком списков.")
        sys.exit(1)

    # Построение плоского порядка
    flat_order = []
    for gen in best_perm:
        flat_order.extend(gen)

    if len(flat_order) != num_keys:
        print(
            f"Ошибка: длина best_perm ({len(flat_order)}) не совпадает с количеством ключей ({num_keys})"
        )
        sys.exit(1)

    # Проверка, что все индексы от 0 до num_keys-1 присутствуют ровно один раз
    if set(flat_order) != set(range(num_keys)):
        print("Ошибка: best_perm должен содержать все индексы от 0 до", num_keys - 1)
        sys.exit(1)

    # Словарь нового ранга для каждого старого индекса
    new_rank = {idx: pos for pos, idx in enumerate(flat_order)}

    # Функция замены для каждого \autocite{...}
    def repl(match):
        inside = match.group(1)
        keys = [k.strip() for k in inside.split(",") if k.strip()]
        try:
            sorted_keys = sorted(keys, key=lambda k: new_rank[key_to_index[k]])
        except KeyError as e:
            print(f"Ошибка: ключ {e} не найден в исходном списке ключей.")
            sys.exit(1)
        new_inside = ", ".join(sorted_keys)
        return r"\autocite{" + new_inside + "}"

    # Выполнение замены
    pattern = r"\\autocite\{([^}]*)\}"
    new_tex = re.sub(pattern, repl, tex)

    # Запись результата
    if output_file:
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(new_tex)
        print(f"Файл сохранён как {output_file}")
    else:
        print(new_tex)


if __name__ == "__main__":
    main()
