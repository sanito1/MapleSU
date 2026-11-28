"""Prepare scoped r4 evidence for review; leave the canonical ledger unchanged."""
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent
INDEX = json.loads((OUT / "CONTINUATION-DRAFT-REFERENCES-r4.json").read_text(encoding="utf-8-sig"))
REFS = {r["id"]: r for r in INDEX["references"]}


def load(key):
    ref = REFS[key]
    raw = Path(ref["capturedCopy"]["path"]).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == ref["sha256"]
    return json.loads(raw.decode("utf-8-sig"))


def relative(path):
    path = Path(path)
    try:
        return path.relative_to(ROOT).as_posix()
    except ValueError:
        return path.as_posix()


def captured(key):
    ref = REFS[key]
    return {"path": relative(ref["capturedCopy"]["path"]), "sha256": ref["sha256"]}


normal = {x["relative"]: x["current"]["sha256"] for x in load("I01")["selectedSources"] if x["production"]}
su = {x["relative"]: x["current"]["sha256"] for x in load("S01")["files"] if "/src/main/" in x["relative"]}
registry = {x["path"]: x["sha256"] for x in load("G01")["productionSources"]}
legacy = {x["path"]: x["sha256"] for x in load("A01")["productionChanges"]}
legacy.update(load("A01")["currentValidationInputs"])
normal_gate = {relative(x["path"]): x["sha256"] for x in load("B01")["sources"]}
exported = load("T01")
export_bindings = {relative(exported["builderAfter"]["path"]): exported["builderAfter"]["sha256"]}
uid = {**load("J01")["productionSources"], **load("J01")["dependencies"], **load("J01")["selection"]}
ui = {x["repositoryPath"]: x["current"]["sha256"] for x in load("U03")["inputs"] if x["repositoryPath"] in load("U03")["continuationOwnedFiles"]}
mode = {x["path"]: x["sha256"] for x in load("M01")["files"] if x["production"]}
authorization = {x["path"]: x["sha256"] for x in load("C01")["files"]}
home = {x["path"]: x["sha256"] for x in load("H02")["files"] if x["production"]}
home_dependency = load("H02")["testedDependency"]["source"]
home[relative(home_dependency["path"])] = home_dependency["sha256"]
main_r2 = {x["path"]: x["sha256"] for x in load("R04")["files"] if x["production"]}
uid_jni = {x["path"]: x["sha256"] for x in load("Q02")["files"]}
legacy_current = {Path(path).as_posix(): expected for path, expected in load("L02")["inputs"].items()}
normal_current = {x["path"]: x["sha256"] for x in load("N02")["files"]}
normal_native = {relative(x["path"]): x["sha256"] for x in load("N11")["sourceInputs"]}
uid_consumer = {relative(x["source"]["path"]): x["source"]["sha256"] for x in load("C06")["files"]}
identity_current = {x["relativePath"]: x["source"]["sha256"] for x in load("K04")["files"] if x["production"]}
unified_current = {x["path"]: x["source"]["sha256"] for x in load("R06")["files"]}
metadata_pending = {relative(x["expected"]["path"]): x["expected"]["sha256"]
                    for x in load("E02")["sourceSnapshots"] if x["role"] == "production"}


