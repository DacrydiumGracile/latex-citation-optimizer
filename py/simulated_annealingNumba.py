import random
import math
from numba import njit
from auxiliary_functions import *


@njit
def row_value_numba(cols_indices, pos, g, a, b, new_a, new_b):
    """
    cols_indices: массив индексов столбцов в строке (int32)
    pos: массив позиций всех столбцов (int32)
    g: массив значений g для всех позиций (int32)
    a, b: индексы столбцов, для которых используются временные позиции new_a, new_b.
           Если a = -1, то замена не применяется.
    """
    m = len(cols_indices)
    if m == 0:
        return 0

    # Формируем массив позиций для данной строки с учётом временной замены
    p = np.empty(m, dtype=np.int32)
    for i in range(m):
        c = cols_indices[i]
        if c == a:
            p[i] = new_a
        elif c == b:
            p[i] = new_b
        else:
            p[i] = pos[c]

    p.sort()
    total = 0
    n = len(p)
    i = 0
    while i < n:
        j = i
        # Ищем непрерывную группу
        while j + 1 < n and p[j + 1] == p[j] + 1:
            j += 1
        l = p[i]
        r = p[j]
        if i == j:  # одиночный крестик
            if j == n - 1:
                total += g[l]
            else:
                total += g[l] + 1
        else:  # группа из нескольких
            if j == n - 1:
                total += g[l] + 1 + g[r]
            else:
                total += g[l] + 1 + g[r] + 1
        i = j + 1
    return total


class SimulatedAnnealing:
    def __init__(
        self,
        columns_number,
        generations,
        rows,
        row_columns,
        g_values,
        initial_perm=None,
    ):
        """
        columns_number: Количество столбцов
        generations: список номеров поколений для каждого столбца (длина C)
        rows: список индексов строк (0..R-1)
        row_columns: список списков столбцов для каждой строки (длина R)
        g_values: массив g(pos) для всех позиций (длина C), где g(pos) = количество цифр в номере позиции (1..C)
        initial_perm: список списков, где каждый подсписок содержит
         все столбцы соответствующего поколения (порядок внутри может быть любой).
        """
        self.C = columns_number
        self.R = len(rows)
        # Преобразуем g в массив NumPy
        self.g = np.array(g_values, dtype=np.int32)
        # Для каждой строки храним массив столбцов (ускоряет доступ в numba)
        self.row_columns = [np.array(cols, dtype=np.int32) for cols in row_columns]

        # Для каждого столбца множество строк (оставим как есть, используется нечасто)
        self.rows_of = [set() for _ in range(self.C)]
        for i, cols in enumerate(row_columns):
            for c in cols:
                self.rows_of[c].add(i)

        # Группировка по поколениям
        gen_dict = {}
        for col, gen in enumerate(generations):
            gen_dict.setdefault(gen, []).append(col)
        self.gen_list = [gen_dict[g] for g in sorted(gen_dict.keys())]
        self.K = len(self.gen_list)

        # Устанавливаем начальную перестановку
        if initial_perm is not None:
            # Предполагается, что initial_perm -- список списков, где каждый подсписок содержит
            # все столбцы соответствующего поколения (порядок внутри может быть любой).
            # Дополнительно можно проверить, что все столбцы присутствуют и нет дубликатов,
            # но для производительности оставим это на совести пользователя.
            self.current_perm = [list(gen) for gen in initial_perm]  # копируем
        else:
            self.current_perm = [random.sample(gen, len(gen)) for gen in self.gen_list]
        self.pos = np.zeros(self.C, dtype=np.int32)
        self._update_positions()
        # Кэш значений f для всех строк
        self.row_f = [self._row_value(i) for i in range(self.R)]
        self.current_score = sum(self.row_f)
        self.best_score = self.current_score
        self.best_perm = [list(gen) for gen in self.current_perm]

    def _update_positions(self):
        idx = 0
        for gen_perm in self.current_perm:
            for col in gen_perm:
                self.pos[col] = idx
                idx += 1

    def _row_value(self, row_idx, temp_a=-1, temp_b=-1, new_a=0, new_b=0):
        """Обёртка для вызова numba-функции"""
        return row_value_numba(
            self.row_columns[row_idx], self.pos, self.g, temp_a, temp_b, new_a, new_b
        )

    def propose_neighbor(self):
        gen_idx = random.randrange(self.K)
        gen = self.current_perm[gen_idx]
        if len(gen) < 2:
            return None
        i, j = random.sample(range(len(gen)), 2)
        a, b = gen[i], gen[j]
        return (gen_idx, i, j, a, b)

    def delta(self, proposal):
        gen_idx, i, j, a, b = proposal
        affected = self.rows_of[a] | self.rows_of[b]
        delta = 0
        new_a = self.pos[b]
        new_b = self.pos[a]
        for row in affected:
            old_val = self.row_f[row]
            new_val = self._row_value(row, a, b, new_a, new_b)
            delta += new_val - old_val
        return delta

    def apply(self, proposal):
        gen_idx, i, j, a, b = proposal
        gen = self.current_perm[gen_idx]
        # Меняем местами в перестановке
        gen[i], gen[j] = b, a
        # Обновляем позиции
        pa, pb = self.pos[a], self.pos[b]
        self.pos[a] = pb
        self.pos[b] = pa
        # Обновляем кэш для затронутых строк
        affected = self.rows_of[a] | self.rows_of[b]
        for row in affected:
            self.row_f[row] = self._row_value(row)

    def run(
        self, max_iter=100000, temp_init=1.0, cooling_rate=0.999, report_freq=10000
    ):
        temp = temp_init
        current_score = self.current_score
        best_score = self.best_score
        best_perm = [list(gen) for gen in self.current_perm]

        for it in range(max_iter):
            if temp < 1e-8:
                break

            proposal = self.propose_neighbor()
            if proposal is None:
                continue

            delta_val = self.delta(proposal)

            if delta_val < 0 or random.random() < math.exp(-delta_val / temp):
                self.apply(proposal)
                current_score += delta_val
                if current_score < best_score:
                    best_score = current_score
                    best_perm = [list(gen) for gen in self.current_perm]

            temp *= cooling_rate

            if it % report_freq == 0:
                print(
                    f"Iter {it}, temp={temp:.6f}, current={current_score:.2f}, best={best_score:.2f}"
                )

        # Восстанавливаем лучшее решение
        self.current_perm = best_perm
        self._update_positions()
        # Пересчитываем кэш для лучшего решения
        for row in range(self.R):
            self.row_f[row] = self._row_value(row)
        self.current_score = best_score
        return best_score

    def reset_random_perm(self):
        """Генерирует новую случайную перестановку внутри каждого поколения и обновляет состояние."""
        self.current_perm = [random.sample(gen, len(gen)) for gen in self.gen_list]
        self._update_positions()
        # Пересчитываем кэш значений f для всех строк
        self.row_f = [self._row_value(i) for i in range(self.R)]
        self.current_score = sum(self.row_f)
        self.best_score = self.current_score
        self.best_perm = [list(gen) for gen in self.current_perm]

    def run_multiple(
        self,
        n_trials,
        max_iter=100000,
        temp_init=1.0,
        cooling_rate=0.999,
        report_freq=10000,
        verbose=True,
    ):
        """
        Запускает имитацию отжига n_trials раз с разными начальными перестановками.
        Возвращает лучшее значение M и список всех результатов.
        """
        best_overall_score = float("inf")
        best_overall_perm = None
        all_results = []  # список кортежей (score, perm_copy)

        for trial in range(n_trials):
            if verbose:
                print(f"\n=== Trial {trial+1}/{n_trials} ===")
            self.reset_random_perm()
            score = self.run(
                max_iter=max_iter,
                temp_init=temp_init,
                cooling_rate=cooling_rate,
                report_freq=report_freq,
            )
            # Сохраняем копию текущей лучшей перестановки (после run)
            perm_copy = [list(gen) for gen in self.current_perm]
            all_results.append((score, perm_copy))
            if score < best_overall_score:
                best_overall_score = score
                best_overall_perm = perm_copy

        # Восстанавливаем лучшее общее решение
        if best_overall_perm is not None:
            self.current_perm = best_overall_perm
            self._update_positions()
            self.row_f = [self._row_value(i) for i in range(self.R)]
            self.current_score = best_overall_score
            self.best_score = best_overall_score
            self.best_perm = best_overall_perm

        if verbose:
            print(f"\nBest over {n_trials} trials: {best_overall_score}")
        return best_overall_score, all_results


