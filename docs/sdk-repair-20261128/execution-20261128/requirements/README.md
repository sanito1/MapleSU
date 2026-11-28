# 本轮逐原 ID 执行账本

此目录在原 `inputs/` 之上记录本轮证据，原文、原 ID、顺序、原勾选、原失败和原验收步骤均保留。`REQUIREMENTS-EXECUTION.jsonl` 的每一行同时携带完整原 ledger record 和 matrix contract；此说明与短索引只用于导航。

当前账本有 465 行：119 主需求、90 反馈、142 验收、50 KPN，以及 20 约束、20 条件组、12 追加条件、12 近期记录。原 80 主项与 20 场景组（29 个原子项）仍在各自原 ID 下；64 条持续/追加已包含在 465 内，未重复加总。

本轮完整原项验收通过为 **0**，465 行完整原验收均记 `NOT_RUN`。这表示完整原标准尚未收齐，不据此断言对应生产实现缺失。生产源码、实际选源、主机执行、正式产物、设备与性能各自记账；局部绿色不自动提升其他层。

## 生成和校验

在仓库根目录执行（Windows 本机使用实际 Python launcher）：

```powershell
$env:PYTHONIOENCODING='utf-8'
py -3.12 docs/sdk-repair-20261128/execution-20261128/requirements/collect_current_evidence.py
py -3.12 docs/sdk-repair-20261128/execution-20261128/requirements/build_ledger.py
py -3.12 docs/sdk-repair-20261128/execution-20261128/requirements/validate_ledger_integrity.py
py -3.12 docs/sdk-repair-20261128/execution-20261128/requirements/build_reading_coverage.py
py -3.12 docs/sdk-repair-20261128/execution-20261128/requirements/build_platform_stop_audit.py
py -3.12 docs/sdk-repair-20261128/execution-20261128/requirements/freeze_delivery_manifest.py
```

- `build_ledger.py` 校验 17 份 portable 输入的大小/SHA、465 原 ID 唯一性与各轴原顺序，并核原行、原记录与 matrix 合同。`ID-INDEX.csv` 可按原 ID 检索，完整条件仍在 JSONL。
- `collect_current_evidence.py` 仅索引已存在且有 SHA 绑定的真实收据。同一 evidenceId 内容变化会使生成失败；后继结果使用新 ID，旧红例、旧绿例和准备失败继续保留。
- 每次生成按收据 `sourceBindings` 对当前实际源码 SHA。源码已变化的历史收据保留 `changedOrMissing`，相关 lane 记 `PRIOR_OR_UNBOUND_INPUT_EVIDENCE_ONLY`，旧绿不冒充当前输入通过。
- `validate_ledger_integrity.py` 仅在 `.scratch/sdk-complete-repair-20261128/requirements/` 隔离副本执行。已验证正常副本 465 行/0 完整通过，并保留字节篡改、传输哈希同步后的标题篡改、传输哈希同步后的删 ID 三个预期失败。实际原输入及原 CSV 前后 SHA 一致。当前收据位置与 SHA 在 `INTEGRITY-VALIDATION.json`，不授产品通过。
- `READING-COVERAGE.json` 绑定完整阅读收据、固定原文和实际行范围；`freeze_delivery_manifest.py` 在原文覆盖完成后生成本目录、阅读收据、已索引执行收据及原日志的 `DELIVERY-MANIFEST.json`。清单不自包含自己的 SHA，交付时另行报出。
- `PLATFORM-STOP-AUDIT.json/.md` 绑定原中止 recovery、failed turn 命令摘录和当前默认启动逐函数可达链。当前 Root/procattr 是产品工作子进程路径的源码事实；审计设备动作 0，不补造原被拒的下一命令，也不将原边界扩大为所有设备动作。当前正常产品 Debug 安装、默认启动和功能验收按最新人类交办推进，旧专用 observer/procattr 诊断不复跑。

## 输入来源差异

`INPUT-INTEGRITY-FAILURE.json` 与首轮原失败日志保留。后继 `INPUT-SOURCE-VARIANTS.json` 明列 7 个直接比较差异，原 false 比较结果未涂改为 true：

- `I001/I002/I003`：portable CSV 的 `evidence_path` 规整为 `WORKSPACE`，原 ledger 仍保存规整前 record digest。本机现有原 CSV 的完整 SHA、字节数及逐记录 digest 已独立重导匹配；可迁移账本不以历史大包可用作执行前置。
- `CONSTRAINT-08/09/19/20`：ledger/matrix 保留后继修正文稿，`CONTINUOUS-CONDITIONS.json` 另保旧变体。当前主需求原文第 312/313/325/327 行的全文、正文 SHA 与 matrix 完整记录独立匹配。旧文字、旧行号和 `historicalOriginal` 同时保留，未删除历史来源。

