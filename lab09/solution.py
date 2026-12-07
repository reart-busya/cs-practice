import numpy as np

def make_hours() -> list[int]:
    return np.arange(0, 24, 3)


def vector_report(values: list[float]) -> dict:
    arr = np.asarray(values, dtype=float)

    return {
        "third": float(arr[2]),
        "last": float(arr[-1]),
        "middle": arr[2:6],
        "every_second": arr[::2],
        "reversed": arr[::-1]
    }


def change_vector(values: list[float]) -> list[float]:
    arr = np.asarray(values, dtype=float).copy()

    arr[2:5] = 99
    arr[::2] = -1

    return arr


def cap_above(values: list[float], limit: float) -> list[float]:
    arr = np.asarray(values, dtype=float).copy()

    arr[arr > limit] = limit

    return arr


def celsius_to_fahrenheit(values: list[float]) -> list[float]:
    arr = np.asarray(values, dtype=float)

    return (arr * 9 / 5 + 32)