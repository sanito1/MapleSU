# 真正 boot 的生产构建、容量红例与安装闭环

记录日期：2026-11-28。范围是只读准备；本次没有启动编译、设备命令、刷写、旧诊断或新来源冻结。生产源码、首个 Debug 冻结目录、历史输入和原日志均保持原字节。本记录不授 SDK clean、正式包、设备或原 ID 验收通过资格。

当前实际缺口是：免 Key 后的真正 boot 生产生成链尚未产出当代候选；原同设备历史 boot 红例在 claim 支持代码的连续可执行空间分配失败。正式 claim/bridge 与当前 SDK 还有已实测的来源差异，首个 Debug 没有补齐这组 carrier 组件。安装事务已有迁移、最小写集和回读恢复实现，仍待本代候选与当前设备 PRE 接通并验收。

## 1. 固定输入和证据资格

旧正常 A 的 5.2.0 历史、镜像及验证边界见同目录 `AB-INITBOOT-HISTORY-20261128.md`。A 的原 boot 是 151 条生产补丁路径；原 init_boot 未承载后来新增的 bridge/deployment。本节的 3212B 容量错误属于后来的免 Key claim，不反填为 5.2.0 的载荷要求，也不替代用户所述“切到 init_boot 后首次识别失败”的运行时 A/B 定位。

| 输入 | 已绑定身份 | 资格 |
|---|---|---|
| 原容量红例 APK | `C:/MapleSU_Build_Preserve/20261128/user-release-r3/candidate/MapleSU-5.2.1-50201-release.apk`；SHA `7851227ee800c2374a3ad4d794e03a5a29a8d54d12777aa992087c61c161f6cb` | 2026-11-28T04:11:14Z 的真实生成输入；本次再次读取其 ZIP 内容 |
| 原容量红例 boot | `C:/MapleSU_Build_Preserve/20261128/user-release-r3/initboot-device-r1/historical-20261126-boot_a.img`；100663296B；SHA `afcabb30ff1573ff114fe2ee7d9734e5c67df048b0b8d2e4db63e540b79183a8` | 2026-11-26T23:59:52Z 同设备历史读回；不是当前 live PRE |
| 原 boot 压缩原件 | `.tmp/issue-fix-20261126-r3/device-baseline-r1/current-boot-a.img.gz`；SHA `7533091af7d875e0bdcf6f8f503fc0b3991b21ae4d38baf557f4afe92fe5e067` | 原件保留 |
| 后期 init_boot B | `.tmp/user-release-20261128-r3/initboot-device-r1/current-source-init_boot_a.img`；SHA `d9e6f5b13614f1dd3de37d85b67d90c4ab1ed5d8566213900362670ca871dfaf` | 已在前一报告独立核原 ramdisk；含 handoff、bridge 和 deployment |
| 当前 boot 读回 | 原 `TRUE-BOOT-SHELL-READBACK.json`、`TRUE-BOOT-LIVE-READBACK.json` | shell Permission denied；fastboot fetch 失败，readbacks 为空；历史图不授当前 PRE |

原 preflight 的稳定设备标签为 `PLQ110本轮设备`，slot `_a`、PLQ110/OP6113L1、Android 16、boot_a 对应 `/dev/block/sde12`、init_boot_a 对应 `/dev/block/sde30`；完整设备绑定引用原 `TRUE-BOOT-PREFLIGHT-DEVICE.json`、本表 boot 输入及同目录 A/B 记录，原捕获保持原字节。实际操作前仍须由事务当前观察重新绑定。本次没有查询设备。

## 2. 首个真正 boot 容量分歧

真实生产调用顺序：

`UltraKernelFlow.prepareTarget()` → `prepareRetainedGenerated()` / `prepareGenerated()` → `UltraKernelSpecGenerator.generate()` → `UltraKernelManagerClaimPayload.load()` → `UltraKernelManagerClaimCarrier.connect()` / `plan()` → `UltraKernelBuilder.generate()`。

原日志 `.tmp/user-release-20261128-r3/initboot-device-r1/TRUE-BOOT-PREPARATION.log` 保留：

```text
ULTRA_KERNEL_GENERATE_CAVE_UNAVAILABLE:MANAGER_CLAIM:need=3212:largest=2120
at UltraKernelManagerClaimCarrier.plan(...:556)
```

