# SDK 当前选源的共享 deadline、Root 回传及 fork 生命周期

本记录只结算本轮实际生产源码、选源与主机证据。正式 archive、同代 JNI/APK、真正 boot、实际内核时延、设备 UI 与原 ID 验收由主线分别留证。本记录中的“前像”是本轮开始时的源码候选；它不代表用户确认的旧正常 A（5.2.0）。

证据目录：`D:\Maple_Workflow\MapleSU\.scratch\sdk-complete-repair-20261128\deadline\sdk`。

本分工未执行设备授权、SELinux、刷写或平台中止动作；`2026-11-27T18:15:46Z` 边界保留。

## 已落实的生产变化

- `runtime/ultra/authorization/request_context.cpp` 定义 hidden C ABI getter/setter：`maplesu_request_operation_deadline_nanos()` 与 `maplesu_request_set_operation_deadline_nanos(int64_t)`。本轮 Debug r2 有效 260 成员 manifest、编译/组合日志和真实对象共同确认：该 TU 是 composed m023 的第 4 个组成源（`0023_3_request_context.o`）；m257 是 getter 消费者。值是 thread-local 的绝对 `CLOCK_MONOTONIC` 纳秒；setter 返回精确旧值。0 保留原显式业务合同；线程之间隔离，fork 子进程继承同一绝对值。
- 当前实际选源 m046 `src/maplesu/process/fork_pipe.cpp` 对页面 scope 的 FD 使用非阻塞传输和 `ppoll` 剩余预算；每次 EINTR/EAGAIN 共用原 deadline。部分 fixed-transfer 回执保留已传字节和 `IoError/ETIMEDOUT`。旧 `usleep(1000)` 重试移除。传入旧阻塞 pipe 时只在本次传输内变更 flags，退出恢复。
- m046 在创建 pipe 前和 fork 前检查预算；到期不创建新 worker。新 `ForkAdmission` 按 publication → managed-address 次序准入，reverse complete；当前生产 m023/m029 提供真实 gate，未选入的旧私有链接保留 weak 符号兼容。
- m023 `dispatch_kernel_request()` 在构包前和真实 syscall 前检查同一预算。入核后的 candidate、完整帧验证和 management effects 解析继续执行，保留已提交 Root 及原回执；没有在 syscall 后凭到期丢弃合法 COMMITTED。
- m023 managed-address pthread-atfork 锁新增一次 try 准入及同线程 depth 配对。争用返回 `EAGAIN` 且不 fork；outer SDK scope、Manager wrapper 与真实 libc atfork 可嵌套，父子分别释放持有层数。无页面 scope 保留原 atfork 等待合同。
- m257 实际 include 的 `runtime/ultra/boot/environment_state.cpp` 在 Root/文件读取前及 EINTR 迭代检查预算；缺证和超时保持 `Unknown`。同一 `maplesu_wait_environment_child()` 被 m055 environment state 和 m053 installed version 消费，子进程等待也使用原 deadline。
- m060 `maplesu_root.cpp` 的 parent receipt wait 接入同预算。页面 scope 下 shell 使用显式 PID/pipe/fork/exec，read 与 shell wait 有界；0 scope 继续原 `popen/pclose`。取消仍保原 Root receipt、shell/error、transport stage/code，缺失回传保未知，未自动重放。
- m060 精确选入 `sdk/include/maplesu_root_private.h` 当前接口和 canonical `fork_legacy_abi.h`；去除对同目录旧 utility 头的间接依赖。旧 `src/maplesu_core/maplesu_root_private.h`、旧类型、其 64 位布局断言均原样保留，没有以更换断言数字绕过 32 位错误。
- Helper vendor 帧的 `uintptr_t` 先扩为 `uint64_t` 再分高低 32 位，消除实际 armv7 的 shift-width warning。固定 wire、fullUID、原 24 字节 pipe 对象和公共 Root 函数签名未变。

## 真实 producer / consumer 与首次分歧

