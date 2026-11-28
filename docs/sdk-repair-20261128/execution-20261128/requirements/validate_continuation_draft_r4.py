"""Verify draft documents and captured references without product execution."""
import ast
import collections
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent
DOC = ROOT / "docs/sdk-repair-20261128/FRONTEND-DETECTION-CONTINUATION-20261128.md"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def load(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def record(path):
    raw = path.read_bytes()
    return {"path": path.as_posix(), "bytes": len(raw), "sha256": digest(raw)}


def write(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")


index_path = OUT / "CONTINUATION-DRAFT-REFERENCES-r4.json"
index_raw = index_path.read_bytes()
index = load(index_path)
assert index["status"] == "DRAFT_RELEASE_NOT_COMPLETED"
assert index["fullOriginalItemCount"] == 465 and index["fullOriginalItemsAccepted"] == 0
assert not index["releaseArtifactsFrozen"] and not index["finalDeviceAcceptanceFrozen"]
assert len({r["id"] for r in index["references"]}) == len(index["references"])
live_drift = []
manifest_paths = [DOC, index_path, OUT / "CURRENT-STATUS-r4-DRAFT.md",
                  OUT / "CONTINUATION-DRAFT-ADDITIONS-r4.json",
                  OUT / "collect_continuation_draft_r4.py", Path(__file__).resolve()]
for ref in index["references"]:
    copied = ref["capturedCopy"]
    copy_path = Path(copied["path"])
    raw = copy_path.read_bytes()
    assert len(raw) == ref["bytes"] == copied["bytes"]
    assert digest(raw) == ref["sha256"] == copied["sha256"]
    live = Path(ref["path"])
    if not live.is_file() or digest(live.read_bytes()) != ref["sha256"]:
        live_drift.append({"id": ref["id"], "path": ref["path"], "capturedSha256": ref["sha256"]})
    manifest_paths.append(copy_path)
draft_evidence = OUT / "CHECKPOINT-EVIDENCE-r4-DRAFT.jsonl"
evidence_validation = []
if draft_evidence.exists():
    draft_rows = [json.loads(line) for line in draft_evidence.read_text(encoding="utf-8-sig").splitlines() if line.strip()]
    assert len({r["evidenceId"] for r in draft_rows}) == len(draft_rows)
    for row in draft_rows:
        assert row["draftOnly"] and not row["qualifiesFullOriginalItem"]
        for item in [row] + row["relatedArtifacts"]:
            assert digest((ROOT / item["path"]).read_bytes()) == item["sha256"]
        changed = [path for path, expected in row["sourceBindings"].items()
                   if not (ROOT / path).is_file() or digest((ROOT / path).read_bytes()) != expected]
        evidence_validation.append({"evidenceId": row["evidenceId"], "sourceBindingsChecked": len(row["sourceBindings"]),
                                    "changedOrMissingSinceFrozen": changed, "qualifiesFullOriginalItem": False})
    manifest_paths += [draft_evidence, OUT / "build_draft_evidence_r4.py"]
for script in [path for path in manifest_paths if path.suffix == ".py"]:
    ast.parse(script.read_text(encoding="utf-8-sig"), filename=str(script))
current = ROOT / "docs/sdk-repair-20261128/CURRENT-STATUS.md"
assert digest(current.read_bytes()) == "d62bbbe77631b5d6d43ab3086463c64fa20011e8c6a0d67987ef53476dbb147c"
assert digest((OUT / "DELIVERY-MANIFEST.json").read_bytes()) == "902ab62a188ef7d447b0192dcbbe9a098aed1498ebb7c46d8c894cd1fc268992"
ledger = [json.loads(line) for line in (OUT / "REQUIREMENTS-EXECUTION.jsonl").read_text(encoding="utf-8-sig").splitlines() if line.strip()]
assert len(ledger) == len({row["id"] for row in ledger}) == 465
all_ids = {row["id"] for row in ledger}
if draft_evidence.exists():
    assert all(set(row["originalIds"]) <= all_ids for row in draft_rows)
counts = collections.Counter(row["currentExecution"]["status"] for row in ledger)
assert counts == {"NOT_RUN": 465}
assert len((OUT / "EVIDENCE-OVERLAY.jsonl").read_text(encoding="utf-8-sig").splitlines()) == 21
matrix_path = OUT / "REQUIREMENTS-SCOPED-r4-DRAFT.jsonl"
matrix = [json.loads(line) for line in matrix_path.read_text(encoding="utf-8-sig").splitlines() if line.strip()]
assert len(matrix) == len(ledger) == 465
ledger_lines = (OUT / "REQUIREMENTS-EXECUTION.jsonl").read_text(encoding="utf-8-sig").splitlines()
evidence_ids = {json.loads(line)["evidenceId"] for line in (OUT / "EVIDENCE-OVERLAY.jsonl").read_text(encoding="utf-8-sig").splitlines() if line.strip()}
evidence_ids.update(row["evidenceId"] for row in draft_rows)
for original, scoped in zip(ledger, matrix):
    review = scoped["scopedDraftReview"]
    assert {key: value for key, value in scoped.items() if key != "scopedDraftReview"} == original
    assert review["draftOnly"] and not review["qualifiesFullOriginalItem"]
    assert review["sourceRecordSha256"] == digest(ledger_lines[review["sourceLine"] - 1].encode("utf-8"))
    assert all(item["evidenceId"] in evidence_ids for item in review["evidence"])
    assert all(not item["qualifiesFullOriginalItem"] for item in review["evidence"])
manifest_paths.append(matrix_path)
draft = DOC.read_text(encoding="utf-8-sig")
candidate = (OUT / "CURRENT-STATUS-r4-DRAFT.md").read_text(encoding="utf-8-sig")
for text in (draft, candidate):
    assert "Release 尚未完成" in text and digest(index_raw) in text
    assert "465" in text and "NOT_RUN" in text and "2026-11-27T18:15:46Z" in text
for term in ["5.2.0", "10 秒", "单 session", "fullUID", "38 SDK / 43 JNI", "119", "90", "142", "50 KPN", "64", "80", "20", "3212", "176B", "首次分歧", "正常产品 Debug", "两主题", "三卡", "RO/NX"]:
    assert term in draft, term
first = load(ROOT / ".scratch/sdk-complete-repair-20261128/ui/device-debug/product-debug-r1/FIRST-DEBUG-OBSERVATION.json")
argv = first["launch"]["argv"]
serials = [argv[i + 1] for i, value in enumerate(argv[:-1]) if value == "-s"]
public = DOC.read_bytes() + (OUT / "CURRENT-STATUS-r4-DRAFT.md").read_bytes() + index_raw
assert serials and all(value.encode() not in public for value in serials)
validation = {"schema": "maplesu-continuation-draft-validation/1", "validatedUtc": datetime.now(timezone.utc).isoformat(),
              "passed": True, "status": "DRAFT_RELEASE_NOT_COMPLETED", "referencesVerified": len(index["references"]),
              "liveReferenceDrift": live_drift, "capturedCopiesValid": True,
              "originalCurrentStatusAndR3ManifestUnchanged": True, "scopedLedgerEvidenceRecords": 21,
              "fullOriginalStatusCounts": dict(counts), "fullOriginalItemsAccepted": 0,
              "deviceSerialAbsentFromPublicOutputs": True, "productActionsStartedByThisBranch": 0,
              "draftScopedRecords": len(evidence_validation), "draftSourceBindingChecks": evidence_validation,
              "fullOriginalRowsCopiedWithoutChanges": len(matrix),
              "originalRowsWithScopedReferences": sum(bool(row["scopedDraftReview"]["evidence"]) for row in matrix),
              "draft": record(DOC), "candidateAppend": record(OUT / "CURRENT-STATUS-r4-DRAFT.md"),
              "referenceIndex": record(index_path)}
validation_path = OUT / "CONTINUATION-DRAFT-VALIDATION-r4.json"
write(validation_path, validation)
manifest_paths.append(validation_path)
manifest = {"schema": "maplesu-continuation-draft-manifest/1", "status": "DRAFT_RELEASE_NOT_COMPLETED",
            "recordedUtc": validation["validatedUtc"], "releaseOrDeviceAcceptance": False,
            "originalIdsAccepted": 0, "files": [record(p) for p in sorted(set(manifest_paths))]}
manifest_path = OUT / "CONTINUATION-DRAFT-MANIFEST-r4.json"
write(manifest_path, manifest)
print(json.dumps({"validation": record(validation_path), "manifest": record(manifest_path),
                  "draft": record(DOC), "references": len(index["references"]),
                  "liveReferenceDriftCount": len(live_drift), "originalItemsAccepted": 0}))
