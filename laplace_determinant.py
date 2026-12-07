from typing import List, Sequence, Union

Number = Union[int, float]
Matrix = Sequence[Sequence[Number]]


def _check_square(matrix: Matrix) -> int:
    n = len(matrix)
    if any(len(row) != n for row in matrix):
        raise ValueError("matrix must be square")
    return n


def _minor(matrix: Matrix, row: int, col: int) -> List[List[Number]]:
    # remove row `row` and column `col`
    return [
        [x for j, x in enumerate(r) if j != col]
        for i, r in enumerate(matrix)
        if i != row
    ]


def det_laplace(matrix: Matrix) -> Number:
    # expand along the first row
    n = _check_square(matrix)

    if n == 0:
        return 1
    if n == 1:
        return matrix[0][0]
    if n == 2:
        return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]

    total: Number = 0
    for j in range(n):
        a = matrix[0][j]
        if a == 0:
            continue
        sign = 1 if j % 2 == 0 else -1
        total += sign * a * det_laplace(_minor(matrix, 0, j))
    return total


if __name__ == "__main__":
    A = [
        [2, 0, 1],
        [1, 3, 2],
        [1, 1, 4],
    ]
    print("det(A) =", det_laplace(A))  # 18
