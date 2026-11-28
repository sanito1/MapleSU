# 5.2.0 显式凭据公开 ABI 恢复

本轮已在生产兼容层恢复审计固定的 35 个旧公开 Key-taking 精确导出、7 个原 include 路径及适用类型声明。标准 Ultra 继续使用免 Key API。旧入口经真实 `maplesu_request_select_legacy` 选择已有认证路径，再委托现有唯一业务；Root、安装、SU、模块、ModuleControl、WebUI 和寄生业务没有复制实现。

交付根目录：`.scratch/sdk-complete-repair-20261128/legacy-abi/`。完整原始日志、前像、后像、生产补丁、逐符号映射与 SHA 见该目录的 `DELIVERY.md`、`DELIVERY.json`、`SOURCE-FREEZE.json`、`EXACT-SYMBOL-MAP.json`、`production.patch` 和 `VERIFICATION-INDEX.json`。

## 固定分歧及源码选源

用户确认旧正常 A 为 5.2.0，并指出切换 init_boot 后真正开始识别失败。本轮固定的窄分歧是：同一消费者使用冻结 5.2.0 原头编译，链接冻结 r2 归档时精确缺失 35 项；加入当前生产适配对象后 strict link 通过。这是 ABI 链接分歧证据，真实 boot A/B 首次运行分歧继续由主线追踪。

生产改动共 19 文件：9 个已有文件、10 个新增文件。260 个 manifest 成员保留；canonical manifest 和 jsonl 的 m053 选源均只在尾部增加 `src/maplesu/compat/keyed_exports_legacy_abi.cpp`。原历史 metadata、raw gate 与 allowlist 保留。本轮没有声明全部成员 raw gate 通过。

## 已执行验证

| 验证 | 结果 | 证据目录 |
| --- | --- | --- |
| 当前生产适配 TU，NDK 26.1 双 ABI | ARM64、ARMv7 均通过，各自 T35/35，额外强定义0 | `android-compile-r3/` |
| 冻结 5.2.0 原头 ARM 布局 | 双 ABI 通过；descriptor9232/align4，record9236/align1 | `original-layout-r2/` |
| 受公开头影响的 11 个生产源 TU | ARM64 窄编译通过；m256 更正测试命令 include 路径后通过 | `android-consumers-r1/`、`android-consumers-r2/` |
| 原头、恢复头编译同一消费者 | 各引用35；冻结r2各缺35；加适配后两者 `--no-undefined` 通过 | `link-r2/` |
| 真实 adapter、identity、m023、deadline TLS、cleanup | 237断言通过，ASAN+UBSAN；业务与 raw syscall 为显式 seam | `host-behavior-r6/` |
| 独立生产补丁 | 按原文件行尾保真生成，反向 dry run 通过；生产文件未变更 | `production-patch-check.json` |

宿主验证保原错误、COMMITTED、status/errno、Root 部分输出、嵌套和异常恢复、TLS 输入别名、callback/vector 所有权、字段转换、继承 deadline 与线程独立性。`function` sanitizer 项未启用。测试准备红、原布局假设红、旧 provider fixture 缺动态访问器头的准备失败、补丁行尾准备失败都保留，未计作生产或实机通过。

## 生命周期及验收边界

旧入口保现有16..1023凭据边界；认证仍由当前任务/boot的真实协议决定。正常 CLOSE 后清临时 Key 并恢复原线程 mode/Key。真实 CLOSE 未确认且 session 仍活时，现有 mode setter 保持拒绝；适配清临时凭据、保首错和 receipt，不强置会话、不盲重试。0 deadline 保留旧显式业务合同，继承的有效 deadline 与业务及清理共用。

宿主 seam 没有授予真实 Root、fresh legacy carrier、安装、模块或设备效果资格。正式完整 SDK、helper/四payload/backend/claim/JNI、同代签名 APK、两次 clean 构建与真正 boot/全部适用模式验收仍由主线统一完成。冻结 r2 只读，原 `2026-11-27T18:15:46Z` 平台中止边界保持。

本轮冻结后其他并发生产改动应按新 SHA 重新结算相应当前验证。例如后继 m023 UID 私有诊断及请求头变更，应在新目录重跑本行为闭包；旧 evidence 继续仅绑定旧来源。
