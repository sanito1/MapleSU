# 全链路修复接续提示词 · 中文完整对应版

检查点：2026-11-28。本检查点已收最后设备事实，仍未宣称 Root/授权、正式包、真正 boot 或完整原验收通过。仓库根记为 `REPO_ROOT`，迁移包解压根记为 `TRANSFER_ROOT`；先读 `docs/sdk-repair-20261128/MIGRATION-HANDOFF-20261128.md` 的最终检查点与逻辑键映射。

最新限定先读 `docs/sdk-repair-20261128/MIGRATION-READONLY-UPDATE-20261128.md`。`UPDATE_ROOT` 为补包根；09ad 基包保原字节，新 main 文档优先，补包 manifest/最终回执绑定新提交。r5 仅重复只读基线，无新生产或验收晋升。

可直接复制以下正文交下一位 Agent。

本次main为source-only修复检查点，后继源码是否编译、入包与设备通过各自记账；它不是正式Release。历史无关未提交工作状态只保private迁移，不覆盖或混入本轮提交。

## 本检查点实际状态

以 `MIGRATION-HANDOFF-20261128.md` 的四事实为起点：SDK生产Root一次id0；UID表command23 EAGAIN；command30有效104B但factory status-116 ESTALE、仅initialized+registry gateway bound、未started/published；104B不含installation.host/active/revision/dev-inode，active登记不足仍属源码待证推导；独立未授权testUID10499标准su真实exec ENOENT。它们不等于Root全坏或已修好，目标授权后SU仍未通过。r4main/test已同签名实装，main SHA584076bff48e50dd799553b19799a862645944a6d6b5ca3f7a60f36ee8a2c5d1，test SHA3cd2594c9172b2ab53bdb129a8b6b4853c2ce8bd3e9004b26a09f4d27c9c4abd；冷启动1402ms，boot未变。

当前helper原getter读取成功不证明active/BEGIN；原signed任务实际LITE/init_boot/REBOOT_REQUESTED/历史boot，不是当前autoSDKreceipt。先用普通authenticated Owner command28/action1/232B补字段，再配对当前xattr/helpermarker；Root/helper会话不适用，helper/vendor同名READ可enroll/写host guard/stale撤销，排除出观察入口。r4缺该JNI，最小同bridge test-only方案仍NOT_IMPLEMENTED_NOT_BUILT_NOT_RUN，需新同代app/test。查UNKNOWN_SUBMISSION，不重放。Owner gate12/4→12/0及loader15/3→15/0只是冻结代主机资格；219仍NOT_RUN。后继Refresh22/3→22/0、UIr6正方卡及卡外按钮未入r4；mirror候选未应用。UI预检未证4/7文字下限失配；待补独立图卡/footer几何、Ultra失败Settings点击及真实底栏/窄屏字号。Release/两clean/真正boot/465完整验收全部继续pending。

## 全部执行要求

**R01.** 直接开展生产修复。完整理解需求后建立可验证目标，开启 Team 并按文件或职责明确分工；共享工作区保留他人修改。持续完成已授权工作，交付具体可复核结果，不仅交计划或概括“已修复”。

**R02.** 先读原入口：docs/development/SDK-COMPLETE-REPAIR-DEVELOPMENT-20261128.md；该路径实际缺失，已核对原件为 docs/sdk-repair-20261128/SDK-COMPLETE-REPAIR-DEVELOPMENT-20261128.md，不造同名副本。再读 docs/sdk-repair-20261128/README.md、docs/sdk-repair-20261128/CURRENT-STATUS.md、docs/sdk-repair-20261128/inputs/SDK-REFACTOR-REQUIREMENTS.md、docs/sdk-repair-20261128/inputs/SDK-REFACTOR-PROGRESS.md、docs/sdk-repair-20261128/inputs/DEVELOPMENT-MATRIX.json、docs/sdk-repair-20261128/inputs/REQUIREMENTS-LEDGER.jsonl 及其列出的完整原文。本文所有这些路径均相对仓库根。

