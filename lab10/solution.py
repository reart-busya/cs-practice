import numpy as np


def make_table(rows: int, columns: int) -> list[list[int]]:
    return np.arange(rows * columns).reshape(rows, columns).tolist()


def rectangle(matrix, row_start, row_stop, column_start, column_stop):
    arr = np.asarray(matrix, dtype=float)
    return arr[row_start:row_stop, column_start:column_stop].tolist()


def replace_rectangle(matrix, row_start, row_stop, column_start, column_stop, value):
    arr = np.asarray(matrix, dtype=float).copy()
    arr[row_start:row_stop, column_start:column_stop] = value
    return arr.tolist()


def matrix_vector_product(matrix, vector):
    matrix_ = np.asarray(matrix, dtype=float)
    vector_ = np.asarray(vector, dtype=float)
    return (matrix_ @ vector_).tolist()


def matrix_multiply(left, right):
    left_ = np.asarray(left, dtype=float)
    right_ = np.asarray(right, dtype=float)
    return (left_ @ right_).tolist()


def transpose_matrix(matrix):
    arr = np.asarray(matrix, dtype=float)
    return arr.T.tolist()


def solve_system(matrix, vector):
    matrix_ = np.asarray(matrix, dtype=float)
    vector_ = np.asarray(vector, dtype=float)
    x = np.linalg.solve(matrix_, vector_)
    return np.round(x, 6).tolist()


def tensor_channel_mean(tensor):
    arr = np.asarray(tensor, dtype=float)
    return arr.mean(axis=-1).tolist()


def point_distance(first, second):
    first_ = np.asarray(first, dtype=float)
    second_ = np.asarray(second, dtype=float)
    return round(float(np.linalg.norm(first_ - second_)), 6)