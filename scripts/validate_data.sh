#!/usr/bin/env bash
# Simple sanity checks for CSVs and JSON structure.
set -euo pipefail

fail=0
for f in data/campaign1_results.csv data/campaign2_results.csv data/summary_metrics.csv; do
  if [ ! -s "$f" ]; then
    echo "Missing or empty: $f"; fail=1
  fi
done

if ! grep -q "click_through_rate" data/summary_metrics.csv; then
  echo "Expected metric not found in summary_metrics.csv"; fail=1
fi

if ! grep -q '"campaign":"C1"' data/raw_events_sample.json; then
  echo "Expected C1 events not found in raw_events_sample.json"; fail=1
fi

if ! grep -q '"campaign":"C2"' data/raw_events_sample.json; then
  echo "Expected C2 events not found in raw_events_sample.json"; fail=1
fi

if [ $fail -eq 0 ]; then
  echo "All data files passed basic validation."
else
  echo "Validation failures occurred." >&2
  exit 1
fi
