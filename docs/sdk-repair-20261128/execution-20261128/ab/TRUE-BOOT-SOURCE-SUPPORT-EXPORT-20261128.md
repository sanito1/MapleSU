# 当前 support 的 source 双入口生产导出修复

日期：2026-11-28。范围：`scripts/build-ultra-manager-claim.py` 与专门 Python 回归；设备、正式 SDK 冻结和真正 boot 载体验收由主线分账。

## 首次分歧与生产修改

生产 C 已有六参数 `msu_manager_claim_materialize_source` 与三参数 `msu_manager_resident_boot_deployment_source`，原 `build_support` 只导出旧 materializer v3 与 deployment anchor v4。用生产 `build_support` 真实构建 AArch64 ELF 后，原回归的 11 个新增字段断言全部失败，日志分别为 `SOURCE_MATERIALIZER_EXPORT_MISSING` / `SOURCE_BOOT_EXPORT_MISSING`。这证实导出层缺少双入口合同；本记录不将该证据等同于 init_boot 首次设备分歧已经完整闭环。

修复直接从本次 ELF 导出 source 入口；要求唯一、全局、`STT_FUNC`、AArch64 64 位小端可执行文件、实际 `.text`、可执行/分配 section、四字节对齐、正长度、完整范围及与配对 `.bin` 逐字节相同。source 入口与旧 ABI 入口别名时失败，不套用旧偏移。

独立 `source-abi.c` 使用本次 staged 头文件和同一 AArch64 编译器，通过真实函数指针类型断言及 `sizeof` / `offsetof` 生成 `source-abi.o`。探针未链接入运行时 support；探针源与 object 身份写入现有 `sourceInputsIdentity` 指向的 `source-inputs.json`。两份 source 宏全部缺失、编译事实为无 source 能力且实际 source 符号也缺失时保留旧合同；半组宏、单边符号、错类型、错布局明确失败。

旧 `protocolVersion=3`、`entryOffset=0`、`deploymentAnchorVersion=4`、`deploymentConfigBytes=48` 和既有功能入口继续保留。新增字段完整组如下。

| producer | 新导出字段与本次实际值 | consumer 合同 |
| --- | --- | --- |
| `manager_claim_loader.c` → `materializer.elf` | `sourceEntryOffset=2428`、`sourceProtocolVersion=4`、`sourceHeaderBytes=56`、`sourceBytesOffset=52`、`sourceChunkBytes=8` | v4 descriptor 与六参数 source materializer；不得调用旧四参数入口 |
| `manager_claim_bootstrap.c` → `bootstrap.elf` | `deploymentSourceBootEntryOffset=2184`、`sourceAnchorVersion=5`、`sourceAnchorBytes=96`、`sourceBindingBytes=56`、`sourceConfigBytes=88`、`sourceRecordBytes=24` | anchor v5 与 source boot 三参数；config 使用 v3 88 字节 |

本次普通 boot 入口是 304，旧 deployment boot 入口是 2104。上述偏移由本次 ELF 读取；当前 bootstrap 已与保留 r3 的历史偏移不同。Gradle / Payload / Carrier 消费者由 `/root/boot_source_metadata` 独立负责，已收到相同字段合同与本次配对 report / ELF 路径。

## 验证与运行时字节

同一原始验收方法 `test_actual_build_exports_paired_source_entries`：原生产红例 1 项、11 个子断言失败；生产修复后原样通过。扩展专项回归 8 项全部通过，包含真实编译拒绝半组宏及两类错误函数 ABI、缺组兼容、错误尺寸、重复/缺失/非函数/非全局/未定义/越界/未对齐/非执行入口、旧入口别名、不匹配 binary、错误目标架构，以及 `bootstrap_only=True` 的真实重建。相邻 retirement 配对 9 项和当前来源选择 4 项全部通过。`git diff --check` 通过。