| 段 | 生产函数及 producer | consumer / 输入输出 | 前像首次分歧与当前处理 |
| --- | --- | --- | --- |
| scope → native SDK | m023 `request_context.cpp` TLS setter | m046/m257/m060/dispatch getter；输入绝对纳秒，0 继承原业务行为 | 旧实际传输没有读取 scope。现在直接使用同一线程值，不重新产生相对预算。Java/JNI scope 的设置与恢复由主线配对。 |
| 当前身份 → kernel | m023 `owner_raw_exchange()` / legacy `exchange_v2()` → `dispatch_kernel_request()` | 实际 syscall 221、18+18 selector、v3 response | 旧到期仍可新提交。当前入核前止步，原 `ERR_MODULE_TEST_CHANNEL` 与 `errno=ETIMEDOUT`；不将其解释为未安装。 |
| 入核回执 → Root | `owner_raw_exchange()` → `management_exchange()` | `RequestManagementReply`，CRED_ROOT/COMMITTED、stage/status/effects | 合法回执在 syscall 内到期后仍保存；测试直接在真实 syscall seam 复制回执后让 deadline 到期。 |
| Root → pipe | m060 `send_command_result()` → m046 真实 `write_*` | m060 `receive_command_result()` → m046 真实 `read_*` | 旧阻塞 read / EAGAIN / EINTR 无界。当前 fixed-transfer 保长度前缀和部分 payload 计数，超时报原 errno。 |
| pipe → child wait | m060 `receive_command_result()`、m257 `maplesu_wait_environment_child()` | 同一 PID 的 `waitpid(WNOHANG)`、pidfd/ppoll；旧内核 fallback 只等待该已存在 PID | 旧读失败后重新卡在 blocking waitpid。当前剩余预算等待；到期取消并仅非阻塞回收，未确认回收保持未知。 |
| shell read → close | m060 `open_deadline_shell()` / `close_deadline_shell()` | 同一显式 shell PID/group，真实输出、wait status、shell errno | libc popen 隐藏 PID，pclose 可越过页面期限。页面 scope 改用同一可追踪子进程；到期 SIGKILL 表示取消请求，不代表回滚。 |
| fork 锁 → raw fork | m029 publication try（另一分工）→ m023 managed try → libc atfork | `ForkAdmission`、Manager `__wrap_fork`，相同锁次序与嵌套 depth | 旧 m023 atfork 直接 lock，可在创建 worker 前阻塞。当前争用一次拒绝，不起新 fork。 |
| 环境读取 → 页面事实 | m257 `maplesu_environment_state()` → m055 / m053 | helper/version/当前 boot receipt；read failure → Unknown/原版本错误 | 到期、无响应、Busy 不形成安装否定；没有添加产品身份标签或强置 Ready。 |

## 前像与修后原始证据

所有 runner 输出含完整命令、源 SHA、source stable 判断。主机 syscall/凭据边界是显式 fixture，不代表设备 Root 成功。

| 范围 | 前像证据 | 当前证据 | 结果 |
| --- | --- | --- | --- |
| m046 完整 TU + m257 精确 wait body | `transport-fallback-red/results.json`，15 checks / 7 failures；约 160 ms 才返回 | `transport-fallback-green/results.json` | 15 checks / 0 failures；约 25 ms，ETIMEDOUT；含 partial bytes、EINTR、阻塞写满 pipe、flags 恢复、到期零 fork、TLS/继承/0 scope，以及 pidfd 缺失的旧内核 fallback。前像只注入 deadline TLS 以证明旧传输忽略期限；绿色直接链接真实 `request_context.cpp` TLS TU，未构建 composed m023 或完整 archive。 |
| m060 完整生产 source、m046 完整 TU | `root-red/results.json`，3 checks / 2 failures | `root-current/results.json` | 4 checks / 0 failures；真实原生产路径 include；Root receipt 已收到但 child 未退出时保 COMMITTED、output 及 timeout/Wait。原始前像只比较相同业务体和明确凭据 seam，不代表 A 包。 |
| m023 完整 source 与真实 m046 gate | `dispatch-red/results.json`，expired identity 仍发送 QUERY，预期断言失败 | `dispatch-final/results.json` | 303 seam assertions；expired 零提交、CLOSE 未提交且保 pending、原 Root receipt、syscall 内到期仍保 COMMITTED、真实 managed mutex 争用、两层 outer + libc atfork 父子配对、Helper vendor 原拒绝回执。 |
| 0 deadline 原协议与生命周期 | 原已有套件本轮重跑 | `keyless-current/receipt.json` | 3490 checks；fullUID/epoch/u64/批读/Helper/错误/不重放/撤销/线程；30 次冷线程 fork 与 inherited session reset 通过。 |
| Android 完整 TU | `android-tus/results.json` 保留真实 32 位编译失败与 shift warning；`android-tus-final/results.json` 保留首次依赖补齐失败 | `android-tus-final-r2/results.json` | NDK26/API31，arm64 与 armv7 各 6 个完整 TU，共 12/12；source stable。仅编译，不代表 composed archive 或设备。 |
| 32 位 Linux 同 ABI 运行 | `dispatch-host32/results.json`、`root-host32/results.json` | 保留待执行 | 固定主机容器缺少 32 位 C++ `bits/c++config.h`，编译止步。没有修改工具链头伪装通过；NDK 32 位完整 TU 与 32/64 跨 ABI 实际运行分开记录。 |

