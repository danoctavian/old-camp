"""Illustrative cost and output demand for one shared inference host. Python 3."""
import argparse
import math
from decimal import Decimal, ROUND_HALF_UP


def nonnegative(value):
    n = float(value)
    if not math.isfinite(n) or n < 0:
        raise argparse.ArgumentTypeError("expected a finite nonnegative number")
    return n


def positive(value):
    n = nonnegative(value)
    if not n:
        raise argparse.ArgumentTypeError("expected a positive number")
    return n


def money(value):
    return Decimal(str(value)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.ArgumentDefaultsHelpFormatter)
    for name, default, kind, help_text in [
        ("price", 7300, nonnegative, "installed cost in dollars"),
        ("months", 36, positive, "amortization period"),
        ("watts", 100, nonnegative, "24-hour average wall power"),
        ("kwh", 0.20, nonnegative, "dollars per kWh"),
        ("ops", 0, nonnegative, "monthly labor, backups and other costs"),
        ("rental", 0.79, positive, "comparable rental dollars per hour"),
        ("requests", 30, nonnegative, "model calls per person per workday"),
        ("output", 800, nonnegative, "generated tokens per call including reasoning"),
        ("hours", 8, positive, "active hours per workday"),
        ("burst", 5, positive, "peak demand multiplier"),
        ("rate", 0, nonnegative, "measured aggregate output tokens/s under representative load"),
    ]:
        parser.add_argument("--" + name, default=default, type=kind, help=help_text)
    parser.add_argument("--seats", nargs="+", type=int, default=[10, 15, 20], help="group sizes")
    a = parser.parse_args()
    if min(a.seats) < 1 or a.hours > 24 or a.burst < 1:
        parser.error("use positive seats, at most 24 hours, and burst >= 1")
    power = a.watts / 1000 * (365 * 24 / 12) * a.kwh
    monthly = a.price / a.months + power + a.ops
    print(f"Power ${money(power)}/mo | total ${money(monthly)}/mo | term ${money(monthly*a.months)}")
    print(f"Equivalent rental hours/mo {monthly/a.rental:.1f} (before rental extras)")
    for n in a.seats:
        daily = n * a.requests * a.output
        avg = daily / (a.hours * 3600)
        peak = avg * a.burst
        load = f" | peak / measured capacity {peak/a.rate:.0%}" if a.rate else ""
        print(f"{n} seats | ${money(Decimal(str(monthly))/n)}/seat/mo | {daily:,.0f} tokens/day | "
              f"{avg:.1f} avg, {peak:.1f} peak output tokens/s{load}")


if __name__ == "__main__":
    main()
