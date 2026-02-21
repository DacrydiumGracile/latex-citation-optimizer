#!/usr/bin/env python3

import json
import argparse
import sys
import os
from simulated_annealingNumba import SimulatedAnnealing
from auxiliary_functions import (
    get_current_matrix,
    get_current_generations,
    get_row_f_values,
    visualize_matrix,
)


def parse_arguments():
    parser = argparse.ArgumentParser(
        description="Оптимизация порядка ключей в JSON-данных с использованием имитации отжига."
    )
    parser.add_argument(
        "json_path",
        help="Путь к JSON-файлу с данными (поля columns, generations, rows, row_columns, g_values)",
    )
    parser.add_argument(
        "--plot",
        action="store_true",
        help="Построить графики начального и конечного состояний",
    )
    parser.add_argument("--verbose", "-v", action="store_true", help="Подробный вывод")
    parser.add_argument(
        "--trials", type=int, default=10, help="Количество запусков (по умолчанию 10)"
    )
    parser.add_argument(
        "--max-iter",
        type=int,
        default=1200000,
        help="Максимальное число итераций на запуск (по умолчанию 400000)",
    )
    parser.add_argument(
        "--x-tick-step",
        type=int,
        default=1,
        help="Шаг деления для оси Х для графиков",
    )
    parser.add_argument(
        "--y-tick-step",
        type=int,
        default=1,
        help="Шаг деления для оси Y для графиков",
    )
    parser.add_argument(
        "--temp-init",
        type=float,
        default=100.0,
        help="Начальная температура (по умолчанию 100.0)",
    )
    parser.add_argument(
        "--cooling-rate",
        type=float,
        default=0.99997,
        # default=0.9999,
        help="Коэффициент охлаждения (по умолчанию 0.9999)",
    )
    parser.add_argument(
        "--no-save",
        action="store_true",
        help="Не сохранять результаты в JSON (только вывод)",
    )
    parser.add_argument(
        "--use-initial",
        action="store_true",
        help="Использовать initial_perm из JSON как начальную перестановку",
    )

    return parser.parse_args()


def load_json(json_path):
    """Загружает JSON и проверяет наличие необходимых полей."""
    try:
        with open(json_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        required = ["C", "generations", "rows", "row_columns", "g_values"]
        for field in required:
            if field not in data:
                raise ValueError(f"В JSON отсутствует обязательное поле '{field}'")

    except FileNotFoundError:
        print(f"Ошибка: файл '{json_path}' не найден.")
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"Ошибка при разборе JSON: {e}")
        sys.exit(1)

    return data


def main():
    args = parse_arguments()

    try:
        data = load_json(args.json_path)
    except Exception as e:
        print(f"Ошибка загрузки JSON: {e}", file=sys.stderr)
        sys.exit(1)

    C = data["C"]  # Количество уникальных ключей
    generations = data["generations"]
    rows = data["rows"]
    row_columns = data["row_columns"]
    g_values = data["g_values"]

    # Определение начальной перестановки
    if args.use_initial and "initial_perm" in data and data["initial_perm"]:
        initial_order = data["initial_perm"]
        if args.verbose:
            print(
                f"Используется начальная перестановка из initial_perm: {initial_order}"
            )
    else:
        initial_order = None
        if args.verbose:
            print("Используется случайная начальная перестановка.")

    if args.verbose:
        print(
            f"Загружено: C={C}, поколений={len(set(generations))}, команд={len(rows)}"
        )

    # Создание объекта оптимизации
    sa = SimulatedAnnealing(
        C,
        generations,
        rows,
        row_columns,
        g_values,
        initial_perm=initial_order,
    )

    # Если нужно построить начальный график
    if args.plot:
        if args.verbose:
            print("Построение графика начального состояния...")
        matrix_initial = get_current_matrix(sa)
        gen_initial = get_current_generations(sa, generations)
        row_f_initial = get_row_f_values(sa)
        # Имя файла для начального графика
        base = os.path.splitext(args.json_path)[0]
        initial_plot = base + "_initial.png"
        max_f = visualize_matrix(
            matrix_initial,
            gen_initial,
            (
                "Initial state (the initial permutation is given)"
                if args.use_initial and "initial_perm" in data
                else "Initial state (random order)"
            ),
            row_f_values=row_f_initial,
            filename=initial_plot,
            x_tick_step=args.x_tick_step,
            y_tick_step=args.y_tick_step,
        )
        if args.verbose:
            print(f"Начальный график сохранён в {initial_plot}")

    if args.verbose:
        print(
            f"Запуск оптимизации: {args.trials} запусков, {args.max_iter} итераций каждый"
        )

    # Запуск оптимизации
    best_score, all_results = sa.run_multiple(
        n_trials=args.trials,
        max_iter=args.max_iter,
        temp_init=args.temp_init,
        cooling_rate=args.cooling_rate,
    )

    print(f"Лучший результат: {best_score}")
    if args.verbose:
        print(f"Все результаты: {[score for score, _ in all_results]}")
        print(f"Лучшая перестановка (best_perm): {sa.best_perm}")

    # Сохранение результатов в JSON, если не запрещено
    if not args.no_save:
        # Проверяем, есть ли уже в данных поле best_score
        old_best = data.get("best_score")
        if old_best is not None and old_best <= best_score:
            # Старое значение лучше или равно, не обновляем
            if args.verbose:
                print(
                    f"Текущий best_score в файле ({old_best}) не хуже нового ({best_score}). Файл не обновлён."
                )
        else:
            # Обновляем best_score и best_perm
            data["best_score"] = best_score
            data["best_perm"] = sa.best_perm
            # Если нужно построить конечный график
            if args.plot:
                if args.verbose:
                    print("Построение графика конечного состояния...")
                matrix_final = get_current_matrix(sa)
                gen_final = get_current_generations(sa, generations)
                row_f_final = get_row_f_values(sa)
                base = os.path.splitext(args.json_path)[0]
                final_plot = base + "_optimized.png"
                visualize_matrix(
                    matrix_final,
                    gen_final,
                    "After optimization",
                    row_f_values=row_f_final,
                    filename=final_plot,
                    max_f=max_f,
                    x_tick_step=args.x_tick_step,
                    y_tick_step=args.y_tick_step,
                )
                if args.verbose:
                    print(f"Конечный график сохранён в {final_plot}")

            # Записываем обратно в тот же файл
            with open(args.json_path, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            if args.verbose:
                print(f"Результаты сохранены в {args.json_path}")
            else:
                print(f"best_score обновлён: {best_score}")
    else:
        if args.verbose:
            print("Сохранение отключено флагом --no-save")


if __name__ == "__main__":
    main()
