# 跨机迁移与全链路问题交接 · 2026-11-28

**当前交付是可继续工作的真实检查点。Root 授权、目标应用标准 SU、正式整代、真正 boot 与原验收仍有未闭合项。** 已完成实际 r4 main/test 打包、覆盖安装、默认冷启动和下列一次设备读取；不再等待 Root 修好或 Release 才交接。

直接交下一位 Agent：中文全文 `CONTINUATION-PROMPT-zh-CN-20261128.md`；同编号英文全文 `CONTINUATION-PROMPT-en-20261128.md`。用户全部硬约束按 R01–R38 对应。原 465 个 ID 逐条索引在 `execution-20261128/requirements/ORIGINAL-ID-INDEX-20261128.md`，完整原账和验收正文继续保留。

最新只读更正与补包规则：`docs/sdk-repair-20261128/MIGRATION-READONLY-UPDATE-20261128.md`。新 main 文档优先；冻结 09ad 基包保原字节，本轮六文档和 r5 原件由增量补包承载。

## 当前四个并列事实

| 链段 | 本次真实证据 | 限定与下一步 |
|---|---|---|
| SDK 生产 Root 回传 | `CURRENT-ROOT-TASK`：一次原生产通道运行 `id -u` 为 0，完整 id 为 uid=0，128.361ms | 证明该次生产 Root 通道与回传；不替代目标应用授权后标准 SU |
| 当前 UID 表 | `UID-CMD23`：28.406ms、scopeCurrent=true；Root0/read-19999 errno11/close0；command23 completed/status-11 EAGAIN，outer/readback phase5 | 首个有完整回执的业务错误是 UID Exchange。没有成功的 revision/schema/count；不要解释为空表、未授权或未安装 |
| 当前 factory | `CURRENT-FACTORY`：command30 有效104B，status-116 ESTALE，flags3=initialized+registry gateway bound；未 started/published/closed，installationFlags/fence=0，两个generation全0；13hooks/targetQualified1，start/target/cleanupError均0 | 104B 不含 installation.host/active/revision/dev-inode；有效 active 登记不足是结合当前源码的待证推导，bound 不证 installation 绑定。先用普通 authenticated Owner command28/action1/232B 补字段；SDK -19997/ERR_MODULE_ROOT_KEY 是 ESTALE 映射，不是缺手动Key证据 |
| 普通未授权应用标准 SU 入口 | `STANDARD-SU-FINAL`：独立 testUID10499 前台一次真实 exec `/system/bin/su`，命令 `/system/bin/id -u`；exec errno2 ENOENT、未启动su、未超时，outer200.902ms/inner0.761ms | 本次确实到exec；该UID未grant，因此这是普通未授权入口基线，不授授权后SU失败资格。r3 `R3-BIND-REJECTED` 在bind前停下，独立保留 |

四者合并说明用户授权主故障尚未闭合，不能概括为 Root 全坏或全部已修。原 durable decision、pending、UID mirror、当前 factory 与目标应用实际 Root 效果仍逐段验。

## 最新真实包与设备

- main：5.2.1 / versionCode50201 / `dev.maplesu.manager`；97,879,018B；SHA256 `584076bff48e50dd799553b19799a862645944a6d6b5ca3f7a60f36ee8a2c5d1`。
- test：3,169,486B；SHA256 `3cd2594c9172b2ab53bdb129a8b6b4853c2ce8bd3e9004b26a09f4d27c9c4abd`；原签名 SHA256 `30bafb57e3604afe93da13a1285516e043feb82b56a861a157b53ccaa27c3506`。
- `R4-PAIR`：main真实编译exit0/513.962s；test真实编译exit0/254.025s。15831输入各自drift0、SDK stage不变。main snapshot `af1d09fc4e5cd15dac7bab4c2760a18da530dab8f531c403ed767dd5964b798b`；test snapshot另含4个androidTest后继，生产/SDK相同。121项native input在test后无漂移。
- 包内Manager ABI为arm64-v8a；Normal双ABI主机链接不代表APK打包双ABI。20 native、127 assets、四payload及Normal完整来源/对象/strip配对由实际审计限定证明。
- main/test都实际覆盖安装，安装SHA对应候选；Manager fullUID10498，test fullUID10499；boot未变。默认启动实际COLD TotalTime1402ms/WaitTime1405ms，命令1.495s。
- 三个原截图保留，视频准备失败。未授连续不闪动、两主题三布局、窄屏字号、底栏触区或授权功能验收。
- 当前 r4 SDK仍用cc27归档及旧lifecycle `47d5a216…`；后继Owner Refresh `f76b8c…` 与UI r6未入包。当前包不是两次clean或正式Release。

