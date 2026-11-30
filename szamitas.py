#!/usr/bin/env python3
"""Verify public aggregates and the disclosed author case study (Python 3.9+)."""
import csv
import json
from math import isclose
from pathlib import Path
from statistics import mean

DATA = Path(__file__).resolve().parent / "data"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def load_json(name):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def load_csv(name):
    with (DATA / name).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def check_positions(rows, expected_count, expected_present, expected_mrr):
    require(len(rows) == expected_count, "Unexpected author run count")
    require(len({r["run_id"] for r in rows}) == expected_count, "Duplicate run ID")
    positions = []
    for row in rows:
        require(row["author_present"] in {"true", "false"}, "Invalid presence flag")
        require(row["coi_flag"] == "true", "Missing author COI flag")
        pos = int(row["author_list_position"]) if row["author_list_position"] else None
        require((pos is not None) == (row["author_present"] == "true"), "Presence/position mismatch")
        require(pos is None or pos > 0, "Nonpositive observed position")
        positions.append(pos)
    observed = [p for p in positions if p is not None]
    reciprocal = [0 if p is None else 1 / p for p in positions]
    mrr = mean(reciprocal)
    require(len(observed) == expected_present, "Appearance count mismatch")
    require(isclose(mrr, expected_mrr, abs_tol=1e-12), "MRR mismatch")
    return {"runs": len(rows), "appearances": len(observed), "appearance_rate": len(observed) / len(rows),
            "mrr": mrr, "conditional_rr_mean": mean(1 / p for p in observed)}


def main():
    questions = load_json("question_bank.json")["questions"]
    published = load_json("aggregate_results.json")
    aggregates = load_csv("question_aggregates.csv")
    baseline = load_csv("author_runs.csv")
    repeats = load_csv("repeat_author_runs.csv")
    require(len(questions) == 26 and len(aggregates) == 26, "Query count mismatch")
    ids = {q["question_id"] for q in questions}
    require(len(ids) == 26 and {r["question_id"] for r in aggregates} == ids, "Query ID mismatch")
    require(sum(q["language"] == "hu" for q in questions) == 24, "Language count mismatch")
    require(sum(q["language"] == "en" for q in questions) == 2, "Language count mismatch")
    require(all(q["original_query"].strip() for q in questions), "Missing original query")
    require(all(q["english_translation"] for q in questions if q["language"] == "hu"), "Missing translation")
    target_ids = {t: {q["question_id"] for q in questions if q["target_type"] == t}
                  for t in ("individual", "organization")}
    require([len(target_ids[t]) for t in target_ids] == [21, 5], "Query target count mismatch")
    results = {}
    for target, expected_runs, expected_pairs in (("individual", 147, 395), ("organization", 35, 105)):
        rows = [r for r in aggregates if r["target_type"] == target]
        require({r["question_id"] for r in rows} == target_ids[target], "Target ID mismatch")
        for r in rows:
            n = int(r["nonempty_list_count"])
            require(int(r["run_count"]) == 7 and 0 <= n <= 7, "Run count mismatch")
            require(int(r["pair_count"]) == n * (n - 1) // 2, "Pair count mismatch")
            require(0 <= float(r["jaccard_mean"]) <= 1, "Invalid Jaccard")
        pairs = sum(int(r["pair_count"]) for r in rows)
        runs = sum(int(r["run_count"]) for r in rows)
        require((runs, pairs) == (expected_runs, expected_pairs), "Group counts mismatch")
        macro = mean(float(r["jaccard_mean"]) for r in rows)
        weighted = sum(float(r["jaccard_mean"]) * int(r["pair_count"]) for r in rows) / pairs
        ref = published["cross_system_jaccard"][target]
        # Query values are printed to 0.1 percentage point; published group means are also rounded.
        require(abs(macro - ref["query_mean_reported"]) <= 0.00101, "Macro mean outside rounding tolerance")
        require(abs(weighted - ref["pair_mean_reported"]) <= 0.00101, "Pair mean outside rounding tolerance")
        results[target] = {"runs": runs, "list_pairs": pairs, "macro_from_rounded_query_means": macro,
                           "pair_weighted_from_rounded_query_means": weighted}
    require(sum(int(r["run_count"]) for r in aggregates) == 182, "Baseline total mismatch")
    require(sum(int(r["nonempty_list_count"]) for r in aggregates) == 174, "Nonempty list count mismatch")
    require(sum(int(r["list_entry_count"]) for r in aggregates) == 832, "Entry count mismatch")
    systems = set(published["systems"])
    require(len(systems) == 7, "System count mismatch")
    require({(r["question_id"], r["ai_system"]) for r in baseline} ==
            {(q, s) for q in target_ids["individual"] for s in systems}, "Baseline author grid mismatch")
    require(all(r["sample_type"] == "baseline" for r in baseline), "Baseline sample type mismatch")
    require(all(r["sample_type"] == "repeat" and r["question_id"] == "Q1-HU" for r in repeats), "Repeat sample mismatch")
    require({r["ai_system"] for r in repeats} == {"CHATGPT", "GEMINI"}, "Repeat system mismatch")
    results["author_baseline"] = check_positions(baseline, 147, 119, published["author_case_study"]["mrr"])
    results["author_repeat"] = check_positions(repeats, 8, 6, 0.43125)
    results["author_repeat_by_system"] = {
        system: check_positions([r for r in repeats if r["ai_system"] == system], 4, count, mrr)
        for system, count, mrr in (("CHATGPT", 4, 0.6875), ("GEMINI", 2, 0.175))}
    results["candidate_url_coverage_from_reported_counts"] = 170 / 182
    results["author_hostname_cooccurrence_from_reported_counts"] = 102 / 119
    results["status"] = "PASS"
    results["scope"] = "Public aggregate arithmetic and author positions only; raw third-party lists and URL records unavailable. Jaccard averages reconstructed from rounded query means are approximate."
    print(json.dumps(results, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