if __name__ == "__main__":
    C = 9
    generations = [0, 0, 0, 0, 0, 1, 1, 1, 2]  # для столбцов 0..8
    rows = list(range(3))
    row_columns = [[0, 1, 2, 3, 4], [0, 2, 5, 6, 7], [1, 6, 8]]
    g_values = [
        len(str(i + 1)) for i in range(C)
    ]  # [1,1,1,1,1,1,1,1,1] для 1..9 все однозначные

    sa = SimulatedAnnealing(list(range(C)), generations, rows, row_columns, g_values)
    print("Initial M =", sa.current_score)
    matrix_initial = get_current_matrix(sa)
    gen_initial = get_current_generations(sa, generations)
    visualize_matrix(
        matrix_initial,
        gen_initial,
        "Начальное состояние (случайный порядок)",
        filename="initial.png",
    )
    # Ожидаемое начальное значение? При случайном порядке может быть любым.
    # Но мы можем запустить отжиг.
    best = sa.run(max_iter=50000, temp_init=10.0, cooling_rate=0.999, report_freq=10000)
    print("Best M =", best)
    matrix_final = get_current_matrix(sa)
    gen_final = get_current_generations(sa, generations)
    visualize_matrix(matrix_final, gen_final, "После оптимизации", filename="itog.png")

    # Выводим значения f для каждой строки
    print("\nЗначения f по строкам:")
    total_check = 0
    for i in range(sa.R):
        val = sa._row_value(i)
        total_check += val
        print(f"  строка {i}: {val}")
    print(f"Сумма (проверка): {total_check} (должно быть {best})")

    # Выводим порядок столбцов
    order = []
    for gen in sa.current_perm:
        order.extend(gen)
    print("\nПорядок столбцов (индексы):", order)