## 首次分歧与接下来的窄闭环

用户已明确旧正常A是5.2.0，切到init_boot后开始真实识别失败。A的原完整包/SDK/镜像与最早B尚需最终绑定；后期r3/r4失败包不冒充首个B。以 `boot.originalInputs`、历史原件及完整A/B账为入口，不重复刷写。

当前短链为：`get_su_uid_profiles → m061 Root/read/close → m053 owner_runtime_profiles → m023 uid_readback_current(handle0,current_host) → command23 → factory view_begin → EAGAIN`。command22同样消费已启动factory，不启动它。真正启动producer为 `helper_boot::boot_child → initialize_core → VendorAttempt::begin → MAPLESU_VENDOR_BEGIN → msu_installation_vendor → msu_su_runtime_post_fs_data`；`msu_su_runtime_post_fs_data_event`没有实际caller，不当真实producer。

command30 将范围限定在当前 installation 状态与 runtime 启动配对，尚未直接读出 active/host。`liveKernelSourceBound=false` 保留；startError0 不证明从未 BEGIN。当前 null-path helper 读取为 1,784,952B、SHA256 `070f5a4813c623237aa28392cf2d8768347e4d494761a91d492910122f987b29`、50.488ms；r4 staged helper 为 1,789,992B、SHA256 `f751bd3fc5bcf87c3def4c4ad572ad18cfe2779fda59063bdba9c65420b23d7d`。只证不同代。下一步使用普通 authenticated Owner 的 command28/action1/232B 纯读，再同轮配对两个 protected xattr 与 helper 原标记；helper/vendor 同名 READ 可 enroll、写 host guard、stale/revoke，排除出观察入口。r4 缺该 Java/JNI getter，最小同 bridge target 的 test-only overlay 仍 NOT_IMPLEMENTED_NOT_BUILT_NOT_RUN，需新同代 app/test。不得启动 helper、清 guard、reconcile 或重放未知事务；精确合同见最新只读更正。

`CURRENT-ROOT-TASK` 已用一次生产Root读取原routing任务：signed record真实为targetMode=LITE、partition=init_boot、state=REBOOT_REQUESTED，boot属于历史而非当前；它不是当前auto SDK提交回执。legacy位置read status1不证明文件缺失。当前boot auto guard解释idle三guard OR，但仍为UNKNOWN_SUBMISSION；不清guard，不reconcile、不安装、不刷写、不授权重放。

## 已修源码与剩余资格

