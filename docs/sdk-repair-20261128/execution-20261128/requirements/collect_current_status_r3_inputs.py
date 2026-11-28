"""Capture read-only checkpoint inputs; do not append r3 before new Debug results."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[4]
OUT = ROOT / ".scratch/sdk-complete-repair-20261128/requirements" / (
    "current-status-r3-preparation-" + datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ"))
BASE = ".scratch/sdk-complete-repair-20261128/"
UI = BASE + "ui/device-debug/product-B-r1/"
BUILD = BASE + "build-pairing/debug-r2/"
AB = BASE + "ab/true-boot-readiness-20261128/"
ABI = BASE + "deadline/sdk/member-gate-followup/"
references = [
    UI + name for name in (
        "BASELINE.json", "BASELINE-ASSESSMENT.json", "first-session-logcat.stdout.txt",
        "installation-and-first-session-logcat.stdout.txt", "after-settings-uid-logcat.stdout.txt",
        "first-frame.png", "at-five-seconds.png", "at-nine-seconds.png",
        "b-health-banner.json", "b-health-banner.png", "b-return-home.json", "b-return-home.png",
        "first-session-video.stderr.txt", "before-uid.stdout.txt", "before-package-details.stdout.txt",
        "candidate-signature.stdout.txt", "default-launch.stdout.txt")
] + [
    "docs/sdk-repair-20261128/execution-20261128/ab/TRUE-BOOT-PADDING-CAPACITY-20261128.md",
    "docs/sdk-repair-20261128/execution-20261128/ab/TRUE-BOOT-PADDING-CAPACITY-20261128.sha256",
    AB + "PADDING-CAPACITY.json", AB + "PAYLOAD-CAPACITY.json",
    AB + "inspect_padding_capacity.py", AB + "inspect_payload_capacity.py",
    BUILD + "MANAGER-NATIVE-INPUTS-r1.json", BUILD + "MANAGER-POLICY-INPUTS-r1.json",
    BUILD + "gradle-assembleDebug-native-inputs-r1/EXECUTION.json",
    BUILD + "gradle-assembleDebug-native-inputs-r1/gradle.log",
    BUILD + "gradle-assembleDebug-policy-inputs-r1/EXECUTION.json",
    ABI + "RESULT.json", ABI + "REPORT.md", ABI + "sdk-migration-38.json",
]


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def read(relative):
    return json.loads((ROOT / relative).read_text(encoding="utf-8-sig"))


OUT.mkdir(parents=True)
bindings = []
for relative in references:
    source = ROOT / relative
    raw = source.read_bytes()
    destination = OUT / "references" / relative
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(raw)
    assert destination.read_bytes() == raw
    bindings.append({"path": relative, "bytes": len(raw), "sha256": digest(raw),
                     "capturedCopy": destination.relative_to(ROOT).as_posix()})

baseline = read(UI + "BASELINE-ASSESSMENT.json")
assert baseline["boot"] == baseline["afterBoot"] and baseline["singleDefaultLaunch"]
assert baseline["beforePid"] == ""
assert not baseline["qualifiesFullOriginalItems"] and not baseline["qualifiesSdkRootBoot"]
assert all(baseline[key] == 0 for key in ("appInstalls", "dataClears", "appRestarts", "bootActions"))
log = (ROOT / (UI + "first-session-logcat.stdout.txt")).read_text(encoding="utf-8-sig")
assert "elapsedUs=14739" in log and "elapsedUs=20067" in log
assert "identity source=Readback known=true" in log
assert "phase=root-snapshot count=4" in log and "phase=list-published count=4" in log
assert "MANAGER_SU_UNVERIFIED" in log

padding = read(AB + "PADDING-CAPACITY.json")
payload = read(AB + "PAYLOAD-CAPACITY.json")
assert padding["stages"]["rawTextUpperBound"]["totalBytes"] == payload["rawPaddingUpperBoundBytes"] == 106612
assert padding["stages"]["rawTextUpperBound"]["maxBytes"] == 2124
assert padding["stages"]["symbolBoundedUpperBound"]["maxBytes"] == 2120
assert payload["fileBytes"] == 232847 > payload["rawPaddingUpperBoundBytes"]
assert not padding["jointPlacementCanFitWholeSupport"]
for record in (padding, payload):
    assert all(record[key] == 0 for key in ("builds", "jvmStarts", "deviceOperations", "imageWrites"))

native = read(BUILD + "gradle-assembleDebug-native-inputs-r1/EXECUTION.json")
assert native["status"] == "FINISHED" and native["exitCode"] == 1
assert not native["sourceBeforeDrift"] and not native["sourceAfterDrift"]
native_log = (ROOT / (BUILD + "gradle-assembleDebug-native-inputs-r1/gradle.log")).read_text(encoding="utf-8-sig")
assert "[33/33] Linking CXX shared library libmaplesu_ultra_bridge.so" in native_log
assert "buildModulePolicy FAILED" in native_log and "missing D:" in native_log
policy = read(BUILD + "MANAGER-POLICY-INPUTS-r1.json")
assert policy["copiedFiles"] == len(policy["addedInputs"]) == 1837
assert policy["sdkSelectionUnchanged"] and policy["deviceOperations"] == policy["networkOperations"] == 0
migration = read(ABI + "sdk-migration-38.json")
assert len(migration) == 38 and sum(row["kind"] == "public-sdk-consumer" for row in migration) == 35
assert sum(row["kind"] == "native-module-provider-callback" for row in migration) == 3
assert not any(row["runtimeValidatedByThisAudit"] for row in migration)

result = {
    "schema": "maplesu-current-status-r3-readonly-preparation/1",
    "capturedUtc": datetime.now(timezone.utc).isoformat(),
    "references": bindings,
    "originalB": {
        "apkSha256": baseline["installedApk"]["sha256"],
        "certificateSha256": baseline["certificateSha256"],
        "fullUid": 10498,
        "sameBoot": True,
        "coldDefaultLaunchMilliseconds": 406,
        "helperReadbackKnown": True,
        "initialHelperReadbackMicroseconds": [14739, 20067],
        "managerSu": "MANAGER_SU_UNVERIFIED",
        "laterRootSnapshotCount": 4,
        "laterListPublishedCount": 4,
        "moduleWholeFailureInferred": False,
        "newDebugResult": False,
        "continuousNoFlickerQualified": False,
    },
    "bootStaticCapacity": {
        "runtimeSectionFileBytes": 232847,
        "rawPaddingTotalUpperBoundBytes": 106612,
        "rawPaddingMaximumContinuousUpperBoundBytes": 2124,
        "singleSupportSplitClosesWholeBoot": False,
        "generatorOrDevicePass": False,
    },
    "buildNativeInputsRound": {"status": native["status"], "exitCode": native["exitCode"],
        "runtimeNativeSteps": 33, "sourceDrift": [], "failure": "pinned .deps/selinux absent"},
    "policyInputs": {"files": 1837, "commit": policy["commit"],
                     "sdkSelectionUnchanged": True},
    "r3AppendState": "WAITING_FOR_FIRST_NEW_DEBUG_ACTUAL_RESULT",
    "publicDocumentDeviceSerialAdded": False,
    "fullOriginalItemsAcceptedThisPreparation": 0,
    "productionSourceEdits": 0,
    "buildsStarted": 0,
    "deviceCommandsStarted": 0,
    "currentStatusEdits": 0,
}
path = OUT / "PREPARATION.json"
path.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
print(json.dumps({"path": str(path), "bytes": path.stat().st_size,
                  "sha256": digest(path.read_bytes()), "references": len(bindings),
                  "currentStatusEdits": 0, "productActions": 0}, ensure_ascii=False))