失败发生在生成阶段，尚未到 builder，更未进入分区写入。本次核了原 APK 的全部 16 项 claim 资产，字节数及 SHA 全与原 `TRUE-BOOT-PREPARATION.json` 捕获记录匹配；support 的 11 项源码仍与原编译副本相同。

| 组件 | 原红例实际消费字节 | 当前工作树 / 首 Debug retained 资产 | 含义 |
|---|---|---|---|
| android15-6.6 bootstrap | 3212B；`da5a9128212a7149b24c8b4b0f40f4939a6b385cd0789deb189a615a48cad41d` | 1308B；`a5e0a9c1c3e9797fefdbdce54958fee12595a4ac4c5efd2fd15401712925497e` | 旧 retained 小 blob 不代表本代合同已通过 |
| materializer | 2440B；`727b262d8081f4cfc9663de0c93a49dc7b4ffbac57f9698cc562a0f7c6545fac` | 1968B；`d5b98b09df7c29011e0f2314399d30850e4924454ecfed2959b3ae377b9b9532` | 修完 bootstrap 后仍有第二个容量门 |
| permissions | 884B；`d7be7669f6f0c3dbc871ba086486ab63ffd42346ad3d751b8ea53eed11a865c4` | retained manifest 没有该项 | 不应将旧 support manifest 当 fresh cohort |
| android15-6.6 claim.so | 370856B；`6ad85cd0ec08ba584030f58e73e50881b4ff41746f5c1d87b785d58c5633fd4e` | 31432B；`3ff4eabfab22d26a233388672bf4ece823e05ed32fa9107abe2352b2e6237c1e` | payload 内容及身份、SU 生命周期合同已发生明显变化 |

红例 bootstrap 当前源 SHA：`manager_claim_bootstrap.c=a9f209a463b910a6c88977b54176bdd49d139fe66d8b1c967bb150276fde9135`；loader 源 SHA：`79375af1fd9d3cb3efc542b643aa2f706ddc1d67231b68a99c694a2865c38c40`；resident ABI SHA：`04c67ef6cbb483fa0bbf4cc680d3d986c28ef0508d9db6342e73e6037598d2d7`。这些与本次读取的工作树和原 support source receipt 均一致。

新 bootstrap 包含 boot/deployment/source 入口、deployment namespace 的长度与 CRC 校验、resident 槽及原错误保存、配置 v3 和真正在途清理的 Image retirement callback。原 6.6 变体还绑定目标实际 KCFI，`normalizeIntegers=false`；原 generic support 为 true，两者不互换。deployment 编译事实为 anchor v4、binding 56B、config 48B、record 24B。materializer 同时保留 v3 Image 源和 v4 独立 source 源；先完成所有校验再写目标，原失败返回码应保全。

## 3. 现有 planner 能力及边界

`UltraKernelManagerClaimCarrier.kt:514` 先解析 ELF、绑定 runtime layout/profile 并校 session、boot events 与 KSU ABI，`:527` 才计算可用空间。`:536` 的分配要求 4B 对齐，连续请求采用 best fit；`:549` 将 bootstrap/materializer 中较大者优先连续放置。原日志落在 `:556`，因此首错是 3212B bootstrap，2440B materializer 尚未被尝试。

`:572` 已允许把 payload ELF 各 section 的文件字节分成 chunks；descriptor 与 chunk table 共同 CRC，chunk 最多 256，table budget 最多重算 16 次。materializer 将这些数据重建到连续的独立 NX allocation，再按真实 import/relocation 发布执行。这项现有能力不等价于支持代码的任意切片执行。

`padding():635–711` 只使用实际 `_stext/_text` 到 `_etext` 的零/NOP 字，排除 runtime alternatives/jump 表、entry/irqentry、init 段、已占 patch/group/shifted 原区及 runtime profile 区，symbol 起点会截断空间。禁止根据发布号猜可执行区，禁止跨真实函数、使用 init 回收区或放开这些排除项来凑尺寸。

现有 recipe `UltraKernelCaveAllocator.allocate()` 将原 recipe 的 cave group 按真实符号搬迁，保 hook 原位置、分支距离、普通与异常调用者；`findPadding()` 是按地址的首次适配。recipe 先渲染，claim 后分配。因此 `largest=2120` 只证明该轮 claim 剩余连续区，不证明原 kernel 在 recipe placement 前的所有可用区也最大为 2120。后续最小改动顺序应先记录前后可用区与占用原因，再决定是否需要分节，避免把空间不足误归为结构限制。

