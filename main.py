"""Entry program for make.fun: writes the one-line entry to /output/entry.txt.
Deterministic, stdlib only, no network, no clock, no files outside the repo.\n"""
import os

LINE = 'v2.0.1 — Fixed: alarm now snoozes itself. Known issue: the 3 a.m. wake-up is still in production, and the chair has officially become a wardrobe.'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