SPECS = [
    ("INSTALL-SINGLE-CURRENT-READBACK-HOST", "I01", "host", "PASS",
     ["OWN-02", "OWN-03", "CASE-09", "CASE-14", "CASE-15", "FINAL-08", "FB-19"],
     "Four complete production files and the same six test sources: 90/5 to 90/0, selected/all-production/dependency drift empty. One current readback, full readback failure retained, no authorization/refresh on unverified results, known successful submission remains known, failed cross-boot continuation does not auto-install. Resume front Probe and whole lifecycle remain separate.", ["I02", "I03", "I04"], normal),
    ("SU-JAVA-SHARED-DEADLINE-HOST", "S01", "host", "PASS",
     ["SU-01", "API-01", "OWN-02", "CASE-15", "T016"],
     "Same selected tests: 23/9 to 23/0. Real Java child/blocked stdin/duplex256KB/descendant/queue/cancel fixtures, shared PageReadDeadline, actual close ownership before admission release, cleanup pending/failure rejected as successful Root. DTO constructor consumers must be rebuilt together; no device ten-second or complete SU acceptance.", ["S02", "S03", "S04"], su),
    ("SDK-REGISTRY-FD-JNI-FINALIZATION-HOST", "G01", "host", "PASS",
     ["CRED-03", "API-01", "API-02", "QA-03", "T003", "T005", "T019"],
     "Actual registry 12/7 to 66/0, actual guard 33/12 and zero-primary39/1 to39/0 with ASAN+UBSAN; deadline10, Root58 allocation cases/zero failures, Legacy21, NDK scope32/64 and JNI64 three TU compilation. TSan startup139 and unexecuted old environment fixture retained. Pending responsibility and conservative snapshots do not prove synchronous cleanup or device deadlines.", ["G02", "G03"], registry),
    ("SDK-LEGACY35-PRODUCTION-ABI-HOST", "A01", "host", "PASS",
     ["SDK-11", "IPC-03", "OWN-01", "CONSTRAINT-07", "D010", "T016"],
     "35 exact old public Key-taking exports, seven old include paths/types, ARM32/64 each35/35 strong definitions, old/restored header same-consumer r2 missing35 and adapter strict-link success, eleven consumer TU builds, 237 ASAN+UBSAN assertions on the frozen dependencies. Later UID m023/private-header changes require new-SHA replay. r2 archive and complete ABI/device acceptance remain open.", ["A02", "A03", "A04"], legacy),
    ("NORMAL-FORMAL-SOURCE-PROVENANCE-REPAIR", "B01", "source", "PASS",
     ["SDK-07", "SDK-11", "QA-01", "FINAL-01"],
     "Production verifier rejects the eleven old missing-provenance contracts; full66/66 and real first Debug Normal three-TU/object/link/merge-strip/APK replay pass. Source/provenance qualification only, no newly built Release or Normal device acceptance.", [], normal_gate),
    ("TRUE-BOOT-SOURCE-SUPPORT-EXPORT-HOST", "T01", "host", "PASS",
     ["SDK-11", "IMG-01", "IMG-08", "INIT-01"],
     "Actual AArch64 ELF paired source entry exports and independent ABI/layout probe: original one test/eleven subassertions red to green; expanded8/retirement9/source4 pass; three runtime bins unchanged. Metadata business consumer, protected source producer, early lifetime/full SDK and actual true boot remain open.", ["T02", "T03"], export_bindings),
    ("TRUE-BOOT-PROTECTED-SOURCE-STORAGE-GAP", "T05", "source", "FAIL",
     ["IMG-01", "IMG-08", "INIT-01"],
     "Fixed original boot/kernel match, ramdisk0B, built-in initramfs512B, full kallsyms109454, BSS-tail gap3744B/slot-aligned3648B outside file. File-tail append enters original BSS and large zeros are real objects. No qualified protected source producer, reserve/RO-NX/hold-release or recovery length closure; support contiguous3212/2440 remains independent.", ["T04"], {}),
    ("UID-READ-WORKER-TYPED-RESULT-HOST", "J01", "host", "PASS",
     ["SU-04", "API-04", "CRED-03", "OWN-02", "SDK-07"],
     "Actual complete m061/worker framing644 checks80 failures to687/0; m023 typed facts red to4123/0 plus30 real forks; ARM32/64 four selected TU builds and original callback/new overload symbols. Auth/storage/kernel replies are explicit seams. New archive plus JNI uidReadResult serialization and Manager consumer and real grant/SU remain open; Manager-only r3 lacks this producer.", ["J02", "J03", "J04", "J05", "J06", "J07", "J08", "J09", "J10", "J11"], uid),
    ("DEVICE-USER-GRANT-PERSISTENCE-DELIVERY-RED", "U01", "device", "FAIL",
     ["SU-01", "SU-04", "OWN-02", "API-01", "API-04", "U001", "U004"],
     "Existing first Debug user incident logs SDK_UID_READ:ERR_MODULE_TEST_CHANNEL:-19999 followed by SU_TRANSPORT_UNAVAILABLE/committed=false/pending=true/unknown=true and decisionRev/markApplied fields. Durable decision, delivery mirror and actual app SU are distinct. No unique target package/UID association and no actual observed app SU success receipt; preserve original logs and screenshots.", [], {}),
    ("DEVICE-SETTINGS-UNKNOWN-REPAIR-RED", "U01", "device", "FAIL",
     ["OWN-02", "OWN-03", "API-02", "CASE-10a", "CASE-10e", "CONSTRAINT-03", "CONSTRAINT-05"],
     "Existing first Debug Settings shows Unknown with current environment OK/0 and historical preflight while recommending repair. Unknown/missing evidence did not justify the recommendation. Preserve this original screenshot as red; later source-only neutral restore and evidence gate do not retroactively qualify the package.", [], {}),
    ("UI-R5-SCOPED-DIAGNOSTIC-FACTS-SOURCE", "U03", "source", "PASS",
     ["OWN-02", "API-02", "API-05", "CASE-10a", "CASE-10e", "CASE-15", "FINAL-04", "CONSTRAINT-02", "CONSTRAINT-03", "CONSTRAINT-05", "CONSTRAINT-17"],
     "Fourteen owned source/resource files frozen with zero drift, XML and whitespace checks. Neutral restore/current receipt repair evidence, original Home-to-Settings diagnostic, owned request clear and fresh returned publication lease fix two deterministic static chains. Complete compile, three UI suites and repaired product/fixture screenshot-click acceptance remain NOT_RUN.", ["U02", "U04", "U05", "U06"], ui),
    ("MODE-STATUS-READ-EXECUTOR-SOURCE-AUDIT", "M02", "source", "PASS",
     ["API-02", "OWN-02", "OWN-03", "CASE-15"],
     "Source pairing identifies ordinary list/status entering durableRoot before a current task. Frozen repair uses original RootExec for observation and retains pinned/isolated transaction executor. Host execution queued; RED/GREEN freeze file names are input snapshots. Preserved warning was followed by successful launch/connect and actual module4, not terminal Binder failure. Manager SU unverified remains independent.", ["M01", "M03", "M04"], mode),
    ("AUTHORIZATION-DETAIL-FIVE-STAGE-SOURCE-AUDIT", "C02", "source", "PASS",
     ["SU-04", "OWN-02", "API-04", "CASE-15"],
     "Three-source frozen repair preserves original failed snapshot/receipt, expected same-rev pending mark, confirmed decision independent of mirror, owner/root on grant failure and one detailed read. Actual old51/21 and detailed5/4 remain red; unified repaired execution pending at this capture. Initial unknown decision is never automatically resubmitted.", ["C01", "C03", "C04", "C05"], authorization),
    ("MANAGER-SELECTED117-PRODUCTION-COMPILE-RED", "R01", "host", "FAIL",
     ["SDK-07", "QA-01", "OWN-02", "API-01", "SU-04"],
     "Preserves real SU24/2, authority36/8, preparation/mixed errors, behavior51/21, detailed5/4 and SU lifecycle23/9 to23/0. First selected117 attempt failed actual Application K2 compilation before JUnit; not117 behavior tests. Original29 input copies and38 PLAN/RESULT/log files match. Later receiver/current-proof/UID detail edits still need complete execution.", ["R02", "R03"], {}),
    ("HOME-PRIMARY-DETAIL-PUBLICATION-HOST", "H02", "host", "PASS",
     ["OWN-02", "OWN-03", "CASE-10e", "CASE-15", "API-04"],
     "Selected old20/3 to82/0 for same-round primary stage/code/receipt, later raw, explicit scope isolation and final publication. Bound to frozen Probe38121cfb and retained dependencies; three parallel UI peer changes recorded currentSourcesQualified=false. Later Probe/authority consumers, full VM coroutines, Settings clicks and device remain separate.", ["H01", "H03", "H04", "H05", "H06"], home),
    ("AUTHORIZATION-CURRENT-READ-VISIBLE-PROJECTION-RED", "K01", "host", "FAIL",
     ["SU-04", "OWN-02", "API-04", "CASE-10b", "U004"],
     "Actual complete old VM/UiState compiled with identical three direct tests:3/2 behavioral failures, expected ENTRY_UNAVAILABLE but WIRED after current authority read failure. K2/preparation/dependency/source drift normal. Twenty original records retained; repaired eight-source consumer execution/package/device not yet qualified.", ["K02", "K03"], {}),
    ("R2-FULL-SOURCE-PRESERVATION-ARTIFACT", "B02", "artifact", "PASS",
     ["SDK-07", "SDK-11", "FINAL-01"],
     "Original r2 full source16415 files/2289 directories/1995320100B preserved at source-frozen-before-r3 with before/copy/after SHA drift empty. Receipt overlayApplied=false at capture; later reuse of original r2/source is a new r3 build root. No product behavior or new package acceptance follows from preservation.", ["B03"], {}),
]

