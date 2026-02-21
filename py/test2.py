# from simulated_annealingNumba import *

from simulated_annealing import *

# Пример из вопроса:
C = 5
# Lescouezec2016,Song2016,Meyer2016,Barriault2016,Masci2005
# Lescouezec2016,Song2016,Barriault2016
generations = [0, 0, 0, 0, 0]  #
rows = [0, 1]
row_columns = [[0, 1, 2, 3, 4], [0, 1, 3]]
g_values = [1] * 5  # все позиции однозначные
initial_perm = [[0, 1, 2, 3, 4]]
# Создаём объект с начальным случайным порядком
sa = SimulatedAnnealing(
    list(range(C)), generations, rows, row_columns, g_values, initial_perm
)

print("Initial M =", sa.current_score)
# Визуализируем начальное состояние
matrix_initial = get_current_matrix(sa)
gen_initial = get_current_generations(sa, generations)
row_f_initial = get_row_f_values(sa)
visualize_matrix(
    matrix_initial,
    gen_initial,
    "Начальное состояние (случайный порядок)",
    row_f_values=row_f_initial,
    filename="initial.png",
)

# Запускаем оптимизацию (умеренное число итераций для демонстрации)
# best = sa.run(max_iter=100000, temp_init=10.0, cooling_rate=0.9999, report_freq=10000)
best_score, all_results = sa.run_multiple(
    n_trials=5, max_iter=100000, temp_init=10.0, cooling_rate=0.999
)

print("Лучший результат:", best_score)
print("Все результаты:", [score for score, _ in all_results])
# print(f"Best M = {best}")

# Визуализируем конечное состояние
matrix_final = get_current_matrix(sa)
gen_final = get_current_generations(sa, generations)
row_f_final = get_row_f_values(sa)
visualize_matrix(
    matrix_final,
    gen_final,
    "После оптимизации",
    row_f_values=row_f_final,
    filename="itog.png",
)
