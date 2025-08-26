#!/usr/bin/env python3
import csv
from datetime import datetime

c1 = {}
c2 = {}
with open('data/campaign1_results.csv', newline='') as f:
    for row in csv.DictReader(f):
        c1[row['metric']] = row

with open('data/campaign2_results.csv', newline='') as f:
    for row in csv.DictReader(f):
        c2[row['metric']] = row

def pct(v):
    return f"{float(v)*100:.0f}%"

lines = []
lines.append("# Executive Summary — Phishing Simulation & User Awareness (Generated)")
lines.append("")
lines.append(f"**Generated:** {datetime.utcnow().isoformat()}Z")
lines.append("")
lines.append("## Key Outcomes")
lines.append(f"- **CTR:** {pct(c1['click_through_rate']['value'])} → {pct(c2['click_through_rate']['value'])}")
lines.append(f"- **Credential Submits:** {pct(c1['credential_submit_rate']['value'])} → {pct(c2['credential_submit_rate']['value'])}")
lines.append(f"- **Report Rate:** {pct(c1['report_rate']['value'])} → {pct(c2['report_rate']['value'])}")
lines.append("")
lines.append("## Artifacts")
lines.append("- `images/results_overview.svg` — Result chart")
lines.append("- `data/` — Aggregates and sample raw events")
open('reports/executive_summary.md','w',encoding='utf-8').write("\n".join(lines))
print("Wrote reports/executive_summary.md")
