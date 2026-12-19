"""Build life expectancy at birth by European region (NUTS 0, 1 and 2), for everyone, men and women, from Eurostat
table demo_r_mlifexp (Life expectancy by age, sex and NUTS 2 region), via Eurostat's JSON-stat API (age under 1).

Writes data/eu-regional-life-expectancy.csv: one row per area and year with any value, with Eurostat's flags
(b break in series, e estimated, p provisional). Standard library only. Run: python3 scripts/build.py
"""
import csv
import json
import re
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
URL = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/demo_r_mlifexp?age=Y_LT1&unit=YR&lang=en"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
COL = {"T": "life_expectancy", "M": "life_expectancy_men", "F": "life_expectancy_women"}


def level(geo):
    if not re.fullmatch(r"[A-Z]{2}[0-9A-Z]{0,2}", geo) or geo.startswith(("EU", "EA", "EFTA")):
        return "aggregate"
    return {2: "country", 3: "nuts1", 4: "nuts2"}[len(geo)]


def main():
    req = urllib.request.Request(URL, headers={"User-Agent": UA})
    d = json.loads(urllib.request.urlopen(req, timeout=300).read())
    ids, size = d["id"], d["size"]
    assert ids == ["freq", "unit", "sex", "age", "geo", "time"], ids
    cats = {k: sorted(d["dimension"][k]["category"]["index"].items(), key=lambda kv: kv[1]) for k in ids}
    labels = d["dimension"]["geo"]["category"]["label"]
    values, status = d["value"], d.get("status", {})
    rows = {}
    for flat, v in values.items():
        i, idx = int(flat), []
        for n in reversed(size):
            idx.append(i % n)
            i //= n
        idx.reverse()
        key = {k: cats[k][j][0] for k, j in zip(ids, idx)}
        geo, year = key["geo"], int(key["time"])
        row = rows.setdefault((geo, year), {"geo": geo, "name": labels[geo], "country": labels.get(geo[:2], ""), "level": level(geo), "year": year, "flags": set()})
        row[COL[key["sex"]]] = f"{v:g}"
        row["flags"].update(status.get(flat, ""))
    out = sorted(rows.values(), key=lambda r: (r["geo"], r["year"]))
    assert len({r["geo"] for r in out if r["level"] == "nuts2"}) > 200
    assert all(r["country"] for r in out), {r["geo"] for r in out if not r["country"]}
    with open(ROOT / "data" / "eu-regional-life-expectancy.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["geo", "name", "country", "level", "year", *COL.values(), "flags"])
        for r in out:
            w.writerow([r["geo"], r["name"], r["country"], r["level"], r["year"], *(r.get(c, "") for c in COL.values()), "".join(sorted(r["flags"]))])
    print(f"{len(out)} rows, {len({r['geo'] for r in out})} areas, {min(r['year'] for r in out)}..{max(r['year'] for r in out)}")


if __name__ == "__main__":
    main()
