import math
import time

from .model import DEFAULTS, best_q, cost, lower_s, q_limit


def validate(c):
    unknown = set(c) - set(DEFAULTS)
    if unknown:
        raise ValueError(f"Неизвестные параметры: {', '.join(sorted(unknown))}")
    for key, value in c.items():
        if key == "approach":
            continue
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not 0 < value < math.inf:
            raise ValueError(f"Параметр {key} должен быть положительным числом")
    if c["approach"] not in ("expected", "guaranteed"):
        raise ValueError("approach: expected или guaranteed")
    if lower_s(c) > c["s_max"] or q_limit(c["s_max"], c) < 1:
        raise ValueError("Нет допустимых решений: проверьте s_max и V")


def broken_lines(f, a, b, L, eps, max_iter):
    points = [(a, f(a)), (b, f(b))]
    for iteration in range(max_iter):
        best = min(value for _, value in points)
        bound, x, i = min(
            ((f1 + f2) / 2 - L * (x2 - x1) / 2, (x1 + x2) / 2 + (f1 - f2) / (2 * L), i)
            for i, ((x1, f1), (x2, f2)) in enumerate(zip(points, points[1:]))
        )
        if best - bound <= eps:
            return min(points, key=lambda point: point[1])[0], iteration, True
        points.insert(i + 1, (x, f(x)))
    return min(points, key=lambda point: point[1])[0], max_iter, False


def solve(params):
    c = {**DEFAULTS, **params}
    validate(c)
    start = time.time()

    def f(s):
        return cost(best_q(s, c), s, c)

    s, iterations, converged = broken_lines(f, lower_s(c), c["s_max"], c["lipschitz"], c["eps"], c["max_iter"])
    s_int = math.ceil(s)
    q_int = math.floor(min(best_q(s_int, c), q_limit(s_int, c)))
    return {"s": s, "Q": best_q(s, c), "F": f(s), "s_int": s_int, "Q_int": q_int,
            "F_int": cost(q_int, s_int, c),
            "warehouse_ok": q_int + s_int - c["d_mean"] * c["L"] <= c["V"],
            "service_ok": s_int >= lower_s(c),
            "iterations": iterations, "converged": converged, "time_sec": time.time() - start}
