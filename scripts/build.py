"""Build data/weekly.csv and data/seasons.csv from CDC's ILINet downloads in archive/."""
import csv, datetime, io, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
A, D = os.path.join(ROOT, "archive"), os.path.join(ROOT, "data")


def week_start(y, w):
    """Sunday starting an MMWR week (week 1 is the Sunday-Saturday week containing 4 January)."""
    jan4 = datetime.date(y, 1, 4)
    first = jan4 - datetime.timedelta(days=(jan4.weekday() + 1) % 7)
    return first + datetime.timedelta(weeks=w - 1)


def season(y, w):
    s = y if w >= 40 else y - 1
    return f"{s}-{(s + 1) % 100:02d}"


rows = []
for name in ("national", "hhs-regions"):
    lines = open(os.path.join(A, f"ilinet-{name}.csv"), encoding="utf-8-sig").read().splitlines()[1:]  # first line is a title
    for r in csv.DictReader(io.StringIO("\n".join(lines))):
        patients = r["TOTAL PATIENTS"].strip()
        if patients in ("", "X", "0"):  # weeks not reported (October-May only before 2002-03) come as zeros
            continue
        y, w = int(r["YEAR"]), int(r["WEEK"])
        region = "national" if r["REGION TYPE"] == "National" else "HHS r" + r["REGION"][1:]
        rows.append({"region": region, "_wili": float(r["% WEIGHTED ILI"]), "epiweek": y * 100 + w,
                     "week_start": week_start(y, w).isoformat(), "season": season(y, w),
                     "weighted_ili_pct": f"{float(r['% WEIGHTED ILI']):.2f}", "ili_pct": f"{float(r['%UNWEIGHTED ILI']):.2f}",
                     "ili_visits": int(r["ILITOTAL"]), "patients": int(patients), "providers": int(r["NUM. OF PROVIDERS"])})
order = {"national": 0, **{f"HHS region {i}": i for i in range(1, 11)}}
rows.sort(key=lambda r: (order[r["region"]], r["epiweek"]))
cols = ["region", "epiweek", "week_start", "season", "weighted_ili_pct", "ili_pct", "ili_visits", "patients", "providers"]
with open(os.path.join(D, "weekly.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, cols, lineterminator="\n", extrasaction="ignore")
    w.writeheader()
    w.writerows(rows)

# national season peaks (compared on unrounded values)
nat = [r for r in rows if r["region"] == "national"]
latest = max(r["epiweek"] for r in nat)
seasons = {}
for r in nat:
    s = seasons.setdefault(r["season"], {"weeks": 0, "peak": r})
    s["weeks"] += 1
    if r["_wili"] > s["peak"]["_wili"]:
        s["peak"] = r
with open(os.path.join(D, "seasons.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["season", "season_start", "peak_weighted_ili_pct", "peak_week_start", "peak_epiweek", "weeks_reported", "complete"])
    for k, s in sorted(seasons.items()):
        end = (int(k[:4]) + 1) * 100 + 39
        w.writerow([k, int(k[:4]), s["peak"]["weighted_ili_pct"], s["peak"]["week_start"], s["peak"]["epiweek"], s["weeks"], "true" if latest >= end else "false"])
print(len(rows), "rows;", len(seasons), "seasons; latest", latest)
