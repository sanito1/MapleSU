# 5.2.0 真正 boot 正常样本与 init_boot 失败链绑定

本记录只读整理历史原件和实际回执。用户在本轮明确：旧正常版本为 **5.2.0**，免 Key 改动后出现退化，真正识别丢失始于改用 init_boot。版本边界据此固定；同为 5.2.0 的后续修复候选不自动归入正常 A。

本轮新增核验没有设备命令、SDK 调用、安装、授权、SELinux、分区写入或重启。`2026-11-27T18:15:46Z` 原平台中止边界保持。旧回执中的命令仅是原执行证据，没有重放。

## 1. 已固定的正常 A 候选

实际原回执目录：

`D:\Maple_Workflow\MapleSU\docs\parallel\2026-11-17\evidence\mainline-integration\image-patcher-validation\target-kmi-and-switch-signing\device-existing-r9-fixed-reads\`

`INVENTORY.json` 固定设备 APK SHA；`RECEIPT.json` 保留五项完整 stdout、stderr、ADB exit、SDK receipt 与调用时间。时间为 **2026-11-17T14:27:17.703129Z–14:27:52.991176Z**。

| 项目 | 原始绑定 |
|---|---|
| Manager | `5.2.0 / 50200`；SHA256 `18951b0830cc9d72a8cf5f413b991905dc36545d5fb65d4a5ae38a8ed9153803` |
| 签名 | SHA256 `30bafb57e3604afe93da13a1285516e043feb82b56a861a157b53ccaa27c3506`；原 v2 验签日志保留 |
| SDK | `maplesu-pro-source-f7acc05a435c3b9f`；SDK、upstream、App 均 `5.2.0` |
| SDK archive | 17,160,228 B；SHA256 `f7acc05a435c3b9f5beba1112cf12b123cca57ad5c1eae3ad4c9529b7a502f0c` |
| helper | 1,369,296 B；原模板 SHA256 `9e5b77b0873e8311339dd32267752b7656a0c44b17de29b2dee4ba9edcb5ec34`；原 receipt 的规范化 SHA256 `667e3240fcf5c2b1f383aadf9cc4a37d127d7bec5e3d3c1125bf125dd362545d`；二者语义分列 |
| backend | SHA256 `273c730d625fbb4575d19c07f43aad88a4eae85d4a9b564645c9ff9b038f30f3` |
| 设备/slot/boot | 原 serial `a261972a`；`_a`；`boot_id=3f83633c-74b2-4cba-af5e-2871e3a5fb21` |
| boot_a | 100,663,296 B；SHA256 `fcdefa5bef01245dbd9b6e6f692e15cfb03a3466eb0a2df9c26d6abc7eb52b4c` |
| init_boot_a | 8,388,608 B；SHA256 `2e4d44d470d6f3572940efb12a87e8b11b9c8458908c7d33487270ec1e164f10` |
| 生产 boot 恢复基线 | SHA256 `c07fd486b563c370d2294f580be02fb5b24feaf4966932d3111d6a61b219f243`；是历史生产补丁可逆恢复结果，不宣称 OEM 原厂来源 |
| fullUID/固件全绑定 | 五读与快照这组原件未完整固定；本轮保持缺项，不从当前设备身份反填 |

原打包证据位于 `D:\Maple_Workflow\MapleSU\docs\dual-mode\impl\_work\2026-11-15-p1\evidence\apk-source-r9\`。`device-apk-signing.json`、`device-apk-public-certificate.txt`、`apk-r9-summary.json`、`RECEIPT.json` 固定原签名、archive、helper、backend 及十项 JNI/runtime 输入。原设备 APK 路径 `.tmp/p1-delivery-r9/manager-r9-device.apk` 当前缺件。本轮在任务工作区的 `.tmp`、`.handoff`、`deliver` 枚举 6,963 个 APK，按原两种 APK 长度筛选没有匹配副本；该检索没有涉及工作区外的用户文件。

五读均为 `foreground=false`，原回执显示：

| 调用 | 结果及有效范围 |
|---|---|
| `get_sdk_build_identity` | SDK、App、upstream 和原 archive 身份匹配 |
| `run_root_cmd` | `ok=true/code=0`，`0%0A` 解码为 UID `0\n` |
| `get_installed_maplesu_environment_version` | `5.2.0` |
| `get_maplesu_environment_state` | `Running` |
| `get_all_modules_list` | 3 项，`unknownStates=0`，均 `Running`；两个模块声明 WebUI |

这组事实比单独一次 Root 调用更完整，但仍未覆盖所有模块生命周期、WebUI 交互、32/64 SU、普通应用观察面和全部原 ID。`completeNormalAAcceptance=false` 保持；它是当前最强的 **历史生产 boot 正常 A 候选**，未把摘要当完整验收。

## 2. 本轮重新读取的原始镜像

上述快照的 `archives` 下三份 gzip 原件仍在。本轮逐字节解压流重新计算长度与 SHA256，全部与 `RETAINED-ARCHIVES.json` 一致，未写出或替换原图：

| 原件 | gzip SHA256 | 解压流 SHA256 |
|---|---|---|
| `current-boot_a.img.gz` | `3f992aaa6ae751da047ab1347d268df04a447fb5c2ad3d07e6aa6a348ad7e467` | `fcdefa5bef01245dbd9b6e6f692e15cfb03a3466eb0a2df9c26d6abc7eb52b4c` |
| `current-init_boot_a.img.gz` | `c0eb9111d6d2150b5887580a4315c65a1b09209159804ce77a9d2d4663276d58` | `2e4d44d470d6f3572940efb12a87e8b11b9c8458908c7d33487270ec1e164f10` |
| `recovered-historical-base-boot_a.img.gz` | `7fea7796809e9c22a8b3c69f92738c0e2dce3718e9c3f8f3d9852fa1990e0209` | `c07fd486b563c370d2294f580be02fb5b24feaf4966932d3111d6a61b219f243` |

本轮另在内存解码正常 A 的 LZ4 legacy ramdisk 和 CPIO：A 的 init_boot 保持原结构，没有 `.maplesu_ultra/bridge.ko` 或 deployment，正常能力来自实际 boot 生产链。原 `HISTORICAL-IDENTITY.json` 将 boot/kernel 精确关联至 151 条生产补丁和前向回放；其记录也明确历史证明不替代当前执行。

## 3. 免 Key 退化的窄运行时 A/B

`D:\Maple_Workflow\MapleSU\.tmp\issue-release-20261126\device-r1\SDK-COMPATIBILITY-RESULT.json` 与 `new-owner-read-only.log`、`new-legacy-read-only.log` 保留同一实际 APK/JNI 下只改变身份路由的原始结果：

- APK SHA256 `d374f6d6b61b0f2099f8ea1aab74a7530f4fd485cefc4dd887380e156e78ab48`。
- JNI SHA256 `3ec38ab6e6fbd38f8c8a8b3b6358fafda41425157c4f65825abd1ed4aae5da59`。
- signer SHA256 `30bafb57e3604afe93da13a1285516e043feb82b56a861a157b53ccaa27c3506`；fullUID `10498`。
- 原 boot 记录为 `2b32eb89-b6eb-4e16-a751-c1cf8ee0375f`；这次兼容读取没有刷写或重启。它不是用户第一份 init_boot 失败镜像的完整绑定。

| consumer 调用 | legacy 原路由 | owner 免 Key 路由 |
|---|---|---|
| `test_maplesu_basics(Channel)` | OK | `ERR_MODULE_TEST_CHANNEL/-19999` |
| `get_sdk_version` | 5.2.1 | 5.2.1 |
| `get_maplesu_environment_state` | Running | Unknown / `boot_state_unconfirmed` |
| `get_installed_maplesu_environment_version` | 5.2.1 | `ERR_MODULE_ROOT_KEY/-19997` |
| `run_root_cmd` | UID 0，完整 receipt | `-19999`，phase 1，尚未调用 Root |
| 模块、授权、Panic 查询 | 全部 OK | 全部 `-19999` |

生产函数 `maplesu_core/maplesu_test.cpp::test_maplesu_basics_with_cb` 在 owner 模式先执行 `storage::WorkerScope::root()`，包括 `BasicItem::Channel`。因此 Channel 名称下的失败并不直接证明内核通道不存在；它定位到 owner 的真实前置与调用链，首错仍须按 receipt 保全。SDK 版本是本地构建身份，不能凭版本读取成功授当前环境或能力。

## 4. 已保留的后期 init_boot 失败 B

实际可重读的 B 原件：

`D:\Maple_Workflow\MapleSU\.tmp\user-release-20261128-r3\initboot-device-r1\current-source-init_boot_a.img`

本轮全文件 SHA256 为 `d9e6f5b13614f1dd3de37d85b67d90c4ab1ed5d8566213900362670ca871dfaf`，8,388,608 B。重新独立解码 LZ4 legacy/CPIO 后所有条目长度与 SHA256 均匹配原 `CANDIDATE-RAMDISK.json`：

| 条目 | 实际字节/SHA256 |
|---|---|
| `/init` handoff | 449,512 B；`8344a55433e7b966921884cb14fea936ac9e739d7c2e6481f883bb4ab857cb38` |
| `/init.maplesu.orig` | 3,510,752 B；`7c3ef71c56a589ee20afaa24bbbc45002d82be11f842e57dd977a4112a2d05ea` |
| `/.maplesu_ultra/bridge.ko` | 885,632 B；`16722aebf056938a0b1ba9fb5ff97f1e9fa6a798896609c4b37aa035b3c7c278` |
| `/.maplesu_ultra/deployment` | 24 B；`3058eafa5adfc20af7fdb5074be470a4fff085c78a8199fa7d7bf0d5ac8769fd` |

`缺 deployment` 假设不适用于该 B。`FINAL-DEVICE-RESULT.json` 记录后期 Android 启动成功、Manager 环境未定、模块 `MODE_UNRESOLVED`；它不是首次失败或完整通过。

更早的原始回执 `D:\Maple_Workflow\MapleSU\.tmp\environment-runtime-r6-control\owner-read-fixed-device-r7\DEVICE-PROBE.json` 于 **2026-11-27T17:35:27Z** 已实际读到 bridge `Live`、raw owner QUERY status 0、metadata version 3；`production_before/after` 查询均成功。后继 `root-domain-device-r8\READ-ONLY-ROOT-VERSION.json` 在 boot `236ac530-f80d-4c16-b63e-ba9db8d5c8e6` 又记录：ownerBound、fullUID10498、protocol3 当前阳性仍在，Root/模块/授权等在 phase11 返回 `ERR_READ_CHILD_ERRCODE/-19914`、childStatus256、receiptComplete=false。该位置是 **Root 效果到回传** 的下一段，不能将其概括成桥没有加载。

两次诊断/正式候选与后期重复刷写各留原 SHA，未互相替换；`earliestFailingInitBootArtifactBound=false` 保持。

## 5. 生产配对链的函数与当前可证分歧

| 段 | producer → consumer / 输入输出 | 当前证据与分歧 |
|---|---|---|
| 载体生成 | `UltraInitBootCatalog.resolveKmi/loadComponent` → `UltraInitBootProducer.produce`；同代 KMI bundle、handoff、bridge、deployment → 输出 init_boot | A 为 boot 生产补丁；B 为独立 init_boot LKM。产物结构变化已证，结构正确不等于全部启动能力 |
| ramdisk | `UltraInitBootProducer.produce` → `UltraInitRamdisk.install`；原 CPIO → 原 init 备份、handoff、bridge、deployment、回读 | 本 B 原件四项齐全；标准 artifact 声明 supportsDeploymentNamespace 时 produce 要求真实 record |
| PID1 | `handoff.c::read_deployment/load_bridge_once/main` → `msu_load_bridge_fd` → 原 `/init` | 消费同一 24 B 公共 record；标准路径一次加载。B 字节已证；最早用户失败时 loader 返回和早期日志尚缺完整绑定 |
| 内核早期 | `bridge.c::msu_init_bridge_start` → runtime BTF/accessor → native layout → preinit/events → `msu_boot_sdk_native_start` | 当前保持真实 native environment facts。历史 `0756244` 的强置 `layout.environment=0` 于 `3f14fa9` 删除；是可证旧实现缺口，尚未映射为用户首失败 APK 的根因 |
| boot owner | `msu_init_bridge_host_start` → `msu_manager_resident_init` v1/v2；deployment 决定同代 config | 后期 raw owner QUERY 已成功，说明该 B 上部分实际启动链已走通；没有由 QUERY 自动授 Root/模块能力 |
| 当前 SDK 会话 | `module_base_kernel_request.cpp::maplesu_request_owner_channel`；当前 UID/auth/host → QUERY、READ、metadata/fullUID/epoch 验证 → 当前 binding | 11月26身份路由差分定位到 owner 路径；11月27修后查询为阳性，后续 Root 仍红。历史/缓存不替代本次 binding |
| JNI消费者 | `native_lib_ultra.cpp` guarded authenticated → SDK `test_maplesu_basics_with_cb` / Root / 环境 / 模块消费者 | Channel 的 owner Root 前置须计入首错；Unknown 与旧缓存没有可靠排除意义，产品身份/能力由当前证据分别发布 |
| Root→回传 | `storage::WorkerScope::root` / owner Root producer → child pipe / error / final receipt → Java consumer | B phase11、childStatus256、receiptComplete=false。原 receipt 指向实际回传缺口，主修复线程的 Root 回传 owner 负责修复与统一测试 |

本轮仅读取这些函数与接口，没有改动其他 owner 的生产文件。当前源码 SHA 单独写入 `sourceReadIdentity`，不当作最后正式冻结代。历史 `layout.environment=0` 的完整 git diff另存原文。

## 6. 本轮复核结果与明确残留

可重放读取入口：

```powershell
Set-Location -LiteralPath 'D:\Maple_Workflow\MapleSU'
py -3 '.scratch/sdk-complete-repair-20261128/ab/ab-initboot-history/verify_history.py'
```

结果：`D:\Maple_Workflow\MapleSU\.scratch\sdk-complete-repair-20261128\ab\ab-initboot-history\VERIFIED-HISTORY.json`。四项实物/原回执核对为 true：三原 gzip 流一致、A 五读成功、B 文件 SHA 一致、B 全 CPIO 条目一致。此核验不是功能测试，也没有关闭任何整项原验收 ID。

保留事项：

1. 正常 A 的原 Manager APK 当前缺件，fullUID/完整固件与全部功能验收仍缺；不按版本号补齐。
2. 最早 init_boot 失败包/镜像、当时 loader/bridge/owner 首错尚未形成完整一对一原件绑定。本记录固定历史正常候选与后期实物 B，并列出窄运行时差分；不宣称已找到用户第一失败提交。
3. 当前完整 SDK/Manager 同代正式包、两次 clean、真正 boot 与各模式/生命周期/UI/普通应用观察面验收由主执行继续；历史五读、宿主编译和静态 source diff 均不替代它们。
4. `0756244` 初始 import 已是 5.2.1，不能称为原 5.2.0 正常源提交。历史环境字段强置0与后期 Root 回传红例分别保留，首错按实际代次解释。
