from pathlib import Path

import matplotlib.pyplot as plt

from .model import DEFAULTS, best_q, cost, lower_s, q_limit, shortage
from .solver import solve

OUTPUT = Path(__file__).resolve().parents[2] / "docs" / "images"
OUTPUT.mkdir(parents=True, exist_ok=True)

c = {**DEFAULTS}
L = c["lipschitz"]
lo, hi = lower_s(c), c["s_max"]
xs = [lo + i * (hi - lo) / 400 for i in range(401)]


def f(s):
    return cost(best_q(s, c), s, c)


def trace():
    """Повторяет цикл solver.broken_lines и запоминает B, R и точки на каждой итерации."""
    pts = [(lo, f(lo)), (hi, f(hi))]
    history = []
    while True:
        best = min(v for _, v in pts)
        bound, x, i = min(
            ((f1 + f2) / 2 - L * (x2 - x1) / 2, (x1 + x2) / 2 + (f1 - f2) / (2 * L), i)
            for i, ((x1, f1), (x2, f2)) in enumerate(zip(pts, pts[1:])))
        history.append((best, bound, list(pts)))
        if best - bound <= c["eps"]:
            return history
        pts.insert(i + 1, (x, f(x)))


# Слайд 4: Q*(s) против 500 - s
star = [(2 * c["d_mean"] * 365 * (c["K"] + c["p"] * shortage(x, c)) / c["h"]) ** .5 for x in xs]
s_opt = solve(c)["s"]
plt.figure(figsize=(8, 4.5))
plt.plot(xs, star, label="Q*(s): формула Уилсона с дефицитом")
plt.plot(xs, [q_limit(x, c) for x in xs], label="500 − s: ограничение склада")
plt.plot(xs, [best_q(x, c) for x in xs], "k--", label="Q(s) = min(...)")
plt.axvline(s_opt, color="red", ls=":", label=f"оптимум s = {s_opt:.2f}")
plt.xlabel("Точка перезаказа s, шт.")
plt.ylabel("Партия Q, шт.")
plt.legend()
plt.grid()
plt.tight_layout()
plt.savefig(OUTPUT / "slide4_q_vs_s.png", dpi=150)
plt.close()

# Слайд 5: нижняя оценка после 5 итераций
history = trace()
best, bound, pts = history[5]
plt.figure(figsize=(8, 4.5))
plt.plot(xs, [f(x) for x in xs], color="0.6", label="f(s)")
for (x1, f1), (x2, f2) in zip(pts, pts[1:]):
    grid = [x1 + i * (x2 - x1) / 100 for i in range(101)]
    plt.plot(grid, [max(f1 - L * (g - x1), f2 - L * (x2 - g)) for g in grid], "b",
             label="нижняя оценка (ломаная)" if x1 == pts[0][0] else None)
plt.scatter([p[0] for p in pts], [p[1] for p in pts], color="red", zorder=3, label="вычисленные точки")
plt.xlabel("s, шт.")
plt.ylabel("Затраты, руб./год")
plt.title(f"Метод ломаных после 5 итераций (L = {L}): B = {best:.0f}, R = {bound:.0f}")
plt.legend()
plt.grid()
plt.tight_layout()
plt.savefig(OUTPUT / "slide5_broken_lines.png", dpi=150)
plt.close()

# Слайд 6: сходимость B и R, f вызывается len(history) + 1 раз
plt.figure(figsize=(8, 4.5))
plt.plot([h[0] for h in history], label="B: лучшее значение")
plt.plot([h[1] for h in history], label="R: нижняя оценка")
plt.ylim(47500, 51000)
plt.xlabel("Итерация k")
plt.ylabel("Затраты, руб./год")
plt.title(f"B − R ≤ {c['eps']} на итерации {len(history) - 1}")
plt.legend()
plt.grid()
plt.tight_layout()
plt.savefig(OUTPUT / "slide6_convergence.png", dpi=150)
plt.close()

print("iterations", len(history) - 1, "B", history[-1][0], "R", history[-1][1])
for k in (0, 5, 10, 25, 50, 100, 150, len(history) - 1):
    print(k, round(history[k][0], 1), round(history[k][1], 1), round(history[k][0] - history[k][1], 2), len(history[k][2]))
