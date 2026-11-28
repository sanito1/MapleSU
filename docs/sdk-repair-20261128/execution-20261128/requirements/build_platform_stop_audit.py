"""Bind original stop artifacts and current startup reachability without replay."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent
SCRATCH = ROOT / ".scratch/sdk-complete-repair-20261128/requirements"
STOP = SCRATCH / "platform-stop"
CAPTURE = STOP / ("source-audit-" + datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ"))
SNAPSHOTS = CAPTURE / "current-source-inputs"


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def record(path):
    raw = path.read_bytes()
    return {"path": path.relative_to(ROOT).as_posix(), "bytes": len(raw),
            "sha256": hashlib.sha256(raw).hexdigest()}


sources = [
    "manager/src/main/AndroidManifest.xml",
    "manager/src/main/java/com/maplesu/core/KernelSUApplication.kt",
    "manager/src/main/java/com/maplesu/core/ui/viewmodel/HomeViewModel.kt",
    "manager/src/main/java/dev/maplesu/manager/workmode/boot/ModeBootstrap.kt",
    "manager/src/main/java/dev/maplesu/manager/runtime/RuntimeBootReceiver.kt",
    "manager/src/main/java/dev/maplesu/manager/workmode/boot/ModeBootReceiver.kt",
    "manager/src/main/java/dev/maplesu/manager/runtime/ultra/UltraApplicationStartup.kt",
    "manager/src/main/java/dev/maplesu/manager/runtime/ultra/UltraStartupWarmup.kt",
    "manager/src/main/java/dev/maplesu/manager/runtime/ultra/UltraIdentityRecovery.kt",
    "manager/src/main/java/dev/maplesu/manager/runtime/ultra/UltraEnvironmentProbe.kt",
    "manager/src/main/java/dev/maplesu/manager/runtime/ultra/UltraRuntimeClient.kt",
    "manager/src/main/java/dev/maplesu/manager/runtime/ultra/UltraEnvironmentAutoSetup.kt",
    "manager/src/main/java/dev/maplesu/manager/runtime/ultra/UltraEnvironmentInstaller.kt",
    "manager/src/main/java/dev/maplesu/manager/runtime/ultra/UltraPolicyBackendDeployment.kt",
    "manager/src/main/java/dev/maplesu/manager/modules/ModuleToolDeployment.kt",
    "runtime/ultra/bridge/native_lib_ultra.cpp",
    "runtime/ultra/bridge/manager_owner_identity.h",
    "runtime/ultra/bridge/manager_owner_root_probe.cpp",
    "runtime/maplesu-sdk/sdk/src/maplesu/install/bootstrap_state.cpp",
    "runtime/maplesu-sdk/sdk/src/maplesu/maplesu_environment_state.cpp",
    "runtime/ultra/boot/environment_state.cpp",
    "runtime/maplesu-sdk/sdk/include/maplesu_storage_worker_private.h",
    "runtime/maplesu-sdk/sdk/src/module/idx070/module_root.cpp",
    "runtime/ultra/identity/kernel/manager_management.c",
]
bindings = []
for relative in sources:
    source = ROOT / relative
    original = record(source)
    snapshot = SNAPSHOTS / relative
    snapshot.parent.mkdir(parents=True, exist_ok=True)
    raw = source.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == original["sha256"]
    snapshot.write_bytes(raw)
    bindings.append({**original, "snapshot": record(snapshot)})

original_bindings = read_json(STOP / "SOURCE-BINDINGS.json")
recovery = read_json(STOP / "RECOVERY-20261127T182653Z.json")
thread = read_json(SCRATCH / "PLATFORM-STOP-THREAD-EXTRACT.json")
companion = ROOT / ".scratch/sdk-complete-repair-20261128/identity-lifecycle/default-startup-boundary-r2/SOURCE-TRACE.json"
assert record(companion)["sha256"] == "6695b9dd167642c94c1dd3baef3d3676e48266efb3839c755afd45943b086b61"
companion_copy = STOP / "IDENTITY-DEFAULT-STARTUP-SOURCE-TRACE.json"
companion_copy.write_bytes(companion.read_bytes())

chains = [
    {"id": "APPLICATION", "functions": [
        "KernelSUApplication.kt:572 onCreate -> :584 ensureUnlockedInitialization (user unlocked)",
        ":611 ModeBootstrap.start -> :616 detectAfterRootGranted",
        ":678 UltraApplicationStartup.start -> :681 requestUltraRecovery -> :407 recoverUltraEnvironment",
    ], "condition": "Only main-manager process schedules Ultra warmup; startup wiring and ModeBootstrap also have process/mode gates.",
     "effect": "RootExec/broker wiring, app-private markers/preferences, asynchronous detection and recovery. App startup is not a pure owner-only query."},
    {"id": "HOME", "functions": [
        "HomeViewModel.kt:194 startEnvironmentSession -> :426 bounded session -> :487 observeEnvironment",
        ":493 checkEnvironmentPresence -> :510 collectEnvironment -> :217 known Ultra -> :218 observeFresh",
        "UltraEnvironmentProbe.kt:183 queryManagerOwnerIdentity -> owner/current-scope gates -> :220 environmentState -> :221 probeManagerOwnerRoot -> :222 queryManagerOwnerIdentity",
    ], "condition": "Health path requires a current owner (or a separately retained current legacy credential); ownerless path returns Unknown after owner query.",
     "effect": "Default Home can reach both full SDK Root preparation in environmentState and the independent Root capability child."},
    {"id": "OWNER_QUERY_ONLY", "functions": [
        "UltraEnvironmentProbe.kt:123 observeFreshIdentity -> :133 owner query only",
        "UltraRuntimeClient.kt:181 -> native_lib_ultra.cpp:1103 -> manager_owner_identity.h:116 query_manager_owner_identity",
        "manager_owner_identity.h:118 local auth-mode selection -> :125 owner_channel -> :126 restore; returns fullUID/epoch/host",
    ], "condition": "This exact identity-only endpoint, not the entire startup graph.",
     "effect": "Does not itself call CRED_ROOT, TASK_STATE or procattr; no Root capability is granted by its returned identity facts."},
    {"id": "ENVIRONMENT_STATE", "functions": [
        "native_lib_ultra.cpp:967 getEnvironmentState -> :971 SDK get_maplesu_environment_state",
        "runtime/maplesu-sdk/sdk/src/maplesu/install/bootstrap_state.cpp:30 environment_state -> :37 InstallerChannel -> :39 child maplesu_environment_state",
        "runtime/maplesu-sdk/sdk/src/maplesu/maplesu_environment_state.cpp:3 includes runtime/ultra/boot/environment_state.cpp",
        "runtime/ultra/boot/environment_state.cpp:69 WorkerScope -> :70 root",
        "maplesu_storage_worker_private.h:38 set_current_root(!auth_helper)",
        "module_root.cpp:262 CRED_ROOT -> :277 TASK_STATE -> :338 conditional setns -> :342 unshare -> :345/:349 cgroup",
        "module_root.cpp:357 shell context -> :361 conditional CURRENT procattr -> :370 conditional EXEC procattr",
    ], "condition": "Authenticated/current worker admission and successful prior operations; conditional operations stop on errors.",
     "effect": "Changes worker credentials/security, task state, its namespace/cgroup and process current/exec SELinux context. This is not proof of a global policy or setenforce change, nor current device execution."},
    {"id": "INDEPENDENT_OWNER_ROOT_PROBE", "functions": [
        "UltraRuntimeClient.kt:185 -> native_lib_ultra.cpp:1134 -> manager_owner_root_probe.cpp:256 probe_child",
        "probe_child :264 select owner auth -> :270 owner_channel -> :278 owner_root -> :289 observe_credentials -> :296 shared checkpoint -> :300 close",
        "manager_management.c:4053 CRED_ROOT -> :4055 msu_management_credentials -> :3584 credential replacement",
        "manager_management.c:3375 msu_credential_prepare -> :3388 prepare_kernel_cred(PID1) under MSU_BOOT_SDK_NATIVE/bootstrap_root -> :3506 commit_creds",
    ], "condition": "Current signed/fullUID owner channel and kernel management validation; native PID1 constructor branch depends on actual selected build definition.",
     "effect": "Probe child changes real credentials/security and records the outcome; it does not itself issue the SDK's later TASK_STATE/CURRENT/EXEC sequence. Absence of direct procattr in this child does not make default startup read-only."},
    {"id": "AUTOMATIC_RECOVERY_AND_PREPARE_TOOLS", "functions": [
        "KernelSUApplication.kt:441 refresh live observation -> :456 UltraStartupWarmup.run",
        "UltraStartupWarmup.kt:39-43 KSU/suspended/quiescing/switch/conflict gates -> :51 recoverIdentity -> :59 setupEnvironment",
        "UltraIdentityRecovery.kt:47 owner query -> :58 protected claim only if no owner -> :66/:96 legacy Root id verification; :77 full observation",
        "UltraEnvironmentAutoSetup.kt:91 resumeFullInstall; :113 verified identity gate; :120 auto-attempt -> :144 UltraEnvironmentInstaller.install(InstallToBundledBuild)",
        "UltraEnvironmentInstaller.kt:163 owner/legacy gate -> :192 prepareInstall; :245 !reuse -> :247 prepareInstall -> :259 submit",
        "UltraPolicyBackendDeployment.kt:18 ModuleToolDeployment.script -> :27 prepareTools -> :37 publishPolicyBackend",
        "ModuleToolDeployment.kt:119-128 private directories/chown/chmod; :149/:175/:251/:285 binary/shim mode+chcon; script/lifecycle/compat publication",
    ], "condition": "New helper preparation, explicit upgrade or eligible automatic recovery. A health read alone is not the tools publication call; automatic recovery can make that installation branch reachable.",
     "effect": "Can write /data/adb/maplesu tool/lifecycle/shim files, permissions and file labels, KSU-compatible directories, then publish backend/helper inputs. Separately preserve actual install/Root/transport receipts and unknown-submission semantics."},
    {"id": "PACKAGE_REPLACEMENT", "functions": [
        "AndroidManifest.xml:224 ModeBootReceiver and :270 RuntimeBootReceiver include MY_PACKAGE_REPLACED at :229/:276",
        "ModeBootReceiver.kt:27 onReceive -> :48 handle -> await current mode -> KSU component switch only; LITE skip; unresolved deny",
        "RuntimeBootReceiver.kt:24 NativeSuBrokerService.initialize; :25 pending marker gate -> :29 reconcilePending",
    ], "condition": "Actual Android delivery/app initialization and current persisted pending marker; no package-install action was executed by this audit.",
     "effect": "Replacing an APK has manifest-reachable receivers; receiver comments alone do not negate Application.onCreate's independent detection/recovery graph."},
]

after = [{"path": b["path"], "expectedSha256": b["sha256"],
          "actualSha256": record(ROOT / b["path"])["sha256"]} for b in bindings]
changed = [item for item in after if item["expectedSha256"] != item["actualSha256"]]
audit = {
    "schema": "maplesu-platform-stop-and-default-startup-audit/1",
    "createdUtc": datetime.now(timezone.utc).isoformat(),
    "scope": "Read-only original stop evidence plus current source reachability; zero device/action replay",
    "originalStopUtc": "2026-11-27T18:15:46Z",
    "originalRecovery": record(STOP / "RECOVERY-20261127T182653Z.json"),
    "originalRecoveryFields": {k: v for k, v in recovery.items() if k in ("failedAt", "platformError", "oversightBoundary")},
    "originalSourceBindings": original_bindings,
    "originalThreadExtract": record(SCRATCH / "PLATFORM-STOP-THREAD-EXTRACT.json"),
    "threadFacts": {k: thread[k] for k in ("turn", "commandExecutionCount", "commandStatusCounts", "commandLevelRejectedItems", "lastCommandOrdinal", "itemsAfterLastCommand")},
    "lastRecordedCommand": thread["lastCommandExecutions"][-1],
    "originalRejectedNextCommandKnown": False,
    "historicalCompletedEvents": [
        {"event": "r8 single-6.6 bridge candidate init_boot_a flash", "startedUtc": "2026-11-27T18:11:00.242462+00:00", "finishedUtc": "2026-11-27T18:11:29.089390+00:00", "exitCode": 0, "diagnosticOnly": False, "releaseQualified": False},
        {"event": "r7 observer instrumentation invoked by r8 probe.py", "utc": "2026-11-27T18:12:17.258306+00:00", "exitCode": 0, "diagnosticOnly": True, "releaseQualified": False},
    ],
    "historicalDiagnosticDifference": {
        "applicationOnCreateSkipped": True,
        "productionQuery": ".tmp/environment-runtime-r6-control/root-namespace-observer-r7/OwnerQueryProbe.java:51-64 only owner query; callApplicationOnCreate override empty",
        "mode1": "root_namespace.cpp:144 ROOT -> :147 TASK_STATE; :149 mode==1 and task-state success -> :151 CURRENT procattr shell",
        "noCausalPromotion": "Those commands completed before the stop. No recorded command identifies the unissued next action as exactly that observer or mode1 procattr call.",
    },
    "companionReadOnlyTrace": record(companion_copy),
    "sourceBindings": bindings,
    "chains": chains,
    "sourceDriftDuringCapture": changed,
    "currentDebugAndReleaseDefaultStartupCanReachRootTaskStateProcattr": True,
    "allDeviceActionsHistoricallyRejected": False,
    "stopBoundaryRetried": False,
    "deviceActions": 0,
    "qualifiesFullOriginalItem": False,
    "qualifiesCurrentDeviceExecutionOrAcceptance": False,
    "conclusion": "Do not equate independent owner query with default app startup. Current startup can reach product Root/TASK_STATE/procattr preparation; original stopped next command remains unknown. Preserve the stop without expanding it into a claim that all device actions were rejected.",
}
assert not changed, changed
(OUT / "PLATFORM-STOP-AUDIT.json").write_text(json.dumps(audit, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
text = """# 原平台中止与当前默认启动调用链