**R03.** 最终目标：旧版刷真正 boot 后环境识别及全部原功能正常，升级后持续检查不到。固定真实旧正常 A 与新失败 B，找首次分歧，从实际生产源码恢复原能力，完成完整 SDK 与 Manager 配套、同代正式包及真实设备验收。

**R04.** 两份主文档、原 80 项/20 场景组、119 主项、90 反馈、142 验收、50 KPN 和 64 持续/追加要求按原 ID 全部处理。20 场景组内 29 原子条件保全；465 条原账所有 originalRecord、matrixContract、requiredEvidence、procedure/expected 原样保留。摘要或局部证据不替代原验收。当前完整原项通过为 0，465 条仍 NOT_RUN。

**R05.** 逐段完成 SDK 配对审计：修补/boot 启动→早期初始化→头/库/helper/四 payload/backend/claim/JNI 实际打包→安装升级迁移→签名/fullUID/owner→会话→当前身份读取→命令/协议/32–64 ABI→Root 效果→pipe/FD 回传→取消清理→bridge/Probe/Adapter/Resolver→Home/Settings→真实 SU/模块/WebUI。每段记录函数、producer/consumer、实参、输入输出、首次分歧和原 receipt。不得新增手动 Key。

**R06.** 修生产源码及全部消费者，保全部原功能。禁止延时、盲重试、反复刷写、Manager 在线前置、吞错、强置 Ready、删入口或只改测试结案。按固定 KernelSU 基线实际源码和本项目真实调用链修同类问题。

**R07.** 产品最终身份只显示 Ultra、Normal、各自有当前证据的越狱模式或未安装；禁止显示“未完成”，不新增产品身份异常标签。内部诊断可准确描述组件失败，产品身份不得以猜测补齐。

**R08.** 整轮最多 10 秒，证据充分提前结束；单 session、单飞、一次最终发布。Java/JNI/native、排队、实际 IO 与取消清理共用同一绝对 deadline；不闪动、不无限探测。

**R09.** “未安装”需当前可靠排除证据；外来 Root 仅在确认不是本项目模式后才显示未安装。Busy、超时、无 Key、无 owner、无响应和 ERR_MODULE_NO_BOOT 都不是独立否定证据。

**R10.** 缓存、JNI 阳性缓存、旧 boot/owner 和历史不授予当前身份或能力。可先显示缓存以改善首帧，但须后台静默核实；缓存展示与当前证据/能力门分开。

**R11.** 已证 Ultra 后，Root/SDK/授权/模块故障保持 Ultra，撤销失效能力，保留原 stage/code/receipt，把组件故障交给真实解决动作。首页短摘要，详情原错完整；缺证不猜身份或无限探测。

**R12.** 保显式 SDK 安装、恢复、升级和真实重试；无 owner 的失败详情仍可读。不得增加 fresh、Ready、Root 或完整备份作为统一前置。

**R13.** 未知提交查原任务，保原 guard 和回执，不自动重放。按真实 boot/init_boot 载体维护最小写集、回读和恢复。原记录直接读取与可能 reconcile/写 journal 的状态 API 分开，传输 exit 0 不冒充文件读取成功。

**R14.** 普通应用未请求或未授权时，不新增可见的全局 SELinux 修改、挂载/namespace、系统属性、可见标记或常驻判定进程；授权后行为另验。普通应用基线、首次冷启、授权后样本分别留原证据。

**R15.** 标准 Ultra 免 RootKey、免手动配对、免 Manager 在线。保签名、fullUID、受保护来源、事件驱动定向撤销、真实在途生命周期及 fresh legacy/carrier 合同；不把观察到的安装身份宣称为 PMS 内存事务零窗口线性化。

**R16.** 固定 KSU 基线与 BTF/访问器真实语义优先；不自加 ROM/framework/PMS 屏障，不猜偏移。若确需比固定基线更强的合同，先说明对应功能及必要性，再确认。

