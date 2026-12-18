"""Build data/weekly.csv and data/seasons.csv from the Delphi FluView responses in archive/."""
import csv, datetime, glob, json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
A, D = os.path.join(ROOT, "archive"), os.path.join(ROOT, "data")
NAMES = {"nat": "national", **{f"hhs{i}": f"HHS region {i}" for i in range(1, 11)}}


def week_start(epiweek):
    """Sunday starting an MMWR week (week 1 is the Sunday-Saturday week containing 4 January)."""
    y, w = divmod(epiweek, 100)
    jan4 = datetime.date(y, 1, 4)
    first = jan4 - datetime.timedelta(days=(jan4.weekday() + 1) % 7)
    return first + datetime.timedelta(weeks=w - 1)


def season(epiweek):
    y, w = divmod(epiweek, 100)
    s = y if w >= 40 else y - 1
    return f"{s}-{(s + 1) % 100:02d}"


rows = []
for path in sorted(glob.glob(os.path.join(A, "fluview-*.json"))):
    d = json.load(open(path))
    assert d["result"] == 1
    for e in d["epidata"]:
        rows.append({
            "region": NAMES[e["region"]], "epiweek": e["epiweek"], "week_start": week_start(e["epiweek"]).isoformat(),
            "season": season(e["epiweek"]), "weighted_ili_pct": "" if e["wili"] is None else f"{e['wili']:.2f}",
            "ili_pct": "" if e["ili"] is None else f"{e['ili']:.2f}", "ili_visits": e["num_ili"], "patients": e["num_patients"],
            "providers": e["num_providers"], "release_date": e["release_date"],
        })
order = {v: i for i, v in enumerate(NAMES.values())}
rows.sort(key=lambda r: (order[r["region"]], r["epiweek"]))
cols = ["region", "epiweek", "week_start", "season", "weighted_ili_pct", "ili_pct", "ili_visits", "patients", "providers", "release_date"]
with open(os.path.join(D, "weekly.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, cols, lineterminator="\n")
    w.writeheader()
    w.writerows(rows)

# national season peaks
nat = [r for r in rows if r["region"] == "national" and r["weighted_ili_pct"]]
latest = max(r["epiweek"] for r in nat)
seasons = {}
for r in nat:
    s = seasons.setdefault(r["season"], {"weeks": 0, "peak": None})
    s["weeks"] += 1
    if s["peak"] is None or float(r["weighted_ili_pct"]) > float(s["peak"]["weighted_ili_pct"]):
        s["peak"] = r
with open(os.path.join(D, "seasons.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["season", "peak_weighted_ili_pct", "peak_week_start", "peak_epiweek", "weeks_reported", "complete"])
    for k, s in sorted(seasons.items()):
        complete = int(k[:4]) + 1 <= latest // 100 and not (latest // 100 == int(k[:4]) + 1 and latest % 100 < 39)
        w.writerow([k, s["peak"]["weighted_ili_pct"], s["peak"]["week_start"], s["peak"]["epiweek"], s["weeks"], "true" if complete else "false"])
print(len(rows), "rows;", len(seasons), "seasons; latest", latest)
