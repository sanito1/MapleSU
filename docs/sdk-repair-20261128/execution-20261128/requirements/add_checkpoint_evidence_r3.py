"""Append scoped observed evidence without accepting complete original items."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent
BASE = ".scratch/sdk-complete-repair-20261128/"
BUILD = BASE + "build-pairing/debug-r2/"
UI = BASE + "ui/device-debug/"
AB = BASE + "ab/true-boot-readiness-20261128/"


def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8-sig"))


def binding(path):
    raw = (ROOT / path).read_bytes()
    return {"path": path, "sha256": hashlib.sha256(raw).hexdigest()}


def evidence(name, path, lane, verdict, ids, scope, extras=(), sources=None):
    return {"evidenceId": name + "-20261128", **binding(path), "lane": lane,
            "verdict": verdict, "originalIds": ids, "scope": scope,
            "sourceBindings": sources or {}, "relatedArtifacts": [binding(p) for p in extras],
            "qualifiesFullOriginalItem": False,
            "limits": "Only the stated original B, first incremental Debug, artifact or static capacity observation is recorded. Complete original acceptance, formal Release/two clean generations, new true boot, full Root/SDK/mode/UI/environment/performance acceptance remain open. No current shared-tree qualification is inferred from package-only binding."}


first = load(UI + "product-debug-r1/FIRST-DEBUG-OBSERVATION.json")
assert first["installed"]["sha256"] == first["candidate"]["sha256"] == "6a4d38e6ffec07988f3ab9c350bd11b23fab7f5ccc7ece0428b058a760c725d3"
assert first["bootUnchanged"] and not first["qualifiesFullOriginalItems"]
assert first["counts"]["installSubmissions"] == first["counts"]["defaultLaunches"] == 1
artifact = load(BUILD + "apk-audit-r3/RESULT.json")
test_artifact = load(BUILD + "test-apk-audit-r1/RESULT.json")
assert artifact["status"] == test_artifact["status"] == "PASSED"
assert not artifact["formalRelease"] and not artifact["cleanReproducibility"] and not artifact["freshClaim"]
padding = load(AB + "PADDING-CAPACITY.json")
payload = load(AB + "PAYLOAD-CAPACITY.json")
assert payload["fileBytes"] > payload["rawPaddingUpperBoundBytes"]

records = [
    evidence("DEVICE-ORIGINAL-B-COLD-OBSERVATION", UI + "product-B-r1/BASELINE-ASSESSMENT.json", "device", "FAIL",
        ["OWN-02", "CASE-10e", "CASE-15", "CONSTRAINT-03"],
        "Original installed 7851227e B, same boot/fullUID10498, one normal COLD launch 406ms and Home→Settings→Home clicks. Helper current readback succeeds at 14739/20067us; Manager SU remains unverified. Initial module probe failure is bounded by later actual root-snapshot/list-published count4. UI repetition/raw OK/0 banner and layout defects remain scoped B observations; no new package qualification.",
        [UI + "product-B-r1/" + name for name in ("BASELINE.json", "first-session-logcat.stdout.txt", "first-frame.png", "at-five-seconds.png", "at-nine-seconds.png", "b-health-banner.json", "b-return-home.json")]),
    evidence("DEVICE-FIRST-INCREMENTAL-DEBUG-OBSERVATION", UI + "product-debug-r1/FIRST-DEBUG-OBSERVATION.json", "device", "FAIL",
        ["SDK-07", "OWN-02", "API-04", "CASE-10e", "CASE-15", "CONSTRAINT-03"],
        "Actual 6a4d38e6 Debug, one same-signer update and normal COLD1361ms launch, same boot/fullUID10498. Helper readback known16–38ms, two scopeChanged results, RootBinder client-connect IllegalStateException and two MANAGER_SU_UNVERIFIED terminals remain separate. Actual module count4 first-list439ms succeeds. Home raw error removed; square card and repeated identity prefix remain. Three timed frames do not qualify continuous no-flicker or the complete two-theme/three-layout UI.",
        [UI + "product-debug-r1/" + name for name in ("INSTALL.json", "LAUNCH.json", "first-session-logcat.stdout.txt", "installation-and-first-session-logcat.stdout.txt", "first-frame.png", "at-five-seconds.png", "at-nine-seconds.png")]),
    evidence("TRUE-BOOT-STATIC-CAPACITY-GAP", AB + "PAYLOAD-CAPACITY.json", "source", "FAIL",
        ["IMG-01", "IMG-08", "INIT-01"],
        "Exact recovered original kernel padding upper bound is total106612/max2124 bytes before protections, max2120 after symbols. Required support3212/2440 already exceeds the continuous upper bound; runtime .text216596/all selected files232847 independently exceeds the total. Support splitting/reordering alone does not close this fixed production raw-boot route; no generator, build, write or device execution is inferred.",
        [AB + "PADDING-CAPACITY.json", AB + "inspect_padding_capacity.py", AB + "inspect_payload_capacity.py", "docs/sdk-repair-20261128/execution-20261128/ab/TRUE-BOOT-PADDING-CAPACITY-20261128.md"], padding["sourceIdentity"]),
    evidence("INCREMENTAL-DEBUG-PAIRED-APK-ARTIFACT", BUILD + "apk-audit-r3/RESULT.json", "artifact", "PASS",
        ["SDK-07", "SDK-11", "QA-01", "FINAL-01"],
        "Actual normal Debug Gradle completes against15816 stable source inputs after preserving earlier preparation failures. Fixed certificate/package, SDK/helper/backend/four payload/UltraJNI and Normal three-TU→object→link→package/current25+1JNI/currentksud/L3 strip/main-asset/deadline pairing are audited. Same-signer paired testAPK is built with the real Root metadata test and verifySdkSnapshot argument; artifact presence does not execute it. Incremental/retained claim and carrier qualification only.",
        [BUILD + name for name in ("DEBUG-APK-GRADLE-EXECUTION.json", "MANAGER-NATIVE-INPUTS-r1.json", "MANAGER-POLICY-INPUTS-r1.json", "gradle-assembleDebug-native-inputs-r1/EXECUTION.json", "gradle-assembleDebug-native-inputs-r1/gradle.log", "gradle-assembleDebug-policy-inputs-r1/gradle.log", "gradle-assembleDebugAndroidTest-online-r1/EXECUTION.json", "test-apk-audit-r1/RESULT.json")]),
    evidence("SDK-OLD-ABI-EXACT-SYMBOL-AUDIT", BASE + "deadline/sdk/member-gate-followup/RESULT.json", "artifact", "FAIL",
        ["SDK-11", "IPC-03", "OWN-01", "CONSTRAINT-07", "D010", "T016"],
        "Read-only original member gate remains177pass/83fail. Of44 old strong symbols,6 relocate exactly;35 public and3 private exact old symbols are absent archive-wide. Original38SDK migration rows comprise35 public consumers plus3 module provider callbacks, a different set from the38 missing symbols. Current replacement link is proven; old binary/type/lifecycle/32–64/real consumer compatibility is not executed or accepted.",
        [BASE + "deadline/sdk/member-gate-followup/" + name for name in ("REPORT.md", "sdk-migration-38.json", "t-missing-44.json", "members-83.jsonl", "all-deltas-2099.jsonl")]),
    evidence("DEVICE-PAIRED-SDK-LARGE-SNAPSHOT", BASE + "device-functional/sdk-snapshot-debug-r2-r1/RESULT.json", "device", "PASS",
        ["SDK-07", "IPC-01", "OWN-02", "API-04", "CASE-15", "QA-03"],
        "One existing real Android RootModuleSnapshot paired SDK test on app6a4d38e6/testa9cae920, same signer/fullUID10498/boot: OK(1test), test2.861s/command4.672s. Eight app-owned metadata files, each about59KB, compare byte-for-byte; the production runner streaming shell remains null. This is the selected m060 snapshot/return path only, not m055/m061, ordinary SU, complete Root consumers or new true boot.",
        [BASE + "device-functional/sdk-snapshot-debug-r2-r1/" + name for name in ("sdk-snapshot-once.log", "target-logcat.log", "boot-before.log", "boot-after.log")]),
]
path = OUT / "EVIDENCE-OVERLAY.jsonl"
before = path.read_bytes()
prior = [json.loads(line) for line in before.decode("utf-8-sig").splitlines() if line.strip()]
assert len(prior) in (15, 20)
existing = {r["evidenceId"]: r for r in prior}
for record in records:
    if record["evidenceId"] in existing:
        assert record == existing[record["evidenceId"]], "Preserve recorded evidence unchanged."
new_records = [record for record in records if record["evidenceId"] not in existing]
assert new_records
capture = ROOT / ".scratch/sdk-complete-repair-20261128/requirements" / (
    "r3-evidence-before-" + datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ"))
capture.mkdir(parents=True)
for name in ("EVIDENCE-OVERLAY.jsonl", "REQUIREMENTS-EXECUTION.jsonl", "ID-INDEX.csv", "SUMMARY.json", "DELIVERY-MANIFEST.json"):
    (capture / name).write_bytes((OUT / name).read_bytes())
added = "".join(json.dumps(r, ensure_ascii=False, separators=(",", ":")) + "\n" for r in new_records).encode()
assert path.read_bytes() == before
path.write_bytes(before + added)
checkpoint = OUT / "CHECKPOINT-EVIDENCE-r3.jsonl"
checkpoint.write_bytes((checkpoint.read_bytes() if checkpoint.exists() else b"") + added)
print(json.dumps({"recordsAdded": len(new_records), "total": len(prior) + len(new_records),
                  "fullOriginalAcceptancesAdded": 0, "beforeCapture": str(capture)}))