现有 `relay()`、`bootInitializer()`、`legacyScopeBridge()` 和 `UltraKernelAsm` 可生成已知控制流的直接分支；`UltraKernelA64` 已有 B/BL/条件分支/ADR/ADRP 编码与距离失败。但没有现成的通用“任意 support blob 自动切片并补跳板”入口。

## 4. 实际函数尺寸与最小修复候选

原 `.o/.elf/.disasm` 仍在 `C:/MapleSU_Build_Preserve/20261128/user-release-r3/claim-build/`。本次仅解析 ELF 的 section、symbol 和 relocation 元数据：

| ELF 函数 | 大小 | 与 2120B 的关系 |
|---|---|---|
| bootstrap `msu_resident_start` | 1720B | 单函数可容纳 |
| `msu_manager_claim_bootstrap_impl` | 328B，输入 section 另含 KCFI 4B | 可作为完整函数单元 |
| `msu_manager_resident_retire_work` | 580B，输入 section 另含 KCFI 4B | callback 与前缀须整体保留 |
| boot / deployment / source 三入口 | 各 80B，输入 section 另含 4B 前缀 | 原 entry/manifest 需重绑定 |
| namespace valid / CRC | 116B / 112B | 保原输入校验 |
| materializer `msu_loader_materialize` | 2400B | 单函数也超 2120B，单拆 bootstrap 仍不足 |

输入 `.o` 已有 `-ffunction-sections -fdata-sections`。bootstrap 的真实重定位只有 JUMP26(282) ×1、CALL26(283) ×6、ADR_PREL_LO21(274) ×3；materializer 为 JUMP26 ×2。最终 `build_support():4230` 的 linker script 将所有 `.text*`、`.rodata*` 合为一段，当前 support manifest 明确要求无 imports、无残留 relocation、entry=0，故打包器、Kotlin loader、planner 都需要一致适配，不能只在 planner 切 bytes。

可依次验证的最小候选，均尚未实施：

1. **先核联合 placement。** 在不放宽已解析可执行区/ABI 的前提下，比较 recipe placement 前后满足 3212B/2440B 的真实区间。若原区足够而小 recipe group 先占用导致碎片，可通过显式保留大 support 区并重排既有 group 关闭；仍须保原 metadata displacement、所有 reach 约束和 source/inverse 回读。当前没有证明该候选一定有空间。
2. **若真没有大区，保真实函数分节。** producer 输出实际支持 section、entry、KCFI 前缀、只读数据和上述真实 relocation；consumer 按已证空间放完整 section，重编码已支持类型并拒绝未知/越界。需要同时更新 `build-ultra-manager-claim.py`、`UltraKernelManagerClaimPayload`、`UltraKernelManagerClaimCarrier`、Gradle `PackageUltraManagerClaim` 的配对校验。
3. **materializer 同时做保语义拆分。** 将现有“完整验证后复制/重定位”的阶段按真实参数与返回码拆为不可被重新内联的函数，维持所有负例目标不写、CRC/计数/指针范围/重叠/重复 relocation 校验。新函数实际尺寸、重定位及总可用区须由真实编译决定；改优化标志或删除 v4/retirement 校验没有通过证据。

两项具体重定位陷阱已从实际 `.o` 确认：retire_work 入口指针引用输入 section +4，须保 KCFI prefix；字符串 ADR 有 addend=49。当前 `UltraKernelA64.encodeAdr():111` 要求 delta 可被 4 整除，它适用于当前已对齐调用点，分节后的该字符串引用需要按真正字节位移编码，不能直接套此额外前置。任何 veneer 都应来自已证 section/距离和真实编译重定位，禁止猜偏移。

## 5. 首 Debug 与正式同代重建边界

首 Debug 冻结根是 `D:/MapleSU_Debug_20261128/r2/source`，SDK selection SHA 为 `b9d959c5f59e9e87bcb50f307b42cfc951228585c597e2e4402c332fa12804b4`。本次比较该 selection 和原红例 claim selection 的共同 195 项，192 项 SHA 相同，3 项已有变化：