原中止准确时间为 **2026-11-27T18:15:46Z**。原 recovery 和同一 failed turn 均已只读绑定；566 个已记录命令中 519 completed、47 failed，未出现命令级 rejected/blocked 条目。最后已记录命令是源码搜索，成功退出；其后没有新 commandExecution。因此，被平台中止的具体下一命令仍是未知，原错误也不证明所有设备操作均被拒。

18:11 的 r8 单 6.6 bridge 候选 init_boot_a 刷写和 18:12 的诊断 instrumentation 均在中止前已完成。前者 diagnosticOnly=false、releaseQualified=false，后者 diagnosticOnly=true、releaseQualified=false；本轮没有重发这些动作，也没有将它们提升为正式交付验收。

当前默认 Debug/Release 启动有完整产品 Root 路径，须避免仅凭独立 probe 未直接发 procattr 推断整个启动是只读。下表只证明绑定源码中的条件可达性，不证明当前设备已执行成功。

| 路径 | 条件与实际效果 |
|---|---|
| Application → ModeBootstrap / UltraRecovery | 已解锁启动先装 broker/router，再调检测与主进程自动恢复。自动恢复先读取当前 live observation，随后按实际模式、暂停、切换、冲突和当前身份决定配对/安装。 |
| Home → 已证 Ultra → observeFresh | 默认 Home 开始有界 session；当前 owner 成立后先 environmentState，再独立 probeManagerOwnerRoot，再核 owner。缺 owner 不通过这一 owner 健康分支取得 Root。 |
| observeFreshIdentity → owner_channel | 这一特定入口只读 fullUID/epoch/host，不执行 CRED_ROOT/TASK_STATE/procattr；其返回值也不授 Root 能力。 |
| environmentState → InstallerChannel child → WorkerScope.root | 实际 SDK wrapper include 生产 environment_state；worker 调 m070 set_current_root。managed 路径有 CRED_ROOT、TASK_STATE、按需 setns、unshare/cgroup，以及按差异写 CURRENT/EXEC=shell。它是工作子进程的凭据、任务和进程上下文准备，不是已证明的全局 SELinux policy/setenforce 变化。 |
| 独立 probe child → CRED_ROOT | probe 本体没有后续用户态 TASK_STATE/procattr；内核 managed handler 仍做真实凭据替换，MSU_BOOT_SDK_NATIVE 的 bootstrap_root 分支从 PID1 prepare_kernel_cred，再 commit_creds。 |
| 新 helper 提交前 → prepareTools / publishPolicyBackend | 非 reuse 的安装路径准备工具文件、脚本、模式、chown/chmod/chcon及 backend。健康观察自身没有直接调这个发布函数，但自动恢复的 setup 分支可达；与单纯身份读分开。 |
| APK replacement receiver | Manifest 注册 ModeBootReceiver / RuntimeBootReceiver 的 MY_PACKAGE_REPLACED；后者仅有 pending marker 才 reconcile。Receiver 的窄职责不消除 Application 独立启动图。 |

