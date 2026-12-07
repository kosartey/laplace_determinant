import random
import time

from laplace_determinant import det_laplace

if __name__ == "__main__":
    random.seed(0)
    print(f"{'n':>3} {'time (s)':>12} {'ratio':>8}")
    prev = None
    for n in range(2, 10):
        # no zeros, so the zero-skip doesn't help
        A = [[random.randint(1, 9) for _ in range(n)] for _ in range(n)]
        t0 = time.perf_counter()
        det_laplace(A)
        t = time.perf_counter() - t0
        ratio = f"{t / prev:.1f}" if prev else "-"
        print(f"{n:>3} {t:>12.6f} {ratio:>8}")
        prev = t
