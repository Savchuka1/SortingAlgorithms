"""
Генератор тестовых CSV-файлов трёх типов:
- random: случайные числа
- nearly_sorted: почти отсортированные
- duplicates: с большим количеством повторений
"""
import os
import numpy as np
import pandas as pd


def generate_datasets(sizes=None):
    """Создаёт CSV-файлы в папке data/."""
    if sizes is None:
        sizes = [1000, 5000, 10000, 50000]

    os.makedirs('data', exist_ok=True)
    np.random.seed(42)

    for size in sizes:
        #Случайные числа
        random_arr = np.random.randint(0, 1_000_000, size)

        #Почти отсортированные
        sorted_arr = np.sort(random_arr.copy())
        nearly_sorted = sorted_arr.copy()
        swaps = int(size * 0.1)
        for _ in range(swaps):
            i, j = np.random.randint(0, size, 2)
            nearly_sorted[i], nearly_sorted[j] = nearly_sorted[j], nearly_sorted[i]

        # С повторами (50 уникальных значений)
        duplicates_arr = np.random.randint(0, 50, size)

        df = pd.DataFrame({
            'random': random_arr,
            'nearly_sorted': nearly_sorted,
            'duplicates': duplicates_arr
        })
        df.to_csv(f'data/dataset_{size}.csv', index=False)
        print(f"Создан data/dataset_{size}.csv")


if __name__ == "__main__":
    generate_datasets()