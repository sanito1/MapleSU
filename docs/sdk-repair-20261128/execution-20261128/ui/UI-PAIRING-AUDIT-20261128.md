# Home / Settings 配对审计

2026-11-28；UI 子线程接续记录。当前已绑定生产源码、原红例、后继主机回归与完整 AndroidTest 源窄编；正式同代包、真正 boot、Root 和设备视觉分别记账。本记录不关闭完整原 ID。

## 原要求与范围

固定 KSU 参考为 `f4603d14bd7f3bf21206d6f7c622ddf1c049ade3`，实际参考源是 `third_party/kernelsu/upstream/manager/app/src/main/java/me/weishu/kernelsu/ui/screen/home/HomeMiuix.kt` 及同树 `settings/SettingsMiuix.kt`、`settings/SettingsMaterial.kt`。Home 状态区使用 `Row.height(IntrinsicSize.Min)`、12dp 分区间隔和 16dp 信息卡内距；Miuix Settings 用原 Card/Preference 标题与摘要层次、12dp 卡间距，Material 用原 SegmentedColumn/ListItem、16dp 横距及 bottomInnerPadding 的反馈位置。两套实现分别保留原滚动与功能门，不把装饰整洁当作删除功能的理由。本轮沿用原两主题、大/小/三卡与操作路径，按文字实际高度放开卡片增长。

当前用户明确要求 UI 展示优化，两主题、三布局、短摘要和完整原详情、真实点击、窄屏及字号验证；它作为 USER-STEERING 覆盖层保留，不伪造新的原 ID。原 `CONSTRAINT-02` 的历史“UI 布局固定”原文保留，由本次用户明确授权调整展示。`CONSTRAINT-03/05/17`、`OWN-02`、`API-02/05`、`CASE-10a/10e/15` 的原行、原验收及关联 142 验收 ID 已从原账本完整复制到 `.scratch/sdk-complete-repair-20261128/ui/source-r2/ORIGINAL-UI-ID-INPUTS.json`；该文件保留完整 originalRecord 和 requiredEvidence，不以本段说明替代原验收。

## Producer / consumer 与首次分歧

