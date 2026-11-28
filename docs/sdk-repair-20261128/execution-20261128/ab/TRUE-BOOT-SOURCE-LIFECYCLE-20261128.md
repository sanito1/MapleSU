# 真正 boot：5.2.0 启动链与 source v5/v4 生产接线审计

本轮为首 Debug 设备验证期间的只读补证。未改生产源码、冻结输入、原图、原包或原日志；未调用 JVM、编译器、SDK 或设备；未重提 `2026-11-27T18:15:46Z` 已中止动作。这里的“C”是当前生产源码读取时点，不代表新的正式包或设备结果。

## 1. 可证结论与首断点

1. 旧正常 A 的真实 boot 生成 spec 是 **anchor v1 + loader descriptor v2**。A 不是当前 raw boot resident v4 的同一实现。原 spec 的实际分支保留普通 exec 到 helper 替换链，元数据含 `/data/<key16>/init`。
2. A SDK 的八份实际源码在现存保留副本中逐字节匹配 r9 `SDK-RELEASE.json/sourceBuild.inputs` 的完整长度和 SHA。旧安装、helper 会话、模块加载与原目标续接可直接从这些原生产输入追溯；无需以当前改写后的文件冒充 A。
3. 当前 C 已有 anchor v5、source descriptor v4、独立 source materializer 和 source boot 入口。保留 r3 的实际 ELF 也确实含这两个 source 符号；不是仅有头文件声明。
4. **生产首断点在 `build_support` 导出合同**：仍把 materializer 固定为 protocol3/entry0，仅导出普通 boot 与 deployment(v4) boot 的 offset。Gradle、Payload、Carrier 随后都消费旧合同，没有 source 地址/长度和持有者。当前全部 payload 仍逐 chunk 写入 kernel padding。
5. 现有 raw resident 在初始化成功后有真实 PID1→init.rc→helper 事件链。该链位于 materialize/resident init 之后，其输入仍依赖此前缺少的 source producer。`boot_events.c::append_source` 是 rc 文本读取，不是 claim payload source。
6. Git 全 refs 的可见首次记录为 `1ef71a33ff7c24869b25b08823b13f8fb9e3ce34`（2026-11-28T04:38:16Z）。它新增 C source 合同，但没有同步生产 Python/Kotlin。未找到 Kotlin `deploymentSourceBootEntryOffset` 历史。因此当前证据支持“C 新合同未接入生产”；不支持“已完成的生产 v4 source 被 Kotlin 回退丢失”。Git 首次记录不当作文件最早产生时间。

## 2. A 的原件与可读旧源码绑定

A 的 boot、APK、SDK、五读和缺件边界继续以 `D:/Maple_Workflow/MapleSU/docs/sdk-repair-20261128/execution-20261128/ab/AB-INITBOOT-HISTORY-20261128.md` 为准。本补证没有把历史五读提升为全部功能验收。

- SDK 5.2.0 原 archive SHA：`f7acc05a435c3b9f5beba1112cf12b123cca57ad5c1eae3ad4c9529b7a502f0c`。
- A boot SHA：`fcdefa5bef01245dbd9b6e6f692e15cfb03a3466eb0a2df9c26d6abc7eb52b4c`。
- 原生成 spec：`D:/Maple_Workflow/MapleSU/work/panic-implementation-20261114/native-audit/production-device-tail-candidate/flow/candidate-generated-6.6.89-android15-8-g7e1f3c083cc6-abogki467167594-20388abc3d64ae44f66ea8127d8c550174c1a1f38ff18b0fc4bc223db953e808.spec`；SHA `20388abc3d64ae44f66ea8127d8c550174c1a1f38ff18b0fc4bc223db953e808`。
- 原 SDK 输入清单：`D:/Maple_Workflow/MapleSU/.tmp/p1-sdk-source-r9/SDK-RELEASE.json`，其 `sourceBuild.inputs` 是本轮匹配依据。
- 本轮选取的旧源码副本根：`D:/Maple_Workflow/MapleSU/.tmp/p1-helper-payload-chain-tests/delivery-r7-fixtures/isolated-candidate-ix6e1se3/fixture/inputs/runtime/upstream-pro/sdk/src/`。目录名称含 fixture，但以下文件经原生产输入 SHA 独立绑定；没有以 fixture 执行结果替代设备。

