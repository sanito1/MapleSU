"""Append one source/selection/host/artifact/device checkpoint without execution."""
import difflib
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent
STATUS = ROOT / "docs/sdk-repair-20261128/CURRENT-STATUS.md"
CAPTURE = ROOT / ".scratch/sdk-complete-repair-20261128/requirements" / (
    "current-status-r2-" + datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ"))
MARKER = '<a id="execution-checkpoint-20261128-r2"></a>'


def file_record(path):
    raw = path.read_bytes()
    relative = path.relative_to(ROOT).as_posix() if path.is_relative_to(ROOT) else str(path)
    return {"path": relative, "absolutePath": str(path),
            "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest()}


def read_json(relative):
    return json.loads((ROOT / relative).read_text(encoding="utf-8-sig"))


base = ".scratch/sdk-complete-repair-20261128/"
references = [
    ("N01", base + "normal/current-snapshot-final/RESULT.json"),
    ("N02", base + "normal/current-snapshot-final-compile/RESULT.json"),
    ("N03", base + "normal/current-packaged-abi/RESULT.json"),
    ("N04", base + "normal/snapshot-patch-chain-final/RESULT.json"),
    ("N05", base + "normal/payload-build/CURRENT-USERLAND-RECEIPT.json"),
    ("N06", base + "normal/payload-build/DELIVERY.md"),
    ("R01", base + "root-return/private-workers-shared-stream/SNAPSHOT.json"),
    ("R02", base + "root-return/probe-tls-deadline-green/RESULT.json"),
    ("R03", base + "root-return/helper-tls-deadline-green/RESULT.json"),
    ("R04", base + "root-return/helper-shared-ring-tls-green/RESULT.json"),
    ("R05", base + "root-return/android-workers-shared-stream/RESULT.json"),
    ("R06", base + "root-return/raw-worker-tls-shared-stream-final/RESULT.json"),
    ("R07", base + "root-return/helper-source-shared-stream-final/RESULT.json"),
    ("R08", base + "root-return/DELIVERY.json"),
    ("D01", base + "deadline-consumers/green-r1/RESULT.json"),
    ("D02", base + "deadline-consumers/root-deadline-green-r1/RESULT.json"),
    ("D03", base + "deadline-consumers/DELIVERY.md"),
    ("D04", base + "deadline-consumers/freeze-r1/SOURCE-MANIFEST.json"),
    ("D05", base + "deadline/native-final-r2/RESULT.json"),
    ("D06", base + "deadline/android-current-r1/RESULT.json"),
    ("D07", base + "deadline/NDK-RESULT-LINEAGE.md"),
    ("M01", base + "manager-regression/unified-current-r2/RESULT.json"),
    ("M02", base + "manager-regression/unified-current-r2/PLAN.json"),
    ("M03", base + "manager-regression/java-deadline-hostjni-r2/RESULT.json"),
    ("M04", base + "normal/host-deadline-jni-r3/HOST-JNI-VERIFICATION.json"),
    ("M05", base + "normal/host-deadline-jni-r3/SOURCE-CLOSURE.json"),
    ("M06", base + "identity-lifecycle/DELIVERY-r2.md"),
    ("M07", base + "identity-lifecycle/FROZEN-INPUTS-r2.json"),
    ("H01", base + "identity-lifecycle/health-detail-followup-r2/RESULT.json"),
    ("H02", base + "identity-lifecycle/health-detail-followup-r2/reproduce.log"),
    ("H03", base + "identity-lifecycle/health-detail-followup-r2/preparation-r1/PREPARATION.md"),
    ("H04", base + "identity-lifecycle/health-detail-followup-r2/preparation-r1/INPUTS.json"),
    ("U01", base + "ui/androidtest-compile-r4/RESULT.json"),
    ("U02", "docs/sdk-repair-20261128/execution-20261128/ui/UI-PAIRING-AUDIT-20261128.md"),
    ("A01", base + "ab/ab-initboot-history/VERIFIED-HISTORY.json"),
    ("A02", "docs/sdk-repair-20261128/execution-20261128/ab/AB-INITBOOT-HISTORY-20261128.md"),
    ("B01", base + "build-pairing/debug-r2/DEBUG-SOURCE-SNAPSHOT.json"),
    ("B02", base + "build-pairing/debug-r2/DEBUG-SDK-EXECUTION.json"),
    ("B03", base + "build-pairing/debug-r2/MANAGER-ADDITIONAL-INPUTS.json"),
    ("B04", base + "build-pairing/debug-r2/SDK-STAGE-EXECUTION.json"),
    ("B05", base + "build-pairing/debug-r2/gradle-assembleDebug/EXECUTION.json"),
    ("B06", "D:/MapleSU_Debug_20261128/r2/sdk-build/report/build-report.json"),
    ("B07", "D:/MapleSU_Debug_20261128/r2/sdk-build/report/member-gate.json"),
    ("B08", base + "build-pairing/debug-r2/gradle-assembleDebug-online-r1/EXECUTION.json"),
    ("B09", base + "build-pairing/debug-r2/gradle-assembleDebug/gradle.log"),
    ("B10", base + "build-pairing/debug-r2/gradle-assembleDebug-online-r1/gradle.log"),
    ("S01", "docs/development/ultra-keyless-20261124/SDK-API-MIGRATION.md"),
    ("T01", ".tmp/user-release-20261128-r3/initboot-device-r1/TRUE-BOOT-PREPARATION.log"),
    ("P01", "docs/sdk-repair-20261128/execution-20261128/requirements/PLATFORM-STOP-AUDIT.json"),
    ("L01", "docs/sdk-repair-20261128/execution-20261128/requirements/SUMMARY.json"),
    ("L02", "docs/sdk-repair-20261128/execution-20261128/requirements/USER-STEERING-20261128.json"),
]
before = STATUS.read_bytes()
assert MARKER.encode("utf-8") not in before, "The append checkpoint already exists."
CAPTURE.mkdir(parents=True)
(CAPTURE / "CURRENT-STATUS-before.md").write_bytes(before)
bindings = []
for identifier, relative in references:
    declared = Path(relative)
    source = declared if declared.is_absolute() else ROOT / declared
    raw = source.read_bytes()
    copy_relative = (Path("external") / hashlib.sha256(str(source).encode()).hexdigest()[:16] / source.name
                     if declared.is_absolute() else declared)
    copy = CAPTURE / "references" / copy_relative
    copy.parent.mkdir(parents=True, exist_ok=True)
    copy.write_bytes(raw)
    bindings.append({"id": identifier, **file_record(source), "capturedCopy": file_record(copy)})

summary = read_json(references[-2][1])
assert summary["rows"] == 465 and summary["fullOriginalItemsAcceptedThisRun"] == 0
assert summary["fullOriginalStatusCounts"] == {"NOT_RUN": 465}
debug = json.loads((CAPTURE / "references" / (base + "build-pairing/debug-r2/DEBUG-SDK-EXECUTION.json")).read_text(encoding="utf-8-sig"))
assert debug["status"] == "FINISHED" and debug["exitCode"] == 0 and debug["sourceSelectionStable"]
apk = json.loads((CAPTURE / "references" / (base + "build-pairing/debug-r2/gradle-assembleDebug/EXECUTION.json")).read_text(encoding="utf-8-sig"))
assert apk["status"] == "FINISHED" and apk["exitCode"] == 1
online_apk = json.loads((CAPTURE / "references" / (base + "build-pairing/debug-r2/gradle-assembleDebug-online-r1/EXECUTION.json")).read_text(encoding="utf-8-sig"))
assert online_apk["status"] == "FINISHED" and online_apk["exitCode"] == 1
assert not apk["sourceBeforeDrift"] and not apk["sourceAfterDrift"]
assert not online_apk["sourceBeforeDrift"] and not online_apk["sourceAfterDrift"]
captured_at = datetime.now(timezone.utc).isoformat()
section = f"""
{MARKER}

## 2026-11-28 本轮接续检查点 r2

本节追加于 {captured_at}。上方 2026-11-28 原检查点及其 671 项/15 失败、旧 Root 诊断和待修项完整保留；本节更新当前可证范围，不追改原失败。按用户最新直接交办，当前顺序为首个增量 Debug 正常安装/默认启动/功能实测、按首错定点生产修复，再收齐完整 SDK、正式同代包、真正 boot 及全部适用验收；旧专用 observer/procattr/SELinux 诊断不复跑。

**本次抓取时首 Debug r2 的 SDK 编译/compose/pack 已 exit0且选源稳定；同签名 Debug APK 的离线准备与后继在线构建均保留 exit1，后者已完成正常 Debug 生产 K2/Javac 后，在 jailbreak provider 的隔离 kernel 输入缺件处失败，尚无本轮 APK/上机验收。真正 boot 当前候选仍被生产生成器的 MANAGER_CLAIM 容量错误挡住，见下文原日志。全部 465 个原 ID 的完整验收仍为 `NOT_RUN`，本轮完整原项通过增量 0。** 源码、选源、host、产物和设备按下表分别记账。

| 配对链 | 生产源码 | 实际选源 | 局部 host / 编译 | 产物 | 设备 |
|---|---|---|---|---|---|
| Normal 当前读取 | `get_current_info/get_info` 每次零初始化并真实 ioctl，失败清字段；新增一次四字段 JNI 当前快照，旧 getter/25 exports 保留。Kotlin/backend/detector 只消费本轮结果。缺响应、失败、同支未认主及 legacy uapi0 不单独否定项目安装；明确不同正 UAPI 才给外来分支证据 | 0028 current-info patch 及完整 applied 树可从前 26 patch 重放，树 SHA `0130e640…`；首包由 AGP 编当前 JNI | 当前真实函数体的 syscall seam 回放通过；完整 ksu.cc/jni.cc arm64/armv7 TU 与 arm64 JNI link 通过。原 12 项/9 失败保留 | 比实际旧包 25 → 新候选 26 exports，仅加 getCurrentInfo；独立候选 JNI SHA `36611724…`。这不是本轮 APK 实际内嵌证明 | 当前识别、hidden/pending、授权、Root 与时延仍待首包实际验证 |
| Normal 用户态 | 当前 27 patch 树的 ksud 与两份 init 真实构建；L3 及 kernel/LKM 按字节与来源复用，未冒称重编 | 首 Debug 追加输入列当前 ksud、L3；kernel 14 份 LKM 与原构建来源闭合 | ksud/init 实际 Android release 构建通过；19/19 内嵌资产逐字核对；初次宿主临时文件失败保留 | ksud `0621dfc5…`，ksuinit `7fe2d453…`，vrinit `51e30590…`，沿用 L3 `d3d760e2…`；均是 staged 输入 | Normal/越狱启动、授权 SU、模块和卸载脚本未由此授设备通过 |
| Ultra Root probe / helper | probe 用私有共享回执保 ROOT effects/credentials，helper 用有界共享帧流交付 parent 实读字节；调用者/local/TLS deadline 取共同界限，取消/关闭及原回执分别保留 | 首 Debug r2 最后覆盖项明确选 `private-workers-shared-stream/SNAPSHOT.json` 四个最终源；旧 pre-stream 只是此前输入记录 | probe 15 例、helper deadline 12 例、共享流 10 例、真实 source/framing/uint32 wrap 9 例通过；真实 m023 TLS 的 6 冷线程×2 worker 检查通过。auth/root/OEM 为明确 seam；NDK26 API31 两 TU×arm64/armv7 共 4/4 编译通过 | 四源冻结/Android TU及本轮 SDK 编译归档有对应资格；实际 APK 和运行时 Root 回传尚待主线闭合 | 旧诊断 ROOT 成功后 FD EACCES/父 EPIPE 仍为历史失败；未推导新生产 Root/SELinux/回传成功 |
| deadline 全链消费者 | JNI/SDK 共享绝对期限；真实过期保 `MAPLESU_SDK_DEADLINE_EXCEEDED/-1007`，Root router 保原观测、installer 区分未提交/未知、module staging 只对精确无矛盾未提交收据清理，授权维护先记原 receipt 再结束；Hidden/Policy/Bugreport 不自动重放过期请求 | 当前根输入及 consumers `freeze-r1` 已入首包快照；原 API/ABI 与真实在途语义保全 | 相同测试字节 124 项/5 失败 → 124/0，root deadline 8 项/2 失败 → 8/0；native scope/JNI 22 项通过。NDK 当前保留第二次完整 TU 编译收据 | host 与 Android TU 不等于同代正式 SDK/APK；两次 clean 与整代正式交付待后续 | 一轮≤10 秒、提前结束、单 session/单飞/一次最终发布及清理设备时延尚待实测 |
| Manager 身份 / 生命周期 | 当前 owner-only 不截断 detector；Root/SDK 故障保当前 Ultra、撤无效能力、传原 detail；当前证据与旧缓存隔离；显式重试和在途请求合并保全 | identity r2 24 个冻结文件（15 生产/9 测试）入首 Debug，未继续改首包生产输入 | 本轮受影响 96 份完整生产源（83 Kotlin/13 Java）真实 K2/Compose+javac；76 类760项保 759通过/1失败，另独立真实JNI两类11/0闭合准备缺口；正常 Gradle Debug 生产 K2/Javac 后继也完成 | 正常 Debug 编译已越过原窄编边界，APK 仍因 provider 构建失败未生成；完整 unit tests、R8 Release 或 APK 运行另验 | 当前第一包仍待实际安装/默认启动/功能验收 |
| Home / Settings / UI | 当前短摘要、完整详情、两主题三卡布局与原功能/能力门的 producer/consumer 已审；显式安装/恢复继续可达 | 首包输入保持冻结；后继 health 详情覆盖缺口单列，不暗改首包 | 统一 r2 的 UI 四类及页读取回归有局部绿；AndroidTest r4 仅编译 28 类。另真实 compiled Home reducer 的后续 Busy 覆盖原 detail 已证红，见下文 | 没有用窄编或静态互审替代截图/点击 | 尚无本轮新包实际 UI 视觉/点击绿例；两主题、三布局、字号、窄屏、触区、滚动和底栏都须实测 |

### 统一回归和真实 JNI 的资格

原统一 `unified-current-r2/RESULT.json` 保留 `tests=760/failures=1/passed=false`，唯一失败为 `ForegroundPageLoadTest.bothColdPagesReadOnceAfterStartupReleasesTheSdkWithinThePageBudget` 的 `MAPLESU_BRIDGE_EXCEPTION`。独立后继以同代对应生产/测试字节，真实 JDK21 JNI callback 和完整 deadline scope/JNI 函数体构建的 host DLL执行两类 **11 项/0失败**；独立 `-Xcheck:jni` 另有 **6 项**通过。fixture 仅 private SDK deadline TLS storage，未加载其他 SDK JNI 能力，未将这个 DLL 注入其余 suite。原 `760/1` 不被改写为 `760/0`。（M01–M05）

这次 96 生产/77 测试、76 类是受影响集合。后继正常 Gradle 的 `compileDebugKotlin/compileDebugJavaWithJavac` 已完成（B08/B10），但全部实际生产 sourceSets 清单（1079 Kotlin、39 Java）仍须按构建变体区分；完整 776 unit-test 源/761 类尚未整套编译执行。原 671/15、679/2、当前 760/1 与其他准备失败均按原收据保留。`deadline/android-current-r1` 因第二次 helper 调用复用了同一目录，首轮空日志/manifest被覆盖；现存 RESULT 只授第二次当时的 source/object 资格，来源限制见 D07，不补造首轮原件。

### Home 后续 health 覆盖原详情：当前已证红，待首包结果后定点修

`health-detail-followup-r2/RESULT.json` 使用本轮实际 compiled `HomeUiStateKt/HomeUiState` reducer 最小复现，`contractSatisfied=false/expectedRed=true/productionEdits=0/frozenCandidateChanged=false`。原 `root:pipe:EACCES:13:receipt=command10,status0,effects8` 已能经 Runtime/Bootstrap/Home 传入，但同轮后续 Busy health 把它覆盖成 `MAPLESU_SDK_BUSY`。**Ultra 身份保留、能力撤销仍正确，原 stage/code/receipt 的最终详情保全尚有此缺口。** 该红例不因原 detail 穿透测试通过而消失；按主线首包冻结安排，在首个 Debug 实测后作最小生产修复和必要回归，不靠吞错或强置 Ready。（H01/H02）

后继只读准备已另保存 14 份当前源/测试字节，前后漂移0，生产/测试编辑、编译及设备动作均0。实际环境详情页目前从 `UltraEnvironmentProbe.Snapshot` 组合详情，没有读取 `HomeUiState.ultraObservationDetail`；故后继 Home reducer 修复还须与实际详情页 consumer 接线及点击配对，单独 reducer 绿不结算产品详情保全。（H03/H04）

### 正常 A / 失败 B 的加强绑定与缺口

A 已加强到 2026-11-17 真实 **5.2.0/50200、生产 boot** 的五项原成功回执：构建身份、Root UID0、安装版本5.2.0、Running、三个 Running 模块；三份 gzip 原件重读流 SHA 与当时原收据一致。历史 APK SHA `18951b08…`、SDK archive `f7acc05a…`、boot `fcdefa5b…`、init_boot `2e4d44d4…` 及 helper/backend/原签名均有原记录；A 的 init_boot 无 bridge/deployment，能力来自 boot 生产补丁。**原 A APK 文件当前缺件，fullUID 与完整固件配对仍缺，全部原功能也尚未由五读覆盖；不从当前设备反填。** `completeNormalAAcceptance=false` 保持。（A01/A02）

免 Key 的同 APK/JNI/fullUID 窄对照已保：legacy 八项成功，owner Channel 首项 `-19999`，环境 Unknown；实际 Channel consumer 先调 worker.root，名称不直接证明内核通道不存在。后期 B `d9e6f5b1…` 的 init_boot 已独立核有 handoff/bridge/deployment，旧 raw owner QUERY 曾成功；Root phase11/-19914/childStatus256/receiptComplete=false 指向后续回传链。用户第一份失败镜像/版本仍未精确一对一绑定，`earliestFailingInitBootArtifactBound=false` 保持，历史分歧不提前结算完整根因。

### 首 Debug 多轮构建、后继实测与原边界

已只读核 B01：`D:/MapleSU_Debug_20261128/r2/source` 的 13574 文件冻结快照与10项覆盖来源；SDK source selection SHA为 `b9d959c5f59e9e87bcb50f307b42cfc951228585c597e2e4402c332fa12804b4`。B03另记389个 Manager-only输入和当前 Normal staged用户态。B02已于2026-11-28T09:14:37.991329Z结束，SDK编译/compose/pack exit0、sourceSelectionStable=true；B06最终归档260成员、18,911,034 B、SHA `11da7fb5d2ba0200d4f27106d47046976da1193bd90df061320637d5d4ce2645`。B04 staging随后exit0。

首个离线 Gradle 从09:16:42.357019Z执行至09:17:56.489665Z，74.126秒、exit1；`compileDebugAidl` 依赖解析缺本地缓存的 `androidx.compose.ui:ui-test-manifest/ui-tooling:1.13.0-alpha01`。后继仅移除 `--offline` 从原仓库补齐同版本依赖，沿用相同冻结源码与SDK；在线r1从09:19:07.522340Z执行至09:24:30.223920Z，322.694秒、exit1。原日志证正常 Debug 的 K2/Javac 已完成，`TRACELESS INVARIANTS OK checks=26 points=19`，随后 `buildJailbreakProviders` 的 `build_root_module.py:7140` 读取隔离目录 `native-inputs/kernels/*/Image` 缺件；首个报 `android15-6.6-ddd760da/Image`，最终 `per-KMI modules for none` 和 task失败。两轮 `sourceBeforeDrift/sourceAfterDrift=[]`、deviceOperations=0；原离线红及在线首错各自保留。（B05/B08/B09/B10）

APK内嵌、签名/fullUID、owner/boot和设备结果后收实际回执，尚不授本轮APK已生成。第一包允许的历史 boot/carrier/claim 资产逐件记来源，不授 fresh/clean/正式整代资格。首轮 pre-stream 构建显式中止与其日志保留；r2为最终四源后的独立继承输入。

**保留完整符号原红：** B07与旧5.2.0参照按member比较T/U符号，260个member中177通过/83失败，T missing 44、T extra317、raw U missing739（baseline后713）/extra1025；manifest仍有complete235/partial25。这83项是member符号比较失败，不是83个功能测试失败。本次完整archive link与当前keyless public ABI link通过，这仍不足以关闭历史符号差异、25项partial或完整原ABI/功能验收；`reference_equivalence=false/runtime_acceptance=false/final_source_acceptance=false`明确保留。44个T missing的搬移、兼容外部符号或真实public缺口由主线逐符号只读审计，未以adjusted gate改绿取代原红。

原接口验收仍是 D010/A10 的38 SDK/43 JNI迁移逐项编译和真实consumer执行，及 T016/A02 的全部public API回归；原 CONSTRAINT-07、IPC-03、OWN-01保外部符号/数字码/格式与旧二进制/模块配对兼容。已全文读取原 `SDK-API-MIGRATION.md` 的91行，38 SDK位于9–46、43 JNI位于47–89；第3行明确它是历史声明定位快照，不是新ABI规格。去标准RootKey参数的迁移说明不授任意删除外部兼容符号资格；38接口、38历史member、38当前归档缺符号也分别计数。D010仍为 `NOT_RUN`。（S01及原ID总账）

**真正boot当前候选尚无：** 已核原生产日志 `D:/Maple_Workflow/MapleSU/.tmp/user-release-20261128-r3/initboot-device-r1/TRUE-BOOT-PREPARATION.log`，目标`6.6.89-android15-8-g7e1f3c083cc6-abogki467167594-4k`。生成器原错是 `ULTRA_KERNEL_GENERATE_CAVE_UNAVAILABLE:MANAGER_CLAIM:need=3212:largest=2120`，栈从 `UltraKernelManagerClaimCarrier.plan/allocate` 经 `connect→UltraKernelSpecGenerator.generate→UltraKernelFlow.prepareGenerated/prepareTarget`返回。该首错和原日志保留；首Debug先在当前设备验证识别/回传，后续独立修复实际boot生成路径。SDK编译绿、历史A生产boot、或第一包retained boot/carrier/claim均不结算当前真正boot已生成或已通过。（T01）

原 `2026-11-27T18:15:46Z` recovery/failed-turn 原记录保留，精确被中止的下一命令未知。当前默认启动在已证 owner 后经 environmentState 可达 worker 的 Root/TASK_STATE/namespace/cgroup/按需进程 procattr；该源码事实与旧专用 instrumentation、全局 policy/setenforce 及当前设备结果分开。按用户最新澄清后直接交办，正常产品 Debug 安装/默认启动/功能实测继续；旧专用 observer/procattr/SELinux 诊断命令不重发。（P01、L02）

### 收据索引与原 ID

本节所有 N/R/D/M/H/U/A/B/S/T/P/L 引用的准确绝对路径、大小、SHA及抓取副本见：

`D:/Maple_Workflow/MapleSU/docs/sdk-repair-20261128/execution-20261128/requirements/CURRENT-STATUS-REFERENCES-r2.json`

总账 `D:/Maple_Workflow/MapleSU/docs/sdk-repair-20261128/execution-20261128/requirements/REQUIREMENTS-EXECUTION.jsonl` 继续携带每个原ID的完整原文/验收，465条完整验收仍全部 `NOT_RUN`。本节仅更新可证范围，完整两 clean SDK、正式同代签名APK/必要镜像、真实boot/全部适用模式、SU/模块/WebUI、UI点击视觉及普通应用环境/时延均按各自实际证据后续结算；32个历史raw-record digest缺口继续保留。
"""
navigation = "\n> 本轮新增状态见 [2026-11-28 接续检查点 r2](#execution-checkpoint-20261128-r2)；下方原检查点与历史失败完整保留。\n"
newline = b"\r\n" if b"\r\n" in before else b"\n"
nav_bytes = navigation.replace("\n", newline.decode()).encode("utf-8")
section_bytes = section.replace("\n", newline.decode()).encode("utf-8")
first_line = before.index(b"\n") + 1
updated = before[:first_line] + nav_bytes + before[first_line:] + section_bytes
assert STATUS.read_bytes() == before, "Another worker changed CURRENT-STATUS; re-read before appending."
STATUS.write_bytes(updated)
(CAPTURE / "CURRENT-STATUS-after.md").write_bytes(updated)
assert updated.replace(nav_bytes, b"", 1).startswith(before)
assert updated.replace(nav_bytes, b"", 1)[len(before):] == section_bytes
patch = "".join(difflib.unified_diff(before.decode("utf-8-sig").splitlines(True),
    updated.decode("utf-8-sig").splitlines(True),
    fromfile="before/docs/sdk-repair-20261128/CURRENT-STATUS.md",
    tofile="after/docs/sdk-repair-20261128/CURRENT-STATUS.md"))
(OUT / "CURRENT-STATUS-r2.diff").write_text(patch, encoding="utf-8", newline="\n")
receipt = {
    "schema": "maplesu-current-status-append-checkpoint/1",
    "capturedAtUtc": captured_at,
    "before": file_record(CAPTURE / "CURRENT-STATUS-before.md"),
    "after": file_record(STATUS),
    "afterCapturedCopy": file_record(CAPTURE / "CURRENT-STATUS-after.md"),
    "diff": file_record(OUT / "CURRENT-STATUS-r2.diff"),
    "oldBytesPreservedExceptNavigationInsertion": True,
    "writeScope": [str(STATUS), str(OUT), str(CAPTURE)],
    "references": bindings,
    "capturedDebugExecutionStatus": debug["status"],
    "capturedApkExecutionStatus": apk["status"],
    "capturedApkExitCode": apk["exitCode"],
    "capturedOnlineApkExecutionStatus": online_apk["status"],
    "capturedOnlineApkExitCode": online_apk["exitCode"],
    "originalIdCount": 465,
    "fullOriginalStatusCounts": {"NOT_RUN": 465},
    "fullOriginalItemAcceptancesAdded": 0,
    "productionSourceEdits": 0,
    "buildCommandsStarted": 0,
    "deviceCommandsStarted": 0,
    "oldDiagnosticActionsRetried": 0,
    "limits": "Receipt copies bind this checkpoint time. Later changing build execution records and later device results require new references; no formal SDK/APK/boot/device qualification is inferred.",
}
path = OUT / "CURRENT-STATUS-REFERENCES-r2.json"
path.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
print(json.dumps({"references": len(bindings), "beforeBytes": len(before), "after": file_record(STATUS),
                  "receipt": file_record(path), "diff": file_record(OUT / "CURRENT-STATUS-r2.diff")}, ensure_ascii=False))