| 阶段 | Producer、函数与输入 | Consumer、函数与输出 | 本轮观察与修复 |
|---|---|---|---|
| 当前身份与健康 | `HomeViewModel` / `HomeUiState`；主线当前检测、能力、pending/hidden 与缓存展示字段 | `homeInstalledStatusTitle()`、`homeInstalledStatusSummary()`、Material/Miuix 状态卡；产品标题、版本及短健康摘要 | 身份由主线裁决；UI 不用版本缓存授身份或能力。摘要优先实际已读版本，缺版本再用组件健康摘要，减少标题/第二行重复。错误详情进入原详情入口。当前身份/SDK/Root 是否有效由其他真实链证据结算。 |
| 首页三卡布局 | `ThemeHomeStatus()` 读取原 `ThemeHomeLayout`、宽度和状态；`ThemeThreeStatus()` 与 `ThemeCountTile()` 产出卡片内容 | 两主题的原三卡、计数与刷新按钮 | 原固定行高会限制大字体；现在保方形尺寸为最小高度，行用 intrinsic minimum，文字撑高全行。计数文字列给 weight、标签允许换行；12dp 卡间距和 16dp 横向内距。计数卡仍无新增导航行为。 |
| 原大卡/小卡与原图 | Miuix `StatusCard()`；原布局偏好、自定义图、主题图、“只留图片”和保护文字条件 | 原状态卡及后继信息/操作 | 大卡由固定 aspect ratio 改为按宽度确定最小高度，小卡保 112dp 最小值；内容超出时增长。图片和压暗层原路径保留，“只留图片”由占位撑起原比例；安全/必要文字条件保留。 |
| 当前事实读取 | `UltraEnvironmentUpdatePanel.refresh()` / `checkForUpgrade()`；activation、owner/legacy scope、页面 foreground 与真实操作状态 | 共享 `BoundedPageRead<Pair<String?, UltraEnvFacts?>>(10_000L)` → `readCurrentObservation()` → `UltraEnvironmentUpgrade.readFacts()` 或显示版本读取 | 原生命周期读取含无限退避和延时等待升级；现一次共享有界读取，由实际生命周期/检测/操作事件触发后继读取。保 generation、request、activation 和 foreground 发布保护。该 Java 容器不单独证明 native 全链 deadline。 |
| 升级完成后的旧读取 | 实际 `UltraEnvironmentUpgrade.submit()`；原同步事务 finally 发布 `OperationState.completedRevision` | `UltraEnvironmentUpdatePanel.operationChanged()` → 取消页面读取、增加发布 generation、`observationRead.invalidate()`、清过期升级决定，再按原门刷新 | 首次分歧：页面取消不取消共享 worker，原 Panel 未在真实升级完成后 invalidate，有机会接收升级前事实。先取得 `completedOperationsRetirePendingReadsBeforeRefreshingThePage` 红例，再修实际 producer/consumer 接线。completion revision 保短操作 true/false 合并后仍可见完成事件；没有重放写操作。`submit` 原有整方法 `@Synchronized` 保留。 |
| 页面取消与共享 worker | `BoundedPageRead.read()` / `readFresh()`，共享 worker 的 key、generation、现有 deadline 与 mutation invalidate | Panel 的挂起 reader 与最终事实发布 | 实际新例 `aCancelledPageCannotPublishAnObservationFromBeforeTheUpgrade`：取消首 reader、旧 worker 仍运行、invalidate 后后继 reader 等旧 worker 完成，只接收新读事实，实际读取 2 次。它验证读取失效，不提供安装写次数或设备生命周期证据。共享生产 `BoundedPageRead.kt` 由主线维护，UI 只消费并绑定。 |
| 原错误详情与无 owner 失败 | 当前 Root / SDK detail、原持久失败日志；只读 `savedUltraInstallFailureDiagnostic()` | `environmentDiagnosticDetail()` → 两主题原诊断/失败详情消费者 | 原消费者未再次脱敏，两项真实红例暴露测试 key；现逐项调用 `UltraSdkLogging.redact` 再去重。保非秘密 stage、code、errno、receipt 与独立 cleanup/Root 原因；历史失败不授当前 owner/身份/能力，不触发 probe 或安装。 |
| 显式安装/恢复及按钮 | 原 `UltraEnvironmentInstallPanel`、`installActionLabel()`、`panel.install()` 与原 busy/可达条件 | `UltraEnvironmentInstallCardMiuix()` / `UltraEnvironmentInstallCardMaterial()` | 保原动作及能力门；按钮用 FlowRow、8dp 间距和 48dp 最小高度，窄屏可换行。Material 标题/说明使用原主题层级和次级颜色。中文失败摘要改为“安装遇到问题，请查看详情”；不引导未知提交自动重放，原详情和真实 retry 保留。 |
| 窄屏/大字体展示验证 | `ThemePresentationDeviceTest.homeCardsKeepAllTextAndRetryReachableOnNarrowScreensWithLargeFonts()`；真实 Home 控件，局部 ≤320dp 与 fontScale=2.0、原双主题/明暗参数 | TextLayoutResult、卡内文字边界、三卡几何、48dp 刷新触区、performClick 回调、滚动及场景截图 | 当前完整测试源 r4 K2/Compose 窄编通过，28 输出类、零源漂移；尚无设备 instrumentation 结论。展示 fixture 的 KSU/USABLE 数据只供呈现，不证明当前设备环境/Root。 |
| 隔离 fixture 安装与启动 | 原 `.themetest` package；`themeTest/AndroidManifest.xml` overlay、`PresentationTestRunner.callApplicationOnCreate()` | 独立展示 instrumentation | overlay 移除 boot/包替换 receiver、Root services/providers 与固定 Soter authority；runner 保 AndroidX 生命周期通知并跳过生产 Application.onCreate。仍须检实际合并清单与包内 runner 后更新；仅本变体移除入口，正常产品 manifest 保留。旧 fixture app/test APK 已拉取并逐字节核 remote SHA。 |

## 原失败与当前资格

