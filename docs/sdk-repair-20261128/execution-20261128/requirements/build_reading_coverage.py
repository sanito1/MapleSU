"""Merge actual full-text reading receipts; do not infer acceptance from reading."""
import csv
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent
SCRATCH = ROOT / ".scratch/sdk-complete-repair-20261128/requirements"


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def file_record(path):
    data = path.read_bytes()
    return {"path": path.relative_to(ROOT).as_posix(), "bytes": len(data),
            "sha256": hashlib.sha256(data).hexdigest()}


records = []


def add_source(path, ranges, receipts, expected_sha=None):
    path = Path(path)
    path = path if path.is_absolute() else ROOT / path
    lines = len(path.read_text(encoding="utf-8-sig").splitlines())
    if ranges and isinstance(ranges[0], int):
        ranges = [ranges]
    covered = set()
    for start, end in ranges:
        assert 1 <= start <= end <= lines, (path, start, end, lines)
        covered.update(range(start, end + 1))
    assert covered == set(range(1, lines + 1)), path
    actual = file_record(path)
    if expected_sha:
        assert actual["sha256"] == expected_sha.lower(), path
    records.append({**actual, "lines": lines, "rawTextFullyRead": True,
                    "coveredLineRanges": ranges, "missingRanges": [],
                    "receiptFiles": [file_record(item) for item in receipts],
                    "productAcceptance": False})


progress_path = SCRATCH / "reader-progress/READING-RECEIPT.json"
for source in read(progress_path)["sources"]:
    assert source["fullOriginalRead"] and not source["missingRanges"]
    span = source["contiguousCoverage"]
    add_source(source["path"], [[span["start"], span["end"]]], [progress_path], source["sha256"])
supplement_path = SCRATCH / "reader-requirements/SUPPLEMENTAL-FULL-READ-RECEIPT-original-reader-20261128.json"
for source in read(supplement_path)["inputs"]:
    assert source["fullyRead"]
    add_source(source["path"], source["boundedFullTextReadRanges"], [supplement_path], source["sha256"])

audit1_path = SCRATCH / "reader-requirements/AUDIT-RANGE-FULL-READ-RECEIPT-original-reader-20261128.json"
audit2_path = SCRATCH / "reader-progress/AUDIT-4001-8336-READING-RECEIPT.json"
audit1, audit2 = read(audit1_path), read(audit2_path)
assert audit1["assignedRangeFullyRead"] and audit1["gapCount"] == 0
assert audit2["coverage"]["fullOriginalReadOfAssignedRange"] and audit2["coverage"]["reachedEof"]
assert not audit2["coverage"]["omittedRanges"]
assert all(item["complete"] for item in audit2["coverage"]["truncationRepairs"])
assert audit1["source"]["sha256"].lower() == audit2["source"]["sha256Before"].lower() == audit2["source"]["sha256After"].lower()
first, second = audit1["assignedRange"], audit2["assignedRange"]
assert first["startLine"] == 1 and first["endLine"] + 1 == second["start"]
assert second["end"] == audit1["source"]["totalLines"]
add_source(audit1["source"]["path"], [[first["startLine"], first["endLine"]],
           [second["start"], second["end"]]], [audit1_path, audit2_path], audit1["source"]["sha256"])
records[-1]["truncationRepairs"] = audit2["coverage"]["truncationRepairs"]

acceptance_path = SCRATCH / "reader-requirements/ACCEPTANCE-FULL-READ-RECEIPT-original-reader-20261128.json"
acceptance = read(acceptance_path)
assert acceptance["fullOriginalRead"] and acceptance["fullProcedureExpectedTextRead"]
assert acceptance["eofReached"] and not acceptance["truncated"]
assert acceptance["recordCount"] == acceptance["uniqueIdCount"] == 142 and acceptance["fieldCount"] == 12
add_source(acceptance["source"]["path"], [[item["startLine"], item["endLine"]]
           for item in acceptance["readRanges"]], [acceptance_path], acceptance["source"]["sha256"])
