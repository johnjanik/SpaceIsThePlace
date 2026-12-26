#!/usr/bin/env python3
"""Exact checks behind the pullback square of the classifier (VI02). No data writes.

The five steps, the lift and the scale come from docs/review/classif.json, and
scripts/check_classif.py tests them. This script turns the tested numbers into
the text that the viewer shows. It adds the chart of Weierstrass equations, the
other curves in the picture, the doubling map, and the five changes that break a
step. Everything runs in exact arithmetic."""
import importlib.util
from copy import deepcopy
from fractions import Fraction as Q
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = "docs/review/classif.json"
O = [0, 1, 0]                                   # the point at infinity, in projective coordinates
MEMBERS = ((-1, 0), (-4, 0), (0, 1), (-1, 1))   # the curves of the family that the picture shows


def script(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / f"scripts/{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


classif, nest = script("check_classif"), script("check_inclusions")


def check(ok, name):
    if not ok:
        raise SystemExit("FAIL: " + name)


# ---------- how the numbers are written ----------
def signed(n):
    return str(n).replace("-", "−")


def term(n, name, first=False):
    """A summand of an equation: ' − 16x', ' + 1', or nothing."""
    if n == 0:
        return ""
    size = "" if abs(n) == 1 and name else str(abs(n))
    return ("−" if n < 0 else "") + size + name if first else (" − " if n < 0 else " + ") + size + name


def equation(a, b):
    return "y² = x³" + term(a, "x") + term(b, "")


def raised(n):
    return str(n).translate(str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹"))


def power_of_two(n):
    e = n.bit_length() - 1
    check(n == 2 ** e, f"{n} is a power of two")
    return "2" + raised(e)


def scaled(q, name):
    """A rational multiple of a coordinate: 4x, −8y, x/4."""
    q = Q(q)
    top = term(q.numerator, name, True)
    return top + ("" if q.denominator == 1 else f"/{q.denominator}")


def scaling(u):
    return f"(x, y) ↦ ({scaled(Q(u) ** 2, 'x')}, {scaled(Q(u) ** 3, 'y')})"


def point(P):
    return "O" if P == nest.O else f"({signed(P[0])}, {signed(P[1])})"


def j(a, b):
    return Q(1728 * 4 * a ** 3, 4 * a ** 3 + 27 * b ** 2)


def curve(a, b):
    return {"at": [a, b], "equation": equation(a, b), "discriminant": classif.delta(a, b), "j": signed(j(a, b))}


# ---------- the worked example ----------
def fixture():
    packet = classif.load(FIXTURE)
    classif.validate(packet)
    return packet


def worked(twist=(-4, 0)):
    """The numbers of the fixture, each taken from a calculation that has just passed."""
    ex = fixture()["example"]
    source, lift, u = tuple(ex["source"]), tuple(ex["lift"]), ex["scale"]
    back = classif.verify(source, lift, O, u)                        # the pointed isomorphism, and the scale of its inverse
    classif.verify(lift, source, O, back)
    classif.verify(source, lift, O, -u)                              # the other one over ℚ
    check(classif.verify(source, twist, O, 1, True) == Q(1, 2), "√2 has the inverse √2/2")
    first, then = [int(source[0] * u ** 4), int(source[1] * u ** 6)], list(lift)
    classif.extend_and_compare(*source, u)                           # substitute and extend, in both orders
    check(first == then, "both orders give the coefficients of the lift")
    points = [(P, P if P == nest.O else (P[0] * u ** 2, P[1] * u ** 3)) for P in nest.POINTS]
    check(all(P == nest.O or P[1] ** 2 == P[0] ** 3 + lift[0] * P[0] + lift[1] for _, P in points), "the four rational points go to points of the second curve")
    a, b = curve(*source), curve(*lift)
    return {
        "source": a, "lift": b, "scale": u,
        "map": scaling(u), "inverse": scaling(back), "second": scaling(-u),
        "factor": power_of_two(u ** 6), "jump": power_of_two(b["discriminant"] // a["discriminant"]),
        "points": [[point(P), point(R)] for P, R in points],
        "field": "ℚ(√2)", "orders": [first, then],
        "twist": {**curve(*twist), "needs": f"u⁴ = {Q(twist[0], source[0])}", "map": "(x, y) ↦ (2x, 2√2 y)"},
    }


def names(w):
    """What a text of the packet may call by name."""
    return {
        "source": w["source"]["equation"], "sourcePoint": point(w["source"]["at"]),
        "lift": w["lift"]["equation"], "liftPoint": point(w["lift"]["at"]),
        "twist": w["twist"]["equation"], "third": equation(*MEMBERS[2]), "fourth": equation(*MEMBERS[3]), "twistPoint": point(w["twist"]["at"]), "needs": w["twist"]["needs"],
        "map": w["map"], "inverse": w["inverse"], "second": w["second"], "scale": signed(w["scale"]), "field": w["field"], "j": w["source"]["j"],
    }


def fourth_power(q):
    """Whether a positive rational number is the fourth power of a rational number."""
    q = Q(q)
    return all(round(n ** 0.25) ** 4 == n for n in (q.numerator, q.denominator))


# ---------- the changes that break a step ----------
# What scripts/check_classif.py reports, the step it is about and a word for the failure. The script meets a wrong lift
# when it compares the curves. A point of the chart lies over f exactly when that comparison works, so the pullback fails first.
FAILS = {"classify": ("classify", "direction"), "section": ("identify", "origin"), "cubic": ("restrict", "scale"), "square": ("square", "input")}


def breaks(change, packet=None):
    """The step that fails first when one thing is changed, and how it fails."""
    p = deepcopy(packet or fixture())
    if change["kind"] == "reverse":
        check(change["arrow"] == "f", "only the classifying map is turned around")
        roles = p["steps"][1]["roles"]
        roles["base"], roles["classifier"] = roles["classifier"], roles["base"]
    elif change["kind"] == "origin":
        x, y = change["point"]
        a, b = p["example"]["source"]
        check(y * y == x ** 3 + a * x + b, "the new mark is a point of the curve")
        p["example"]["origin"] = [x, y, 1]
    elif change["kind"] == "lift":
        p["example"]["lift"] = change["at"]
        a, b = p["example"]["source"]
        c, d = change["at"]
        check(b == d == 0 and Q(c, a) > 0, "both curves have the form y² = x³ + ax with the same sign of a")
        if fourth_power(Q(c, a)):
            return None, ""                                          # another scale would do, so nothing breaks
    elif change["kind"] == "omit":
        check(change["term"] == "alpha", "only the comparison is left out")
        del p["steps"][4]["roles"]["comparison"]
    elif change["kind"] == "map":
        check(change["map"] == "double" and doubling() == 4, "x ↦ 2x sends the four rational points to O")
        return "identify", "inverse"                                 # the map to the pullback has none
    else:
        raise ValueError(f"unknown change {change['kind']}")
    try:
        classif.validate(p)
    except ValueError as why:
        return FAILS[str(why)]
    return None, ""


# ---------- the doubling map ----------
def doubling():
    """Multiplication by 2 on y² = x³ − x: how many of the four rational points go to O. The degree is checked on the way."""
    to_o = sum(nest.add(P, P) == nest.O for P in nest.POINTS)
    # The tangent at (x, y) has slope (3x² − 1)/2y, so 2(x, y) has first coordinate (x² + 1)²/4(x³ − x).
    # After multiplying with 4y² both sides are polynomials of degree 4, so nine places decide.
    for x in map(Q, (2, 3, 4, 5, 6, 7, 8, 9, 10)):
        f = x ** 3 - x
        check((3 * x * x - 1) ** 2 - 8 * x * f == (x * x + 1) ** 2, "the first coordinate of 2(x, y)")
    # Numerator and denominator have no common root, so this function has degree 4 in x. The coordinate x has degree 2 on
    # the curve, and x ∘ [2] has degree 2 · 4. So multiplication by 2 has degree 4.
    check(all((x * x + 1) ** 2 != 0 for x in (0, 1, -1)), "numerator and denominator have no common root")
    return to_o


def main():
    w = worked()
    check((w["map"], w["inverse"], w["second"]) == ("(x, y) ↦ (4x, 8y)", "(x, y) ↦ (x/4, y/8)", "(x, y) ↦ (4x, −8y)"), "the comparison as the page writes it")
    check((w["source"]["discriminant"], w["lift"]["discriminant"], w["factor"], w["jump"]) == (64, 262144, "2⁶", "2¹²"), "the equation and the discriminant")

    # The chart: scaling by u carries (a, b) to (u⁴a, u⁶b) and keeps j.
    for a, b in ((-1, 0), (0, 1), (1, 1), (-1, 1), (2, -3)):
        for u in (Q(2), Q(3), Q(1, 2), Q(-2), Q(5, 3)):
            c, d = a * u ** 4, b * u ** 6
            classif.verify((a, b), (c, d), O, u)
            check(j(a, b) == j(c, d), "scaling keeps j")
    check(classif.delta(0, 0) == classif.delta(-3, 2) == 0, "the chart leaves out the cusp and the nodes")

    # The four curves of the picture, and what the j-line does with them.
    seen = [curve(*at) for at in MEMBERS]
    check([c["j"] for c in seen] == ["1728", "1728", "0", "−6912/23"], "the j-invariants of the drawn curves")
    check(w["twist"] == {**seen[1], "needs": "u⁴ = 4", "map": "(x, y) ↦ (2x, 2√2 y)"} and not fourth_power(4), "the second curve with j = 1728 needs u⁴ = 4")
    # A rational p/q with p⁴ = 4q⁴ would have an even number of factors 2 on one side of 4 = 2² and a multiple of four on the other.
    check(all(p ** 4 != 4 * q ** 4 for p in range(1, 200) for q in range(1, 200)), "no small fraction has the fourth power 4")

    # Five changes, each with the step that it breaks.
    want = [({"kind": "reverse", "arrow": "f"}, ("classify", "direction")), ({"kind": "origin", "point": [0, 0]}, ("identify", "origin")),
            ({"kind": "lift", "at": [-4, 0]}, ("restrict", "scale")), ({"kind": "omit", "term": "alpha"}, ("square", "input")),
            ({"kind": "map", "map": "double"}, ("identify", "inverse")), ({"kind": "lift", "at": [-81, 0]}, (None, ""))]
    for change, result in want:
        check(breaks(change) == result, f"the change {change['kind']} breaks {result[0]}")
    check(doubling() == 4, "x ↦ 2x sends the four rational points to O")
    print(f"VI02: {w['source']['equation']} and {w['lift']['equation']} by {w['map']}, five changes that break a step, four curves over the j-line")


if __name__ == "__main__":
    main()