| 记录 | 实际结果 | 资格 |
|---|---|---|
| `manager-regression/red-r1` | 22 完整生产源编译；68 类 679 项中 2 项详情脱敏红；当轮有源漂移 | 保留原失败，不作当前整包结论 |
| `manager-regression/ui-read-lifecycle-red-r1` | 3 完整生产源编译；2 类 19 项中 1 项 completion invalidate 接线红；零准备错误/漂移 | 实际生产接线首错红例 |
| `manager-regression/unified-current-r2` | 96 完整当前生产源 K2 + javac 成功；76 类 760 项，1 项 hostJNI 边界红；UI 四类及实际 Bounded 新例无失败，全部源/依赖零漂移 | UI 后继绿例；统一整轮仍保其原 `passed=false`，独立真 hostJNI 闭环由回归线程另记 |
| `ui/androidtest-compile-r4` | 完整当前 ThemePresentationDeviceTest 源，12.578 秒、28 输出类、零漂移 | 编译资格；非整包、instrumentation 或设备视觉通过 |
| `ui/device-debug/preflight` | 同设备 boot、显示参数与旧 Manager APK 已读；未启动 Manager | 设备前置只读资格 |
| `ui/device-fixture/original-packages-r1` | 原 `.themetest` app 56,525,333 B 与 test 2,559,251 B 保全，remote/local SHA 一致；原 Manager 无 PID、boot 未变 | 保原包；未安装/清数据/启动或操作 Root |
| `ui/device-debug/product-B-r1` | 原已装 B 单次默认冷启动，固定签名、fullUID 10498、boot 不变；首帧 0.516–0.938s、5s 与 9s 帧，实际 Home→Settings→Home；9s 仍显示组件待确认与 `sdkError=OK/0`；helper Readback 成功而后继 Root/UID 失败分别保留 | 当前 B 产品基线；无重装、清数据、重启应用或点击安装/授权/SELinux动作；不授新 Debug、Root 或全项通过 |
| `ui/device-debug/screenrecord-stdout-r1` | B 文件录屏因目标权限失败；后继单次 stdout 能力探针本机 15s 超时，精确 screenrecord PID 与一次 INT 清理的 Permission denied 原错保留；没有再次启动应用 | 观察准备失败；新 Debug 暂以真实三帧/日志取证，连续无闪动仍待验证 |

12 份 UI 变更文件的完整当前字节、逐份 before/source SHA、共享输入绑定和可审 diff 保存于 `.scratch/sdk-complete-repair-20261128/ui/source-r2/`。旧 `ui/SOURCE-CHECKPOINT.json` 与旧 diff 保原历史，不覆盖为当前通过。

## 后继验收

首同签 Debug r2 已完成一次原数据更新与一次默认冷启动，见下方独立收据。后继按当前源重新绑定产品包，继续实际 Home/Settings、底栏、滚动、两主题、三布局、短摘要和非秘密完整详情，并恢复原用户外观偏好。窄屏/200% 字号 fixture 作为单独展示补充。

当前 `productVisualAndClick=NOT_RUN`、`fixtureVisualAndClick=NOT_RUN`。正式 Release、真正 boot、冷暖分布、真实 SU/模块/WebUI 和全部原 ID 仍按各自原文由主线逐项结算。`2026-11-27T18:15:46Z` 原中止记录保留，本线程未重放旧专用 Root observer/procattr 诊断命令。

## 首 Debug 实际产品观察与后继展示修正

首包为 `D:/MapleSU_Debug_20261128/r2/deliveries/debug-r1/MapleSU-5.2.1-debug.apk`，88,076,690 B，SHA256 `6a4d38e6ffec07988f3ab9c350bd11b23fab7f5ccc7ece0428b058a760c725d3`；产品包名、fullUID 10498、原证书与 boot 已按 `product-debug-r1/FIRST-DEBUG-OBSERVATION.json` 固定，收据 SHA256 `0e4a194e047a3d0dc256515e9fb89e3f9f0f3632e300b8ead6943be70c71968a`。一次 `install -r -t` 成功，设备回读 APK 精确匹配；安装后记录点主进程为空，默认启动为 COLD，TotalTime 1361 ms。三帧实际窗口为 1.469–1.797 s、5.000–5.735 s、9.000–9.578 s。没有再录屏，也未用后续重开替代该首轮。

9 秒实图保持 Ultra 身份，Home 原 `OK/0` 详细串已从短 banner 移出；真实 helper Readback 多次成功，模块列表实际发布 4 项。这与两次 `MANAGER_SU_UNVERIFIED`、中间 `SDK_IDENTITY_SCOPE_CHANGED`、RootBinder `stage=client-connect / IllegalStateException / ModeSwitchRootBinderOwner.current:22` 分开记录。主线另一次实际 Root 大快照 instrumentation 已通过；其范围不扩展到所有 Root 消费者、真正 boot 或完整 SDK。

实际首 Debug 图仍暴露两处展示缺口：Miuix 大卡为接近正方形；第二行显示“版本：MapleSU_Ultra 5.2.1”，继续重复首行身份。`HomeMiuix.StatusCard()` 仍按原 `CARD_ASPECT_RATIO=1` 计算，Material 原 `MaterialStatusCard()` 则未消费 `homeLargeCard`。后继两个消费者改用 `homeStatusCardMinHeight()`：大卡按宽度 / 1.6，并限制最小图像空间在 176–240 dp；小卡保留 112 dp，文字仍可撑高。原图源、取景、缩放、压暗、“只留图片”和保护文字分支保留。两个 Home 调用方传实际 `version`，身份仍只由独立标题输出；Settings 的 `ultraEnvironmentLabel()` 原升级用途保留。