早期测试将 m060 body 复制到 `/work`，曾改变 quoted-header 的相对解析。最终绿色 runner 改成 include 原生产路径，并用 NDK 完整 TU 单独验证依赖；早期绿色保留为历史，最终引用 `root-current` 与 `android-tus-final-r2`。

`sdk/tests/run_root_vendor_order_test.py`、`run_p4_root_receipt_test.py` 的历史 helper 选源覆盖由 `root_return_resume` 另行修正为真实 m046。它们的最终报告以对应分工交付为准；早先 590 checks 不作为本代 m046 完整通过。

## 来源、接口与 diff

- 最终本分工 9 文件生产清单：`SOURCE-FREEZE-DEBUG-3.json`。`DEBUG-1` 是较早候选；本轮已启动的 Debug r2 实际快照与 `DEBUG-3` 的全部 9 文件 SHA 相符，见 `member-ownership-r2/RESULT.json`。主线仍须按实际构建 snapshot 绑定代次。
- 当前选源 / SHA / 前像 SHA / patch：`PRODUCTION-CHANGES.json` 与 `production.patch`。m023、m046、m060、m257 的 manifest 实际 sources 已记入 JSON。
- 原 5 个生产源修改前已保存到 `before/runtime/...`；Root command 注释前像在修改后以单一反向变更重建，并与此前独立记录的 SHA `a625e3fd4f51769e6b7826f579f597b9f80509ee34a34543cc578285318ff844` 精确匹配，重建来源明确写入 JSON。
- parent-owned 新 deadline C ABI 头包含在闭包清单中；m029 publication gate 与 Manager wrapper 属另一分工，须一起完成同代 archive/JNI 链接检查。
- `deadline-symbols-arm64.txt`、`deadline-symbols-armv7.txt` 是 NDK 两 ABI 单独编译 `request_context.cpp` 对象的符号表摘录；两个 getter/setter 均为 `FUNC GLOBAL HIDDEN`。这些摘录只证明该 TU 的符号，未证明 composed m023、archive 或 JNI 已含定义。
- 实际成员归属收据为 `member-ownership-r2/RESULT.json`，保全有效 manifest、编译/组合日志、compiler dependency 与完整对象符号表及 SHA。r2 有效 manifest SHA 为 `34eda001d506cb5508a6bd58baf3aa06efc3353904487f5e1f7ba4fa7d974be4`；m023 的 4 个实际 TU 是 request、kernel_read、kernel_read_legacy、request_context。真实 composed m023 对象中 getter/setter 各有 1 个 `FUNC GLOBAL HIDDEN` 定义；m257 的 aggregator 只 include `ultra/boot/environment_state.cpp`，两份编译依赖均无 context，其对象仅含 getter 的 `GLOBAL HIDDEN UND` 引用。团队先前的“m257 提供 TLS”是任务称呼误记，已以这些实际证据纠正。
- `PRODUCTION-CHANGES.json` 与早期主机报告保留当时冻结的 3-TU 声明；上述 r2 收据记录本轮实际 4-TU 组合，历史报告不覆写。完整 archive 内两个符号各唯一定义、hidden 可见性及最终 JNI 的解析/导出后验交构建分工记录，本收据不提前提升为打包闭包通过。

## 仍须独立证明的边界

1. 原始 syscall 一旦入核，用户态入核前检查本身不构成内核执行的硬时限证明。页面最终 10 秒、单 session/单飞/一次发布与 JNI/native/清理的实机时序，继续由主线按当前包验证。
2. `SIGKILL` 不是回滚；仅 `waitpid` 回收成功才授予有效 child status。到期后只做非阻塞回收；未回收的 worker、shell 与会话不宣称已清理。若 parent 取消 SDK worker 与 worker 取消 shell group 同时发生，shell group 的实际退出仍需设备证据，缺失 PID/最终回执保持未知提交责任，禁止重放。
3. 过期 CLOSE 不再同步入核；本地 `owner_management.session` 与 `uncertain` 保留，cleanup receipt 未完成。`CleanupReceiptScope` 保存原已提交 Root receipt。实际退出链源码是 `runtime/ultra/identity/kernel/manager_management.c`：`msu_management_init()` 注册 sched_process_exit → `msu_management_process_exit()` → `msu_management_task_retire()`；exec 也 retire 原 task lease。这只是生产链证明，目标设备注册、触发、资源归零与时延仍待验。
4. 32 位 Linux 主机运行、32/64 跨 ABI 协议实跑、正式 archive 的符号/打包闭包、两次 clean、同代 SDK/APK/镜像 SHA、原正常 A / 失败 B 的真正 boot、安装升级/Root/SU/模块/WebUI/UI 验收均独立记账。源码和上述主机绿色不会自动改动任何原 ID 的设备验收状态。
