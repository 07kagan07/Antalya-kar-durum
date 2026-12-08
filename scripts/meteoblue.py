"""Fetch Meteoblue basic-1h forecasts for every point in index.html into data/meteoblue.json.

The API key comes from the MB_KEY environment variable (a GitHub Actions secret) and is never
written anywhere. Points are read from the REGIONS list in index.html, so a new region there is
picked up automatically.
"""
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "meteoblue.json"
POINT_RE = re.compile(r"\{ad:'[^']*',lat:([\d.]+),lon:([\d.]+),el:(\d+)\}")


def points():
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    found = POINT_RE.findall(html)
    if not found:
        sys.exit("index.html içinde nokta bulunamadı")
    return [(float(a), float(o), int(e)) for a, o, e in found]


def fetch(key, lat, lon, el):
    q = urllib.parse.urlencode({
        "apikey": key, "lat": lat, "lon": lon, "asl": el,
        "format": "json", "tz": "Europe/Istanbul", "forecast_days": 7,
    })
    url = "https://my.meteoblue.com/packages/basic-1h?" + q
    for attempt in range(3):
        try:
            with urllib.request.urlopen(url, timeout=40) as r:
                d = json.load(r)
            if d.get("error"):
                raise RuntimeError(d.get("error_message", "meteoblue hatası"))
            return d
        except Exception as e:  # noqa: BLE001 - report and retry
            err = e
            time.sleep(3 * (attempt + 1))
    raise RuntimeError(str(err))


def main():
    key = os.environ.get("MB_KEY", "").strip()
    if not key:
        sys.exit("MB_KEY ortam değişkeni yok")
    out, run, failed = {}, None, 0
    for lat, lon, el in points():
        k = f"{lat},{lon},{el}"
        try:
            d = fetch(key, lat, lon, el)
        except Exception as e:  # noqa: BLE001
            failed += 1
            print(f"{k}: {e}", file=sys.stderr)
            continue
        b = d["data_1h"]
        run = d["metadata"].get("modelrun_utc", run)
        out[k] = {
            "time": [t.replace(" ", "T") for t in b["time"]],
            "T": b["temperature"],
            "P": b["precipitation"],
            "sf": b["snowfraction"],
            "pp": b.get("precipitation_probability"),
            "ws": [None if v is None else round(v * 3.6, 1) for v in b["windspeed"]],
        }
        print(f"{k}: ok")
    if not out:
        sys.exit("hiçbir nokta alınamadı, dosya değiştirilmedi")
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps({
        "updated": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ"),
        "modelrun_utc": run,
        "points": out,
    }, separators=(",", ":")), encoding="utf-8")
    print(f"{len(out)} nokta yazıldı, {failed} hata")


if __name__ == "__main__":
    main()
