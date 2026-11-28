"""Validate the append-only checkpoint and captured evidence without product actions."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def check_record(record):
    path = ROOT / record["path"]
    raw = path.read_bytes()
    assert len(raw) == record["bytes"], str(path)
    assert hashlib.sha256(raw).hexdigest() == record["sha256"], str(path)
    return raw


checkpoint = read_json(OUT / "CURRENT-STATUS-REFERENCES-r2.json")
before = check_record(checkpoint["before"])
after = check_record(checkpoint["after"])
assert check_record(checkpoint["afterCapturedCopy"]) == after
check_record(checkpoint["diff"])
newline = b"\r\n" if b"\r\n" in before else b"\n"
navigation = (
    "\n> 本轮新增状态见 [2026-11-28 接续检查点 r2](#execution-checkpoint-20261128-r2)；"
    "下方原检查点与历史失败完整保留。\n").replace("\n", newline.decode()).encode()
first_line_end = before.index(b"\n") + 1
assert after[:first_line_end] == before[:first_line_end]
assert after[first_line_end:first_line_end + len(navigation)] == navigation
original_and_append = after[:first_line_end] + after[first_line_end + len(navigation):]
assert original_and_append[:len(before)] == before
append = original_and_append[len(before):]
assert append.startswith(newline + b'<a id="execution-checkpoint-20261128-r2"></a>')
assert after.count(b'<a id="execution-checkpoint-20261128-r2"></a>') == 1
for reference in checkpoint["references"]:
    raw = check_record(reference["capturedCopy"])
    assert len(raw) == reference["bytes"]
    assert hashlib.sha256(raw).hexdigest() == reference["sha256"]

summary = read_json(OUT / "SUMMARY.json")
ledger = [json.loads(line) for line in (OUT / "REQUIREMENTS-EXECUTION.jsonl").read_text(
    encoding="utf-8-sig").splitlines() if line.strip()]
assert len(ledger) == len({row["id"] for row in ledger}) == summary["rows"] == 465
assert all(row["currentExecution"]["status"] == "NOT_RUN" for row in ledger)
assert summary["fullOriginalItemsAcceptedThisRun"] == 0
assert summary["fullOriginalStatusCounts"] == {"NOT_RUN": 465}
for key in ("productionSourceEdits", "buildCommandsStarted", "deviceCommandsStarted",
            "oldDiagnosticActionsRetried", "fullOriginalItemAcceptancesAdded"):
    assert checkpoint[key] == 0

result = {
    "schema": "maplesu-current-status-append-validation/1",
    "validatedUtc": datetime.now(timezone.utc).isoformat(),
    "passed": True,
    "originalLines": len(before.splitlines()),
    "originalBytes": len(before),
    "originalBytesPreserved": True,
    "onlyNavigationAndAppendAdded": True,
    "referencesVerified": len(checkpoint["references"]),
    "originalIdCount": len(ledger),
    "fullOriginalStatusCounts": summary["fullOriginalStatusCounts"],
    "productActions": 0,
    "checkpointSha256": hashlib.sha256((OUT / "CURRENT-STATUS-REFERENCES-r2.json").read_bytes()).hexdigest(),
    "currentStatusSha256": hashlib.sha256(after).hexdigest(),
}
path = OUT / "CURRENT-STATUS-VALIDATION-r2.json"
path.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
print(json.dumps(result, ensure_ascii=False))
