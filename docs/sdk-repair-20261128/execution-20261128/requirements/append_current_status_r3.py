"""Append the first actual Debug checkpoint; preserve earlier text and failures."""
import difflib
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent
STATUS = ROOT / "docs/sdk-repair-20261128/CURRENT-STATUS.md"
BASE = ".scratch/sdk-complete-repair-20261128/"
BUILD = BASE + "build-pairing/debug-r2/"
UI = BASE + "ui/device-debug/"
AB = BASE + "ab/true-boot-readiness-20261128/"
MARKER = '<a id="execution-checkpoint-20261128-r3"></a>'
CAPTURE = ROOT / (BASE + "requirements") / (
    "current-status-r3-" + datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ"))


def read(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8-sig"))


def record(path):
    raw = path.read_bytes()
    return {"path": path.relative_to(ROOT).as_posix(), "bytes": len(raw),
            "sha256": hashlib.sha256(raw).hexdigest()}


before = STATUS.read_bytes()
assert MARKER.encode() not in before
previous = read("docs/sdk-repair-20261128/execution-20261128/requirements/CURRENT-STATUS-REFERENCES-r2.json")
assert record(STATUS)["sha256"] == previous["after"]["sha256"]
summary = read("docs/sdk-repair-20261128/execution-20261128/requirements/SUMMARY.json")
assert summary["scopedEvidenceRecords"] == 21
assert summary["fullOriginalStatusCounts"] == {"NOT_RUN": 465} and summary["fullOriginalItemsAcceptedThisRun"] == 0
first = read(UI + "product-debug-r1/FIRST-DEBUG-OBSERVATION.json")
functional = read(BASE + "device-functional/sdk-snapshot-debug-r2-r1/RESULT.json")
assert first["candidate"]["sha256"] == functional["appApk"]["sha256"]
assert functional["passed"] and not functional["fullOriginalIdAcceptance"] and functional["bootUnchanged"]
assert not first["qualifiesFullOriginalItems"] and not first["qualifiesSdkRootBoot"]
execution = read(BUILD + "DEBUG-APK-GRADLE-EXECUTION.json")
assert execution["status"] == "FINISHED" and execution["exitCode"] == 0
assert not execution["sourceBeforeDrift"] and not execution["sourceAfterDrift"]

entries = [json.loads(line) for line in (OUT / "CHECKPOINT-EVIDENCE-r3.jsonl").read_text(encoding="utf-8-sig").splitlines()]
references = {row["path"] for row in entries}
references.update(artifact["path"] for row in entries for artifact in row["relatedArtifacts"])
references.update({BUILD + "DEBUG-DELIVERY.json", BUILD + "DEBUG-SOURCE-SNAPSHOT.json",
    BUILD + "MANAGER-ADDITIONAL-INPUTS.json", BUILD + "gradle-assembleDebug-policy-inputs-r1/EXECUTION.json",
    BASE + "publication-gate/REGISTRY-BOUNDARY-FOLLOWUP.md",
    BASE + "publication-gate/REGISTRY-BOUNDARY-SOURCES.json"})
references.update("docs/sdk-repair-20261128/execution-20261128/requirements/" + name for name in (
    "SUMMARY.json", "REQUIREMENTS-EXECUTION.jsonl", "EVIDENCE-OVERLAY.jsonl",
    "CHECKPOINT-EVIDENCE-r3.jsonl", "CURRENT-STATUS-REFERENCES-r2.json"))
CAPTURE.mkdir(parents=True)
(CAPTURE / "CURRENT-STATUS-before.md").write_bytes(before)
bindings = []
for relative in sorted(references):
    source = ROOT / relative
    original = record(source)
    item = dict(original)
    if relative.startswith(UI) or source.suffix in (".log", ".txt", ".png") or "device-functional/" in relative:
        item["retention"] = "ORIGINAL_ONLY; raw evidence remains at its original path"
    else:
        copy = CAPTURE / "references" / relative
        copy.parent.mkdir(parents=True, exist_ok=True)
        copy.write_bytes(source.read_bytes())
        item["capturedCopy"] = record(copy)
        assert item["capturedCopy"]["sha256"] == original["sha256"]
    bindings.append(item)

captured_at = datetime.now(timezone.utc).isoformat()
section = f"""
{MARKER}

## 2026-11-28 本轮接续检查点 r3：首个新 Debug 实测

本节追加于 {captured_at}。上方原检查点、r2、原离线/在线准备失败、Root 回传及统一回归原红全部保留。**同代增量 Debug 已完成正常 Gradle 构建、包内配对审计、一次覆盖安装和一次正常冷启；仍存在默认启动未 Ready、RootBinder 入口和 scope 变化的实际红例。另一次既有 Root 快照测试局部通过。当前真正 boot、正式整代及全部原项验收继续待核。**

465 个原 ID 完整验收仍全部 `NOT_RUN`，本轮完整原项通过增量0。119主项、90反馈、142验收、50KPN、64持续/追加及原80/20保持原文与原ID；局部证据由15增至21份，不把限定观察晋升为完整原项。

### 本轮源码、选源、host、产物与设备分账

| 范围 | 实际新增证据 | 资格及保留缺口 |
|---|---|---|
| 源码 / 选源 | SDK source selection继续为 `b9d959c5f59e9e87bcb50f307b42cfc951228585c597e2e4402c332fa12804b4`；补齐14份固定kernel/symbol输入及1837份原module-policy SELinux源码，后者commit `be1b39a657fee7faacfae548b75cb53302043a01`、31,958,451B，CRLF→LF核合同 | SDK选源未变；1837份属于主机离线构建输入。历史boot/carrier/claim按原来源沿用，fresh claim/两clean/正式来源冻结资格保持待核 |
| host / 正常构建 | 正常 Debug 生产K2/Javac完成；runtime实际33/33含最终UltraJNI链接。native-inputs-r1在固定`.deps/selinux`缺件处exit1；补固定输入后的policy-inputs-r1于09:43:18.073385Z exit0、198.873秒，15,816输入前后漂移均`[]` | r2保存的离线依赖缺缓存、在线kernel输入缺件及本轮policy准备红各自保留；正常构建不替代完整776 unit-test源/761类、R8 Release或运行验收 |
| 主APK / 包内配对 | 新Debug `6a4d38e6ffec07988f3ab9c350bd11b23fab7f5ccc7ece0428b058a760c725d3`，88,076,690B；固定证书 `30bafb57e3604afe93da13a1285516e043feb82b56a861a157b53ccaa27c3506`；包名dev.maplesu.manager，5.2.1/50201。apk-audit-r3为PASSED | 只授该增量Debug：`formalRelease=false/cleanReproducibility=false/freshClaim=false`；不从审计PASS关闭旧ABI、真实boot或全部功能 |
| 同代testAPK | 正常assembleDebugAndroidTest于09:50:50.783032Z exit0、244.655秒，同15,816输入前后漂移`[]`；2,655,711B、SHA `a9cae920565f36738dcf37f0617759785cf6448f6016c550ca9ab3d587a3684a`，同证书，manifest目标/runner与实际DEX选择项配对 | 包存在与后述一次实际执行分开；其余instrumentation、两主题三布局、全部模式及全部原验收不从testAPK编译获得通过 |
| 当前设备首次安装 / 冷启 | 首新包一次正常覆盖安装Success，回读安装SHA精确相同；fullUID10498、同boot；安装后PID空，没有package-replaced提前起进程；正常默认启动COLD，TotalTime1361ms | 这是固定当前设备的一个样本。旧B单样本406ms与新1361ms均保原，尚不作p50/p95或归因结论；没有因此完成冷暖30样本及KSU同机对照 |
| 当前设备真实Root快照 | 同app/test、同签、同boot的一次既有测试`pairedSdkSnapshotPreservesLargeMetadataWithoutOpeningAStreamingShell`为`OK (1 test)`；测试2.861秒、命令4.672秒；8份metadata每份约59KB逐字一致，真实runner的streaming shell为null | 该绿例只覆盖本次选定m060/Root快照及回传消费者。m055/m061、真实SU、其他Root消费者、完整SDK与真正boot继续分别验；默认启动红不被覆盖 |

包内配对已从原“独立候选/未证明实际内嵌”推进至真实产物：SDK archive仍为 `11da7fb5d2ba0200d4f27106d47046976da1193bd90df061320637d5d4ce2645`；SDK/helper/backend/四payload及UltraJNI有对应字节。Normal实际三个完整TU（jni.cc/ksu.cc/adbroot.cc）到object、link、包链闭合，原25 JNI exports加`getCurrentInfo`保留；current ksud精确入包，L3的`llvm-strip --strip-unneeded`重放逐字一致，127份retained主资产均有对应；两个deadline符号在archive各唯一GLOBAL HIDDEN定义，最终JNI中无动态导出或未定义。该Manager包的native filter为arm64-v8a；32/64传统su及跨ABI实际功能仍是独立原合同。

冻结本代开发包：

- `D:/MapleSU_Debug_20261128/r2/deliveries/debug-r1/MapleSU-5.2.1-debug.apk`
- `D:/MapleSU_Debug_20261128/r2/deliveries/debug-r1/MapleSU-5.2.1-debug-androidTest.apk`

### 原 B 与首新 Debug 的真实效果：阳性、失败和 UI 分开

原B为安装SHA `7851227ee800c2374a3ad4d794e03a5a29a8d54d12777aa992087c61c161f6cb`。同签/fullUID、同boot、PID空后一次默认冷启406ms；首帧、5秒、9秒及Home→Settings→Home真实点击有原件。helper当轮`Readback known=true`为14,739/20,067微秒。初次`MODULE_ROOT_PROBE_FAILED`保原，但同轮稍后真实`root-snapshot count=4`、`list-published count=4`已成功；不据初次probe失败判模块整体失败。Manager SU未确认、UID原错与组件状态独立留账。

首新Debug的原日志继续分别显示：helper当前`known=true`为16,807/21,310/21,944/29,455/38,035微秒；两次`SDK_IDENTITY_SCOPE_CHANGED`保原；Root consumer在`stage=client-connect`抛`IllegalStateException`，实际点为`ModeSwitchRootBinderOwner.current:22`；两次startup terminal仍`ready=false/MANAGER_SU_UNVERIFIED`，requestElapsedMs为3169/6331。模块实际`root-snapshot count=4/list-published count=4`，首次列表439ms，及后继Root大输出绿例均限定各自范围。故已有helper/模块阳性、默认启动健康失败、RootBinder入口失败同时成立，后续按对应producer/consumer首错修复。

新首帧抓取在launch开始后1.469秒请求、结束后1.797秒完成；5秒/9秒请求，分别在launch结束后5.735/9.578秒完成。原图对应SHA和实际时界均入引用。9秒Home实际仍显示`MapleSU_Ultra`和组件待确认横幅；首页已去除原`operation=...;sdkError=OK;sdkErrorCode=0`原串，版本行变为`版本：MapleSU_Ultra 5.2.1`。大图卡仍近方形，版本行仍重复身份前缀。这是实际改进及残留，尚未完成两行不重复、卡片比例和全部主题/布局/字号/窄屏/触区/滚动/底栏验收。旧B的设置导航点击和新包三帧分别记账；屏录准备条件与连续不闪动资格也单列，`continuousNoFlickerQualified=false`保持。

### 真正 boot 容量补证：支持代码分节尚不闭环

`TRUE-BOOT-PADDING-CAPACITY-20261128.md`及两个原JSON只读绑定到该次生产恢复原图，恢复kernel SHA `346d51ea1f63413ffa5d99c5c426806291af3573f0a1d66a7621c388e835880e`。未扣保护的text零/NOP最宽上界为总106,612B、最大连续2124B；按真实符号截断后最大2120B，与原失败`need=3212:largest=2120`配对。bootstrap3212B与materializer2440B已经超过原图最大连续上界。

同时，原claim ELF的`.text`文件字节216,596B、全部16个选中runtime section文件字节232,847B，均超过106,612B总量上界；232,847−106,612=126,235B缺口尚未计支持代码、anchor、deployment等占用。因此重排小group或只拆support不结清固定输入的完整真正boot路线。已有C source anchor/materializer合同与Kotlin内嵌chunk planner的真实早期source producer/consumer仍须生产闭合；本轮静态容量证据不授新generator执行、镜像写入、启动或设备通过，也不自动以另一载体替代原路线。

### 原 ABI、期限清理和后继修复边界

原member gate仍177通过/83失败。44个旧强T符号中6个精确搬移，归档整体仍缺35个旧public和3个旧private精确符号；原38SDK迁移表则是35个普通consumer加3个module provider callback，两个“38”集合不同。当前替代实现/新头consumer link与已有LegacyRootKey/KeylessV1 loader分支有证据，旧二进制/类型/调用约定/输出生命周期/32–64及真实consumer逐项执行仍待做；D010/T016/IPC-03/OWN-01/CONSTRAINT-07均未结算。

后继还保留Home health覆盖原首错及实际详情consumer接线缺口（见r2）。registry边界只读复核另证pipe2/close/scope析构会等待同一阻塞registry锁，fork持锁跨真实libc/atfork；JNI guarded读取process_error早于析构。后继应把稳定FD/child所有权、清理最终化及一次最终发布纳入共同deadline，现有scope/JNI和publication窄绿不结算整轮清理时限。首新Debug结果已取得，后续生产修复由对应主线执行，本分支仅登记。

本轮正常产品安装/默认启动及上述一次既有功能测试沿用户直接交办继续；原`2026-11-27T18:15:46Z`平台收据和旧专用observer/procattr/SELinux诊断不复跑边界保持。公开文档使用稳定设备标签`PLQ110本轮设备`，设备serial及秘密值不新增；raw日志和原图保原地、按SHA引用。

### 收据与逐原 ID

新增限定证据为`CHECKPOINT-EVIDENCE-r3.jsonl`六条：原B冷启、首Debug实际观察、真正boot静态容量、同代开发包配对、旧ABI精确符号审计和一次Root大快照。它们已挂到对应原ID；`REQUIREMENTS-EXECUTION.jsonl`仍465个完整原验收全部`NOT_RUN`。完整两clean SDK、正式同代签名APK/必要镜像、真正boot及全部适用模式、SU/模块/WebUI/越狱寄生、零模块无Manager冷启、开机/卸载脚本、UI和普通应用环境/时延继续按原验收逐项收实际证据。32个历史raw-record digest缺口保持。

准确路径、大小、SHA和原地/副本保留方式见：

`D:/Maple_Workflow/MapleSU/docs/sdk-repair-20261128/execution-20261128/requirements/CURRENT-STATUS-REFERENCES-r3.json`
"""
navigation = "\n> 最新实测见 [2026-11-28 接续检查点 r3](#execution-checkpoint-20261128-r3)；下方原检查点与全部历史失败保留。\n"
device_serials = []
argv = first["launch"]["argv"]
for i, value in enumerate(argv[:-1]):
    if value == "-s":
        device_serials.append(argv[i + 1])
assert device_serials
assert all(value not in section and value not in navigation for value in device_serials)
newline = b"\r\n" if b"\r\n" in before else b"\n"
nav = navigation.replace("\n", newline.decode()).encode()
added = section.replace("\n", newline.decode()).encode()
first_line = before.index(b"\n") + 1
updated = before[:first_line] + nav + before[first_line:] + added
assert STATUS.read_bytes() == before
for item in bindings:
    assert record(ROOT / item["path"]) == {key: item[key] for key in ("path", "bytes", "sha256")}
STATUS.write_bytes(updated)
(CAPTURE / "CURRENT-STATUS-after.md").write_bytes(updated)
assert updated.replace(nav, b"", 1) == before + added
patch = "".join(difflib.unified_diff(before.decode("utf-8-sig").splitlines(True), updated.decode("utf-8-sig").splitlines(True),
    fromfile="before/docs/sdk-repair-20261128/CURRENT-STATUS.md", tofile="after/docs/sdk-repair-20261128/CURRENT-STATUS.md"))
(OUT / "CURRENT-STATUS-r3.diff").write_text(patch, encoding="utf-8", newline="\n")
receipt = {"schema": "maplesu-current-status-append-checkpoint/1", "capturedAtUtc": captured_at,
    "before": record(CAPTURE / "CURRENT-STATUS-before.md"), "after": record(STATUS),
    "afterCapturedCopy": record(CAPTURE / "CURRENT-STATUS-after.md"),
    "diff": record(OUT / "CURRENT-STATUS-r3.diff"), "references": bindings,
    "oldBytesPreservedExceptNavigationInsertion": True, "publicDocumentDeviceSerialAdded": False,
    "rawDeviceEvidenceCopiedThisAppend": False, "originalIdCount": 465,
    "fullOriginalStatusCounts": {"NOT_RUN": 465}, "scopedEvidenceRecords": 21,
    "fullOriginalItemAcceptancesAdded": 0, "productionSourceEdits": 0,
    "buildCommandsStarted": 0, "deviceCommandsStarted": 0, "oldDiagnosticActionsRetried": 0}
raw_receipt = (json.dumps(receipt, ensure_ascii=False, indent=2) + "\n").encode()
assert all(value.encode() not in raw_receipt for value in device_serials)
path = OUT / "CURRENT-STATUS-REFERENCES-r3.json"
path.write_bytes(raw_receipt)
print(json.dumps({"references": len(bindings), "after": record(STATUS), "receipt": record(path),
                  "diff": record(OUT / "CURRENT-STATUS-r3.diff")}, ensure_ascii=False))