| 责任段 | 已有修复/真实结果 | 后继工作 |
|---|---|---|
| Owner transport gate | 删除Root健康对当前owner transport的额外前置；15完整生产源、同12测试，旧12/4→修后12/0，`OWNER-DEADLINE-HOST` | 绿仅原冻结代；command30后继另账；已纳r4，不授授权后SU |
| 列表deadline | 完整loader/PageReadDeadline/WorkMode同测试旧15/3→15/0；VM/loader共享deadline/Job源纳r4 | 该窄绿未编完整VM；整页10秒/单session/取消清理/一次发布仍待实机与联合回归 |
| SU Java生命周期 | 已有23/9→23/0，真实子进程、阻塞IO、cleanup责任/queue/cancel原件保留 | 只授冻结源主机闭包，Root/SDK/native链与设备仍分开 |
| Normal当前读取 | JNI默认未授权不授阳性；完整getter7/4→7/0；双ABI完整native链接；最终Kotlin25已封源 | 旧22/0是历史代；最终25、全部consumer与Normal实机待联合验 |
| UID typed/JNI/消费者 | worker/m023与JNI修前红/修后绿原件保留；r4实际已保Root/read/close与command30事实 | UID表读取仍EAGAIN，factory与active登记未闭合；`MIRROR-CANDIDATE`仅scratch、productionApplied=false/NOT_RUN，保同次profiles/receipt/scope候选未应用 |
| SDK legacy/keyless gate | 原真实exit7/29和raw177/83保留；独立R5同归档PASS；contract TOCTOU修前2红→14绿，整库/双ABI35旧符号probe及标准135依赖通过 | 主机gate不等于新cleanSDK；需后继完整双clean及正式同代来源 |
| 独立Owner Refresh | `REFRESH-HOST`：旧22/3→22/0 ASan/UBSan；完整lifecycle双AndroidABI语法通过，各54原警告；仅legacy保pre-commit cmd22 | 此分支只对显式Refresh，不是当前HotLoad首因；未链接、未入r4SDK/包、无设备Refresh资格 |
| 普通模式状态读取 | 原Root观察路径修复已落，旧真实8/7；green依赖准备错保留，后继green准备但执行0 | `ROOT-OBSERVATION`，SERVICE/持久Rootservice及原错误保留未整体结案 |
| UI r6 | 正方形大卡恢复1:1最小高度、大字体可增长，按钮移卡外；两主题WarningCard移到状态后，保原回调/小卡/三卡。4源已落，20输入drift0；原4/7文字下限仍兼容，静态不授设备通过 | 编译、测试、r4入包、修后截图/点击全false。补独立图卡/footer几何、Ultra组件失败顺序及Settings点击；fixture底栏0dp不覆盖真实底栏。两主题三布局/滚动/缩放/窄屏和详情完整仍待实际产品页验证 |
| 真正boot | sourceSupport导出及support限定主机结果保留；存储原件核出BSS/真实对象，未把零区当空闲 | protected producer、RO/NX、早期hold/release、carrier/resident、metadata业务consumer和support连续放置均未闭合；metadata候选未应用/NOT_RUN |

219项统一回归仍NOT_RUN；当前live与旧候选因command30后继不同，要新建当前代输入后执行，不覆写旧绿。465完整原验收全部NOT_RUN；两份原主文档、80/20、119/90/142/50KPN/64均保原ID。

## 迁移包与根目录

仓库根统一记为 `REPO_ROOT`。ZIP只有一个顶层 `MapleSU-Transfer-20261128/`，解压该层记为 `TRANSFER_ROOT`。Git文档采用相对路径；旧raw中的原主机路径仅是历史字符串，按字节保留，不要求新设备创建该盘符。

`TRANSFER-MANIFEST.json` 是跨机位置/大小/SHA依据。`entries`逐文件有logicalKey、relativePath、bytes、sha256；相同字节可指同一实体。`roots`或对应entry指向plan，目录可能去重存储，先用 `restore_source.py` 重建，不拼一个假物理目录。

| 逻辑键 | 必须覆盖的内容 |
|---|---|
| `private.evidence` | 全部SDK修复scratch：原raw/失败/图/回执/冻结源/候选/恢复基线，包括本次r4最后设备与原长草稿。子项键为 `private.evidence/<相对scratch根路径>` |
| `debug.r3.app` / `debug.r3.test` | 已保留的r3 app/test二进制 |
| `debug.r4.app` / `debug.r4.test` | 本检查点实际已装的r4同签名main/test |
| `sdk.r3.archive` / `sdk.r3.report` / `sdk.r3.stage` | cc27原归档、原完整红报告及stage/头/库/四载荷/来源合同 |
| `source.r2.original` / `source.r4.selected` | 原r2完整前像、r4真实选源树与各自重建plan |
| `boot.originalInputs` | 原boot/init_boot/恢复、镜像spec与已知A/B输入；未绑定A5.2.0或最早B明确列缺口 |
| `metadata.publisher.original` | 原publisher assets/fullmetadata/support与必要source inputs，保旧reader回归输入 |
| `ksu.fixedBaseline` | 固定KSU基线及实际Home/Settings/SU/模块参考实现 |
| `repository/main-source.zip` 和Git提交descriptor | 最终main的tracked字节快照与提交绑定；bundle是否存在按manifest，不猜 |

本次main为source-only修复检查点，存在尚未编译/入当前包/实机验收的后继源码；不是正式Release。历史无关未提交回退、删除和其他工作状态由private ZIP保全，不混入本轮提交，也不覆盖他人修改。