| 文件 | 原 claim selection | 首 Debug SDK selection |
|---|---|---|
| `manager_management.c` | `7ed366c6e8f0451a2095795fba85b9dfdf39152f952a1ea0270ea85c0fbc1506` | `ea6f66f7adc5d80d3e985923fbcbaadbf633cff9a188717422bb01a1d7057d71` |
| `manager_credential_profile.h` | `e0121d8280d3ca0c4b8121da426ffac1942068f20ba436b95e756c6bbe1b761e` | `1a86cefd3aeb5006c3c38f5cda7f6e2c81845d4c024993870b67bfafb92f0e3f` |
| `runtime/ultra/boot/init-bridge/Kbuild` | `64d699a579d8ce9e2ee32922568e721aae3ea23369535a2a8150a5f9edd4e6ba` | `8c417cb9c5ba3c1da17f7beef1dcddd416cfec7afec38cf861dc22d2b72d0cc8` |

首 Debug 实际 Gradle argv 没有 `maplesuUltraClaimDirectory` 或 `maplesuInitBridge.*` 参数，其 source main assets 没有 `ultra-init-bridge` 目录；本次读取时也没有生成 bridge 包装收据。它保留旧 boot/claim assets，不能授新 carrier 或 fresh claim 资格。正式 `mergeReleaseAssets` 还显式要求 fresh claim 目录，不能通过 Debug 资格外推。

生产重建入口及消费者：

| 生产者 | 输入及产物 | 实际消费者 |
|---|---|---|
| `scripts/build-ultra-manager-claim.py` | 稳定后的 `--freeze-current-sources NEW_SELECTION`，随后以 selection+SHA、全新 `--out`、六族及 `--assets` 构建；6.18 绑定实际 source/objtree/toolchain | Gradle `maplesuUltraClaimDirectory`；`PackageUltraManagerClaim`；`UltraKernelManagerClaimPayload.load()`；真正 boot planner |
| `runtime/ultra/boot/init-bridge/stage.py` | 同源 selection+SHA、实际 kernel source/build、新 out；按真实 `--target-kmi` 或 `--runtime-facts` 选择 | Kbuild、selected-runtime/core、root-loader kernel SDK producer、owner/runtime 与 kernel SU 对象 |
| `init-bridge/build_target.py` | 实际 kernel build/LLVM、全新 module-source/evidence、逐 `--source`；目标合同/BTF/CFI按真实输入 | `maplesu_ultra_bridge.ko`；`package.py` 或 `package_catalog.py`；Manager init_boot/KMI bundle |
| `runtime/ultra/boot/ultra-init/build.py` | NDK、CMake、Ninja、独立 build-dir；真实 main/handoff 源及 receipt | handoff、handoff verifier；bridge 包装输入；ramdisk init |
| Gradle `PackageUltraInitBridge` | exact bundle、exact catalog 或 component catalog plan；参数与全部 source selection inputs 纳入 task | `UltraInitBootCatalog`、`UltraInitBootTargetResolver`、`UltraInitBootProducer`；按实际 boot/init_boot 载体生成 |
| SDK source delivery / Ultra JNI | 260 成员 archive、helper、backend、四 payload及身份 | `runtime/CMakeLists.txt` 与 APK JNI；不自动替代 bridge 内核对象 |

bridge LKM 没有直接链接用户态 260 成员 archive。其 kernel SDK 来自 `root-loader/module/maplesu_boot_sdk.c`、`boot_sdk_call.S`、protocol/allocator/ABI，另编 SDK 的 `su_install_registry`、`su_profile_apply/namespace/execution/resolve` 与当前 include closure 中的 `su_exec_session`、`su_session_receipt.h`。claim 也消费这些 kernel SU/session 及 request protocol/execution frame。正式同代应逐这组共享路径绑定 source/object/最终字节，保 Java/JNI 用户态 Root/pipe/deadline 与 kernel SU 的生产边界。

## 6. 载体决策和最小安装写集

`InstallPartitionPolicy` 的 Ultra 默认目标为 boot，显式 boot/init_boot 依实际拓扑；不能据旧 UI 默认值推执行目标。实际 image header 含 kernel 则为 boot，v4 kernel=0 且 ramdisk>0 则为 init_boot。

`UltraKernelFlow.prepareTarget():130–175` 仅在 kernel=0、实际 legacy-CFI 合同或显式 KMI component 时选模块路线；普通有 kernel 的 boot 进入 generated 路线。该容量错误不会自动转成 init_boot 来掩盖。`generateInitBoot()` 的产物分区也由实际源 kernelSize 决定，所以“模块路线”和“init_boot 分区”需要分别记账。