readme_path = ROOT / "docs/sdk-repair-20261128/README.md"
add_source(readme_path, [[1, len(readme_path.read_text(encoding="utf-8-sig").splitlines())]], [])
records[-1]["directRawToolObservation"] = {
    "toolChunk": "8c67e6",
    "method": "Complete Get-Content -Raw output read in the requirements continuation; no omitted or truncated lines."}
assert len(records) == 14 and len({item["path"] for item in records}) == 14

matrix = read(ROOT / "docs/sdk-repair-20261128/inputs/DEVELOPMENT-MATRIX.json")
matrix_sources = []
for source in matrix["sources"]:
    actual = file_record(ROOT / source["path"])
    assert actual["bytes"] == source["bytes"] and actual["sha256"] == source["sha256"]
    equivalent = [item["path"] for item in records if item["sha256"] == actual["sha256"]]
    assert equivalent, source["path"]
    matrix_sources.append({**actual, "fullTextCoverageBoundByEqualBytesSha256": equivalent})

structured = []
for source in read(ROOT / "docs/sdk-repair-20261128/INPUT-PROVENANCE.json")["inputs"]:
    if "/inputs/" not in source["path"]:
        continue
    path = ROOT / source["path"]
    actual = file_record(path)
    assert actual["bytes"] == source["exportedBytes"] and actual["sha256"] == source["exportedSha256"]
    entry = {**actual, "format": path.suffix, "wholeFileLoaded": True,
             "humanFullRawTextRead": any(item["path"] == source["path"] for item in records)}
    if path.suffix == ".json":
        entry.update(completeJsonParse=True, topLevelType=type(read(path)).__name__)
    elif path.suffix == ".jsonl":
        values = [json.loads(line) for line in path.read_text(encoding="utf-8-sig").splitlines()]
        entry.update(completeJsonlParse=True, records=len(values))
    elif path.suffix == ".csv":
        with path.open(encoding="utf-8-sig", newline="") as stream:
            values = list(csv.DictReader(stream))
        entry.update(completeCsvParse=True, records=len(values))
    else:
        path.read_text(encoding="utf-8-sig")
    structured.append(entry)
assert len(structured) == 17

coverage = {
    "schema": "maplesu-original-reading-coverage/1", "createdUtc": datetime.now(timezone.utc).isoformat(),
    "scope": "Full raw-text reading receipts and whole structured-file parsing; no production or device acceptance",
    "rawTextSources": records, "rawTextSourceCount": len(records),
    "portableInputsLoadedAndHashMatched": structured, "matrixOriginalSources": matrix_sources,
    "matrixSourceFullTextCoverageComplete": True, "allRequestedOriginalTextRead": True,
    "meaningOfRequestedOriginalText": "Fourteen enumerated text documents/CSV, including the full AUDIT, requirements/progress and all 142 procedures/expected. Structured matrix/ledger/JSON sources are separately recorded as complete parses, not independent human line-by-line reads.",
    "additionalReadingReceiptFiles": [file_record(SCRATCH / "reader-requirements/FULL-READ-RECEIPT-original-reader-20261128.json")],
    "sourceAliasResolution": {
        "requestedPath": "docs/development/SDK-COMPLETE-REPAIR-DEVELOPMENT-20261128.md",
        "requestedPathExists": (ROOT / "docs/development/SDK-COMPLETE-REPAIR-DEVELOPMENT-20261128.md").exists(),
        "actualExistingSource": "docs/sdk-repair-20261128/SDK-COMPLETE-REPAIR-DEVELOPMENT-20261128.md",
        "fullReadAndHashBound": True},
    "historicalDigestGapCount": 32, "historicalDigestRederivedFromReading": False,
    "fullOriginalItemsAcceptedThisRun": 0, "platformStopPreserved": "2026-11-27T18:15:46Z"}
(OUT / "READING-COVERAGE.json").write_text(
    json.dumps(coverage, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
print(json.dumps({"rawTextSources": len(records), "portableInputs": len(structured),
                  "matrixSources": len(matrix_sources), "auditCoverage": [1, 8336],
                  "coverage": file_record(OUT / "READING-COVERAGE.json")}))
