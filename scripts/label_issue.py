#!/usr/bin/env python3
"""Auto-label newly opened issues based on keywords in title/body.

Rules:
  - contains "error" -> label "bug"
  - contains "add"   -> label "feature"

The script reads JSON from stdin (the issue payload) and prints the list of
labels to apply. It is designed to be invoked from a GitHub Actions workflow.
"""
import json
import sys


def determine_labels(issue):
    text = ((issue.get("title") or "") + " " + (issue.get("body") or "")).lower()
    labels = []
    if "error" in text:
        labels.append("bug")
    if "add" in text:
        labels.append("feature")
    return labels


if __name__ == "__main__":
    payload = json.load(sys.stdin)
    print(",".join(determine_labels(payload)))