Root 测试结束回桌面后，UI 按主线要求正常重开产品，仅打开一次超级用户页；未点击任何应用或授权。`superuser-settled.png` SHA256 `6f382ef19f71a0c4e81a31bcc14d883f510837f588a51cc605c527f6af92bb84` 显示真实应用列表，XML 当时只导出底栏语义。列表可渲染不等于 SDK UID 读取已成功，后继实际授权红另记如下。

## Settings 缺证被推荐修复的首个分歧

追加反馈指向 Settings 的修复误报。当前 r2 现场已在 Settings：一次准备点击的 fresh XML 同时匹配标题与底栏两个“设置”，唯一目标守卫退出，未发送 tap；随后仅用 `snapshot` 保留实际页面。`settings-repair-observed.json` SHA256 `618149577dcf34d06536cc1da0f6eb5ad2464e9086326bc99425a78d3e8dc4e9` 与 PNG 原件仍在 `ui/device-debug/product-debug-r1/`。

同一实图同时显示：Ultra 5.2.1、组件“状态未知”、`operation=get_maplesu_environment_state;sdkError=OK;sdkErrorCode=0`、`lastFailure=PREFLIGHT_SUBMITTED_THIS_BOOT`，下方却是“修复工作环境 / 重新安装工作环境，保留已有数据 / 修复”。首次分歧为原 `UltraEnvironmentPanel.canShowRepair` 将 `State.Unknown` 无条件送进修复推荐；历史 preflight 也不证明当前组件故障。

固定 KSU 源的 `settings/SettingsMiuix.kt:71 SettingPagerMiuix()` 与 `settings/SettingsMaterial.kt:69 SettingPagerMaterial()` 沿用 Preference / SegmentedListItem 和 `KsuIsValid` 的实际能力区，读取状态不另造环境损坏结论。本项目保留 Ultra 专有安装与恢复功能，调整的是 producer 到展示与确认动作的判据，未移除入口。

| 本次证据 | 后继展示 | 原动作与诊断 |
|---|---|---|
| Unknown，含 Busy / 超时 / 缺读；或本页尚只显示缓存 | 中性“SDK 安装与恢复 / 安装 / 恢复”；不建议“需要修复” | 保原确认与 `panel.repairEnvironment()` → `UltraEnvironmentUpgrade.repairEnvironment()`；原 SDK 安装/升级/恢复入口及提交保护保留 |
| 当前 SDK 环境原回执为 OK/0，当前 owner 或 fresh legacy 匹配，实际状态为 Fault | 原“修复工作环境” | 保原错误、修复确认和真实后端资格检查 |
| 当前可靠 NotInstalled 回执，且具有当前 Kernel Root 合法动作证据 | 原“修复工作环境” | NotInstalled 与 Root 分别有证；无 owner、ERR_MODULE_NO_BOOT 或 Busy 本身均不晋升为此条件 |
| diagnosticsOnly 或 Hook 专属环境 | 原只读诊断与原能力门 | 不从 Home 诊断 DTO 新授安装/修复能力 |

互审进一步发现 `UltraEnvironmentProbe.stateAfterAdmission()` 可在本次 Busy 时保留旧 Fault。因此 `Facts.repairEvidence` 明确取本次状态匹配、`sdkChannelAvailable`、原环境回执 `sdkError=OK/NONE; sdkErrorCode=0`、当前 owner 或 legacy；缓存首帧不授 repair recommendation。新 direct fixtures 覆盖 Unknown、保留 Fault 下的 Busy/-1005、deadline/-1007、ERR_MODULE_NO_BOOT/-19998、历史 preflight、无 owner、fresh legacy、诊断与 Hook 门。测试源已准备，当前尚待统一编译执行；实机修后绿例尚待后继包，原 r2 红图保留。

原始错误接线同时补齐：主线 `Snapshot.managerSuFailureDetail` 的 scope 与成功清理由 Probe/Application 负责；Settings 直接消费该纯诊断字段。既有 `UltraComponentDiagnosticRequests` 仅增加一次点击请求，Home 原导航携带同轮 `HomeUltraComponentDiagnostic`，Settings 校验 activation / revision / boot / 非空 owner 或 legacy 的明确变化，展示经再次脱敏的原 code 与 detail。没有新增 Flow 总线、持久化诊断缓存或自动 Root 读取。原完整面板把该原错并入现有详情；无 owner 且无面板时，只展示只读诊断行。离开页、明确 scope 变化或 Home 当前真实成功会清理该点击请求。