SPECS += [
    ("MANAGER-MAIN-R2-COMPILATION-PENDING", "R04", "source", "NOT_RUN",
     ["SDK-07", "OWN-02", "API-01", "CASE-15"],
     "Three complete production files and two tests frozen after original24/2 behavior red and117 selected-input K2 receiver error. Same owner/boot ManagerSU first error, queue-inclusive shared PageReadDeadline and23 explicit Application receivers are source repairs. Current complete compilation and behavior remain pending; old Home82/0 binds another Probe.", ["R05", "R06"], main_r2),
    ("UID-READ-JNI-SERIALIZATION-HOST", "Q01", "host", "PASS",
     ["SDK-07", "SU-04", "API-04", "CRED-03", "OWN-02"],
     "Same final fixture tests against original JNI228 assertions/131 failures to final406/0 with ASAN+UBSAN;143 cJSON allocation-failure positions, retained intermediate406/5, minimal existing ALLOC/-1003 receipt. Actual finalize39/0, complete ARM32/64 JNI TU each194 stable dependencies, typed overload plus legacy callback references. Frame-available flags govern phase facts; I64/U64 are decimal strings, handle value never emitted. SDK/VM/auth seams and no linked full SDK, actual Root, APK or device qualification.", ["Q02", "Q03", "Q04", "Q05", "Q06", "P03"], uid_jni),
    ("UID-PRODUCER-CLAIM-PAIRING-STATIC-AUDIT", "P02", "source", "PASS",
     ["SDK-07", "SDK-11", "SU-04", "API-04", "OWN-02"],
     "Read-only comparison binds old B schema2 claim/234 inputs, original first Debug schema1 retained claim/13 inputs, nine unchanged retained assets and8 sources across4 families. Seven sources equal; management preparation six-line ifdef difference alone does not establish execution. Empty-package publication needs a failed inserted row and a later successful UID refresh publishing all rows. Original-19999 lacks phase and does not select that cause. New176B result distinguishes Root/capability/exchange/runtime/metadata/binding/projection branches; await same-generation actual receipt.", ["P01", "P03"], {}),
    ("SDK-LEGACY35-CURRENT-UID-M023-HOST", "L02", "host", "PASS",
     ["SDK-11", "IPC-03", "OWN-01", "CONSTRAINT-07", "D010", "T016"],
     "Independent r7 replay of237 ASAN+UBSAN assertions using actual complete adapter/credential/identity/current m023/deadline TLS. Seventeen direct source inputs, m02366491ccc/private header e16eadd3 and before/after drift empty. Function sanitizer disabled; current business APIs and raw kernel calls explicit fixtures. Does not rewrite old4f827 freeze, qualify all transitive new inputs, whole SDK/formal package or actual old binary/device.", ["L01", "L03", "A01"], legacy_current),
    ("MODE-STATUS-OBSERVATION-REAL-BEHAVIOR-RED", "M06", "host", "FAIL",
     ["API-02", "OWN-02", "OWN-03", "CASE-15"],
     "Actual complete old observation implementation compiled with one unused68-byte statusRunner constructor declaration as API seam; removing that declaration equals BEFORE bytes, Protocol equals BEFORE and all8 test/deadline bytes are identical across red/green. Eight tests/seven failures with compilation/preparation null, selected/dependency/all-production drift empty. Tests expose ordinary status/list starting transaction readiness, lost original read errors and inherited deadline violations. Static baseline qualification is separate from execution; no device Binder-final-failure verdict.", ["M05", "M07", "M08", "M13", "M14", "M15"], {}),
    ("MODE-STATUS-GREEN-PREPARATION-ERROR", "M09", "host", "FAIL",
     ["SDK-07", "QA-01", "API-02", "CASE-15"],
     "Green-r1 stopped in K2 on missing nested actual image-core classes; tests/failures=null and no behavior green. Later GREEN-FREEZE-r3 supplies31 complete real Java dependencies but has no executed result. No stub-derived pass or implicit eight-test failure count; shared JVM belongs to Fast Debug.", ["M10", "M11", "M12"], mode),
    ("UID-READ-MANAGER-CONSUMER-REAL-RED", "C08", "host", "FAIL",
     ["SU-04", "OWN-02", "API-04", "CASE-15"],
     "Original production with same final21 test bytes executes21/16 actual business red; javac/K2 normal, preparation null and selected drift empty. All-production drift lists only concurrent ManagerAuthorizations change. Prior red-r2 was nullable custom-getter smart-cast K2 preparation error, JUnit not started; r3 was not run. Real failure and preparation failure remain separate.", ["C07", "C09", "R05"], {}),
    ("UID-READ-MANAGER-CONSUMER-FINAL-SOURCE", "C06", "source", "NOT_RUN",
     ["SU-04", "OWN-02", "API-04", "CASE-15"],
     "Five complete production files frozen after21/16 red. Independent readReceipt, same actual refreshDetailed scope/snapshot/error shared by page, scope-change drops stale READ, strict bounded scalar summary preserves original codes and omits unknown/raw/command/handle values. Legacy refresh signatures retained. Same final21 tests and current unified green remain pending; diagnostics confer no identity, Ready or Root capability.", ["C10", "C11", "C12", "Q02"], uid_consumer),
    ("NORMAL-CURRENT-DELIVERY-HISTORICAL-HOST", "N06", "host", "PASS",
     ["SU-04", "OWN-02", "API-04", "CASE-15"],
     "Original complete Kotlin production15/1 rejects persisted successful watermark alone; then r1 current-proof implementation22/0 with drift empty. Later same full23 tests on prior composition give23/1 for scopeChangeWhileReadingProfileDoesNotPublishAnEarlierPositive. This PASS is limited to old22 r1 source; it does not qualify final25, final-scope repair or current tree.", ["N01", "N03", "N05", "N07"], {}),
    ("NORMAL-PROFILE-FRESH-NATIVE-GETTER-HOST", "N11", "host", "PASS",
     ["SDK-07", "SDK-11", "API-02", "OWN-02"],
     "Complete actual selected getter and identical ioctl/JNI-boundary fixture7/4 to7/0. Default non-authorized Profile retained while actual code/errno travels in nonpersistent fields. Original26 patches plus regenerated0028 exactly reproduce three applied sources. Full CMake links JNI/adbroot ARM32/64, same26 JNI exports, all LOAD alignment>=16K and sourceDrift empty. Separate from final Kotlin25, packaging and Normal device acceptance.", ["N08", "N09", "N10", "N02"], normal_native),
    ("NORMAL-CURRENT-DELIVERY-FINAL25-SOURCE", "N02", "source", "NOT_RUN",
     ["SU-04", "OWN-02", "API-04", "CASE-15"],
     "Final nine source/test inputs frozen; ProfileReadResult adds default trailing entryConfirmed. One actual UID snapshot plus one same-scope standard SU entry under caller deadline, final scope recheck, editable default-deny without UID row and sharedUID current-member matching. UID mirror, durable decision and actual SU entry remain separate. Final25 declared tests await unified execution; old22/0 does not transfer.", ["N01", "N03", "N04", "R06"], normal_current),
    ("AUTHORIZATION-TEN-CONSUMERS-FINAL43-SOURCE", "K04", "source", "NOT_RUN",
     ["SU-04", "OWN-02", "API-04", "CASE-10b", "U004"],
     "Ten production consumers/seven tests/43 methods frozen. Same-page actual typed read, one standard-entry read, cache/copy/Parcel drops ephemeral proof, read failure revokes WIRED while retaining confirmed decision/pending, write feedback remains reopenable in both themes. Original3/2 actual red retained. Current compile,43 tests, AGP/APK/device remain pending. Known startup15s plus detached refreshSuState Job retained by parent urgent Debug ordering; no whole-page10s/single-session qualification.", ["K05", "K06", "K07", "K01", "K02", "K03"], identity_current),
    ("AUTHORIZATION-LIST-SHARED-DEADLINE-REMAINING", "K06", "source", "FAIL",
     ["API-01", "OWN-02", "CASE-15", "T016"],
     "Static exact remaining chain: SuperUserViewModel.startupLoader.awaitMode still calls awaitPageMode15000ms; refreshSuState launches detached viewModelScope IO Job and legacy path may probe.refresh; Screen entry/resume calls it separately before list load. Parent explicitly froze these bytes for urgent Debug first. Needs same absolute page deadline/Job/scope with cancellation and final publication; this source finding is not a timed device measurement.", ["K04"], identity_current),
    ("MANAGER-UNIFIED192-INPUTS-PREPARED", "R06", "source", "NOT_RUN",
     ["SDK-07", "QA-01", "OWN-02", "API-01", "SU-04"],
     "Complete48 files=28 production+20 tests frozen for192 declared methods, including main-r2, Normal final25, UID final21 matching real-red test bytes and identity final43. This is an input manifest only; no JVM/compile/JUnit started. Priority Fast Debug owns JVM. Does not replace old117 compiler failure or old selected greens, and no current unified pass is claimed.", ["R04", "R05", "N02", "C06", "K04"], unified_current),
    ("SDK-R3-FULL-DELIVERY-GATE-REAL-RED", "B04", "artifact", "FAIL",
     ["SDK-07", "SDK-11", "QA-01", "FINAL-01"],
     "Actual source build finished exit7 with stable selection aa9e2829. Four source payloads/helper/backend, whole-archive validation and keyless public ABI compile/link completed; actual260-member19003714B archive cc27b6a5 exists. Actual full build-report gate FAIL/29 rejects restored exact compatibility exports as retired. Raw member gate separately177pass/83fail over260, missing/extra/deferred0,203 problem records rather than203 functional failures. Preserve both raw red reports even if later exact compatibility classifier is repaired; no two-clean/full-delivery/formal/device acceptance.", ["B05", "B06", "B07", "B08", "B09", "B10"], {}),
    ("TRUE-BOOT-METADATA-CONSUMER-PENDING", "E02", "source", "NOT_RUN",
     ["SDK-11", "IMG-01", "IMG-08", "INIT-01"],
     "Only SourceSupport API declaration exists; actual metadata reader and Gradle candidates not applied. Static whitelist rejects exported six boot plus five materializer facts; sourceConfigBytes88. Planned38 JUnit reports include actual support input and one optional publisher assumption; fixed three-byte synthetic ELF helper is preparation debt. Zero executed red/green/JVM/SDK/APK/device. Source holder/RO-NX/early caller/Carrier/support placement and true boot remain open.", ["E01", "E03", "T01", "T05"], metadata_pending),
]


