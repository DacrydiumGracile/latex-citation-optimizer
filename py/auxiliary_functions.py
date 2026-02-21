import matplotlib.pyplot as plt
import numpy as np
import random
from matplotlib.colors import ListedColormap


def get_fcolor(ratio):
    """
    Возвращает цвет RGB для значения f(i) в зависимости от его доли от максимума.
    ratio = f_i / max_f, ожидается в диапазоне [0, 1].
    """
    if ratio <= 0:
        return (1.0, 1.0, 1.0)  # белый для нулевых значений (можно изменить)

    # Определяем ключевые точки (ratio -> (r, g, b))
    points = [
        (0.0, (0.95, 1.0, 0.95)),  # очень бледный зелёный
        (0.2, (0.7, 1.0, 0.7)),  # светло-зелёный
        (0.3, (1.0, 0.95, 0.7)),  # песочный (бледно-жёлтый)
        (0.5, (1.0, 0.8, 0.5)),  # золотисто-оранжевый
        (0.75, (1.0, 0.5, 0.0)),  # оранжевый
        (0.9, (0.8, 0.0, 0.0)),  # красный
    ]

    # Линейная интерполяция между ближайшими точками
    for i in range(len(points) - 1):
        r1, color1 = points[i]
        r2, color2 = points[i + 1]
        if r1 <= ratio <= r2:
            # вес для интерполяции
            t = (ratio - r1) / (r2 - r1)
            # линейная интерполяция каждой компоненты RGB
            r = color1[0] + t * (color2[0] - color1[0])
            g = color1[1] + t * (color2[1] - color1[1])
            b = color1[2] + t * (color2[2] - color1[2])
            return (r, g, b)

    # Если ratio > 1 (маловероятно), вернём бордовый
    return (0.8, 0.0, 0.0)


def visualize_matrix(
    matrix,
    generations,
    title,
    row_f_values=None,
    filename=None,
    figsize=(24, 18),
    max_f=None,
    x_tick_step=1,
    y_tick_step=1,
):
    # Создаём фигуру и основную ось (матрица)
    fig, ax = plt.subplots(figsize=figsize)

    # Настраиваем цветовую карту для бинарной матрицы
    cmap = ListedColormap(["white", "#2c7bb6"])
    im = ax.imshow(matrix, aspect="equal", cmap=cmap, interpolation="nearest")

    # Заголовок с общей суммой f
    total_f = sum(row_f_values) if row_f_values else 0
    ax.set_title(f"{title} | Total f = {total_f:.0f}", pad=20, fontsize=20)
    ax.set_xlabel("Position (column order)", fontsize=18)
    ax.set_ylabel("Row", fontsize=18)

    # Границы поколений
    change_indices = [
        i for i in range(1, len(generations)) if generations[i] != generations[i - 1]
    ]
    if change_indices:
        ax.axvline(
            x=change_indices[0] - 0.5,
            color="red",
            linestyle="--",
            linewidth=1,
            label="Generation boundary",
        )
        for idx in change_indices[1:]:
            ax.axvline(x=idx - 0.5, color="red", linestyle="--", linewidth=1)
        ax.legend(loc="upper right")

    # Верхняя ось с номерами поколений
    ax_top = ax.secondary_xaxis("top")
    # Вычисляем центры групп поколений
    unique_gens = []
    centers = []
    start = 0
    cur_gen = generations[0]
    for i, g in enumerate(generations + [None]):
        if i == len(generations) or g != cur_gen:
            unique_gens.append(cur_gen + 1)
            centers.append((start + i - 1) / 2)
            if i < len(generations):
                cur_gen = g
                start = i
    ax_top.set_xticks(centers)
    ax_top.set_xticklabels(unique_gens, rotation=90, fontsize=9)
    ax_top.set_xlabel("Generation", labelpad=10, fontsize=16)

    # Сетка для разделения ячеек
    ax.set_xticks(np.arange(-0.5, matrix.shape[1], 1), minor=True)
    ax.set_yticks(np.arange(-0.5, matrix.shape[0], 1), minor=True)
    ax.grid(which="minor", color="lightgray", linestyle="-", linewidth=0.5)

    x_ticks_pos = np.arange(0, matrix.shape[1], x_tick_step)
    x_ticks_labels = [str(i + 1) for i in x_ticks_pos]
    ax.set_xticks(x_ticks_pos)
    ax.set_xticklabels(x_ticks_labels, fontsize=9)

    y_ticks_pos = np.arange(0, matrix.shape[0], y_tick_step)
    y_ticks_labels = [str(i + 1) for i in y_ticks_pos]
    ax.set_yticks(y_ticks_pos)
    ax.set_yticklabels(y_ticks_labels, fontsize=9)

    # Дополнительная ось для значений f(i)
    if row_f_values is not None and len(row_f_values) > 0:
        # Используем make_axes_locatable для создания оси справа
        from mpl_toolkits.axes_grid1 import make_axes_locatable

        divider = make_axes_locatable(ax)
        ax_f = divider.append_axes("right", size="5%", pad=0.1)

        # Настраиваем ось f(i)
        ax_f.set_xlim(0, 1)
        ax_f.set_ylim(-0.5, matrix.shape[0] - 0.5)
        ax_f.invert_yaxis()  # чтобы первая строка была сверху
        ax_f.axis("off")  # убираем рамки и метки

        # Если не был передан max_f, то значит это до оптимизации, поэтому мы
        # вычисляем этот max_f
        # В противном случае мы отображаем цвет относительно переданного max_f
        if max_f is None:
            max_f = max(row_f_values) if max(row_f_values) > 0 else 1

        for i, fval in enumerate(row_f_values):
            # Цвет ячейки пропорционален f(i) (от зелёного (мало) до красного (много))
            color = get_fcolor(fval / max_f)
            rect = plt.Rectangle((0, i - 0.5), 1, 1, facecolor=color, edgecolor="none")
            ax_f.add_patch(rect)
            # Текст значения
            ax_f.text(
                0.1 if (i % 2 == 0) else 0.9,
                i,
                f"{fval:.0f}",
                ha="left" if (i % 2 == 0) else "right",
                va="center",
                fontsize=10,
                color="black",
                weight="bold",
            )
        ax_f.set_title("f(i)", fontsize=14, pad=5)

    if filename:
        plt.savefig(filename, dpi=300, bbox_inches="tight")

    return max_f


