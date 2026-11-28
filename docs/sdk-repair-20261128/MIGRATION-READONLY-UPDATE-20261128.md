# 只读更正与跨机补包 · 2026-11-28

本文更正旧交接中超出直接观测的结论。新 main 中本文及接续入口优先；原 raw、旧报告、原验收和冻结基包按原字节保留。`REPO_ROOT` 为仓库根，`TRANSFER_ROOT` 为基包解压根，`UPDATE_ROOT` 为补包解压根。R01–R38 保留；R02 仅补齐仓库相对路径。

This update corrects evidence boundaries in the earlier handoff. Use the latest main documents and this update; retain original raw evidence, reports, acceptance ledgers, and the frozen base package unchanged. R01–R38 remain intact; R02 only clarifies repository-relative paths.

## command30：事实与推导分开

当前回执为有效 104B、status `-116 ESTALE`、flags3：initialized + **registry gateway bound**，未 started/published；fence0、installationFlags0、installation/runtime generation 全零，13 hooks、targetQualified1、start/target/cleanupError0。**104B 没有输出 installation.host、active、revision 或 dev/inode。** bound 不等于 installation 已绑定；当前 `runtime/ultra/identity/kernel/manager_su_runtime_factory.c:853` 先置 bound，随后 bind_lifecycle 失败仍可保 initialized/bound。

“当前 host 没有有效 active installation 登记”只是结合当前源码的待证推导。`msu_su_runtime_status_get:487` 先核 host，`:490` 再核 active/flags/fence；尚未区分 host 不同、active/flags/fence 或未 commit。`liveKernelSourceBound=false` 保留，当前源码解释原值不证明整个 live resident 与当前源逐字一致。startError0 不证明从未 BEGIN：enroll、expected-state、helper 入口或准备 stage 可先失败。SDK `-19997 ERR_MODULE_ROOT_KEY` 是 ESTALE 映射，不是缺手动 Key。

The 104-byte command30 frame proves initialized/gateway-bound and not started/published, with the values above. It does not expose installation host, active, revision, or inode identity. Missing valid active registration is a source-assisted hypothesis, not a directly read field. Keep `liveKernelSourceBound=false`; startError0 does not prove BEGIN was never attempted. The SDK RootKey error is the ESTALE mapping.

live helper 为 1,784,952B / `070f5a4813c623237aa28392cf2d8768347e4d494761a91d492910122f987b29`；r4 staged helper 为 1,789,992B / `f751bd3fc5bcf87c3def4c4ad572ad18cfe2779fda59063bdba9c65420b23d7d`。只证不同代，不独立证明最早首因、未升级、BEGIN 错误或缓存原因。

The live and staged helpers differ in generation. This does not independently identify the first cause, a missed upgrade, a BEGIN error, or a cache issue.

## 下次只读入口及尚未实施的接线

应使用**普通 authenticated Owner session 的 command28/action1/232B**：SDK `runtime/maplesu-sdk/sdk/src/kernel_request/module_base_kernel_request.cpp:1651` 的 `kernel_module::maplesu_request_owner_installation`；内核 `runtime/ultra/identity/kernel/manager_installation_state.c:224`、`:295`、`:299` 仅锁定、检查 ready、复制当前内存 state、解锁，ready 不足返回 EOPNOTSUPP，不 enroll、不读写 xattr。`runtime/ultra/identity/kernel/manager_management.c:3899`、`:4022`、`:4084` 保当前 session/epoch 和协议校验。Root session 与 helper session 均不适用，不先提升该观察会话。内存快照不替代磁盘、helper 执行或 SU 启动证明。

**helper/vendor 同名 INSTALLATION_READ 有副作用**：`runtime/ultra/identity/kernel/manager_installation_state.c:550` 可 enroll，commit 的 `:278` 写 `trusted.maplesu.install.host.v1` 并保目录/helper inode，revalidate 失败可经 `:373` 标 stale、撤消费者。`runtime/maplesu-sdk/sdk/src/helper/helper_boot.cpp:61` 的 locate 先调用它；为读状态执行 helper 还涉及 lock/log/boot。不要启动 helper、清 guard、reconcile、重放 unknown submission，或调用 COMMIT/REVOKE/VENDOR_BEGIN 来“观察”。

Use command28 READ in an ordinary authenticated Owner session. Its kernel installation handler copies current memory state without enrollment or xattr access. Root/helper sessions are unsuitable. The helper/vendor operation with the same READ name can enroll, write the host guard, or mark stale and revoke consumers; executing helper is not a read-only observation.

r4 没有 command28 Java/JNI getter。实际 bridge 动态符号没有 private owner_installation/owner_channel/owner_close/operation_deadline 出口；独立 test `.so` 静态链接 SDK 会产生独立 TLS/owner binding/deadline，其结果不证明借用原生产会话。最小后继是独立冻结 debug overlay：固定 test-only READ JNI 编入生产 bridge 同一 native target，加测试声明，重新冻结同代 app/test；单重打 test APK 不足。保持 borrowed session，仅本次新建 session 由本次 close；原 read/close/errno/effects 和 Java/JNI/native/Root/清理共用单个绝对 10s deadline，最终发布一次。

同轮重新调用当前 helper getter 后，才用本次 namespace/路径读取两个固定 xattr（160B/88B）、原 helper 标记和有界日志；保 descriptor/no-follow、owner/type/nlink、读前后 identity，直接 fgetxattr，lock 只读 metadata，不 create/flock，日志每件最多尾 16KiB。完整最小方案见下表原件，状态 **NOT_IMPLEMENTED_NOT_BUILT_NOT_RUN**，无新 JNI、构建或设备结果。

The proposed same-target test-only JNI is not implemented, built, or run. It requires a newly paired app/test generation and preserved session/receipt/deadline semantics. Read current paths and protected records only through the documented bounded plan; historical paths do not supply current evidence.

