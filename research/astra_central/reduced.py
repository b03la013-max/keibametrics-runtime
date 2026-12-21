"""Independent scalar cross-check of the active numeric map, for synthetic analysis only.

The map carries no evidence, identity, authority, activation or replay metadata.
It is valid only for the registered v1.2 WIN / v1.1 PLACE regime.
"""

from math import isfinite

BASE = "HPI SSI CFI RFI BVI JTI CSI TRI BWI GCI PRI KGI VMI".split()
ORDER = "HPI SSI CFI RFI JTI CSI TRI BWI GCI PRI KGI BVI VMI".split()
WIN = [
    0.132764,
    0.118178,
    0.081296,
    0.051185,
    0.074610,
    0.061508,
    0.052803,
    0.028229,
    0.061401,
    0.081462,
    0.069690,
    0.087204,
    0.099672,
]
PLACE = [0.128, 0.112, 0.08, 0.112, 0.04, 0.048, 0.04, 0.064, 0.064, 0.064, 0.048, 0.15, 0.05]
TPI = [0.15, 0.14, 0.10, 0.10, 0.05, 0.06, 0.05, 0.07, 0.06, 0.08, 0.08, 0.06]


def dot(x, keys, beta):
    value = 0.0
    for k, w in zip(keys, beta, strict=True):
        value += x[k] * w
    return value


def reconstruct(x):
    if set(x) != set(BASE + ["DCR"]) or not all(
        type(v) in (int, float) and isfinite(v) and 0 <= v <= 100 for v in x.values()
    ):
        raise ValueError("NEED_13_PLUS_DCR")
    a, b = sorted(x[k] for k in ["HPI", "SSI", "CFI", "RFI", "TRI", "PRI"])[:2]
    penalty = 0.4 * max(60 - a, 0) + 0.2 * max(65 - b, 0)
    raw = dot(x, BASE[:-1], TPI) - penalty
    tpi = 50 + (raw - 50) * (0.7 + 0.3 * x["DCR"] / 100)
    win = dot(x, ORDER, WIN)
    place = dot(x, ORDER, PLACE)
    scenario = round(dot(x, ["PRI", "CFI", "GCI", "SSI", "RFI"], [0.35, 0.25, 0.2, 0.12, 0.08]), 6)
    sri = (
        0.45 * place + 0.25 * tpi + 0.1 * x["RFI"] + 0.08 * x["PRI"] + 0.07 * x["KGI"] + 0.05 * x["BWI"]
    )
    third = (
        0.35 * place
        + 0.2 * tpi
        + 0.15 * x["RFI"]
        + 0.1 * x["PRI"]
        + 0.08 * x["GCI"]
        + 0.07 * x["CFI"]
        + 0.05 * x["VMI"]
    )
    f3s = 0.3 * win + 0.25 * place + 0.25 * tpi + 0.15 * sri + 0.05 * scenario
    return {
        k: round(v, 6)
        for k, v in dict(TPI=tpi, ZAI_WIN=win, ZAI_PLACE=place, SRI=sri, T3I=third, F3S=f3s).items()
    }


def reconstruction_errors(full):
    derived = reconstruct({k: full[k] for k in BASE + ["DCR"]})
    return {k: abs(full[k] - v) for k, v in derived.items()}