def generate_test_data(
    num_cols=300,
    num_rows=200,
    num_generations=30,
    density=0.15,
    seed=random.randint(0, 100000),
    appearance="random",  # 'spread', 'random' или список start_row для поколений
    ensure_all_nonempty=True,
    ensure_rows_nonempty=True,  # гарантировать, что каждая строка содержит хотя бы один столбец
    decay_steps=30,  # количество строк, за которое вероятность падает до min_density (0 = без затухания)
    min_density=0.01,  # минимальная вероятность после затухания
):
    """
    Генерирует синтетические данные для задачи упорядочения столбцов по поколениям.

    Параметры:
        num_cols: общее количество столбцов
        num_rows: количество строк (наборов S_t)
        num_generations: количество поколений (<= num_rows)
        density: вероятность присутствия уже появившегося столбца в последующих строках
        seed: для воспроизводимости
        appearance: способ выбора строк, в которых появляются новые поколения:
            'spread' – равномерно от 0 до num_rows-1,
            'random' – случайно с сохранением порядка,
            список – явно заданные начальные строки (длины num_generations, строго возрастают, все < num_rows)
        ensure_all_nonempty: гарантировать, что каждое поколение содержит хотя бы один столбец
        ensure_rows_nonempty: гарантировать, что каждая строка содержит хотя бы один столбец
        decay_steps: количество строк, за которое вероятность линейно падает от density до min_density
                     (после появления следующего поколения)
        min_density: минимальная вероятность после затухания

    Возвращает:
        num_cols: int
        generations: список номеров поколений (1‑based) для каждого столбца (длина num_cols)
        rows: список индексов строк (0 .. num_rows-1)
        row_columns: список списков, row_columns[i] содержит столбцы, присутствующие в строке i
        g_values: список значений g(pos) для каждого столбца (количество цифр в номере позиции)
    """
    random.seed(seed)
    np.random.seed(seed)
    print(f"seed = {seed}")

    if num_generations > num_rows:
        raise ValueError("num_generations cannot exceed num_rows")

    # 1. Определяем строки появления поколений
    if isinstance(appearance, list):
        start_rows = appearance
        if len(start_rows) != num_generations:
            raise ValueError("appearance list must have length num_generations")
        if not all(
            start_rows[i] < start_rows[i + 1] for i in range(num_generations - 1)
        ):
            raise ValueError("appearance list must be strictly increasing")
        if start_rows[-1] >= num_rows:
            raise ValueError("last generation start row must be < num_rows")
    else:
        if appearance == "spread":
            # Равномерно распределяем строки появления от 0 до num_rows-1
            indices = np.linspace(0, num_rows - 1, num_generations, dtype=int)
            # Убираем дубликаты (если они есть из-за округления)
            start_rows = sorted(set(indices))
            # Если дубликаты были, дополняем недостающие уникальными значениями (кроме 0)
            while len(start_rows) < num_generations:
                candidates = [r for r in range(1, num_rows) if r not in start_rows]
                new = random.sample(candidates, num_generations - len(start_rows))
                start_rows = sorted(start_rows + new)
            start_rows = start_rows[:num_generations]  # обрезаем до нужного числа
        elif appearance == "random":
            # Первое поколение обязательно в строке 0
            # Остальные выбираем случайно из 1..num_rows-1 (уникальные)
            if num_generations == 1:
                start_rows = [0]
            else:
                other_rows = sorted(
                    random.sample(range(1, num_rows), num_generations - 1)
                )
                start_rows = [0] + other_rows
        else:
            raise ValueError("appearance must be 'spread', 'random', or a list")

    # 2. Распределяем столбцы по поколениям
    if ensure_all_nonempty and num_generations > num_cols:
        raise ValueError(
            "num_generations cannot exceed num_cols when ensure_all_nonempty=True"
        )

    if ensure_all_nonempty:
        base = [1] * num_generations
        remaining = num_cols - num_generations
        if remaining > 0:
            extra = np.random.multinomial(
                remaining, [1 / num_generations] * num_generations
            )
            gen_sizes = [base[i] + extra[i] for i in range(num_generations)]
        else:
            gen_sizes = base
    else:
        gen_sizes = np.random.multinomial(
            num_cols, [1 / num_generations] * num_generations
        )

    generations = []
    for gen_idx, size in enumerate(gen_sizes, start=1):
        generations.extend([gen_idx] * size)
    random.shuffle(generations)

    # 3. Формируем row_columns
    rows = list(range(num_rows))
    row_columns = [[] for _ in range(num_rows)]

    # Функция вычисления вероятности для поколения g в строке i
    def prob_for_gen(g, i):
        t = start_rows[g - 1]  # строка появления поколения g
        if i < t:
            return 0.0  # ещё не появилось
        if g == num_generations:
            # последнее поколение – затухания нет
            return density
        next_t = start_rows[g]  # строка появления следующего поколения
        if i < next_t:
            # до появления следующего поколения – постоянная плотность
            return density
        else:
            # после появления следующего поколения начинается затухание
            if decay_steps <= 0:
                return min_density
            steps_passed = i - next_t
            if steps_passed >= decay_steps:
                return min_density
            # линейное убывание
            return density + (min_density - density) * (steps_passed / decay_steps)

    for col, gen in enumerate(generations):
        t = start_rows[gen - 1]
        row_columns[t].append(col)  # обязательно в строке первого появления
        for i in range(t + 1, num_rows):
            p = prob_for_gen(gen, i)
            if random.random() < p:
                row_columns[i].append(col)

    # 4. Гарантируем, что каждая строка непуста (если требуется)
    if ensure_rows_nonempty:
        for i in range(num_rows):
            if not row_columns[i]:
                # Доступные столбцы: те, чьё поколение уже появилось
                available = [
                    c for c in range(num_cols) if start_rows[generations[c] - 1] <= i
                ]
                if available:
                    chosen = random.choice(available)
                    row_columns[i].append(chosen)

    # 5. Вычисляем g_values
    g_values = [len(str(i + 1)) for i in range(num_cols)]

    return num_cols, generations, rows, row_columns, g_values, seed


def get_current_matrix(sa):
    """Возвращает бинарную матрицу (строки × столбцы) по текущему порядку sa.pos."""
    rows, cols = sa.R, sa.C
    matrix = np.zeros((rows, cols), dtype=int)
    for i, row_cols in enumerate(sa.row_columns):
        for col in row_cols:
            matrix[i, sa.pos[col]] = 1
    return matrix


def get_current_generations(sa, original_generations):
    """Возвращает список номеров поколений для столбцов в текущем порядке."""
    # Получаем порядок столбцов из current_perm
    order = []
    for gen_perm in sa.current_perm:
        order.extend(gen_perm)
    # Сопоставляем поколения
    return [original_generations[col] for col in order]


def get_row_f_values(sa):
    """Возвращает список значений f для всех строк на основе текущего состояния sa."""
    return [sa._row_value(i) for i in range(sa.R)]