| 原 source 相对上述根 | 原输入 SHA256 | 本轮比对 |
|---|---|---|
| `helper/helper_boot.cpp` | `edc9f26536cb61a5b7a5dddb3beb6898e8fa8ba9d4e8d328598950f70ad21fec` | 长度/SHA 相同 |
| `helper/helper_session.cpp` | `a3e1f2ae06b7171dc501dfc32b28361c621557f24a3da09e137c206eb3abf7a0` | 长度/SHA 相同 |
| `helper/bootstrap_runtime.cpp` | `5d6257418eddcdc090b8633e5155cf3b995b0e240d9b2c033dc7e4ec3f2c212d` | 长度/SHA 相同 |
| `helper/helper_platform_android.cpp` | `8d381b417ba4bf1d7744546d029a9c864d34473eb6c0e2d0ebf6b17e0af51c66` | 长度/SHA 相同 |
| `skroot/skroot_autorun_bootstrap_install.cpp` | `91af278cc94e7a5892acfa16ed29f66d51577d3cf81d46a399a925a3dcac27b3` | 长度/SHA 相同 |
| `skroot_core/skroot_installer.cpp` | `7e659578255813e5f91ff0b8590517b8dfd277495c9bc04e1f86a9b911beb031` | 长度/SHA 相同 |
| `skroot_core/module_runtime.cpp` | `dc3080f388e948c9f31fd045b135203e69639eb52019a2475b28fb3368194b50` | 长度/SHA 相同 |
| `patch/patch_do_execve.cpp` | `6cad27a7568e29576da16e76d0f16a27727f98b270a1e85eaf6c7a5f80306e3c` | 长度/SHA 相同 |

A 生成器 `ProKernelShellcode.kt` 原 hash `9c0a79ccd2963ec00ce7e16d6d0ee59175aa85b43ec94d149fd79024c37f5a6e` 与 `ProKernelRecipe.kt` 原 hash `6aa096083613b0247553275c8d558c2bc5c01d0df73800cf46d40d3ec8df7fa6` 尚无一致源码副本。当前及稍后保留源均有变化。因此 A 内核启动分支按原 emitted spec 记录；稍后的 `ProKernelBodies` 只作可读语义参考。

## 3. A：真实 producer→写入/读取→启动/生命周期

本节旧源码行号均相对第 2 节固定副本根。

| 段 | 实际函数/原件 | 输入→输出及生命周期 |
|---|---|---|
| 显式环境安装 | `skroot_core/skroot_installer.cpp:406`，`install_skroot_environment` | 原 root identity、mode、config→fork worker。先 Root、目录、当前 boot，再按实际安装条件写四 payload；原错经 pipe 回父进程。 |
| 四 payload | 同文件 `:447–461` | `unsafe_install_su`→`unsafe_install_webui_loader`→`unsafe_install_autorun_bootstrap`→`unsafe_install_resetprop`；失败立即走该次 child receipt。 |
| helper producer/写入 | `skroot/skroot_autorun_bootstrap_install.cpp:29,31,83` | 由同一 `env::kernel_file_path("init")` 定位。复制原 helper 模板，在既有 token 槽绑定当前安装 identity，`maplesu_publish_executable` 发布；创建锁、工作/日志状态及 SDK version。该历史机制没有作为本轮新增手动 Key 方案。 |
| 安装收尾 | `skroot_core/skroot_installer.cpp:537–598` | reset safe/duplicate、sync，Boot 与 HotLoad 的真实 fork/exec/wait/结果管道分别处理。原 Boot 有 3 秒重启等待，只记录历史；本轮未增加或运行延时。 |
| kernel exec 接力 | A emitted spec | frame 的末跳进入 claim continuation，continuation 最终回到旧 `die` gate；gate 地址 `260996` 实际跳至 `__dev_printk+4=261524`，后者 `261596` 跳至 `__drm_puts_coredump+4=261140`。`free_initmem` 元数据真实包含 `/data/<key16>/init`。源码原件缺项不由函数名推断填满。 |
| helper 定位/门 | `helper/helper_boot.cpp:39,59,95` | `/proc/self/exe`（或 argv 回退）、安装 token→env_dir→校验精确 self path；拿 `.running.lock` 的非阻塞独占锁，fork boot worker。 |
| 当前 boot 与失败保护 | `helper/helper_boot.cpp:75`；`helper/helper_session.cpp:144,185,194` | 读实际 boot_id→当前 work 完成则去重→读 safe flag→写当前 duplicate→按现有 protection 判断。初始化成功才 `maplesu_bootstrap_finish` 并写 work；失败保留原 rc/保护标记。 |
| 原生启动顺序 | `helper/bootstrap_runtime.cpp:63`，`initialize` | bind→config Root→读 install.mode→allocation reset→OEM→Root/environment→真实 SU redirect→proc→重新读配置→policy与native SELinux→tombstone→identity→native module batch。这里只恢复历史调用事实；当前普通应用基线与授权后效果仍分开验。 |
| 模块/零模块 | `skroot_core/module_runtime.cpp:163`，`run_batch` | 当前 Running/Abnormal/Removed 与 run-once 清单→先持久消费→枚举/校验→原生 DSO entry→逐模块结果。modules 目录确实缺失 ENOENT 时返回 OK；无 Manager 调用位于该链。 |
| 原目标续接与释放 | `helper/helper_boot.cpp:119–131` | wait child→释放 helper 锁/日志 fd→依原 argc/argv 分支 `execve(argv[0],argv,envp)`；保留原向量与环境。当前源已扩展 original_target/事件处理，不用旧分支覆盖现改动。 |

