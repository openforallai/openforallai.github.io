#!/usr/bin/env python3
"""Rebuilds data/chip_inference.csv from SemiAnalysis InferenceX's public API.

Run it from the repository root: `python3 scripts/fetch_inferencex.py`.
It needs no key. It replaces the rows for each model it fetches with the
chips' current best curves (SemiAnalysis's "optimal" view) and keeps every
other model's rows. Old values stay in git history.

Every number comes straight from the API; nothing is computed here.
"""
import csv
import json
import sys
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

API = "https://inferencex.semianalysis.com/api/v1/views/inference"
OUT = Path(__file__).resolve().parent.parent / "data" / "chip_inference.csv"
COLUMNS = [
    "chip", "maker", "software", "model", "benchmark", "latency_p90_s",
    "tokens_per_s_per_mw", "tokens_per_s_per_chip", "usd_per_m_tokens_owner",
    "usd_per_m_tokens_rental", "date", "source_url", "notes",
]
# InferenceX model name -> the model's name in benchmarks.csv.
MODELS = {"Muse-Spark-Open": "Muse Spark Open"}


def view(model, metric):
    q = {
        "model": model, "scenario": "agentic-traces", "metric": f"y_{metric}",
        "xmode": "e2e", "percentile": "p90", "optimal": "true", "format": "json",
    }
    url = f"{API}?{urllib.parse.urlencode(q)}"
    req = urllib.request.Request(url, headers={"User-Agent": "openforallai-tracker"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return url, json.load(r)


def prices():
    req = urllib.request.Request("https://inferencex.semianalysis.com/api/v1/views/options", headers={"User-Agent": "openforallai-tracker"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return {h["key"]: h.get("costPerHour") or {} for h in json.load(r)["hardware"]}


def rows_for(model, price):
    url, base = view(model, "tpPerMw")
    cost = {m: {p["id"]: p["y"] for s in view(model, m)[1]["series"] for p in s["points"]} for m in ("costh", "costr")}
    out = []
    for s in base["series"]:
        chip, _, software = s["label"].partition(" (")
        for p in sorted(s["points"], key=lambda p: p["x"]):
            m = p["metrics"]
            run = f"https://github.com/SemiAnalysisAI/InferenceX/actions/runs/{p['runId']}" if p.get("runId") else ""
            note = f"InferenceX point {p['id']}, {p['precision']}, concurrency {p['concurrency']}"
            note += f"; run {run}" if run else "; no public GitHub run listed for this point"
            c = price.get(s["gpu"], {})
            note += (f"; costs from the same query with metric=y_costh (owner) and y_costr (rental),"
                     f" at SemiAnalysis's ${c.get('h')}/hr owner and ${c.get('r')}/hr rental per chip")
            out.append({
                "chip": chip, "maker": s["vendor"], "software": software.rstrip(")"),
                "model": MODELS.get(model, model), "benchmark": "InferenceX AgentX",
                "latency_p90_s": f"{p['x']:.2f}",
                "tokens_per_s_per_mw": str(round(m["tpPerMw"])),
                "tokens_per_s_per_chip": str(round(m["tpPerGpu"])),
                "usd_per_m_tokens_owner": f"{cost['costh'][p['id']]:.4f}" if p["id"] in cost["costh"] else "",
                "usd_per_m_tokens_rental": f"{cost['costr'][p['id']]:.4f}" if p["id"] in cost["costr"] else "",
                "date": p["date"], "source_url": url, "notes": note,
            })
    return out


def main():
    models = sys.argv[1:] or list(MODELS)
    keep = []
    if OUT.exists():
        with OUT.open(newline="") as f:
            keep = [r for r in csv.DictReader(f) if r["model"] not in {MODELS.get(m, m) for m in models}]
    price = prices()
    new = [r for m in models for r in rows_for(m, price)]
    with OUT.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS, lineterminator="\n")
        w.writeheader()
        w.writerows(keep + new)
    kst = datetime.now(timezone(timedelta(hours=9))).date()
    print(f"{len(new)} rows for {', '.join(models)} written to {OUT.name} (read {kst} KST)")


if __name__ == "__main__":
    main()
