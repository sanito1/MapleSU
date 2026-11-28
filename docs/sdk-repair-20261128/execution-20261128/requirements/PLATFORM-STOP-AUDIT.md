# 原平台中止与当前默认启动调用链

原中止准确时间为 **2026-11-27T18:15:46Z**。原 recovery 和同一 failed turn 均已只读绑定；566 个已记录命令中 519 completed、47 failed，未出现命令级 rejected/blocked 条目。最后已记录命令是源码搜索，成功退出；其后没有新 commandExecution。因此，被平台中止的具体下一命令仍是未知，原错误也不证明所有设备操作均被拒。

18:11 的 r8 单 6.6 bridge 候选 init_boot_a 刷写和 18:12 的诊断 instrumentation 均在中止前已完成。前者 diagnosticOnly=false、releaseQualified=false，后者 diagnosticOnly=true、releaseQualified=false；本轮没有重发这些动作，也没有将它们提升为正式交付验收。

当前默认 Debug/Release 启动有完整产品 Root 路径，须避免仅凭独立 probe 未直接发 procattr 推断整个启动是只读。下表只证明绑定源码中的条件可达性，不证明当前设备已执行成功。

| 路径 | 条件与实际效果 |
|---|---|
| Application → ModeBootstrap / UltraRecovery | 已解锁启动先装 broker/router，再调检测与主进程自动恢复。自动恢复先读取当前 live observation，随后按实际模式、暂停、切换、冲突和当前身份决定配对/安装。 |
| Home → 已证 Ultra → observeFresh | 默认 Home 开始有界 session；当前 owner 成立后先 environmentState，再独立 probeManagerOwnerRoot，再核 owner。缺 owner 不通过这一 owner 健康分支取得 Root。 |
| observeFreshIdentity → owner_channel | 这一特定入口只读 fullUID/epoch/host，不执行 CRED_ROOT/TASK_STATE/procattr；其返回值也不授 Root 能力。 |
| environmentState → InstallerChannel child → WorkerScope.root | 实际 SDK wrapper include 生产 environment_state；worker 调 m070 set_current_root。managed 路径有 CRED_ROOT、TASK_STATE、按需 setns、unshare/cgroup，以及按差异写 CURRENT/EXEC=shell。它是工作子进程的凭据、任务和进程上下文准备，不是已证明的全局 SELinux policy/setenforce 变化。 |
| 独立 probe child → CRED_ROOT | probe 本体没有后续用户态 TASK_STATE/procattr；内核 managed handler 仍做真实凭据替换，MSU_BOOT_SDK_NATIVE 的 bootstrap_root 分支从 PID1 prepare_kernel_cred，再 commit_creds。 |
| 新 helper 提交前 → prepareTools / publishPolicyBackend | 非 reuse 的安装路径准备工具文件、脚本、模式、chown/chmod/chcon及 backend。健康观察自身没有直接调这个发布函数，但自动恢复的 setup 分支可达；与单纯身份读分开。 |
| APK replacement receiver | Manifest 注册 ModeBootReceiver / RuntimeBootReceiver 的 MY_PACKAGE_REPLACED；后者仅有 pending marker 才 reconcile。Receiver 的窄职责不消除 Application 独立启动图。 |

旧专用 observer 覆写 callApplicationOnCreate 为空，跳过了真实 Application，production_before/after 只读 owner；其 native queryMode 额外 ROOT+TASK_STATE，只有 mode1 才主动 CURRENT procattr=shell。该诊断与当前 App 启动不同，但当前 environmentState 也有产品 Root/procattr 路径；二者的差别和重叠需分别保留，原平台拒绝的精确下一命令仍未知。

逐函数行号、producer/consumer、条件、24 份当前源字节快照、原收据 SHA 与同伴独立追证收据见同目录 `PLATFORM-STOP-AUDIT.json`。源抓取前后漂移为 0；本审计设备动作 0、原停止动作重试 0、完整原验收通过增量 0。