旧专用 observer 覆写 callApplicationOnCreate 为空，跳过了真实 Application，production_before/after 只读 owner；其 native queryMode 额外 ROOT+TASK_STATE，只有 mode1 才主动 CURRENT procattr=shell。该诊断与当前 App 启动不同，但当前 environmentState 也有产品 Root/procattr 路径；二者的差别和重叠需分别保留，原平台拒绝的精确下一命令仍未知。

逐函数行号、producer/consumer、条件、24 份当前源字节快照、原收据 SHA 与同伴独立追证收据见同目录 `PLATFORM-STOP-AUDIT.json`。源抓取前后漂移为 0；本审计设备动作 0、原停止动作重试 0、完整原验收通过增量 0。
"""
(OUT / "PLATFORM-STOP-AUDIT.md").write_text(text, encoding="utf-8", newline="\n")
for name in ("PLATFORM-STOP-AUDIT.json", "PLATFORM-STOP-AUDIT.md"):
    (CAPTURE / name).write_bytes((OUT / name).read_bytes())
print(json.dumps({"sources": len(bindings), "sourceDrift": len(changed), "audit": record(OUT / "PLATFORM-STOP-AUDIT.json"), "report": record(OUT / "PLATFORM-STOP-AUDIT.md"), "deviceActions": 0}, ensure_ascii=False))
