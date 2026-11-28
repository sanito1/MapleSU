# 标准免 Key 与 5.2.0 显式 ABI 的生产交付 gate

本轮修复完整 SDK 的生产交付判定，使标准免 Key API 与已恢复的 35 个精确旧公开 ABI 同时接受实际来源、归档成员、签名和双 ABI 验证。标准消费者继续禁止依赖旧凭据入口；只有本次完整验证通过的兼容符号对才参与归档退役项过滤。

证据根目录：`.scratch/sdk-complete-repair-20261128/legacy-keyless-gate/`。本轮没有更改真实完整 r3 归档或其 exit 7 原报告；独立重新验证由构建线另目录执行。

## 首次分歧与生产修复

恢复 35 个旧公开 ABI 后，原生产 classifier 对实际 r3 归档仍产生 29 个问题：8 个精确退役符号和21个旧参数 ABI。标准免 Key probe 本身没有引用这些兼容入口。原始结果保存在 `ORIGINAL-RED.json`；该结果不是运行时 boot A/B 首错。用户固定旧正常 A 为 5.2.0，指出切换 init_boot 后实际开始识别失败；该真实载体问题由主线单独验证。

固定合同 `sdk/tools/explicit_legacy_abi.json` 保留每个原迁移行的 `ordinal`、`line` 与原 member，指定生产 provider 为 m053 的 `keyed_exports_legacy_abi.cpp`。同一 `explicit_legacy_public_abi.cpp` 分别消费冻结 5.2.0 原头与当前恢复头。原成员比较、历史报告和标准免 Key probe 均保留。

| producer / 函数 | consumer | 输入与输出 | 本轮核验 |
| --- | --- | --- | --- |
| `build.py::stage_keyless_public_abi` | `stage_explicit_legacy_abi` | 完整归档、标准 probe 的真实未定义符号、实际 cxxfilt 映射 | 标准 probe 的旧凭据或兼容 ABI 依赖导致失败 |
| m053 原 `compile` / `compose` receipt | `stage_explicit_legacy_abi` | manifest、生产 adapter TU、全部私有依赖、原 object、归档 member | 选源、源码、依赖、object、compose 输入和归档字节逐段配对 |
| 全归档 `llvm-nm -A` | `archive_legacy_providers` / `explicit_legacy_abi_problems` | 35 项的实际 provider 和 kind | 每项恰好一次 m053 的 T；错 member、缺失、重复、弱定义失败 |
| NDK 新编译 adapter 与同一消费者 | `explicit_legacy_abi_problems` | ARM64 / ARMv7，各 adapter、原头、当前头，共6个 probe | 每 ABI adapter 恰好35项 T；原头、当前头消费者均精确引用35项；额外 strong、缺 ABI、缺项失败 |
| 两个 ARM64 原头 / 当前头 probe | 完整真实 r3 归档 strict link | `--no-undefined --no-gc-sections` 共享对象 | 全链路实际链接；原 m053 adapter object 的强导出再与新编译 adapter 比较 |
| 已验证 `explicit.symbol_signatures` | `retired_api_problems` | exact raw + 实际 demangle pair | 仅完整 proof 通过后传入；默认调用保持原严格行为，未知 pair 与错签名失败 |
| `stage_gate` 与独立新 gate receipt | `scripts/source_sdk_delivery.py` | 实际文件、nm、ELF、依赖和原归档 | 构建线独立消费者复核，不仅信任 status；完整重验结果另记录 |

## 合同来源绑定修复

只读互审发现两个真实窗口：explicit 阶段解析合同后，原实现直到6个 probe 编译结束才记录合同当前 SHA；外层又重新读取磁盘合同生成批准集合。这会把晚到字节的 SHA 配给先前解析内容，或将未经本次验证的新映射用于退役项过滤。