原 A 的具体 root key、设备 serial 均未写入本报告或新增 JSON。

## 4. C：source 合同实际实现及生产首断点

以下路径均在 `D:/Maple_Workflow/MapleSU/` 下，完整读取 SHA 见证据 JSON。

| producer/consumer | 函数、字段与输入输出 | 现状/首断点 |
|---|---|---|
| C source 入口 | `runtime/ultra/identity/kernel/manager_claim_bootstrap.c:300`，`msu_manager_resident_boot_deployment_source(anchor,source_base,source_bytes)` | 只接受 anchor5；转 `msu_resident_start(...,initialize=1,source...)`。普通 request `:319` 传零 source，anchor5 只观察现有 READY。 |
| source 消费/校验 | 同文件 `:133,200`；`manager_claim_loader.c:232`，`msu_manager_claim_materialize_source` | descriptor4/header56、source 长度、全部 metadata/chunks/imports/relocs、CRC 校验后才写目标，之后 permissions→resident init→发布 READY。source caller 负责 RO/NX、来源保护和至返回仍有效；CRC只用于损坏检测。 |
| 实际 ELF 双入口 | 保留 r3 `claim-build/support/materializer.elf` | v3 `msu_manager_claim_materialize` offset **0**、28B；v4 `msu_manager_claim_materialize_source` offset **2428**、12B。binary SHA `727b262d8081f4cfc9663de0c93a49dc7b4ffbac57f9698cc562a0f7c6545fac`。 |
| 实际 ELF boot 双入口 | 保留 r3 `claim-build/android15-6.6/support/bootstrap.elf` | deployment(v4) offset **1812**；source(v5) offset **1896**，各80B。binary SHA `da5a9128212a7149b24c8b4b0f40f4939a6b385cd0789deb189a615a48cad41d`。这些是该原 ELF 的事实，后续构建重新取符号。 |
| support 导出 producer | `scripts/build-ultra-manager-claim.py:4220–4232,4276–4318`，`build_support` | materializer 链接入口仍选择旧四参数函数，固定 entryOffset0/protocol3；只导出 boot/deployment old offsets。**这是 source 合同第一个生产导出缺段。** source wrapper 虽在 ELF 中，未在 paired manifest 中导出。 |
| 包装消费者 | `manager/build.gradle.kts:900` | bootstrap allowed keys只有旧 boot/deployment 身份；没有 source 入口/长度/来源合同字段。 |
| Kotlin 读取消费者 | `UltraKernelManagerClaimPayload.kt:7,2907,2968,3024` | data class只有两个旧 boot offset；deployment严格v4/facts `[4,56,48,24]`；materializer严格protocol3。 |
| payload 放置 | `UltraKernelManagerClaimCarrier.kt:572–607`，`plan` | 全部 payload section.file 仍 chunk 到 padding；descriptor写死v3/header52；anchor.materializer_offset取旧 blob base。没有独立 source artifact。 |
| early boot 调用 | 同文件 `:216,275,300,367`，`connect/bootStart`；`UltraKernelResidentStorage.kt:77,85` | 实际定位 `kernel_init` 到 `kernel_init_freeable` 的唯一调用。wrapper先调原 freeable，再只设置 X0=anchor 调旧start；没有设置 source X1/X2，也没有负责保留/释放 source 的 caller。 |
| 错误/清理 | `manager_claim_bootstrap.c:191–281` | allocation失败回EMPTY；materialize/permission/init失败保last_error。真实在途/permission回滚未退净则QUARANTINED并交既有retire，不假置READY。source仍由外部caller持有至返回。 |
| 测试夹具 producer | `scripts/tests/test-ultra-manager-claim-permissions.py:68–133,212–235`，`Replay` | host Unicorn 直接映射独立RO source，手造anchor5/header4/table，再把source/64设入X1/X2。这覆盖support分支/验证，不是生产source持有者或真实启动。 |

**只升级协议号会产生额外 ABI 错配**：v5 bootstrap按六参数调用 source materializer；旧 entry0 是四参数 wrapper。完整配对必须绑定本次实际 ELF 中的 source wrapper，而非沿用 blob base，偏移也从本次产物读取。上述保留 r3 offset 是证据，不是新硬编码。

## 5. 已存在的当前 boot→helper 生命周期

