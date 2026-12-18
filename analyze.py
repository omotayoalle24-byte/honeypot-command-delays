"""Audit the reported ANOVA and Tukey tables using only aggregate data."""
import json
import math
from pathlib import Path

RESULTS = Path(__file__).with_name("results.json")


def summarize(table):
    """Recover sample size, F, and eta squared from one-way ANOVA output."""
    between, within = table["between_ss"], table["within_ss"]
    df1, df2 = table["between_df"], table["within_df"]
    n = df1 + df2 + 1
    f_ratio = (between / df1) / (within / df2)
    eta_sq = between / (between + within)
    if not math.isclose(f_ratio, table["f"], abs_tol=1e-6):
        raise ValueError("F statistic disagrees with the source table")
    return n, f_ratio, eta_sq


def comparisons(rows):
    """Check all pairwise intervals. Return delay minus control, in seconds."""
    seen = set()
    contrasts = {}
    for a, b, diff, low, high, reject in rows:
        pair = tuple(sorted((a, b)))
        if pair in seen or a == b:
            raise ValueError(f"Invalid or duplicate comparison: {pair}")
        seen.add(pair)
        if not low <= diff <= high or (low > 0 or high < 0) != reject:
            raise ValueError(f"Inconsistent Tukey interval: {pair}")
        if b == 0:
            # Tukey reports group 2 minus group 1. Flip both interval endpoints.
            contrasts[a] = (-diff, -high, -low)
        elif a == 0:
            contrasts[b] = (diff, low, high)
    if seen != {(0, 1), (0, 2), (0, 5), (1, 2), (1, 5), (2, 5)}:
        raise ValueError("Expected all six comparisons for four conditions")
    return contrasts


def main():
    results = json.loads(RESULTS.read_text(encoding="utf-8"))
    print(results["outcome"])
    for sample, table in results["anova"].items():
        n, f_ratio, eta_sq = summarize(table)
        print(f"{sample:>10}  n={n:,}  F={f_ratio:.4f}  "
              f"reported p={table['p']:.6g}  eta²={eta_sq:.3%}")
    print("\nDelay    Mean difference vs control    Tukey 95% interval")
    for delay, (diff, low, high) in sorted(comparisons(results["tukey_sessions"]).items()):
        print(f"{delay:>3} s              {diff:+.4f} s            [{low:+.4f}, {high:+.4f}] s")


if __name__ == "__main__":
    main()
