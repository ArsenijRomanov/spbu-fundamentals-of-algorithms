from abc import ABC, abstractmethod

import numpy as np
from numpy.typing import DTypeLike

from practicum_7.lu import LinearSystemSolver
from src.common import NDArrayFloat


class LuSolverWithPermute(LinearSystemSolver):
    def __init__(self, A: NDArrayFloat, dtype: DTypeLike, permute: bool) -> None:
        super().__init__(A, dtype)
        self.L, self.U, self.P = self._decompose(permute)

    def solve(self, b: NDArrayFloat) -> NDArrayFloat:

        dtype = self.dtype
        A = self.A
        n = A.shape[0]

        b = b.astype(dtype)
        L, U, P = self.L, self.U, self.P

        b_perm = P @ b

        y = np.zeros_like(b_perm, dtype=dtype)
        for i in range(n):
            s = dtype(0.0)
            if i > 0:
                s = np.dot(L[i, :i], y[:i])
            y[i] = (b_perm[i] - s) / L[i, i]

        x = np.zeros_like(y, dtype=dtype)
        for i in range(n - 1, -1, -1):
            s = dtype(0.0)
            if i + 1 < n:
                s = np.dot(U[i, i + 1:], x[i + 1:])
            x[i] = (y[i] - s) / U[i, i]

        return x

        pass

    def _decompose(self, permute: bool) -> tuple[NDArrayFloat, NDArrayFloat, NDArrayFloat]:

        A = self.A.copy()
        dtype = self.dtype
        n = A.shape[0]

        U = A.astype(dtype).copy()
        L = np.zeros_like(U, dtype=dtype)
        P = np.eye(n, dtype=dtype)

        for k in range(n):
            if permute:
                pivot = k + np.argmax(np.abs(U[k:, k]))
                if U[pivot, k] == 0:
                    raise ValueError("Matrix is singular to working precision")
                if pivot != k:
                    U[[k, pivot], :] = U[[pivot, k], :]
                    P[[k, pivot], :] = P[[pivot, k], :]
                    if k > 0:
                        L[[k, pivot], :k] = L[[pivot, k], :k]
            else:
                if U[k, k] == 0:
                    raise ValueError("Zero pivot encountered without pivoting")

            L[k, k] = dtype(1.0)

            for i in range(k + 1, n):
                L[i, k] = U[i, k] / U[k, k]
                U[i, k:] = U[i, k:] - L[i, k] * U[k, k:]

        return L, U, P

    pass


def get_A_b(a_11: float, b_1: float) -> tuple[NDArrayFloat, NDArrayFloat]:
    A = np.array([[a_11, 1.0, -3.0], [6.0, 2.0, 5.0], [1.0, 4.0, -3.0]])
    b = np.array([b_1, 12.0, -39.0])
    return A, b


if __name__ == "__main__":
    p = 16  # modify from 7 to 16 to check instability
    a_11 = 3 + 10 ** (-p)  # add/remove 10**(-p) to check instability
    b_1 = -16 + 10 ** (-p)  # add/remove 10**(-p) to check instability
    A, b = get_A_b(a_11, b_1)

    solver = LuSolverWithPermute(A, np.float64, permute=True)
    x = solver.solve(b)
    assert np.all(np.isclose(x, [1, -7, 4])), f"The anwser {x} is not accurate enough"