`INPUT-INTEGRITY.json` 分开记录 portable 字节校验、原行/记录校验及来源变体。来源差异解释只解决账本基准问题，未提升任何原验收。

另保留 `ORIGINAL-HASH-COVERAGE.json` 明列的 32 个历史 digest 缺口：20 个 `originalAcceptanceSha256`、12 个 `originRecordSha256` 尚未从独立历史 raw record 重导。本轮已核当前展开记录和固定原文行，不把二者宣称为该 32 个历史 digest 的独立重导。

## 已索引的局部执行收据

以下是本目录建立时的 8 份收据；当前集合以 `EVIDENCE-OVERLAY.jsonl` 和 `SUMMARY.json` 为准。收据均为主机范围，Root 授权/OEM/系统效果或 gateway 等 fixture 范围在各条完整记录中明列，均未取得正式 SDK/APK、实际 boot、Android Root/SELinux、UI 或设备时延资格。

| evidenceId（均带 `-20261128`） | 已发生的范围 |
|---|---|
| `NORMAL-CURRENT-INFO-RED` | 所选 native info 真实函数 12 断言，保留旧阳性缓存下 9 个失败 |
| `NORMAL-CURRENT-INFO-GREEN` | 同 12 断言通过；后继单快照 JNI/消费者为另一输入代 |
| `OWNER-ROOT-RECEIPT-RED` | 完整生产 probe/fork/pipe，EACCES 复现 Root 已生效而回执丢失 |
| `OWNER-ROOT-RECEIPT-GREEN` | 私有共享回执下 7 独立场景通过；授权与 Root 效果仍为 fixture seam |
| `SDK-ROOT-VENDOR-ORDER` | m060/m046 真实主体与 Linux fork/pipe/popen 回放，m070/auth/OEM 为 fixture |
| `INSTALL-STATE-LIFETIME` | 11 Mutation 场景，真实目录/xattr I/O；gateway/lifetime/publication 范围见原收据 |
| `KEYLESS-INSTALLER-PREPARATION` | installer TU/真实 publisher 先达 27 检查，metadata fixture 缺 3 新依赖声明导致整体 exit 1，记 `PREPARATION_FAILED` |
| `MANAGER-UNIFIED-RED-R1` | 22 完整生产 Kotlin 源 K2/Compose 编译，68 类/679 项/2 脱敏失败；保留 source drift |

执行收据自身有 SHA 绑定，生产源继续修改后应重跑对应真实执行并追加新 evidenceId。仅重跑账本生成不产生新的生产执行结果。

后继已追加 7 份收据，当前共 15 份：760 项统一回归原 1 失败、Java deadline 原 11 项/2 失败及真实 Java/JNI 后继 11/0、6 项真实 VM 烟测、22 项 native deadline、UI 页调度原 19 项/1 失败，以及 Home/bootstrap 详情链原 18 项/2 失败均分别保留。Java/JNI 后继仅闭合相应 host 准备路径，原 760 项收据仍为失败；失效的输入绑定按当前源漂移保留。以上均不授设备 Root、UI 点击/视觉、整轮 10 秒或正式产物资格。

## 最新用户线索与原边界

`USER-STEERING-20261128.json` 精确保留用户线索：“旧正常A5.2.0真正boot全部正常；免Key之后逐渐异常，init_boot引入后真正识别不到。”它是 `USER_REPORTED_SEQUENCE_EXACT_ARTIFACT_BINDING_PENDING`，关联原 ID 保持，不覆盖历史失败 B。A/B 的 APK、SDK/helper/JNI/backend/claim、签名/fullUID、固件、实际 boot/槽位及安装状态尚需精确实物配对，单段 Root 旧证据不替代完整正常 A。

原 `2026-11-27T18:15:46Z` 平台中止边界保持，受阻授权/SELinux动作未自动重提。阅读收据与隔离账本验证不调用该动作。

最新正常产品 Debug 安装、默认启动与真实功能验证继续按人类直接交办推进；旧专用 observer/procattr/SELinux 诊断命令保留原记录。`USER-STEERING-20261128.json` 分开记录执行顺序与本轮 UI 优化原话；当前显式 UI 指令允许所要求的展示改进，原布局约束文字和原 ID 保留。`UI-ORIGINAL-ID-ANCHORS.json` 提供相关 11 个原 ID 导航，全部原验收仍从完整 JSONL 读取。

实际开发要求位于 `docs/sdk-repair-20261128/SDK-COMPLETE-REPAIR-DEVELOPMENT-20261128.md`；用户早先所指 `docs/development/` 同名路径在当前检查点不存在。本目录引用现有 portable 原文及其 SHA，不另造重复源。