三份实际运行时 `.bin` 与修前逐字节相同，独立探针未增加运行时 payload 大小。

| 运行时文件 | 字节 | SHA256 |
| --- | ---: | --- |
| `bootstrap.bin` | 3020 | `c966dc56f1b2f6250b4f5eb25734f6375dfe7742040a71491ac19b12eab1f87c` |
| `materializer.bin` | 2440 | `727b262d8081f4cfc9663de0c93a49dc7b4ffbac57f9698cc562a0f7c6545fac` |
| `permissions.bin` | 884 | `d7be7669f6f0c3dbc871ba086486ab63ffd42346ad3d751b8ea53eed11a865c4` |

## 原件与可审交付

所有原件位于：

`D:/Maple_Workflow/MapleSU/.scratch/sdk-complete-repair-20261128/ab/source-support-implementation-20261128/`

- `build-ultra-manager-claim.before.py`、`BEFORE.json`：修前原件。
- `RED-TEST.log` / `RED-TEST.json`、`red-build/actual/support/`：原生产失败和实际编译原件。
- `GREEN-TEST.log` / `GREEN-TEST.json`：原始方法的首次修后真实构建通过。
- `GREEN-BOUNDARIES.log` / `GREEN-BOUNDARIES.json`、`green-boundaries/support-report.json`：完整专项回归与最终配对 metadata。
- `green-boundaries/actual/support/`：最终 ELF、bin、object、disasm、build.sh、build.log、staged sources、`source-abi.c` / `.o` 及来源凭据。
- `green-boundaries/bootstrap-only/`、`green-boundaries/bootstrap-only-report.json`：家族 override 使用的 bootstrap 单独重建合同。
- `green-boundaries/negative-abi/`：三份错误头文件样本、真实编译原日志与命令/退出码。
- `ADJACENT-RETIREMENT.log`、`ADJACENT-CURRENT-SOURCES.log`：相邻验证原日志。
- `PRODUCTION.diff`、`RESULT.json`：只包含本次 builder / 专门测试的差异与完整 SHA 清单。

| 交付项 | SHA256 |
| --- | --- |
| 修前 builder | `38a09397f94c1a9aceafa9e1fa1d688a0a6a9519b71c1e4b739b4988130a428c` |
| 修后 builder | `9226aa5dbb4f25c2985173848f2a5f9f410ecf127cd5544b90a0de05c31451d9` |
| 专门回归脚本 | `cb175339ddc4facd2a1d4e8674b6aa35fddbc050b0a1dd8a1984a73723d404d1` |
| `PRODUCTION.diff` | `41ae6345de96b73aa105097bda9ec61f24c4916039566b3d9f875ffe83735df0` |
| `RESULT.json` | `0427c357f71505188ae54578c289e8e2324ec6bf9f71fe6efeaffaa5f45c6e3a` |
| 最终 `support-report.json` | `6543919bd60a6607df4b6e7539be837e9aae69536abedfb0a9833c79ab3885c6` |
| 最终 `source-inputs.json` | `41328c8f4933019a7679eda5f98605f644492b54fba0f7a6928cbbe7a7d9c565` |
| `source-abi.c` | `cccd54465f70fe4ced4625b2dca604a37a5a26fe31c1a2c9f921f6ed6afb7ab4` |
| `source-abi.o` | `5c16f782303af0ded27b022ce868586f0400827515495fa447f4cd9dca6cbbee` |

## 结论边界与后续归属

本次结算为生产 source 双入口及 ABI facts 导出修复、真实独立 support 编译通过。消费者联调、两次 clean 完整 SDK、同代正式包/签名 APK、source 载体保留到 boot owner、真正 boot 与所有适用模式/功能/UI 的设备验收仍按主线逐原 ID 结算。本次未触 r2 冻结、原图/原包、设备状态，也未重提 `2026-11-27T18:15:46Z` 平台中止动作；此前容量分析和 source 生命周期缺口继续保留。