后继当前 UI 源冻结于 `.scratch/sdk-complete-repair-20261128/ui/source-r4/SOURCE-CHECKPOINT.json`，24,180 B，SHA256 `f2327d211f8836a01d6486e34bad5387f89880e96149263eb02feea8447ffbc8`。20 项输入中，14 项为本接续修改，其余为上轮 UI 关联输入；逐字节复制、当前漂移 0，values/zh XML 完整且无重复名，`git -c core.whitespace=cr-at-eol diff --check` 通过。`source-r3` 与首 Debug 冻结源保原字节。此收据仅授源与资源静态检查资格，编译、单测、后继产品点击与两主题全布局验收分开登记。

## 现场授权红的只读交接

主线转交用户实际反馈“正在授权长时间等待 → 瞬闪更新 APP profile 失败 → 列表已授权但应用无 Root”后，本线程只读保存当前界面与现存相关 UID 日志，没有再授权、清日志、清数据、重装或切离现场。`grant-incident-current.png` SHA256 `003746c67c08716ffcfbc8ad3ceb585c26ee1c32facd3a61c97f5a0956e80833` 当时为 MT 更新提示；XML 实际 package 为 `bin.mt.plus`，package 服务只读回报 fullUID 10472。该前台包尚未与日志中的两次 profile 提交建立唯一关联。

`grant-incident-logs/manager-uid-logcat.stdout.txt:335`、`:407` 保留实际结果：`profile write code=SU_TRANSPORT_UNAVAILABLE committed=false pending=true unknown=true expectedRev=3/4 observedRev=3/4 ... SDK_UID_LIST_UNREADABLE; decisionRev=3/4 markApplied=failed`；前驱第 328、405 行为 `SDK_UID_READ:ERR_MODULE_TEST_CHANNEL:-19999`，并有 `record belongs to another kernel boot`。原日志不含该 profile 的 package/UID，当前前台信息不补成这一缺失字段。该现场已交主线/install producer 与 identity 授权 UI consumer 分支处理。

观察包自己的 UID 日志为 33,954 B，SHA256 `b71d39cec5ec5995291cbc2536914aff36df7fca249e2a0bd0834a674c356251`，未出现足以证明实际 SU 成败的回执；其中 OS `Permission denied` 不作为 SU 首错。Manager 原日志抓取命令、stdout/stderr 与大小/SHA 见 `grant-incident-logs/RESULT.json`，SHA256 `4139f4a54bdd420c2ddb60404a39eb6e9b7a13228bb08605ed12b7f4540203b6`。所有原证据保留，当前不授予授权链或完整原项通过。


## r5：诊断请求持有与本轮 Facts 发布

r4 后继只读互审确认两处生产生命周期首错，未将它们冒充为已在设备上复现的发生频率。第一处是 Main 尚未完成 Settings 预组合时，Home 先保存点击诊断 D 并导航到独立 Settings；固定 Miuix 依赖保留下层 Main，随后 warmPages 首次组合非当前 Settings。原 SettingsScreen 的初始非当前页 effect 无参清除当前请求 D。现仅当前非 appearance 页持有请求，DisposableEffect(heldDiagnostic) 退场时 clear(heldDiagnostic)，预组合的 null 与旧 D 均只尝试清自己持有的引用。旧 r4 两生产文件和测试前像完整保留在 ui/lifecycle-r5/before/。

第二处是 readFacts() 原先调用 non-fresh Probe.refresh() 后另取快照：锁忙可复用旧成功 Fault。另一路是获取成功 Fault F 后，版本读取期间新 Busy B 已发布，旧 F 仍通过仅核 boot/owner/session 的 guard 写回，覆盖 B 原错并重授修复推荐。现在先捕获原作用域，直接取 observeFresh() 的本轮返回，绑定真实 publication，再在版本完成与最终发布检查同一 publication。Probe 的发布会复制快照并按同 scope 合入 ManagerSU 原错，因此比较完整字段时只允许该纯诊断字段由 producer 合并；较新 publication（包括纯诊断更新）到来即丢旧 Facts，不自动重读。

