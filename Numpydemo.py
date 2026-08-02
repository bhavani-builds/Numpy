"""
numpy_demo.py

A small collection of NumPy examples demonstrating common
array creation, manipulation, and statistical operations.

Run with:
    python numpy_demo.py
"""

import numpy as np


def array_basics():
    print("\n--- Array Basics ---")
    a = np.array([1, 2, 3, 4, 5])
    b = np.arange(0, 10, 2)
    c = np.linspace(0, 1, 5)

    print("a:", a)
    print("b (arange 0-10 step 2):", b)
    print("c (linspace 0-1, 5 pts):", c)
    print("shape of a:", a.shape, "| dtype:", a.dtype)


def reshaping_and_indexing():
    print("\n--- Reshaping & Indexing ---")
    m = np.arange(12).reshape(3, 4)
    print("Matrix m:\n", m)
    print("First row:", m[0])
    print("Column 2:", m[:, 2])
    print("Transpose:\n", m.T)


def math_operations():
    print("\n--- Math Operations ---")
    x = np.array([1, 2, 3])
    y = np.array([4, 5, 6])

    print("x + y:", x + y)
    print("x * y:", x * y)
    print("Dot product:", np.dot(x, y))
    print("Element-wise square:", x ** 2)


def statistics():
    print("\n--- Statistics ---")
    data = np.random.default_rng(seed=42).normal(loc=50, scale=10, size=1000)

    print("Mean:", round(data.mean(), 3))
    print("Std Dev:", round(data.std(), 3))
    print("Min / Max:", round(data.min(), 3), "/", round(data.max(), 3))
    print("Median:", round(np.median(data), 3))


def broadcasting_example():
    print("\n--- Broadcasting ---")
    matrix = np.ones((3, 3))
    vector = np.array([1, 2, 3])
    print("Matrix:\n", matrix)
    print("Vector:", vector)
    print("Matrix + Vector (broadcast):\n", matrix + vector)


def main():
    array_basics()
    reshaping_and_indexing()
    math_operations()
    statistics()
    broadcasting_example()


if __name__ == "__main__":
    main()