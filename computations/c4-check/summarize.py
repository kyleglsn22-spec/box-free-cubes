#!/usr/bin/env python3
"""Summarise the 512 solver verdicts of the 17-cube reduction (paper section 4.2).
    python3 -I computations/c4-check/summarize.py
Each log line is one SAT case (`cube` 0..511). Some chunks were re-run (files ending -b); every case must be UNSAT."""
import glob, json, os, collections, sys
here = os.path.dirname(os.path.abspath(__file__))
res = collections.defaultdict(set); secs = {}
for f in sorted(glob.glob(os.path.join(here, "logs", "c4-chunk-*.jsonl"))):
    for line in open(f):
        line = line.strip()
        if line:
            r = json.loads(line)
            if "cube" in r:
                res[r["cube"]].add(r["result"]); secs[r["cube"]] = max(secs.get(r["cube"], 0), r.get("secs", 0))
missing = [c for c in range(512) if c not in res]
bad = [c for c, v in res.items() if v != {"UNSAT"}]
print("cases logged: %d of 512; all UNSAT: %s; missing: %s; not UNSAT: %s" % (len(res), not bad and not missing, missing, bad))
print("total solver time %.1f CPU-hours, hardest case %.1f hours" % (sum(secs.values()) / 3600, max(secs.values()) / 3600))
sys.exit(0 if not bad and not missing else 1)
