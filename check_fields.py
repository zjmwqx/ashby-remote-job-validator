"""Count workplace fields in an Ashby board export supplied by its operator."""

import argparse
import json
from collections import Counter
from pathlib import Path


def count_fields(board):
    if not isinstance(board, dict) or not isinstance(board.get("jobs"), list):
        raise ValueError("Expected an Ashby export containing a jobs array.")
    totals = Counter()
    for job in board["jobs"]:
        if not isinstance(job, dict):
            raise ValueError("Each job must be an object.")
        if job.get("isListed") is not True:
            continue
        totals["listed_jobs"] += 1
        workplace = job.get("workplaceType")
        if workplace not in ("Remote", "Hybrid", "OnSite"):
            totals["missing_or_unknown_workplace_type"] += 1
        if job.get("isRemote") is True:
            totals["isRemote_true"] += 1
            if workplace == "Hybrid":
                totals["isRemote_true_and_Hybrid"] += 1
    return {key: totals[key] for key in ("listed_jobs", "isRemote_true",
            "isRemote_true_and_Hybrid", "missing_or_unknown_workplace_type")}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("board", type=Path)
    args = parser.parse_args()
    try:
        board = json.loads(args.board.read_text(encoding="utf-8-sig"))
        print(json.dumps(count_fields(board), indent=2))
    except (OSError, ValueError) as exc:
        parser.exit(2, f"Could not read this board: {exc}\n")
