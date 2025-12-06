import numpy as np
from numpy.typing import ArrayLike


def cholesky(A: ArrayLike) -> ArrayLike:
    A = np.array(A, dtype=float)
    n = A.shape[0]
    L = np.zeros_like(A)

    for i in range(n):
        s = np.dot(L[i, :i], L[i, :i])
        val = A[i, i] - s
        if val <= 0:
            raise ValueError("Matrix is not positive definite")
        L[i, i] = np.sqrt(val)

        for j in range(i + 1, n):
            s = np.dot(L[j, :i], L[i, :i])
            L[j, i] = (A[j, i] - s) / L[i, i]

    return L

    pass


if __name__ == "__main__":
    L = np.array(
        [
            [1.0, 0.0, 0.0],
            [4.0, 2.0, 0.0],
            [6.0, 5.0, 3.0],
        ]
    )
    A = L @ L.T
    L = cholesky(A)
    print(L)
