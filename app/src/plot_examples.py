from pathlib import Path

import matplotlib.pyplot as plt

from .model import DEFAULTS, best_q, cost, lower_s
from .solver import solve

OUTPUT = Path(__file__).resolve().parents[2] / "docs" / "diagrams"
OUTPUT.mkdir(parents=True, exist_ok=True)

c = {**DEFAULTS, "lipschitz": 500}
r = solve(c)
lo = lower_s(c)
xs = [lo + i * (c["s_max"] - lo) / 500 for i in range(501)]
plt.plot(xs, [cost(best_q(x, c), x, c) for x in xs])
plt.scatter([r["s"]], [r["F"]], color="red", label="Оптимум")
plt.xlabel("Точка перезаказа s, шт.")
plt.ylabel("Затраты, руб./год")
plt.legend()
plt.grid()
plt.savefig(OUTPUT / "cost.png", dpi=200)
