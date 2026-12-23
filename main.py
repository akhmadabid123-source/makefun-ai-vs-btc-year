#!/usr/bin/env python3
"""Writes the one-line AI-stocks-or-Bitcoin call to /output/entry.txt."""
import os  # stdlib only; deterministic, no network

LINE = (
    "Bitcoin wins the next year: AI stocks must depreciate $400B of GPUs "
    "before they earn it back, while 21 million coins collect fresh ETF "
    "and treasury bids and issue nothing new."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
