"""Exercise input guards in isolated copies; never mutate repair inputs."""
import hashlib
import json
import os
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent
RUN = ROOT / ".scratch/sdk-complete-repair-20261128/requirements" / (
    "integrity-validation-" + datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ"))
RUN.mkdir(parents=True, exist_ok=False)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                    encoding="utf-8", newline="\n")


provenance_path = Path("docs/sdk-repair-20261128/INPUT-PROVENANCE.json")
provenance = read_json(ROOT / provenance_path)
input_paths = [Path(item["path"]) for item in provenance["inputs"]
               if "/inputs/" in item["path"]]
assert len(input_paths) == 17
builder_path = OUT.relative_to(ROOT) / "build_ledger.py"
historical_path = Path("docs/development/ultra-keyless-20261124/ACCEPTANCE.csv")
protected_paths = input_paths + [provenance_path, builder_path]
if (ROOT / historical_path).is_file():
    protected_paths.append(historical_path)
before = {path.as_posix(): sha(ROOT / path) for path in protected_paths}


def fixture(name):
    root = RUN / name
    for path in protected_paths:
        target = root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / path, target)
    return root


def update_fixture_transport_hash(root, path):
    local = read_json(root / provenance_path)
    record = next(item for item in local["inputs"] if item["path"] == path.as_posix())
    record["exportedBytes"] = (root / path).stat().st_size
    record["exportedSha256"] = sha(root / path)
    write_json(root / provenance_path, local)


def run_builder(root):
    env = {**os.environ, "PYTHONIOENCODING": "utf-8"}
    completed = subprocess.run([sys.executable, str(root / builder_path)], cwd=root,
                               env=env, capture_output=True, text=True, encoding="utf-8")
    (root / "stdout.log").write_text(completed.stdout, encoding="utf-8", newline="\n")
    (root / "stderr.log").write_text(completed.stderr, encoding="utf-8", newline="\n")
    return completed


results = []
control = fixture("control")
process = run_builder(control)
assert process.returncode == 0, process.stderr
summary = read_json(control / OUT.relative_to(ROOT) / "SUMMARY.json")
assert summary["rows"] == 465 and summary["fullOriginalItemsAcceptedThisRun"] == 0
assert summary["fullOriginalStatusCounts"] == {"NOT_RUN": 465}
results.append({"case": "control", "expected": "465 complete original rows, zero full acceptances",
                "exitCode": process.returncode, "guardVerified": True,
                "summary": summary})

corrupt = fixture("portable-bytes-tampered")
document_path = Path("docs/sdk-repair-20261128/inputs/SDK-REFACTOR-REQUIREMENTS.md")
with (corrupt / document_path).open("ab") as stream:
    stream.write(b"\nISOLATED_INPUT_TAMPER\n")
process = run_builder(corrupt)
assert process.returncode != 0 and "assert len(input_files) == 17" in process.stderr
results.append({"case": "portable-bytes-tampered", "mutation": document_path.as_posix(),
                "expected": "portable byte/SHA guard rejects unchanged provenance",
                "exitCode": process.returncode, "guardVerified": True})

ledger_path = Path("docs/sdk-repair-20261128/inputs/REQUIREMENTS-LEDGER.jsonl")


def read_fixture_ledger(root):
    return [json.loads(line) for line in (root / ledger_path).read_text(
        encoding="utf-8-sig").splitlines()]


def write_fixture_ledger(root, rows):
    (root / ledger_path).write_text("".join(
        json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n" for row in rows),
        encoding="utf-8", newline="\n")
    update_fixture_transport_hash(root, ledger_path)


semantic = fixture("title-tampered-with-valid-transport")
rows = read_fixture_ledger(semantic)
original_id = rows[0]["id"]
rows[0]["originalTitle"] += " ISOLATED_SEMANTIC_TAMPER"
write_fixture_ledger(semantic, rows)
process = run_builder(semantic)
failure_path = semantic / OUT.relative_to(ROOT) / "INPUT-INTEGRITY-CURRENT-FAILURE.json"
assert process.returncode != 0 and failure_path.is_file()
failure = read_json(failure_path)
assert [item["id"] for item in failure] == [original_id]
assert failure[0]["extractedTitleMatchesSource"] is False
results.append({"case": "title-tampered-with-valid-transport", "mutation": original_id,
                "expected": "source row/matrix semantic guard rejects transport-correct alteration",
                "exitCode": process.returncode, "guardVerified": True, "failure": failure})

missing = fixture("original-id-deleted-with-valid-transport")
rows = read_fixture_ledger(missing)
removed_id = rows.pop(0)["id"]
write_fixture_ledger(missing, rows)
process = run_builder(missing)
assert process.returncode != 0 and "assert len(ledger) == 465" in process.stderr
results.append({"case": "original-id-deleted-with-valid-transport", "mutation": removed_id,
                "expected": "original ID cardinality guard rejects omitted requirement",
                "exitCode": process.returncode, "guardVerified": True})

after = {path.as_posix(): sha(ROOT / path) for path in protected_paths}
assert before == after, "Live input or ledger-builder bytes changed during isolated validation."
result = {"schema": "maplesu-ledger-isolated-validation/1",
          "scope": "ledger guards only; no product, artifact, device or performance acceptance",
          "runDirectory": RUN.relative_to(ROOT).as_posix(),
          "builder": {"path": builder_path.as_posix(), "sha256": before[builder_path.as_posix()]},
          "controlAndNegativeCases": results, "allGuardsVerified": True,
          "liveInputsUnchanged": True, "protectedFilesBefore": before, "protectedFilesAfter": after,
          "qualifiesFullOriginalItem": False,
          "platformStopPreserved": "2026-11-27T18:15:46Z"}
write_json(RUN / "RESULT.json", result)
write_json(OUT / "INTEGRITY-VALIDATION.json", {
    "path": (RUN / "RESULT.json").relative_to(ROOT).as_posix(), "sha256": sha(RUN / "RESULT.json"),
    "allGuardsVerified": True, "controlCases": 1, "negativeCases": 3,
    "liveInputsUnchanged": True, "qualifiesFullOriginalItem": False})
print(json.dumps({"result": str(RUN / "RESULT.json"), "allGuardsVerified": True,
                  "controlCases": 1, "negativeCases": 3, "liveInputsUnchanged": True}))
