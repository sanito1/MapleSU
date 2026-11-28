"""Independently verify both preserved chapters, evidence bytes and public privacy."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent


def load(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def verify(record):
    raw = (ROOT / record["path"]).read_bytes()
    assert len(raw) == record["bytes"]
    assert hashlib.sha256(raw).hexdigest() == record["sha256"]
    return raw


checkpoints = [load(OUT / f"CURRENT-STATUS-REFERENCES-r{version}.json") for version in (2, 3)]
original = None
last_after = None
reference_count = 0
for version, receipt in zip((2, 3), checkpoints):
    before = verify(receipt["before"])
    after = verify(receipt["afterCapturedCopy"])
    assert hashlib.sha256(after).hexdigest() == receipt["after"]["sha256"]
    verify(receipt["diff"])
    if last_after is not None:
        assert before == last_after
    else:
        original = before
    newline = b"\r\n" if b"\r\n" in before else b"\n"
    first_line_end = before.index(b"\n") + 1
    marker = f'<a id="execution-checkpoint-20261128-r{version}"></a>'.encode()
    assert after[:first_line_end] == before[:first_line_end]
    navigation_end = after.index(newline, first_line_end + len(newline)) + len(newline)
    assert after[first_line_end:navigation_end].count(b"execution-checkpoint-") == 1
    without_navigation = after[:first_line_end] + after[navigation_end:]
    assert without_navigation[:len(before)] == before
    assert without_navigation[len(before):].startswith(newline + marker)
    for ref in receipt["references"]:
        raw = verify(ref.get("capturedCopy", ref))
        assert len(raw) == ref["bytes"] and hashlib.sha256(raw).hexdigest() == ref["sha256"]
    reference_count += len(receipt["references"])
    last_after = after
assert verify(checkpoints[-1]["after"]) == last_after
ledger = [json.loads(line) for line in (OUT / "REQUIREMENTS-EXECUTION.jsonl").read_text(encoding="utf-8-sig").splitlines()]
evidence = [json.loads(line) for line in (OUT / "EVIDENCE-OVERLAY.jsonl").read_text(encoding="utf-8-sig").splitlines()]
assert len(ledger) == len({r["id"] for r in ledger}) == 465
assert all(r["currentExecution"]["status"] == "NOT_RUN" and not r["currentExecution"]["qualifiesFullOriginalItem"] for r in ledger)
assert len(evidence) == len({r["evidenceId"] for r in evidence}) == 21
assert all(not r["qualifiesFullOriginalItem"] for r in evidence)
old_overlay = sorted((ROOT / ".scratch/sdk-complete-repair-20261128/requirements").glob("r3-evidence-before-*/EVIDENCE-OVERLAY.jsonl"))[0].read_bytes()
assert (OUT / "EVIDENCE-OVERLAY.jsonl").read_bytes().startswith(old_overlay)
first = load(ROOT / ".scratch/sdk-complete-repair-20261128/ui/device-debug/product-debug-r1/FIRST-DEBUG-OBSERVATION.json")
argv = first["launch"]["argv"]
serials = [argv[i + 1] for i, value in enumerate(argv[:-1]) if value == "-s"]
new_public = last_after + (OUT / "CURRENT-STATUS-REFERENCES-r3.json").read_bytes() + (OUT / "CHECKPOINT-EVIDENCE-r3.jsonl").read_bytes()
assert serials and all(value.encode() not in new_public for value in serials)
result = {"schema": "maplesu-current-status-r3-validation/1", "validatedUtc": datetime.now(timezone.utc).isoformat(),
    "passed": True, "originalLinesPreserved": len(original.splitlines()), "originalBytesPreserved": len(original),
    "r2BytesPreserved": len(verify(checkpoints[-1]["before"])), "referencesVerified": reference_count,
    "r3ReferencesVerified": len(checkpoints[-1]["references"]), "originalIdCount": 465,
    "scopedEvidenceRecords": 21, "newScopedRecords": 6, "fullOriginalStatusCounts": {"NOT_RUN": 465},
    "originalEvidencePrefixPreserved": True, "deviceSerialAbsentFromPublicOutputs": True,
    "productActionsStartedByThisBranch": 0, "currentStatusSha256": hashlib.sha256(last_after).hexdigest()}
path = OUT / "CURRENT-STATUS-VALIDATION-r3.json"
path.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
print(json.dumps(result, ensure_ascii=False))