真正 boot builder `generate():246`：核实际 header/kernel release 与 base SHA → 独立 applier 应用 spec → 校 generated record/changed-byte 数 → 构造原图 inverse、可用时 image-bound recovery snapshot → 重建 → 逐字节读回 kernel component → 核 output boot SHA、原输入未变 → 保存 spec/receipt。builder 生成文件，不打开分区。原红例 driver 还要求 candidate.partition=boot、原 header保留、empty receipt 下 exact恢复与既有 namespace不变；这些断言在原失败后未到达。

`NativeInstallTransaction.prepare():84` 以 taskId 绑定参数、当前设备/slot/分区观察和 immutable PRE。`:158–172` 仅当另一 carrier 当前影像证明属于可恢复安装时设置 carrierRestoration；`:179` 只为该 carrier 求恢复原图，不统一要求全部 stock 完整备份。

从已安装本项目 init_boot 迁到真正 boot，通常的变化写集是：**恢复 init_boot 的已证原结构 → 写新 boot**。签名/vbmeta或真正需要的 compatibility image按本次实际合同追加；其他校验集合中的未变分区不写。`commit():404–413` 明确排序，`NativeInstallSequence.commit():35` 还比较 padded digest后只写变化分区。每段通过完整写/读回，整个集合再次读回后才记录 REBOOT_REQUIRED。

失败自动恢复只按 attempted集合反序恢复，原 stage/code与事务保留；明确恢复入口会重校所有 PRE 文件、反序恢复，并核所有分区当前摘要，最终状态为 RESTORED或RECOVERY_REQUIRED。已有提交状态的 `commit():341` 只验候选SHA和读回；客户端 `installationStatus()` 与 `continueInstallation()` 先查原 task。实际后续执行仍须核未知提交路径不自动生成/重放新任务。

## 7. 可重现入口和后续结算门

原可跑红例入口：`.tmp/user-release-20261128-r3/initboot-device-r1/prepare_true_boot.py`，配同目录 `PrepareTrueBoot.kt`。其 `_host_runtime()` 对当前生产源码、依赖、工具与编译标志做 fingerprint；实际调用生产 Flow，包含候选与逆向恢复断言。**本轮没有运行**。

原 wrapper 的日志固定写到自身 HERE，且 WORK必须新建。后续重现应复制 wrapper与driver到本轮独立执行目录，将 WORK、APK/EXPECTED_APK、BOOT/EXPECTED_BOOT、PRIOR_INIT及HOST_CACHE显式绑定当次输入后执行，防止覆盖04:11原记录；新源码与原APK重现红例、新源码与fresh cohort验证修后分别留档。原包、图、原log都继续保留。

后续依序需要的证据：

1. 同原图、原 APK 的当前生产红例；补 placement 前后原区/占用原因，保原错误；根据结果选择最小源码候选。
2. 当前源码 support 真编译；尺寸/sections/KCFI/reloc/entry与 manifest全配对，loader失败时目标不写；原 v3/v4、signed owner/fullUID、retirement及fresh legacy合同均通过相应原例。
3. 新来源冻结的两次 clean SDK及六族claim/bridge/handoff，签名APK逐件SHA绑定；源、工具、对象、包各自记账。
4. 当前设备boot_id、slot、firmware、分区PRE和安装task绑定；候选及恢复原图先核，再按真实最小写集提交、回读、重启核验。
5. 真正 boot 下当前身份、免Key无Manager首次冷启、Root回传与32/64 SU、安装升级恢复、模块/WebUI、Panic、越狱/寄生及全部适用UI/环境原ID验收。

2026-11-27T18:15:46Z 专用 observer/procattr 平台中止边界保持；上述源码/编译/正常生产链准备不重提该动作。本记录没有新增手动Key、强置身份、全局探测或环境修改。

## 8. 本轮原始证据

只读脚本：`.scratch/sdk-complete-repair-20261128/ab/true-boot-readiness-20261128/inspect_readiness.py`。

结果：同目录 `INSPECTION.json`，记录原 APK/manifest/support/ELF 身份、16资产0差异、11支持源0差异、195共同选源的3差异、support实际函数/section/relocation表和Debug未选新bridge事实。只输出本任务新证据文件，不改任何输入。

剩余为待实施、待编译或待实机事项；本次没有结算原119/90/142/50/64项中的任何设备验收为通过。