基包 `MapleSU_Transfer_20261128.zip` 已冻结为提交 `09ad9c68eef396a30df65fd8cef925cc440dec97`，1,891,937,326B，SHA256 `f5598eb3e30d419a63f168f0cbdb581f579f11fea74f56abc4c3b32b3340ed35`。它的 source/checksums/bundle 保留 09ad 绑定。补包 `MapleSU_Transfer_20261128_Update.zip` 解压顶层 `MapleSU-Transfer-20261128-Update/` 记为 `UPDATE_ROOT`，以 `UPDATE-MANIFEST.json`、`repository/MapleSU-main-update.bundle` 和最终主线回执绑定新 main。新文档优先，基包旧文档及旧 HANDOFF SHA 仅属历史检查点；校验/显式恢复命令见最新只读更正，离线 Git 按补包 README。新提交/push/补包总 SHA 不预填。

## 新设备精确开始步骤

```powershell
# 在目标仓库目录执行；REPO_ROOT 与 TRANSFER_ROOT 用本设备实际路径赋值。
Set-Location $REPO_ROOT
git status --short
git switch main
git pull --ff-only origin main
git rev-parse HEAD
Set-Location $TRANSFER_ROOT
python verify_transfer.py --root .
# 目录键按plan恢复，不依赖去重包内的实体位置。
python restore_source.py --manifest TRANSFER-MANIFEST.json --key private.evidence --out (Join-Path $REPO_ROOT '.scratch/sdk-complete-repair-20261128')
python restore_source.py --manifest TRANSFER-MANIFEST.json --key source.r2.original --out (Join-Path $TRANSFER_ROOT 'restored/source-r2-original')
python restore_source.py --manifest TRANSFER-MANIFEST.json --key source.r4.selected --out (Join-Path $TRANSFER_ROOT 'restored/source-r4-selected')
Set-Location $REPO_ROOT
Get-Content docs/sdk-repair-20261128/MIGRATION-HANDOFF-20261128.md
Get-Content docs/sdk-repair-20261128/CONTINUATION-PROMPT-zh-CN-20261128.md
```

已有本地改动时先保存并按实际状态处理，保他人修改。ZIP未解压也可 `python verify_transfer.py --zip ZIP_PATH`。原始argv仅用于解释历史；不复制旧serial/boot/host/handle作为当前输入，不重跑已有提交。

最小源码定位：

```powershell
rg -n 'msu_su_runtime_status_get|msu_su_runtime_post_fs_data|msu_installation_vendor|INSTALLATION_READ|trusted.maplesu.install' runtime
rg -n 'captureOwnerScope|readCurrentSuRuntime|readInstalledHelper|currentUidReadPreservesItsTypedReceipt' manager
rg -n 'CARD_ASPECT_RATIO|ThemeHomeStatus|WarningCard' manager/src/main/java/com/maplesu/core
```

先读最新只读更正、`RUNTIME-PAIRING` 和四份当前raw；先以普通 Owner 232B 补未输出字段，再按同轮 record/host guard/helper 标记区分首因，修对应真实 producer/consumer。选定分支闭合后，重验受影响消费者与真实目标授权SU；不一开始重跑数百窄回归。所有原验收仍按原procedure/expected最终结算。

## 必须保留的原入口与边界

先读 `SDK-COMPLETE-REPAIR-DEVELOPMENT-20261128.md`、`README.md`、`CURRENT-STATUS.md`、`inputs/SDK-REFACTOR-REQUIREMENTS.md`、`inputs/SDK-REFACTOR-PROGRESS.md`、矩阵/ledger及全部列明原文。原development路径缺失已在阅读收据解析，不造原件。

原21局部证据、r3清单和465完整账不改；旧119引用/33草稿和原长提示词已存private前像。新关键SHA索引为 `execution-20261128/requirements/HANDOFF-EVIDENCE-REFERENCES-20261128.json`，只用少量直接入口引导下一步，完整历史保留。

`2026-11-27T18:15:46Z`原平台中止边界保持；不自动重提旧专用observer/procattr/SELinux动作。正常产品Debug安装/默认启动/功能验收已获明确交办。未授权普通应用不新增全局环境变化，授权后另验。最终身份仍只限Ultra/Normal/当前证据越狱模式/未安装；禁止“未完成”，缓存和Busy/超时/无owner等不授身份结论。