`runtime/ultra/identity/kernel/manager_resident_host.c:227–254` 在 deployment模式绑定真实 lookup/targets→`msu_installation_init`→`msu_su_runtime_init`；raw模式在原 `kernel_init_freeable` 返回后、用户态init读取rc之前调用 `msu_boot_events_start`。其成功初始化仍由bootstrap之后发布READY。

`runtime/ultra/boot/init-bridge/boot_events.c:445` 仅接受当前PID1/有效deployment，并为真实 `/data/<deployment>/init` 生成 post-fs-data、service两个实际触发和boot-completed命令。post-mount保持在真实post-fs-data消费者内部同步处理。

`boot_read_pre:373` 对PID1的真实只读 `/system/etc/init/hw/init.rc` 单文件流绑定fops；`boot_read:280/boot_read_iter:316` 在实际EOF追加这些rc和原生module initrc；非线性或身份变化保留原读路径。raw回调以同一个READY resident allocation为所有者。`boot_release:352` 释放module_rc、原fops和task引用；`msu_boot_events_stop:505` drain probe/work，已bound的实际file保Busy，在其release返回尾部完成前保留回调存活。

同代LKM路径为 `runtime/ultra/boot/init-bridge/bridge.c:137–150` 先恢复native layout事实→preinit/events→`msu_boot_sdk_native_start`。`jailbreak-providers/root-loader/module/maplesu_boot_sdk.c:1329` 当前验证真实CFI前缀→`msu_boot_sdk_init`→configure→bootstrap。该路径由原handoff装载已编译LKM，未调用raw source v5入口，因而不构成该入口的source producer。

当前显式SDK安装链仍在 `runtime/maplesu-sdk/sdk/src/maplesu/install/lifecycle.cpp:407–551` 写原SU/WebUI/helper/resetprop、当前配置、版本及bootstrap状态；`bootstrap_install.cpp:48–63` 用当前受保护storage定位并发布helper。这是后续原生能力和脚本的实际资产producer。source v4还要求另一个位于resident materialize之前的payload供给环节；现安装helper文件本身不等于该内核source映射。

## 6. 最小缺段与后续主线入口

本轮只标出现有实代码缺段，不选新载体、不自动转init_boot：

1. `build_support` 同时导出**本次实际ELF**的source boot与source materializer入口、版本/布局facts；Gradle与Payload读取同一严格合同。
2. `Carrier.plan/connect` 仍只有padding内payload。应先补真实source字节的生产和持有合同，再写header56、source-relative chunks及实际materializer地址；全部原sections/imports/relocs/CFI与descriptor身份仍保留。
3. 当前 `bootStart` 无source输入。必须由真实boot caller供给并持有RO/NX source至正常、失败或quarantine返回，按真实释放点记录；request/Manager/PMS不充当该caller，不以SDK版本或旧boot历史替代来源证据。
4. 既有 boot resident→init.rc→helper、安装迁移、module/WebUI和原目标续接都作为消费者继续验收，避免只让materializer单测通过。
5. 独立source只涉及大payload来源，现bootstrap/materializer的连续代码区约束仍在。`TRUE-BOOT-PADDING-CAPACITY-20261128.md` 已证明固定原图单块上限2120B、极宽松总padding106612B，而当前runtime文件总232847B；support自身3212B/2440B也超过单块。搬payload或改协议号均不自动关闭support放置门。

生产实现、选源、两次clean、同代签名包、真正boot/全部适用模式、普通应用基线、UI/真实SU/模块/WebUI及逐原ID验收仍由主线分别结算。本报告没有关闭整项原验收ID，未宣称首个失败init_boot原件已经找到。

## 7. 新增可重读证据

读取入口：`D:/Maple_Workflow/MapleSU/.scratch/sdk-complete-repair-20261128/ab/source-lifecycle-20261128/inspect_source_lifecycle.py`。本次运行结果：8/8旧SDK输入长度/SHA相同；A实际协议v1/v2；当前八项静态调用形状符合所列缺段。脚本仅执行文件读取和限定Git历史查询；JSON用exclusive create保留既有回执。

- `SOURCE-LIFECYCLE.json`：SHA `3119b5d40a1ee63d34ac462b3d171e30a6eb249e2e3d8bdee67558a369b56c19`，含18份当前源码读取身份、8份旧源码完整来源、A emitted分支/协议和Git历史。
- `SOURCE-ENTRY-SYMBOLS.json`：SHA `c5c2b017ab9a25ee39dffcb104b001c8656ba83ecfec5486985b600960960522`，含保留r3的6份实际support ELF/binary身份与独立source符号偏移；没有编译。

两份JSON均位于上述脚本同目录。这些是源码/原产物读取证据，设备实效仍按同代正式执行另记。