R2 在读取前保存合同 identity，直接核对实际解析 bytes 的 size / SHA，读取后和验证结束再复核同一 identity。receipt 保留初始绑定。外层只消费本次 `explicit.symbol_signatures`，移除第二次合同读取。完整 gate 的初始 `input_snapshots` 同时纳入固定合同和旧头消费者。

`TOCTOU-RED-R2.log` 保存两个修前行为失败；修后 `DIRECT-TESTS-R2.log` 的14项测试通过。第一次测试准备调用的缺参错误保存在 `TOCTOU-RED.log`，不计作生产首错。`SOURCE-FREEZE-R1.json`、R1 补丁与原日志继续保留；R2 用独立 `SOURCE-FREEZE-R2.json` 和 `production-r2.patch`，反向 dry run 通过。

## 已有证据及资格

- `REAL-R3-SOURCE-PREFLIGHT.json`：实际完整 r3 m053 的 source / unit object / 私有依赖 / compose / archive member / exact35 provider 只读核验全部通过。
- `SOURCE-FREEZE-R2.json`：固定5个修改文件、14项主机测试、修前行为日志、补丁与原归档 SHA。它保留生成时的 pending 状态，实际后继终态另附于 `REAL-R5-RESULT.json` 和 `DELIVERY.json`。
- 原完整 r3 为260 members、280 TU、compile fail0、四个源码 payload、reference copy0、final archive stability true；其原 exit7 / 29 red 保留。
- 新 m023 / 私有请求头之后，完整 legacy 宿主行为闭包已在 `legacy-abi/host-behavior-r7-uid-current/` 独立重跑：237断言、ASAN+UBSAN通过，sourceDrift为空；业务与 raw syscall 使用明确 seam，`function` sanitizer 未启用。

本轮资格限生产交付 gate、明确来源的主机行为和独立构建验证。两次 clean、同代正式 SDK / helper / payload / backend / claim / JNI、签名 APK、真正 boot、真实 Root / SU / 模块 / WebUI 与 UI 环境验收由主线分别结算。原 `2026-11-27T18:15:46Z` 平台中止边界保持。

## 真实完整归档后继终态

构建线使用 R2 的5项 gate 工具，在独立 R5 目录对原完整 r3 归档重新执行生产 gate，终态为 PASS，耗时93.752秒。整库 `--whole-archive --no-undefined --no-gc-sections` 链接、135项标准公开依赖 probe、ARM64 / ARMv7 的6个显式 ABI probe、两个原头 / 当前头 ARM64 strict link 与独立消费者均通过。每 ABI adapter 为 T35/35；原头、当前头各精确引用35项。归档、原29MB报告、5个工具及2,768个原源码输入前后均未变化。

| 原件 | SHA256 |
| --- | --- |
| `D:/MapleSU_Debug_20261128/r2/source/.debug/sdk-gate-revalidation-r5/GATE-REVALIDATION.json` | `9171bbaa2c0a48a6bb78a71a070e7ac4d29c2123a3c72de7cd0756d5ae234144` |
| 同根 `report/gate-result.json` | `a166378d1bced845663fdb32c8928352db7593f33d5c657377113132aeff38bb` |
| 原完整 r3 `sdk-build-r3/out/libkernel_module_kit_static.a` | `cc27b6a5f5198d73f8771c67e2992285cd1114fc17d850865959027b55a96d16` |
| 原完整 r3 `sdk-build-r3/report/build-report.json` | `ccbd035d8ed3da96c575ae5021d78258ba130e5e5ac6fd0f877019d550b43c62` |

R5 的新 gate 为 PASS；其历史等价比较仍是177 pass / 83 fail，`reference_equivalence=false`，未被改成历史等价通过。R4 的 Python 3.12 缺少 `elftools` 准备失败另目录保留；R5 使用具有完整依赖的 Python3.14。该收据明确 `formalRelease=false`、`cleanReproducibility=false`、`freshClaim=false`、`runtime_acceptance=false`，JVM及设备动作均为0。