canonical_before = (OUT / "EVIDENCE-OVERLAY.jsonl").read_bytes()
execution_before = (OUT / "REQUIREMENTS-EXECUTION.jsonl").read_bytes()
all_ids = {json.loads(line)["id"] for line in execution_before.decode("utf-8-sig").splitlines() if line.strip()}
prior = {json.loads(line)["evidenceId"] for line in canonical_before.decode("utf-8-sig").splitlines() if line.strip()}
records = []
for name, key, lane, verdict, ids, scope, extras, sources in SPECS:
    assert ids and set(ids) <= all_ids
    evidence_id = name + "-20261128"
    assert evidence_id not in prior
    records.append({"evidenceId": evidence_id, **captured(key), "originalReceiptPath": relative(REFS[key]["path"]),
                    "lane": lane, "verdict": verdict, "originalIds": ids, "scope": scope,
                    "sourceBindings": sources, "relatedArtifacts": [captured(k) for k in extras],
                    "draftOnly": True, "recordedUtc": INDEX["recordedUtc"], "qualifiesFullOriginalItem": False,
                    "limits": "Draft scoped evidence only. No complete original-item, final current-tree, two-clean SDK, formal generation, actual true-boot, whole SU/modules/WebUI/UI/environment/device acceptance. Canonical ledger remains unchanged until the parent freezes final handoffs."})
