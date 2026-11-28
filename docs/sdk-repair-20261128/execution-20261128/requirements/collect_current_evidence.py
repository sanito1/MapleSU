"""Index actual repair receipts; retain failures and distinguish their input generations."""
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent
BASE = ".scratch/sdk-complete-repair-20261128/"


def load(relative):
    return json.loads((ROOT / relative).read_text(encoding="utf-8-sig"))


def relative_path(value):
    path = Path(value)
    return path.relative_to(ROOT).as_posix() if path.is_absolute() else path.as_posix()


entries = []
definitions = [
    ("NORMAL-CURRENT-INFO-RED", "normal/red/RESULT.json", "FAIL",
     ["OWN-03", "CASE-10a", "FB-84", "FB-86", "QA-01"],
     "Exact selected production info functions; controlled ioctl/prctl. Twelve assertions, nine failures on the retained positive cache."),
    ("NORMAL-CURRENT-INFO-GREEN", "normal/green/RESULT.json", "PASS",
     ["OWN-03", "CASE-10a", "FB-84", "FB-86", "QA-01"],
     "The same twelve native info assertions pass after the cache repair. Later additive JNI/consumer work has a separate input generation."),
    ("OWNER-ROOT-RECEIPT-RED", "root-return/red-baseline/RESULT.json", "FAIL",
     ["IPC-01", "CRED-03", "OWN-02", "API-04", "QA-03"],
     "Complete production worker/parent with real fork/pipe/poll/watchdog; injected EACCES on the inherited receipt FD reproduces lost Root facts."),
    ("OWNER-ROOT-RECEIPT-GREEN", "root-return/green-shared-receipt/RESULT.json", "PASS",
     ["IPC-01", "CRED-03", "OWN-02", "API-04", "QA-03"],
     "Seven isolated production probe scenarios pass using a private shared receipt. Root authorization/effects remain fixture seams."),
    ("SDK-ROOT-VENDOR-ORDER", "root-return/existing-root-vendor/RESULT.json", "PASS",
     ["CRED-03", "SU-01", "API-01", "QA-03"],
     "Production m060 entry/helper and m046 transport host replay; real Linux fork/pipes/popen. m070/auth/OEM effects are explicit fixtures."),
    ("INSTALL-STATE-LIFETIME", "install-lifecycle/baseline-state/RESULT.json", "PASS",
     ["API-02", "OWN-02", "OWN-03", "ADD-INSTALLER-RECOVERY-01"],
     "Eleven production Mutation scenarios with real directory/xattr I/O and fixture gateway/lifetime/publication; commit and compensation errors retained."),
    ("KEYLESS-INSTALLER-PREPARATION", "install-lifecycle/baseline-keyless/RESULT.json", "PREPARATION_FAILED",
     ["API-02", "SDK-03", "SDK-06", "TRUST-02"],
     "Four installer TUs and the real atomic publisher reach 27 checks; later metadata fixture fails to compile three new production dependencies. The whole runner has exit 1."),
    ("MANAGER-UNIFIED-RED-R1", "manager-regression/red-r1/RESULT.json", "FAIL",
     ["OWN-02", "OWN-03", "API-02", "CASE-10a", "CASE-10e", "FB-84"],
     "Twenty-two complete production Kotlin sources compile with real K2/Compose dependencies; 68 classes/679 tests produce two diagnostic-redaction failures. One source drift is retained."),
    ("MANAGER-UNIFIED-CURRENT-R2", "manager-regression/unified-current-r2/RESULT.json", "FAIL",
     ["OWN-02", "OWN-03", "API-02", "API-04", "CASE-10a", "CASE-10e", "CASE-15", "FB-84"],
     "Ninety-six complete production files and 77 test files compile with K2/Javac; 760 tests retain one ForegroundPageLoad MAPLESU_BRIDGE_EXCEPTION. The separate real Java/JNI closure does not rewrite this original failure."),
    ("MANAGER-JAVA-DEADLINE-RED-R1", "manager-regression/java-deadline-current-r1/RESULT.json", "FAIL",
     ["OWN-02", "API-04", "CASE-15", "QA-03"],
     "Eleven selected Java/Kotlin deadline/page tests retain two failures: unavailable host JNI callback and the old BUSY-vs-DEADLINE_EXCEEDED expectation. Later native fixture and test-generation changes have their own receipt."),
    ("MANAGER-JAVA-DEADLINE-HOSTJNI-R2", "manager-regression/java-deadline-hostjni-r2/RESULT.json", "PASS",
     ["OWN-02", "API-04", "CASE-15", "QA-03"],
     "Five complete production Java/Kotlin files and two tests execute 11/0 through the real JDK/JNI callback. Only private SDK deadline TLS storage is a fixture. This closes the selected host preparation path, not a full repeated 760-test run or Android execution."),
    ("HOST-JNI-DEADLINE-VM-R3", "normal/host-deadline-jni-r3/HOST-JNI-VERIFICATION.json", "PASS",
     ["IPC-01", "OWN-02", "API-04", "QA-03"],
     "Six real JDK21 -Xcheck:jni checks use exact complete production deadline JNI/scope bodies and real CLOCK_MONOTONIC. The host DLL links only this JNI capability; private SDK deadline TLS storage is a fixture."),
    ("NATIVE-DEADLINE-FINAL-R2", "deadline/native-final-r2/RESULT.json", "PASS",
     ["IPC-01", "OWN-02", "API-04", "CASE-15", "QA-03"],
     "Current production bridge admission/scope and extracted JNI bodies execute 22 selected host scenarios; VM and SDK deadline TLS storage are fixtures. Source SHA before/after matches; no SDK/APK/device qualification."),
    ("UI-READ-LIFECYCLE-RED-R1", "manager-regression/ui-read-lifecycle-red-r1/RESULT.json", "FAIL",
     ["API-02", "CASE-15", "OWN-02", "CONSTRAINT-03"],
     "Nineteen selected UI scheduling/lifecycle host tests retain one pending-page-read retirement failure. This is a scoped actual failure, not a device visual or click result."),
    ("HOME-DETAIL-CONSUMER-RED-R2", "manager-regression/diagnostic-detail-red-r2-inputfix/RESULT.json", "FAIL",
     ["OWN-02", "CASE-10a", "CASE-10e", "CONSTRAINT-03"],
     "Eighteen selected complete-production consumer tests retain two lost-full-detail failures through Home/bootstrap. The first product Debug generation and the follow-up detail correction must remain separate."),
]
for name, suffix, verdict, ids, scope in definitions:
    path = BASE + suffix
    data = load(path)
    bindings = data.get("sourceSha256", data.get("before", {}))
    if suffix.startswith("root-return/") and "/existing-root-vendor/" not in suffix:
        bindings = data["inputs"]
    if suffix.startswith("install-lifecycle/baseline-keyless/"):
        bindings = {row["path"]: row["sha256"] for row in data["inputs"]}
    if suffix.startswith("manager-regression/"):
        plan = load(str(Path(path).parent / "PLAN.json"))
        bindings = {relative_path(row["source"]["path"]): row["source"]["sha256"]
                    for row in plan["sourceSnapshots"]}
    if suffix.startswith("normal/host-deadline-jni-r3/"):
        build = load(BASE + "normal/host-deadline-jni-r3/BUILD.json")
        bindings = {relative_path(row["path"]): row["sha256"] for row in build["sources"]}
    if suffix.startswith("deadline/native-final-r2/"):
        bindings = data["inputsBefore"]
    entries.append({"evidenceId": name + "-20261128", "path": path,
                    "sha256": hashlib.sha256((ROOT / path).read_bytes()).hexdigest(),
                    "lane": "host", "verdict": verdict, "originalIds": ids,
                    "scope": scope, "sourceBindings": bindings,
                    "qualifiesFullOriginalItem": False,
                    "limits": "No formal SDK/APK, actual boot, Android Root/SELinux, device/UI or latency-distribution acceptance is granted by this receipt."})
    if suffix.startswith("normal/host-deadline-jni-r3/"):
        extras = [BASE + "normal/host-deadline-jni-r3/" + name for name in
                  ("BUILD.json", "SOURCE-CLOSURE.json", "DELIVERY.md", "maplesu_ultra_bridge.dll",
                   "host_deadline_jni.cpp", "NativeBridge.java", "DeadlineHostSmoke.java")]
        entries[-1]["relatedArtifacts"] = [
            {"path": extra, "sha256": hashlib.sha256((ROOT / extra).read_bytes()).hexdigest()}
            for extra in extras]

output = OUT / "EVIDENCE-OVERLAY.jsonl"
prior = [json.loads(line) for line in output.read_text(encoding="utf-8-sig").splitlines() if line.strip()] if output.exists() else []
new_by_id = {row["evidenceId"]: row for row in entries}
for row in prior:
    if row["evidenceId"] in new_by_id:
        assert row == new_by_id[row["evidenceId"]], "A recorded receipt changed; retain the old record and use a distinct evidence ID."
    else:
        entries.append(row)
output.write_text(
    "".join(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n" for row in entries),
    encoding="utf-8", newline="\n")
print(json.dumps({"receipts": len(entries), "fullOriginalAcceptances": 0}))
