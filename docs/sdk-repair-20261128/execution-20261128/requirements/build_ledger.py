"""Bind all original repair IDs to current evidence without inheriting old passes."""
import collections
import csv
import hashlib
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent
INPUT = ROOT / "docs/sdk-repair-20261128/inputs"


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def digest(value):
    if not isinstance(value, bytes):
        value = json.dumps(value, sort_keys=True, ensure_ascii=False,
                           separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(value).hexdigest()


def write_json(name, value):
    (OUT / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                            encoding="utf-8", newline="\n")


matrix = read_json(INPUT / "DEVELOPMENT-MATRIX.json")
ledger_lines = (INPUT / "REQUIREMENTS-LEDGER.jsonl").read_text(encoding="utf-8-sig").splitlines()
ledger = [json.loads(line) for line in ledger_lines]
axes = {"requirements": 119, "feedback": 90, "acceptance": 142,
        "kpatchNextFunctions": 50, "constraints": 20, "conditionGroups": 20,
        "additionalConditions": 12, "currentWork": 12}
matrix_axes = {axis: "acceptanceCases" if axis == "acceptance" else axis for axis in axes}
assert len(ledger) == 465 and len({row["id"] for row in ledger}) == 465
assert collections.Counter(row["axis"] for row in ledger) == axes
original_checks = read_json(INPUT / "ORIGINAL-ID-CHECKS.json")
for axis, matrix_axis in matrix_axes.items():
    expected = original_checks[matrix_axis]["expectedOriginalIds"]
    actual = [row["id"] for row in ledger if row["axis"] == axis]
    assert expected == actual == [row["id"] for row in matrix[matrix_axis]], axis

provenance = read_json(INPUT.parent / "INPUT-PROVENANCE.json")
input_files = []
for record in provenance["inputs"]:
    if "/inputs/" not in record["path"]:
        continue
    path = ROOT / record["path"]
    data = path.read_bytes()
    item = {"path": record["path"], "bytes": len(data), "sha256": digest(data),
            "expectedBytes": record["exportedBytes"], "expectedSha256": record["exportedSha256"]}
    item["matchesPortableInput"] = item["bytes"] == item["expectedBytes"] and item["sha256"] == item["expectedSha256"]
    input_files.append(item)
assert len(input_files) == 17 and all(item["matchesPortableInput"] for item in input_files)

requirements_text = (INPUT / "SDK-REFACTOR-REQUIREMENTS.md").read_text(encoding="utf-8-sig").splitlines()
feedback_text = (INPUT / "FEEDBACK-ISSUES.md").read_text(encoding="utf-8-sig").splitlines()
csv_rows = list(csv.DictReader((INPUT / "ACCEPTANCE.csv").open(encoding="utf-8-sig", newline="")))
csv_by_id = {row["id"]: row for row in csv_rows}
kpn_by_id = {row["id"]: row for row in read_json(INPUT / "KPATCH-NEXT-FUNCTION-MATRIX.json")["functions"]}
continuous = read_json(INPUT / "CONTINUOUS-CONDITIONS.json")
integrity = []
source_variants = []
original_csv_cache = {}
for row in ledger:
    checks = {"id": row["id"], "axis": row["axis"]}
    if row["axis"] == "requirements":
        source = row["originalIntegrity"]
        checks["exactOriginalRow"] = requirements_text[source["sourceLine"] - 1] == source["originalRow"]
        checks["rawRowSha256"] = digest(source["originalRow"].encode()) == source["originalRowSha256"]
        contract = next(item for item in matrix["requirements"] if item["id"] == row["id"])
        checks["extractedTitleMatchesSource"] = row["originalTitle"] in source["originalRow"] and row["originalTitle"] == contract["title"]
        checks["extractedAcceptanceMatchesContract"] = row["originalAcceptance"] == contract["acceptance"]
    elif row["axis"] == "feedback":
        checks["uniqueOriginalRow"] = feedback_text.count(row["originalRow"]) == 1
        checks["rawRowSha256"] = digest(row["originalRow"].encode()) == row["originalRowSha256"]
        checks["extractedTitleMatchesSource"] = row["originalTitle"] in row["originalRow"]
        checks["matrixTitleMatchesContract"] = row["matrixTitle"] == next(
            item for item in matrix["feedback"] if item["id"] == row["id"])["title"]
    else:
        checks["originalRecordSha256"] = digest(row["original"]) == row["originalRecordSha256"]
        if row["axis"] == "acceptance":
            checks["portableCsvFields"] = row["original"] == csv_by_id[row["id"]]
            if not checks["originalRecordSha256"]:
                assert row["id"] in ("I001", "I002", "I003"), row["id"]
                original_source = row["originalSource"]
                original_path = ROOT / original_source["path"]
                original_check = {"state": "PRESERVED_HISTORICAL_DIGEST_NOT_REDERIVED"}
                if original_path.is_file():
                    if original_source["path"] not in original_csv_cache:
                        data = original_path.read_bytes()
                        assert len(data) == original_source["bytes"] and digest(data) == original_source["sha256"]
                        with original_path.open(encoding="utf-8-sig", newline="") as stream:
                            original_csv_cache[original_source["path"]] = {item["id"]: item for item in csv.DictReader(stream)}
                    historical = original_csv_cache[original_source["path"]][row["id"]]
                    changed_fields = [key for key in historical.keys() | row["original"].keys()
                                      if historical.get(key) != row["original"].get(key)]
                    assert changed_fields == ["evidence_path"] and digest(historical) == row["originalRecordSha256"]
                    original_check = {"state": "INDEPENDENT_ORIGINAL_CSV_DIGEST_MATCHED",
                                      "source": original_source, "changedFields": changed_fields}
                source_variants.append({"id": row["id"], "kind": "PORTABLE_EVIDENCE_PATH_NORMALIZATION",
                                        "portableRecordSha256": digest(row["original"]),
                                        "declaredHistoricalRecordSha256": row["originalRecordSha256"],
                                        "historicalCheck": original_check})
        elif row["axis"] == "kpatchNextFunctions":
            checks["fullKpnRecord"] = row["original"] == kpn_by_id[row["id"]]
        else:
            continuous_record = next(item for item in continuous[row["axis"]] if item["id"] == row["id"])
            checks["fullContinuousRecord"] = row["original"] == continuous_record
            if not checks["fullContinuousRecord"]:
                assert row["id"] in ("CONSTRAINT-08", "CONSTRAINT-09", "CONSTRAINT-19", "CONSTRAINT-20"), row["id"]
                source = row["originalSourceLine"]
                actual_line = requirements_text[source["sourceLine"] - 1]
                body = re.sub(r"^\d+\.\s*", "", actual_line)
                checks["currentMatrixRecord"] = row["original"] == next(
                    item for item in matrix[row["axis"]] if item["id"] == row["id"])
                checks["currentSourceLineExact"] = actual_line == source["originalRow"]
                checks["currentSourceBodyExact"] = body == row["original"]["text"]
                checks["currentSourceBodySha256"] = digest(body.encode()) == row["original"]["source"]["originalTextSha256"]
                source_variants.append({"id": row["id"], "kind": "CORRECTED_CURRENT_CONSTRAINT_AND_RETAINED_OLDER_VARIANT",
                                        "currentSource": source, "continuousRecord": continuous_record,
                                        "currentRecordSha256": digest(row["original"]),
                                        "continuousRecordSha256": digest(continuous_record),
                                        "historicalOriginal": row["original"].get("historicalOriginal"),
                                        "qualifiesFullOriginalItem": False})
    integrity.append(checks)
known_variant_fields = {item["id"]: ("originalRecordSha256" if item["kind"] == "PORTABLE_EVIDENCE_PATH_NORMALIZATION"
                                      else "fullContinuousRecord") for item in source_variants}
failed_checks = [item for item in integrity if any(value is not True for key, value in item.items()
                 if key not in ("id", "axis", known_variant_fields.get(item["id"])))]
if failed_checks:
    write_json("INPUT-INTEGRITY-CURRENT-FAILURE.json", failed_checks)
    raise AssertionError(json.dumps(failed_checks, ensure_ascii=False))
write_json("INPUT-SOURCE-VARIANTS.json", {"schema": "maplesu-repair-input-source-variants/1",
           "directComparisonDifferencesRetained": len(source_variants), "records": source_variants,
           "rule": "Portable byte integrity, current source text and historical digests have separate bases; no original input is rewritten."})

evidence_path = OUT / "EVIDENCE-OVERLAY.jsonl"
evidence = [json.loads(line) for line in evidence_path.read_text(encoding="utf-8-sig").splitlines() if line.strip()] if evidence_path.exists() else []
steering_path = OUT / "USER-STEERING-20261128.json"
steering = read_json(steering_path)["records"] if steering_path.exists() else []
all_ids = {row["id"] for row in ledger}
for item in steering:
    assert set(item["relatedOriginalIds"]) <= all_ids
assert len({item["evidenceId"] for item in evidence}) == len(evidence)
for item in evidence:
    assert item["originalIds"] and set(item["originalIds"]) <= all_ids
    assert item["qualifiesFullOriginalItem"] is False, "Full original acceptance requires a separate explicit review."
    assert item["lane"] in ("source", "selection", "host", "artifact", "device", "performance")
    assert item["verdict"] in ("PASS", "FAIL", "PREPARATION_FAILED")
    assert (ROOT / item["path"]).is_file() and digest((ROOT / item["path"]).read_bytes()) == item["sha256"], item["evidenceId"]
    bindings = item.get("sourceBindings", {})
    changed = [path for path, expected in bindings.items()
               if not (ROOT / path).is_file() or digest((ROOT / path).read_bytes()) != expected]
    item["currentInputBinding"] = {"sourcesChecked": len(bindings), "changedOrMissing": changed,
                                   "matchesCurrentTree": bool(bindings) and not changed}

execution = []
for index, row in enumerate(ledger):
    contract = next(item for item in matrix[matrix_axes[row["axis"]]] if item["id"] == row["id"])
    related = contract.get("relatedRequirements", [])
    domains = set(contract.get("domains", []))
    for requirement in matrix["requirements"]:
        if requirement["id"] in related:
            domains.update(requirement["domains"])
    dimensions = sorted({dimension for domain in domains for dimension in matrix["domains"][domain]["dimensions"]})
    entry = {
        "id": row["id"], "axis": row["axis"], "originalOrder": index + 1,
        "input": {"path": "docs/sdk-repair-20261128/inputs/REQUIREMENTS-LEDGER.jsonl",
                  "line": index + 1, "rawLineSha256": digest(ledger_lines[index].encode())},
        "originalRecord": row, "matrixContract": contract,
        "inputSourceVariant": next((item for item in source_variants if item["id"] == row["id"]), None),
        "currentUserSteering": [item for item in steering if row["id"] in item["relatedOriginalIds"]],
        "applicability": {"domains": sorted(domains), "dimensionRules": dimensions,
                          "status": "REQUIRES_ACTUAL_SOURCE_AND_TARGET_BINDING",
                          "rule": "No Cartesian expansion; N/A requires actual source/configuration evidence."},
        "currentExecution": {"status": "NOT_RUN", "displayStatus": "完整原验收待核",
                             "statusScope": "本轮完整原验收尚未取得；不据此断言生产实现不存在。",
                             "source": "NOT_RUN", "selection": "NOT_RUN", "host": "NOT_RUN",
                             "artifact": "NOT_RUN", "device": "NOT_RUN", "performance": "NOT_RUN",
                             "evidence": [item for item in evidence if row["id"] in item["originalIds"]],
                             "qualifiesFullOriginalItem": False},
        "requiredEvidence": {"acceptanceIds": contract.get("acceptanceTests", row.get("acceptanceIds", [])),
                             "originalProcedure": contract.get("procedure"),
                             "originalExpected": contract.get("expected", contract.get("acceptance", contract.get("gate"))),
                             "positive": contract.get("positive"), "negative": contract.get("negative"),
                             "remainingFromOriginal": row.get("remaining", contract.get("assessment", {}).get("remaining", [])),
                             "sameGenerationRequired": True}
    }
    for lane in ("source", "selection", "host", "artifact", "device", "performance"):
        linked = [item for item in entry["currentExecution"]["evidence"] if item["lane"] == lane]
        if linked:
            current = [item for item in linked if item["currentInputBinding"]["matchesCurrentTree"]]
            entry["currentExecution"][lane] = (
                "SCOPED_RESULTS_INCLUDE_FAILURE" if any(item["verdict"] != "PASS" for item in current)
                else "SCOPED_EVIDENCE_ONLY" if current else "PRIOR_OR_UNBOUND_INPUT_EVIDENCE_ONLY")
    execution.append(entry)
(OUT / "REQUIREMENTS-EXECUTION.jsonl").write_text(
    "".join(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n" for row in execution), encoding="utf-8", newline="\n")
with (OUT / "ID-INDEX.csv").open("w", encoding="utf-8-sig", newline="") as stream:
    writer = csv.DictWriter(stream, fieldnames=("order", "id", "axis", "originalTitle", "fullOriginalStatus",
                                              "source", "selection", "host", "artifact", "device", "performance", "evidenceIds"))
    writer.writeheader()
    for row in execution:
        contract, status = row["matrixContract"], row["currentExecution"]
        writer.writerow({"order": row["originalOrder"], "id": row["id"], "axis": row["axis"],
                         "originalTitle": contract.get("title", contract.get("scenario", contract.get("text", ""))),
                         "fullOriginalStatus": status["status"],
                         **{lane: status[lane] for lane in ("source", "selection", "host", "artifact", "device", "performance")},
                         "evidenceIds": ";".join(item["evidenceId"] for item in status["evidence"])})
write_json("INPUT-INTEGRITY.json", {"schema": "maplesu-repair-input-integrity/1", "files": input_files,
           "orderedIdsAndCountsVerified": axes, "recordChecks": integrity,
           "unexplainedRecordMismatchCount": len(failed_checks), "declaredSourceVariantCount": len(source_variants),
           "sourceVariants": "INPUT-SOURCE-VARIANTS.json", "initialDirectComparisonFailurePreserved": "INPUT-INTEGRITY-FAILURE.json",
           "historicalDigestGaps": read_json(INPUT / "ORIGINAL-HASH-COVERAGE.json")["historicalDigestGaps"],
           "productAcceptance": False})
write_json("APPLICABILITY-RULES.json", {"dimensions": matrix["dimensions"], "domains": matrix["domains"], "rules": matrix["rules"]})
write_json("SUMMARY.json", {"schema": "maplesu-repair-execution-overlay/1", "date": "2026-11-28",
           "rows": len(execution), "axisCounts": axes,
           "original80": sum(row.get("cohort") == "ORIGINAL_80" for row in ledger),
           "continuousIncludedIn465": 64, "fullOriginalItemsAcceptedThisRun": 0,
           "fullOriginalStatusCounts": {"NOT_RUN": 465}, "scopedEvidenceRecords": len(evidence),
           "inputIntegrity": "17 portable input hashes and all ordered IDs verified; seven direct-comparison source variants explicitly retained and independently explained",
           "productOrDevicePassInferred": False,
           "platformStop": "2026-11-27T18:15:46Z; blocked authorization/SELinux action is not re-submitted."})
print(json.dumps(read_json(OUT / "SUMMARY.json"), ensure_ascii=False))
