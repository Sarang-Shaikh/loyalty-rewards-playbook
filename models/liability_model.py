"""Points liability model for a loyalty programme.

Projects 12 months of points issued, redeemed, expired and outstanding,
and the liability that results. Change the inputs, run the script, and
read the new CSV. Standard library only. All figures are illustrative.

Usage:
    python liability_model.py                    # print the default model
    python liability_model.py --earn-rate 2      # change an input
    python liability_model.py --out my-model.csv # write to a file

See 02-points-economics.md for the formulas.
"""

import argparse
import csv
import sys

DEFAULTS = {
    "members": 10000,
    "monthly_spend": 50.0,
    "earn_rate": 1.0,
    "cost_per_point": 0.01,
    "expected_redemption_rate": 0.80,
    "monthly_redemption_share": 0.18,
    "monthly_expiry_share": 0.0,
    "months": 12,
}

COLUMNS = [
    "month",
    "members",
    "member_sales",
    "earn_rate",
    "points_issued",
    "points_redeemed",
    "points_expired",
    "points_outstanding",
    "cost_per_point",
    "expected_redemption_rate",
    "reward_cost",
    "liability",
]


def project(**overrides):
    """Return one dict per month. Unknown inputs raise KeyError."""
    for key in overrides:
        if key not in DEFAULTS:
            raise KeyError(key)
    p = dict(DEFAULTS, **overrides)
    if not 0 <= p["expected_redemption_rate"] <= 1:
        raise ValueError("expected_redemption_rate must be between 0 and 1")
    if p["monthly_redemption_share"] + p["monthly_expiry_share"] > 1:
        raise ValueError("redemption and expiry shares cannot exceed 1 together")
    rows = []
    outstanding = 0
    for month in range(1, int(p["months"]) + 1):
        sales = p["members"] * p["monthly_spend"]
        issued = round(sales * p["earn_rate"])
        # Redemption and expiry apply to the opening balance of the month.
        redeemed = round(outstanding * p["monthly_redemption_share"])
        expired = round(outstanding * p["monthly_expiry_share"])
        outstanding = outstanding + issued - redeemed - expired
        rows.append({
            "month": month,
            "members": int(p["members"]),
            "member_sales": round(sales, 2),
            "earn_rate": p["earn_rate"],
            "points_issued": issued,
            "points_redeemed": redeemed,
            "points_expired": expired,
            "points_outstanding": outstanding,
            "cost_per_point": p["cost_per_point"],
            "expected_redemption_rate": p["expected_redemption_rate"],
            "reward_cost": round(redeemed * p["cost_per_point"], 2),
            "liability": round(outstanding * p["cost_per_point"] * p["expected_redemption_rate"], 2),
        })
    return rows


def write_csv(rows, handle):
    writer = csv.DictWriter(handle, fieldnames=COLUMNS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Project loyalty points liability.")
    for key, value in DEFAULTS.items():
        parser.add_argument("--" + key.replace("_", "-"), type=type(value), default=value)
    parser.add_argument("--out", default="-", help="CSV path, or - for standard output")
    args = vars(parser.parse_args(argv))
    out = args.pop("out")
    rows = project(**args)
    if out == "-":
        write_csv(rows, sys.stdout)
    else:
        with open(out, "w", newline="", encoding="utf-8") as handle:
            write_csv(rows, handle)


if __name__ == "__main__":
    main()
