import unittest
import random
from simulated_annealing import (
    SimulatedAnnealing,
)


class TestSimulatedAnnealing(unittest.TestCase):

    def setUp(self):
        # Фиксируем seed для воспроизводимости
        random.seed(42)

    def test_trivial_one_row_all_ones(self):
        # Одна строка, все три столбца подряд
        C = 3
        generations = [0, 0, 0]
        rows = [0]
        row_columns = [[0, 1, 2]]
        g_values = [1, 1, 1]

        sa = SimulatedAnnealing(C, generations, rows, row_columns, g_values)
        best = sa.run(max_iter=1000, temp_init=1.0, cooling_rate=0.99, report_freq=1000)
        # Ожидаемое значение 3
        self.assertEqual(best, 3)

    def test_three_ones_can_be_grouped(self):
        # Три крестика, можно сгруппировать
        C = 5
        generations = [0] * 5
        rows = [0]
        row_columns = [[0, 2, 4]]
        g_values = [1] * 5
        sa = SimulatedAnnealing(C, generations, rows, row_columns, g_values)
        best = sa.run(
            max_iter=5000, temp_init=5.0, cooling_rate=0.995, report_freq=5000
        )
        # Оптимум 3
        self.assertEqual(best, 3)

    def test_two_generations_example(self):
        # Пример из условия: проверим, что M не больше исходного 15
        C = 9
        generations = [0, 0, 0, 0, 0, 1, 1, 1, 2]  # A1..A5 (0-4), B1..B3 (5-7), C1 (8)
        rows = [0, 1, 2]
        row_columns = [[0, 1, 2, 3, 4], [0, 2, 5, 6, 7], [1, 6, 8]]
        g_values = [1] * 9  # все позиции однозначные
        # Поколение 0: A1, A2, A3, A4, A5 (индексы 0..4)
        # Поколение 1: B1, B2, B3 (индексы 5..7)
        # Поколение 2: C1 (индекс 8)
        # Хотим начать с порядка, где внутри поколения 0 они идут как A1, A2, A3, A4, A5; внутри поколения 1 -- B1, B2, B3; внутри поколения 2 -- C1. Это будет список:
        # initial_perm = [[0,1,2,3,4], [5,6,7], [8]]
        sa = SimulatedAnnealing(C, generations, rows, row_columns, g_values)
        # Начальное значение при случайном порядке может быть любым, но мы можем сравнить с 15
        # Запустим отжиг
        best = sa.run(
            max_iter=10000, temp_init=10.0, cooling_rate=0.999, report_freq=10000
        )
        # Проверим, что лучший результат ≤ 15 (в идеале должно быть меньше)
        self.assertEqual(best, 11)

    def test_first_example_Canageek(self):
        # Пример из вопроса:
        C = 5
        # Lescouezec2016,Song2016,Meyer2016,Barriault2016,Masci2005
        # Lescouezec2016,Song2016,Barriault2016
        generations = [0, 0, 0, 0, 0]  #
        rows = [0, 1]
        row_columns = [[0, 1, 2, 3, 4], [0, 1, 3]]
        g_values = [1] * 5  # все позиции однозначные
        initial_perm = [[0, 1, 2, 3, 4]]
        sa = SimulatedAnnealing(
            C, generations, rows, row_columns, g_values, initial_perm
        )
        # Запустим отжиг
        best = sa.run(
            max_iter=10000, temp_init=10.0, cooling_rate=0.999, report_freq=10000
        )
        # Проверим, что лучший результат 8
        self.assertEqual(best, 8)


if __name__ == "__main__":
    unittest.main()
