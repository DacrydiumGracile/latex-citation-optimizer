from simulated_annealingNumba import *

# from simulated_annealing import *

# Генерируем данные
num_cols, gens, rows, row_cols, gvals, seed = generate_test_data(
    # seed=82474,
    num_cols=300,
    num_rows=200,
    num_generations=20,
)

# Создаём объект с начальным случайным порядком
sa = SimulatedAnnealing(num_cols, gens, rows, row_cols, gvals)
print("Initial M =", sa.current_score)
# Визуализируем начальное состояние
matrix_initial = get_current_matrix(sa)
gen_initial = get_current_generations(sa, gens)
row_f_initial = get_row_f_values(sa)
max_f = visualize_matrix(
    matrix_initial,
    gen_initial,
    f"Initial state (random seed={seed})",
    row_f_values=row_f_initial,
    filename="initial.png",
    x_tick_step=10,
    y_tick_step=10,
)

# Запускаем оптимизацию (умеренное число итераций для демонстрации)
# best = sa.run(max_iter=100000, temp_init=10.0, cooling_rate=0.9999, report_freq=10000)
best_score, all_results = sa.run_multiple(
    n_trials=10, max_iter=1000000, temp_init=500.0, cooling_rate=0.99995
)

print("Best result:", best_score)
print("All results:", [score for score, _ in all_results])
# print(f"Best M = {best}")

# Визуализируем конечное состояние
matrix_final = get_current_matrix(sa)
gen_final = get_current_generations(sa, gens)
row_f_final = get_row_f_values(sa)
visualize_matrix(
    matrix_final,
    gen_final,
    f"After optimization (random seed={seed})",
    row_f_values=row_f_final,
    filename="itog.png",
    max_f=max_f,
    x_tick_step=10,
    y_tick_step=10,
)
