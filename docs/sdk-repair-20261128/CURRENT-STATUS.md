# 当前源码检查点

> 最新实测见 [2026-11-28 接续检查点 r3](#execution-checkpoint-20261128-r3)；下方原检查点与全部历史失败保留。

> 本轮新增状态见 [2026-11-28 接续检查点 r2](#execution-checkpoint-20261128-r2)；下方原检查点与历史失败完整保留。

2026-11-28；这是接续开发输入。最终整包、完整SDK与全部设备功能尚未验收通过。

| 已观察范围 | 真实结论 |
|---|---|
| Manager上一候选窄编译 | 19份完整生产源经K2/Compose编译成功，441个输出；不等于整个Manager/Gradle或新APK通过 |
| Manager上一候选统一回归 | 67类、671项、15失败；原日志保留。后继测试/部分UI已调整，但未重新统一编译执行 |
| 恢复控制流窄测 | 93项/0失败；仅涵盖对应Manager fixture控制流/诊断，未证明native、SDK或设备 |
| Root诊断 | init_boot诊断证Root command10 status0/effects8、UID/GID0、TASK_STATE成功；随后pipe写入EACCES、父EPIPE，正式产品回执仍失败。diagnosticOnly，Application初始化跳过，不作为产品Root成功 |
| 真正boot升级回归 | 旧正常APK/SDK/boot精确绑定与新失败版首次分歧仍需补齐；旧init_boot诊断不替代boot验收 |

优先待修：

1. **SDK配套和Root回传**：核当前原生Root主体源码、SDK调用链和pipe/FD权限；已有原生修复仍须从同代正式构建到真实boot验证。保原errno/stage/receipt，禁止把“已提权但回传失败”归为身份变化或提权本身失败。
2. **Normal原生阳性缓存**：实际JNI选源 `third_party/kernelsu/applied/manager/app/src/main/cpp/ksu.cc` 的 `get_info()` 在版本阳性且Manager位为1时跳过 `ksuctl`，`get_version()`/`is_manager()`复用缓存；Kotlin fresh轮仍可能消费旧阳性并激活KSU业务路由。修真实native当前读及消费者，禁止靠fixture变绿关闭。未证明权限绕过或真实Root成功。legacy INHERITED的phase2映射尚保留，现新增负例只覆盖phase1。
3. **重新运行统一回归**：上次15失败分布为UltraEvidenceFirstTest 1、NormalRebootRecognitionTest 7、HomeTabCacheDisplayTest 6、HomeRuntimeRecognitionWiringTest 1。后继修改经静态核对，尚无新执行结果；从当前完整输入重新编译运行，保原失败。
4. **无owner失败详情**：Settings两主题已新增只读历史失败消费者，后继定向复审及统一运行待做；写入端已有脱敏，消费者再次调用 `UltraSdkLogging.redact` 与对应key脱敏测试仍待补。不得新增Root/probe/安装副作用或改变能力门。
5. **UI展示优化与全部原项**：按开发要求参考KSU完成两主题/原布局、状态、文字、交互和实机视觉验收；原账本及历史检查仅作输入，逐原ID重新结算。

保存失败：磁盘满曾造成两个内部准备JSON为空，未提升为有效收据；后继源码已读回完整。此包不依赖那两个内部文件。原平台中止边界见README。来源、主机、产物、设备各自给证据，禁止从源码/窄测推导完整通过。

<a id="execution-checkpoint-20261128-r2"></a>

## 2026-11-28 本轮接续检查点 r2

本节追加于 2026-11-28T09:27:42.986027+00:00。上方 2026-11-28 原检查点及其 671 项/15 失败、旧 Root 诊断和待修项完整保留；本节更新当前可证范围，不追改原失败。按用户最新直接交办，当前顺序为首个增量 Debug 正常安装/默认启动/功能实测、按首错定点生产修复，再收齐完整 SDK、正式同代包、真正 boot 及全部适用验收；旧专用 observer/procattr/SELinux 诊断不复跑。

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

<a id="execution-checkpoint-20261128-r3"></a>

## 2026-11-28 本轮接续检查点 r3：首个新 Debug 实测

本节追加于 2026-11-28T09:58:23.646041+00:00。上方原检查点、r2、原离线/在线准备失败、Root 回传及统一回归原红全部保留。**同代增量 Debug 已完成正常 Gradle 构建、包内配对审计、一次覆盖安装和一次正常冷启；仍存在默认启动未 Ready、RootBinder 入口和 scope 变化的实际红例。另一次既有 Root 快照测试局部通过。当前真正 boot、正式整代及全部原项验收继续待核。**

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


---

## 2026-11-28 r4：真实设备检查点与跨机全链路交接

按用户最新要求，本轮先汇总问题并交下一位Agent继续全链路排查，不等待Root修好或Release完成。问题总汇与迁移入口：`MIGRATION-HANDOFF-20261128.md`；中文全部要求：`CONTINUATION-PROMPT-zh-CN-20261128.md`；同编号英文：`CONTINUATION-PROMPT-en-20261128.md`。原ID逐条索引与关键SHA位于 `execution-20261128/requirements/ORIGINAL-ID-INDEX-20261128.md`、`HANDOFF-EVIDENCE-REFERENCES-20261128.json`。

当前四事实分开记账：一次SDK生产Root id-u0/fullid uid0；当前UID表command23 EAGAIN（Root0/read-19999 errno11/close0）；command30有效104B、ESTALE-116，initialized+bound但未started/published、无有效active installation登记；独立未授权testUID10499真实标准su exec ENOENT且未超时。最后一项是未授权入口基线，不授已授权后SU失败；目标应用真实授权SU仍未验收成功。-19997/ERR_MODULE_ROOT_KEY是ESTALE映射，不是手动Key缺失证据。

r4同签名main/test都已实装并核SHA/fullUID10498/10499，boot未变；main冷启动1402ms。main SHA584076bff48e50dd799553b19799a862645944a6d6b5ca3f7a60f36ee8a2c5d1，test SHA3cd2594c9172b2ab53bdb129a8b6b4853c2ce8bd3e9004b26a09f4d27c9c4abd。当前helper读取成功不证明active或BEGIN；原routing的signed任务实为LITE/init_boot/REBOOT_REQUESTED/历史boot，不是当前auto SDK receipt。当前提交仍待原INSTALLATION_READ/xattr/helpermarker配对，不清guard、不自动重放。

Owner gate冻结15源同12测试旧12/4→12/0；loader完整3源同15测试旧15/3→15/0；219统一仍NOT_RUN。独立Refresh22/3→22/0及双ABI完整TU语法通过，但未入r4SDK；UIr6四源已恢复正方形大卡/按钮移卡外，编译/测试/r4入包/修后截图点击均未执行；mirror候选仅scratch。真正boot存储与metadata、完整功能/UI/环境、两clean和Release仍pending。

旧正文/r2/r3逐字保留，原21局部证据、r3manifest和465完整原验收账不变；465仍全部NOT_RUN，完整原项通过0。原长草稿/119引用及raw原件均保private迁移前像。Gitmain提交推送、ZIP与manifest总SHA由主线最终交付回执证明，不在此先行声称完成。2026-11-27T18:15:46Z原边界保持，正常产品Debug动作已有用户直接交办；不自动重提旧专用observer/procattr/SELinux动作。

---

## 2026-11-28 r5：只读更正优先，基包与补包分代

最新更正与精确补包接口见 `docs/sdk-repair-20261128/MIGRATION-READONLY-UPDATE-20261128.md`；本段优先于上文 r4 的过强 active 登记结论，旧正文及原 raw 保字节。command30 的 104B 仅直接给出 ESTALE、initialized+registry gateway bound、未 started/published 及原零值；不含 installation.host/active/revision/dev-inode。bound 不证明 installation 绑定，startError0 不证明从未 BEGIN；liveKernelSourceBound=false 保留。有效 active 登记不足仍待普通 authenticated Owner command28/action1/232B 与当前 record/host guard/helper 配对。helper/vendor 同名 READ 可 enroll、写 host guard 或 stale/revoke，不作纯观察入口，不执行 helper、不清 guard、不 reconcile、不重放 UNKNOWN_SUBMISSION。

r4 缺该 Owner READ JNI；同 bridge target test-only overlay 与新同代 app/test 仅为 NOT_IMPLEMENTED_NOT_BUILT_NOT_RUN 方案。live/staged helper SHA 不同只证代际差异。UI 静态预检未证原4/7文字下限失配；图卡/footer独立几何、Ultra失败入口/Settings点击、真实底栏及窄屏字号仍待验。r5只读基线确认boot及main/test SHA与r4相同，deviceWrites0/rootRequests0；无新生产、构建、安装、授权、镜像动作或验收晋升。四事实仍并列，目标授权SU、219联合、Release、两clean、真正boot及465完整原验收继续pending/NOT_RUN，完整原项通过0。

基包 MapleSU_Transfer_20261128.zip 固定09ad9c68eef396a30df65fd8cef925cc440dec97，SHA f5598eb3e30d419a63f168f0cbdb581f579f11fea74f56abc4c3b32b3340ed35，保原字节。新main文档优先；MapleSU_Transfer_20261128_Update.zip 的 UPDATE-MANIFEST.json、增量bundle及最终主线回执绑定新提交和r5原件。旧基包文档/旧HANDOFF清单SHA不覆盖本轮六文档。原465账、21局部、r3清单与2026-11-27T18:15:46Z边界均保持。