## UI 预检与本轮资格

r6 刷新移出图卡后仍位于 `home-original-status` 外层 Column 的 tag 后代；三卡 `home-three` 同样含 footer。设备测试按 tag 后代计数，原 **4/7 下限没有因此确定性失配**；不降低下限、不删断言、不把按钮移回卡。待补独立图卡/footer 几何及不重叠、正方形最小高度与大字体增长、Ultra 组件失败入口顺序及 Settings 点击。fixture 固定 KSU，且 `bottomInnerPadding=0.dp`，不覆盖真实浮动底栏遮挡、滚动和触区；窄屏/字号/方向仍需实际产品页。host banner 尾标过期使检查范围扩大，尚非已证确定性失败，可仅收紧区间。

The original 4/7 text thresholds remain structurally compatible. Outstanding checks are independent card/footer geometry, square minimum height with font growth, Ultra failure navigation, and the actual product page with its bottom bar. Static preflight grants no rendering or click acceptance.

r5 只重复普通只读设备基线；boot、main/test SHA 与 r4 相同，deviceWrites0/rootRequests0。四事实仍并列：一次生产 SDK Root id0（128.361ms）；command23 EAGAIN（Root0/read-19999 errno11/close0，28.406ms）；上述有限 command30 事实；未授权 testUID10499 的真实标准 su exec ENOENT（未启动/未超时，outer200.902ms/inner0.761ms）。未授权基线不授授权后 SU 红。无新增生产修改、构建、安装、授权或镜像动作；r6 未入 r4，219 联合、Release、两 clean、真正 boot 和 465 完整原验收仍未通过/NOT_RUN。`2026-11-27T18:15:46Z` 原边界与 UNKNOWN_SUBMISSION 保持。

r5 adds read-only baseline evidence, not a new product generation or acceptance. The four facts remain separate. Authorized target-app SU, unified regression, Release, two-clean, real boot, and all 465 full original acceptances remain pending/NOT_RUN.

原件均相对 `.scratch/sdk-complete-repair-20261128/continuation-r5/`；补包按原字节收录：

| 原件 | bytes | SHA256 |
|---|---:|---|
| `device-baseline/RESULT.json` | 2250 | `87d20a6bc5914bf62e123f4d61ba49a725a0579f1785d036a3baafe7ebe70cd4` |
| `install-read-plan/HANDOFF.md` | 6338 | `aa1007ef82bd21af6310e710ac48e6908db193e6dd10db1471bf3bef2a28b5e2` |
| `install-read-plan/RESULT.json` | 19885 | `9e3e0d9ba5cdb8b60edf75b1b7182a302ad0bf88bd50191849f7529b29a0cd7c` |
| `ui-consumer-preflight/REPORT.md` | 7652 | `3886336ca934a1a47ba3b4d97c3c20095d450be97e22c8aeb439af6e1a7efbfc` |
| `ui-consumer-preflight/NEXT-DEBUG-MINIMUM.json` | 2077 | `1638b588d04ec3522e531c636e244fe41bfd3b9494456d983b0470eaec9a9411` |
| `ui-consumer-preflight/RESULT.json` | 2133 | `29a5dc3c87a6b103c74e6c5496ddbeaf2d329b723e3b1994747d57cff568942f` |

## 固定基包与新补包

基包 `MapleSU_Transfer_20261128.zip` 固定提交 `09ad9c68eef396a30df65fd8cef925cc440dec97`，1,891,937,326B，SHA256 `f5598eb3e30d419a63f168f0cbdb581f579f11fea74f56abc4c3b32b3340ed35`；顶层 `MapleSU-Transfer-20261128/` 即 `TRANSFER_ROOT`。其 `TRANSFER-MANIFEST.json` SHA 为 `34ae650220b1eeb32115723de658c17253b067e6dc7938d9af1d03c30e2248cb`。基包、原 source/checksums/Git bundle 不改，仍属 09ad 检查点。

补包 `MapleSU_Transfer_20261128_Update.zip` 顶层 `MapleSU-Transfer-20261128-Update/` 即 `UPDATE_ROOT`，以 `UPDATE-MANIFEST.json` 绑定本轮文件与新 main，`repository/MapleSU-main-update.bundle` 承载增量 Git。六份新交接文档从最终新 main 的 Git blob 导出；补包另含 r5 原件、README、Python 3.11+ 校验及显式恢复脚本。新提交、push 与补包 ZIP 总 SHA 以主线最终回执为准，本文不预填未生成值。**新 main 文档优先；基包文档及旧 HANDOFF 清单/SHA 是历史检查点，不覆盖本轮六文档。**

The base ZIP stays bound to 09ad and its original checksum set. The update carries the newer main bundle, six documents exported from that main, and r5 evidence. Use the final delivery receipt and update manifest for the new generation; old base checksums do not validate updated documents.

按补包 README 执行校验；下列为已固定接口：

```text
python verify_update.py --zip UPDATE_ZIP --base-zip BASE_ZIP
python verify_update.py --root UPDATE_ROOT --base-zip BASE_ZIP
python verify_update.py --root UPDATE_ROOT --restore-r5 REPO_ROOT/.scratch/sdk-complete-repair-20261128/continuation-r5
```

恢复先核补包全部文件 SHA；目标已存在且内容不同则停止，不覆盖。脚本不执行设备、构建或 Git 动作；离线 bundle verify/fetch/ff-only 以最终补包 README 为准。先恢复基包已有证据，再按补包显式恢复 r5，保原件和他人改动。

Verify every update entry before explicit restoration; stop on conflicting existing bytes. Follow the final update README for offline Git steps. Restoration scripts perform no device, build, or Git actions.
