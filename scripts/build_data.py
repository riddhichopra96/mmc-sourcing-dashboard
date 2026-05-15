"""Regenerate data.json from MMC's pipeline Excel files.

Usage:
    python scripts/build_data.py --pipeline path/to/Pipeline.xlsx --deals path/to/PipelineCompanies.xlsx

Reads the two source xlsx files, merges them, writes data/data.json.
This is the bridge between MMC's Excel-as-source-of-truth and the dashboard.
"""
import argparse
import json
from pathlib import Path
# TODO: implement extraction logic — for now, regeneration happens manually
# via the agent. Future versions will read xlsx + emit data.json directly.

def main():
    print("Stub. To regenerate data.json, re-run the dashboard extraction agent in Cowork.")
    print("Future implementation will read Pipeline.xlsx + Pipeline Companies.xlsx and emit data/data.json.")

if __name__ == "__main__":
    main()