assert len({r["evidenceId"] for r in records}) == len(records)
path = OUT / "CHECKPOINT-EVIDENCE-r4-DRAFT.jsonl"
path.write_text("".join(json.dumps(r, ensure_ascii=False, separators=(",", ":")) + "\n" for r in records), encoding="utf-8", newline="\n")
canonical_rows = [json.loads(line) for line in canonical_before.decode("utf-8-sig").splitlines() if line.strip()]
by_original_id = {key: [] for key in all_ids}
for row in canonical_rows + records:
    for key in row["originalIds"]:
        assert key in by_original_id, (row["evidenceId"], key)
        by_original_id[key].append({"evidenceId": row["evidenceId"], "lane": row["lane"],
                                    "verdict": row["verdict"], "draftOnly": row.get("draftOnly", False),
                                    "qualifiesFullOriginalItem": False})
matrix = []
for line_number, raw in enumerate(execution_before.decode("utf-8-sig").splitlines(), 1):
    if not raw.strip():
        continue
    original = json.loads(raw)
    assert original["currentExecution"]["status"] == "NOT_RUN"
    matrix.append({**original, "scopedDraftReview": {
        "draftOnly": True, "qualifiesFullOriginalItem": False,
        "sourceLedger": "docs/sdk-repair-20261128/execution-20261128/requirements/REQUIREMENTS-EXECUTION.jsonl",
        "sourceLine": line_number, "sourceRecordSha256": hashlib.sha256(raw.encode("utf-8")).hexdigest(),
        "originalContractCopiedWithoutChanges": True,
        "evidence": by_original_id[original["id"]],
        "scope": "Navigation to separately scoped evidence only. All original fields and complete acceptance status are copied unchanged; original procedure/expected remain authoritative. A frozen historical PASS does not qualify current sources or the full original item."
    }})
assert len(matrix) == 465
matrix_path = OUT / "REQUIREMENTS-SCOPED-r4-DRAFT.jsonl"
matrix_path.write_text("".join(json.dumps(r, ensure_ascii=False, separators=(",", ":")) + "\n" for r in matrix), encoding="utf-8", newline="\n")
assert canonical_before == (OUT / "EVIDENCE-OVERLAY.jsonl").read_bytes()
assert execution_before == (OUT / "REQUIREMENTS-EXECUTION.jsonl").read_bytes()
print(json.dumps({"path": str(path), "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                  "draftScopedRecords": len(records), "canonicalScopedRecordsUnchanged": len(prior),
                  "completeOriginalItemsAccepted": 0, "fullOriginalRowsCopied": len(matrix),
                  "originalRowsWithScopedReferences": sum(bool(r["scopedDraftReview"]["evidence"]) for r in matrix),
                  "matrix": {"path": str(matrix_path), "sha256": hashlib.sha256(matrix_path.read_bytes()).hexdigest()}}))