未发布的早期 Fresh Busy/失败绑定读取后仍未变化的旧 publication，只用于以本次原错误和中性恢复显示撤掉旧推荐，不从旧成功 Fault 授新证据。observeDiagnostic() 在新 publication 到来时撤掉旧修复证据；它的 effect 改为 (panel, observation)，覆盖 state 已改变但错误文本相同的发布，且只读取快照，不启动新 probe。

本轮扩展原 UltraEnvironmentDiagnosticRedactionTest 的实际生产条件测试，覆盖返回/发布 copy、producer 保留 ManagerSU 原错、较新 Busy、同详情 Running、纯诊断新 publication、未发布 early Busy，以及请求 holder 的 clear(null)、旧请求和当前请求。原 wiring 类校验 fresh 接线、读取前作用域、完整 observation effect 与非当前页持有条件。它们当前均是测试源准备完成，编译与执行仍为 NOT_RUN；同一批 source/read-only 检查不晋升为动态回归或修后产品通过。

最终 UI 来源为 ui/source-r5/SOURCE-CHECKPOINT.json，24,890 B，SHA256 c2a49ef87fbdcc02181846d024ec87d5e69e99e8658f731a12803525d6140134。14 项本接续修改与 6 项关联续承输入全部有字节副本；漂移 0、两语言 XML 齐全且无重复名、CR-at-EOL diff check 通过。r5 的首 Debug 对照使用已完整保全的 D:/MapleSU_Debug_20261128/r2/source-frozen-before-r3；r3/r4 及首包、原图、原日志保留。首轮编辑准备曾因假定 CRLF 未匹配而在首个替换前退出，随后按每文件原换行编辑；该准备失败未计作生产行为红例。

独立互审最后核对当前 UltraEnvironmentSettings.kt SHA256 dce670a29540f3cdb33e589ec648566721d67860c1b732b9d9761b9504c0a82e，两项确定性问题及完整 observation key 闭口均符合本次窄范围。互审仅静态只读；完整编译、三类 UI 回归、后继 Debug/Release 的真实截图与点击、完整原 ID 仍独立待验。


## r6：按最新反馈恢复原正方形大卡并移出按钮

用户最新明确要求保留原正方形大卡，并将遮挡展示的按钮移出去。原 r5 的宽高比 1.6 与 176–240dp clamp 属于本轮展示误改，现恢复读取原 StatusDecoration.CARD_ASPECT_RATIO=1f；历史方案和截图保留，不再作为后继目标。HomeThemeLayouts.homeStatusCardMinHeight() 为大卡返回 width / 原比例，小卡继续 112.dp，文字仍按原最小高度路径增长。原图、压暗、“只留图片”、保护文字、两主题和三卡计数未删。

首次展示分歧分别是两主题将 EnvironmentRefreshAction 放在 Card/Surface 内，以及新增的组件诊断 WarningCard 在主图卡之前。r6 只调整四个文件：共享原卡外层 Column 顺序放 status() 与原刷新动作；三卡原 footer 保留；两主题将完整组件诊断入口移至 ThemeHomeStatus 之后，原文案、失败分类与 Settings 回调保留。原 r4 实机 2800×1272 横屏图位于 .scratch/sdk-complete-repair-20261128/device-debug-r4/product-r4/at-nine-seconds.png；本轮未将原 LKM、工作模式等状态标签当成遮挡原因删除。

完整来源 ui/source-r6/SOURCE-CHECKPOINT.json 为 25,371 B，SHA256 a79fa682ce2db2f72ee48a89993c7a2a8462eb16e661d0ca9e963ecad5dfc8fb；20 项输入漂移 0、两语言 XML 完整且无重复名、CR-at-EOL diff check 通过。square-card-r6/from-r5.patch 仅含本次四文件差异，RESTORATION-OVERLAY.json 列出同四项来源；四文件独立只读互审核对了比例、按钮与诊断顺序、括号闭合和原入口保全。source-r5 与修改前像保原字节。生产源码写入于本轮冻结后停止。

r6 仅获得源码与静态检查资格：未编译、未执行单测、未进入已安装 r4 APK、尚无修后设备截图或点击结论，完整原 ID 通过数不因本修正增加。已安装 r4 APK 的设备回读 SHA256 仍为 584076bff48e50dd799553b19799a862645944a6d6b5ca3f7a60f36ee8a2c5d1。后继同代包需实际验证大/小/三卡、双主题、竖横屏、窄屏、字号、滚动与底栏，以及卡外刷新触区和组件详情导航；本线程未开启新 build、JVM 或 ADB，未修改 D 盘隔离构建树。