**R17.** 同时优化 Home 和 Settings，参考固定 KSU 首页/Settings 实际实现，改善信息层级、卡片比例与间距、排版、状态色、按钮及反馈。遵守身份与证据语义，产品流程不塞入无助用户决策的实现细节。

**R18.** 保大卡、小卡、三卡和 Material/Miuix 两主题，两行不重复。保原授权、hidden、pending、long 等原接口字段与全部能力门；保手动安装/恢复可达，不用隐藏功能换整洁。

**R19.** 用原图和实际点击验证触区、滚动、底栏、字体缩放与窄屏。原偏好与系统设置分开记录和恢复；三帧不等于连续不闪动，单次耗时不等于时延分布。

**R20.** 最新 UI 追加：恢复正方形大卡，把被遮挡的按钮移到卡外，保持入口和可点击触区。源码、是否编译、是否入当前包、实机截图/点击分别结算，不把后继修复倒填进 r4。

**R21.** Settings 已有组件状态未知却提示修复的原错须闭合。已证 Ultra 与组件故障分开显示，保完整原 receipt。详情不能无限撑页或被底栏遮挡；修复按钮须有当前证据及对应真实动作。

**R22.** 保原 SDK/ABI、原生模块、32/64 su、Panic、越狱/寄生、全部模块/WebUI、零模块无 Manager 首次冷启、开机与卸载脚本。38 SDK / 43 JNI 全部接口及未改 public API、旧外部符号、数字码、格式、类型/调用约定和生命周期均需真实消费者回归。

**R23.** 原图、原包、旧失败、他人改动、原日志及修前输入保全。生产实现、选源、主机测试、实际包、签名、镜像与设备效果分开记账；窄编译和静态互审不冒充完整通过或侧信道/时延实机验收。

**R24.** 先处理 CURRENT-STATUS 的 Root 回传、Normal 原生阳性缓存和待重新执行的 Manager 回归。已冻结窄绿只有在相关来源仍匹配时复用；变更后只重验受影响闭包，不要求新 Agent 机械重跑全部历史测试。

**R25.** 保留 2026-11-27T18:15:46Z 原平台中止边界，不自动重提原受阻的专用 observer/procattr/SELinux 动作。精确下一条被中止命令未知，不猜测。先完成独立源码、生命周期、编译和文档工作。

**R26.** 正常产品 Debug 安装、默认启动及功能验收已由用户明确直接交办，不重复确认。优先尽快取得可用 Debug 的真实安装/启动/操作证据，再按首次分歧修复；保原授权反馈和 pending/long 等接口语义，真实授权后须由目标应用的实际 SU/Root 效果证明，不以 durable decision、UID mirror 或 Manager 自身 Root 代替。

**R27.** 用户已明确旧正常 A 为 5.2.0，切到 init_boot 后真正开始识别失败。继续精确绑定 APK/SDK/helper/backend/boot/init_boot/签名/fullUID/owner 与运行原件；当前尚未绑定最早失败 B 时如实列缺口，不拿后期失败候选冒充首个 B。

**R28.** 执行闭环仍是 A/B 复现→首错与生产修复→所有消费者适配→必要修前失败/修后与统一正式回归→两次 clean SDK 与同代来源冻结→真正 boot 及全部适用模式、功能/UI/环境实机验收→逐原 ID 结算。阶段间不挪用通过资格。

**R29.** 最终交付生产 diff、逐 ID 矩阵、接口/来源/SHA 清单、原日志、同代 SDK/签名 APK/必要镜像及明确残留。Release、两次 clean、真正 boot 或原验收未完成时须明确 pending，不得把整体目标标为完成。

**R30.** 本次最新优先级：尽快汇总问题入文档，交下一位 Agent 做全链路排查，不再等当前 Root 修好或 Release 完成才交接。问题总汇须清楚区分已证事实、首处分歧、修复、待验和下一步，不只交摘要。

**R31.** 最终变更提交并推送 main，不另建分支；提交信息、署名和新文档不加工具署名或品牌宣传。保留他人修改，不重置或覆盖原工作。实际 commit、push 结果及远端 main 绑定由最终交付回执证明。

