"""Build data/us-state-population.csv from the Census Bureau Vintage 2026 file in archive/.

    python3 scripts/build.py

Frozen snapshot: each vintage revises every year since 2020, so a new vintage (December each year) replaces this one:
download NST-EST<vintage>-ALLDATA.csv into archive/, update VINTAGE and rebuild.
"""
import csv, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
VINTAGE = 2026
SRC = ROOT / "archive" / f"NST-EST{VINTAGE}-ALLDATA.csv"
LEVEL = {"010": "nation", "020": "region", "030": "division", "040": "state"}
MEASURES = [("population", "POPESTIMATE{y}"), ("change", "NPOPCHG_{y}"), ("births", "BIRTHS{y}"), ("deaths", "DEATHS{y}"),
            ("natural_change", "NATURALCHG{y}"), ("international_migration", "INTERNATIONALMIG{y}"),
            ("domestic_migration", "DOMESTICMIG{y}"), ("net_migration", "NETMIG{y}"), ("residual", "RESIDUAL{y}")]


def main():
    rows = list(csv.DictReader(open(SRC, encoding="latin-1")))
    need = {"SUMLEV", "REGION", "DIVISION", "STATE", "NAME", "ESTIMATESBASE2020"} | {c.format(y=y) for _, c in MEASURES for y in range(2020, VINTAGE + 1)}
    if missing := need - set(rows[0]):
        raise SystemExit(f"columns missing: {sorted(missing)[:5]}")
    out = []
    for r in rows:
        level = LEVEL[r["SUMLEV"]]
        if r["STATE"] == "72":
            level = "territory"  # Puerto Rico: not in the US, region or division totals
        name = r["NAME"].replace(" Region", "")
        prev = int(r["ESTIMATESBASE2020"])
        for y in range(2020, VINTAGE + 1):
            v = {k: int(r[c.format(y=y)]) for k, c in MEASURES}
            if v["population"] - prev != v["change"]:
                raise SystemExit(f"{name} {y}: population change does not add up")
            if v["natural_change"] + v["net_migration"] + v["residual"] != v["change"] or v["births"] - v["deaths"] != v["natural_change"]:
                raise SystemExit(f"{name} {y}: components do not add up")
            prev = v["population"]
            out.append({"year": y, "area": name, "area_type": level, "fips": r["STATE"] if level in ("state", "territory") else "", **v})
    states = [r for r in out if r["area_type"] == "state" and r["year"] == VINTAGE]
    us = next(r for r in out if r["area_type"] == "nation" and r["year"] == VINTAGE)
    if len(states) != 51 or sum(r["population"] for r in states) != us["population"]:
        raise SystemExit("50 states plus DC do not add up to the US total")
    order = {"nation": 0, "region": 1, "division": 2, "state": 3, "territory": 4}
    out.sort(key=lambda r: (r["year"], order[r["area_type"]], r["area"]))
    with open(ROOT / "data" / "us-state-population.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(out)
    print(len(out), "rows")


if __name__ == "__main__":
    main()
