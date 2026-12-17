import math

DEFAULTS = {"d_mean": 20, "d_std": 5, "d_max": 30, "L": 5, "K": 1500, "h": 100, "p": 200,
            "V": 400, "z_min": 1.6449, "s_max": 200, "lipschitz": 200, "eps": 0.5,
            "max_iter": 20000, "approach": "expected"}


def lower_s(c):
    if c["approach"] == "guaranteed":
        return c["d_max"] * c["L"]
    return c["d_mean"] * c["L"] + c["z_min"] * c["d_std"] * math.sqrt(c["L"])


def shortage(s, c):
    sigma = c["d_std"] * math.sqrt(c["L"])
    z = (s - c["d_mean"] * c["L"]) / sigma
    density = math.exp(-z * z / 2) / math.sqrt(2 * math.pi)
    return sigma * (density - z * 0.5 * math.erfc(z / math.sqrt(2)))


def q_limit(s, c):
    return min(c["V"], c["V"] + c["d_mean"] * c["L"] - s)


def best_q(s, c):
    D = c["d_mean"] * 365
    return min(math.sqrt(2 * D * (c["K"] + c["p"] * shortage(s, c)) / c["h"]), q_limit(s, c))


def cost(Q, s, c):
    D = c["d_mean"] * 365
    return c["K"] * D / Q + c["h"] * (Q / 2 + s - c["d_mean"] * c["L"]) + c["p"] * D / Q * shortage(s, c)