**R32.** 为另一设备提供 Git 拉取说明及包含所有必需文件/文档的迁移 ZIP。仓库文件使用相对路径；外盘产物、原日志、原图、原包、失败、原冻结源和所需工具输入通过迁移 manifest 的逻辑键映射，解压后统一用 REPO_ROOT/TRANSFER_ROOT 重定位。未知或缺失项明确标 pending，不假称 ZIP 完整。

**R33.** 中文提示词包含全部用户要求；英文按相同编号逐项完整对应，包含本轮所有追加要求。原文 ID、完整 procedure/expected 与硬约束继续保留，不用英文摘要取代原文。新正文不要求另一设备拥有原主机盘符或缓存目录；private 迁移包中的原 raw 按字节保留。

**R34.** 最小实现、外科式修改：每条生产改动能追溯到真实要求与首错，保原风格。先复现并缩小问题，改变一个变量，保存可复现输入与修前/修后证据；遇到冲突回到最早不确定阶段。

**R35.** 按实际运行时→原网络/IPC 回执→正在使用的产物→当前配置→持久状态→生成物→仓库源码的顺序解释证据；注释与死代码不覆盖运行事实。受控源码分析、fixture、编译、真实协议和真实设备效果分别说明。

**R36.** command23 EAGAIN、Root/UID/close 分阶段回执、factory started/published/start/target 首错必须原样配对。operationResultAvailable 或有效帧成立才用 child facts；I64/U64 用十进制字符串，未知值不补零，不打印 native handle。当前 UID 列表失败不当成空表、未授权或未安装。

**R37.** 真正 boot 的 protected source producer、早期持有/释放、RO/NX、carrier/resident 存储、metadata consumer、support 连续放置及镜像长度/恢复须逐段闭合。当前 metadata 或 sourceSupport 声明不等于生产存储与真正 boot 已可用，不用零字节空区猜空闲存储。

**R38.** 同代包来源不混淆：当前 r4 沿用原 cc27 SDK，Owner Refresh 后继源码和最新 UI 改动若未入包，须明确列出。main APK、testAPK、fixture 源、SDK 归档/四载荷、签名与设备实际安装 SHA 分别核；只改测试夹具不能结算产品修复。

## 原 ID 与完整验收正文

完整 465 个原 ID 逐条列在 `docs/sdk-repair-20261128/execution-20261128/requirements/ORIGINAL-ID-INDEX-20261128.md`，对应同目录 `REQUIREMENTS-EXECUTION.jsonl` 的准确行。原账的完整字段和全部原文仍为验收依据。按当前待办先追首处分歧，变更涉及的原 ID 必须回到完整原 procedure/expected；无需为开始调查而机械重跑全部历史测试。

分组原数：119 requirements、90 feedback、142 acceptance、50 kpatchNextFunctions、20 constraints、20 conditionGroups、12 additionalConditions、12 currentWork；原 80 项/20 组/29 原子及 64 持续/追加要求继续保留。本提示词的 R01–R38 是用户指令对应编号，不替换任何原 ID。

## 开始工作

1. 核 Git main 与迁移 manifest 的提交/文件 SHA，读取问题总汇中的少量当前入口。保原 raw，不直接执行历史 argv。
2. 以最后实际 main/test/设备三方配对结果为起点，先定位 command23/factory/Root/授权的首处分歧。当前 Root 授权仍未验收成功。
3. 先闭合一个真实端到端分支，再扩大到完整 SDK 配对链。对于未知提交读取原任务，任何显式新提交保用户意图和真实原 receipt。
4. 完成生产及消费者修复后，只重验受影响依赖闭包并记录原失败/修后；随后继续统一回归、两 clean、同代正式交付、真正 boot/功能/UI/环境和逐原 ID 验收。
5. 旧 5.2.0/init_boot 首分歧、Owner/legacy/Normal、真正 boot 存储、模块/WebUI、普通应用与授权后环境均保独立证据。完成后明确交付与残留。
