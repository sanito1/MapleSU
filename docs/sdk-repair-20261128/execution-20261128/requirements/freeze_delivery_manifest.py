"""Freeze this ledger delivery and its actual receipts, not product acceptance."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent
SCRATCH = ROOT / ".scratch/sdk-complete-repair-20261128/requirements"


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def file_record(path):
    data = path.read_bytes()
    return {"path": path.relative_to(ROOT).as_posix(), "bytes": len(data),
            "sha256": hashlib.sha256(data).hexdigest()}


summary = read_json(OUT / "SUMMARY.json")
integrity = read_json(OUT / "INPUT-INTEGRITY.json")
validation = read_json(OUT / "INTEGRITY-VALIDATION.json")
coverage = read_json(OUT / "READING-COVERAGE.json")
assert summary["rows"] == 465 and summary["fullOriginalItemsAcceptedThisRun"] == 0
assert integrity["unexplainedRecordMismatchCount"] == 0
assert validation["allGuardsVerified"] and validation["liveInputsUnchanged"]
assert coverage["matrixSourceFullTextCoverageComplete"]
assert coverage["allRequestedOriginalTextRead"]
validation_path = ROOT / validation["path"]
assert file_record(validation_path)["sha256"] == validation["sha256"]

paths = {path for path in OUT.iterdir() if path.is_file() and path.name != "DELIVERY-MANIFEST.json"}
for reader in (SCRATCH / "reader-progress", SCRATCH / "reader-requirements"):
    paths.update(path for path in reader.rglob("*") if path.is_file())
paths.add(validation_path)
paths.update(path for path in validation_path.parent.rglob("*.log") if path.is_file())
paths.update(path for path in SCRATCH.glob("*.log") if path.is_file())
paths.add(SCRATCH / "PLATFORM-STOP-THREAD-EXTRACT.json")
paths.update(path for path in (SCRATCH / "platform-stop").rglob("*") if path.is_file())
checkpoints = [read_json(OUT / name) for name in (
    "CURRENT-STATUS-REFERENCES-r2.json", "CURRENT-STATUS-REFERENCES-r3.json")]
checkpoint_status = ROOT / checkpoints[-1]["after"]["path"]
assert file_record(checkpoint_status)["sha256"] == checkpoints[-1]["after"]["sha256"]
paths.add(checkpoint_status)
for pattern in ("current-status-r2-*", "current-status-r3-*", "r3-evidence-before-*"):
    for capture in SCRATCH.glob(pattern):
        paths.update(path for path in capture.rglob("*") if path.is_file())
for checkpoint in checkpoints:
    frozen_status = ROOT / checkpoint["afterCapturedCopy"]["path"]
    assert file_record(frozen_status)["sha256"] == checkpoint["after"]["sha256"]
    for reference in checkpoint["references"]:
        retained = reference.get("capturedCopy", reference)
        path = ROOT / retained["path"]
        actual = file_record(path)
        assert actual["bytes"] == reference["bytes"]
        assert actual["sha256"] == reference["sha256"]
        assert all(actual[key] == retained[key] for key in ("path", "bytes", "sha256"))
        paths.add(path)
evidence = [json.loads(line) for line in (OUT / "EVIDENCE-OVERLAY.jsonl").read_text(
    encoding="utf-8-sig").splitlines() if line.strip()]
for record in evidence:
    path = ROOT / record["path"]
    assert file_record(path)["sha256"] == record["sha256"], record["evidenceId"]
    paths.add(path)
    if record["lane"] != "device":
        paths.update(item for item in path.parent.rglob("*")
                     if item.is_file() and item.suffix in (".log", ".txt", ".xml"))
    plan = path.parent / "PLAN.json"
    if plan.is_file():
        paths.add(plan)
        for source in read_json(plan).get("sourceSnapshots", []):
            snapshot = Path(source["snapshot"]["path"])
            assert snapshot.is_relative_to(ROOT)
            assert file_record(snapshot)["sha256"] == source["snapshot"]["sha256"]
            paths.add(snapshot)
    for artifact in record.get("relatedArtifacts", []):
        path = ROOT / artifact["path"]
        assert file_record(path)["sha256"] == artifact["sha256"]
        paths.add(path)
matrix = read_json(ROOT / "docs/sdk-repair-20261128/inputs/DEVELOPMENT-MATRIX.json")
source_records = []
for source in matrix["sources"]:
    actual = file_record(ROOT / source["path"])
    assert actual["bytes"] == source["bytes"] and actual["sha256"] == source["sha256"]
    source_records.append(actual)
manifest = {
    "schema": "maplesu-requirements-delivery-manifest/1",
    "createdUtc": datetime.now(timezone.utc).isoformat(),
    "scope": "Original-ID ledger, source integrity, full-text reading, original platform-stop, source-reachability and append-only current-status receipts, and scoped host evidence",
    "files": [file_record(path) for path in sorted(paths, key=lambda path: str(path).lower())],
    "matrixOriginalSources": source_records,
    "portableInputFiles": integrity["files"],
    "summary": summary,
    "fullTextCoverage": "READING-COVERAGE.json",
    "platformStopAudit": "PLATFORM-STOP-AUDIT.json",
    "currentStatusCheckpoint": "CURRENT-STATUS-REFERENCES-r3.json",
    "priorCurrentStatusCheckpoints": ["CURRENT-STATUS-REFERENCES-r2.json"],
    "historicalDigestGapCount": len(integrity["historicalDigestGaps"]),
    "sourceVariantCount": integrity["declaredSourceVariantCount"],
    "residuals": [
        "32 declared historical raw-record digests remain preserved but not independently rederived.",
        "Historical 5.2.0 normal production boot A has strengthened original artifact and five-read binding; its original APK file, fullUID, complete firmware pairing and all original feature acceptance remain gaps.",
        "Scoped host receipts do not qualify complete original requirements, formal SDK/APK, actual boot, device UI or latency acceptance.",
        "Shared production inputs continue to change; rerun build_ledger.py to refresh per-receipt source drift before using this snapshot."
    ],
    "qualifiesFullOriginalItem": False,
    "platformStopPreserved": "2026-11-27T18:15:46Z"
}
(OUT / "DELIVERY-MANIFEST.json").write_text(
    json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
print(json.dumps({"files": len(paths), "scopedEvidenceRecords": len(evidence),
                  "manifest": file_record(OUT / "DELIVERY-MANIFEST.json")}))
