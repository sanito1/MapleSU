# CURRENT-STATUS r4 追加候选 · 草稿

本文件尚未追加到 live `CURRENT-STATUS.md`。下一份 Release 尚未完成，正式产物与最终实机章节等主线提供实际 SHA 后再冻结。原检查点、r2/r3 和原失败继续逐字保留；这份候选不覆盖它们。

截至11:31:04Z已抓取119个显式局部引用，索引为 `CONTINUATION-DRAFT-REFERENCES-r4.json`，SHA256 `5d20e74dd606cd6cc77ccd47e1371845a3763fe92e4c8855a41aa47b0d8434e8`。旧61引用索引`ced29eae7…`及全部旧抓取副本保留；既有ID只复用原字节，live漂移单列，新阶段新ID。完整前端/探测长提示词草稿为 `docs/sdk-repair-20261128/FRONTEND-DETECTION-CONTINUATION-20261128.md`。这些引用不等于119项通过；33条草稿限定证据仍全部`draftOnly=true/qualifiesFullOriginalItem=false`，canonical局部账21条未变。465条完整原验收仍全部`NOT_RUN`，完整原项通过增量0。

`REQUIREMENTS-SCOPED-r4-DRAFT.jsonl`已逐项原样复制465条完整原记录及验收字段，只追加限定证据导航；47条原ID当前有历史/草稿证据，其余亦保原行。每条完整状态仍`NOT_RUN`，原ledger不变；验证脚本逐条断言原字段完全相等。

## 原61引用时点的冻结与限定主机范围

下表保历史资格；后到新阶段见后文，不随live路径更新倒填旧绿。

| 配对段 | 当前证据 | 尚未取得的资格 |
|---|---|---|
| 安装后回读/跨boot续装 | I01–I04：4完整生产、同6测试，90/5→90/0；单次当前读，保readback原错，未验证停止附带授权/刷新；成功提交未验证保持已知提交；失败continuation不自动补装 | resume前置Probe与共同scope另核；非新SDK/APK/设备通过 |
| SU共享deadline与清理receipt | S01–S04：同23/9→23/0，真实Java子进程、阻塞stdin、256KB双向IO、descendant/排队/取消；pending清理保单槽且不授Root成功 | DTO全部构造者须同源重编；未授设备整轮10秒 |
| Registry/FD/child/JNI最终化 | G01–G03：registry12/7→66/0，guard33/12及39/1→39/0，ASAN+UBSAN；deadline10、Root58 allocation cases/0failure、Legacy21，NDK三TU通过 | TSan exit139、旧environment fixture未通过；syscall/allocator不承诺抢占，完整SDK/APK/设备另验 |
| 旧ABI35 | A01–A04：35精确public/7原include与类型、双ABI35/35、原头consumer链接红绿、11TU、旧冻结237断言 | r2仍缺35；UID后继m023/私有头已变，237只绑旧freeze，后继回归与整代另收 |
| UID-read私有回传 | J01–J11：worker644/80→687/0，m023红→4123/0及30fork，ARM32/64四编译；旧callback保留、只m061私有头选源更新 | kernel/auth等为seam；Manager-only包不含新producer，新SDK+JNI序列化+consumer及设备待验 |
| 正式Normal来源门 | B01：原11否定合同红→完整66/66，真实首Debug Normal三TU到包内重放 | verifier/source资格，不是新Release或Normal实机完整通过 |
| source support导出 | T01–T03：实际ELF双source入口+独立AArch64 ABI探针，原11新增字段红→绿；扩展8/retirement9/来源4；runtime.bin相同 | metadata业务候选仍等红绿，source载体producer/earlyconsumer/SDK/boot设备未闭合 |

## 实际红与尚未执行的后继

用户授权红U01：`SDK_UID_READ:ERR_MODULE_TEST_CHANNEL:-19999`，profile返回`SU_TRANSPORT_UNAVAILABLE/committed=false/pending=true/unknown=true`。原日志未含该profile的package/UID，不把当前前台包补成目标。**持久授权决定、mirror/mark与真实app SU交付分别记账**；已知决定不因交付失败被擦除，pending/watermark不授SU。C01/C02冻结原失败透传、同rev pending合同、owner/root保留、一次snapshotDetailed；原行为51/21和新增5/4保原件。后继统一green尚未取得。

R01/R02保存117选定统一输入。第一轮117在真实Application源码编译处失败，JUnit未启动；不冒称117功能测试已跑。后继Application receiver、当前proof及UID-read原诊断修改仍需完整再执行。原SU24/2、授权36/8、准备/混合红和全业务51/21均保留。

H01–H06为Home首错/最终publication的所选host修复：旧20/3→82/0，只绑定当时Probe`38121cfb…`；三份UI peer并行变化如实保`currentSourcesQualified=false`。K01/K02是真实旧VM/UiState的授权consumer红3/2，当前UID读取失败后仍显示WIRED，K2及准备/依赖/源漂移均正常；20条完整关联原文在K03。后继Probe及8源consumer新green、包和设备另收，不由旧82/0倒填。

M01–M04普通mode list/status的首次分歧是进入durableRoot/ensureReady过早；冻结生产改原RootExec观察，已pin事务保原executor。当前只是source audit/host queued；freeze文件名RED/GREEN不等于执行结果。实际早期PING warning后launch/connect及模块4项成功，不判Binder最终失败；ManagerSU未verified仍独立。

U02–U06为UI r5：Settings Unknown中性恢复、本次成功receipt才推荐repair；Home原错进入原Settings详情；非当前预组合不清新诊断；fresh返回/真实publication租约挡旧Facts，较新publication撤旧推荐且不自动重读。14owned漂移0、资源静态核对通过。**完整编译、3类UI回归、修后产品截图/点击、两主题三布局/窄屏字号均NOT_RUN**；静态首错不授设备发生频率。

## 后到收据与当前未闭合点

- R04–R06：main-r2的3生产/2测试已封，保同owner/boot首个ManagerSU错、共享deadline含排队、修23处Application receiver。旧24/2行为红和117输入的K2编译失败保留；新统一48完整文件=28生产+20测试/192声明方法，只是冻结准备，尚未执行。JVM归Fast Debug build。
- Q01–Q06、P01–P03：UID JNI原同fixture228/131→最终406/0 ASAN+UBSAN，143分配失败位置及中间406/5保留；真实finalize39/0，完整JNI32/64 TU各194稳定依赖、旧callback和typed overload在。原`-19999`缺phase；新176B分段事实只在有效帧输出，无帧为未知，Root pre-CLOSE不当typed READ，I64/u64用string。SDK/VM/auth为seam，不授真实Root/包/设备。旧B schema2/首Debug schema1 retained claim来源已配对；包内不证明runtime替换或唯一首因。
- L01–L03：旧ABI237已在当前m023`66491ccc…`/request-private`e16eadd3…`独立重验ASAN+UBSAN，17直接输入与前后漂移空。保旧freeze；业务/rawsyscall为fixture、function sanitizer未启用，新完整SDK/旧binary/设备另验。
- N01–N11：Normal原持久watermark15/1→当时22/0，尾scope旧组装23/1真实红；最终r3为25方法待统一，补无UID行默认拒绝可编辑/sharedUID成员匹配。当前UID、applied和标准SU entry分账，`entryConfirmed`为默认尾字段。Normal原实际getter同fixture7/4→7/0，26patch+新0028精确重现，完整CMake32/64 JNI/adbroot link、26exports相同、LOAD≥16K；这项仍非最终Kotlin25/包/设备绿。
- C06–C12：install UID detail先有red-r2 K2准备错、JUnit未起；red-r4实际21/16，K2/Javac正常、selected漂移空。5生产已封，独立readReceipt、同一refreshDetailed scope/snapshot/error整页复用，scope变丢旧READ，summary严格安全标量。当前21修后绿待执行，诊断不授身份/能力。
- K04–K07：10生产/7测试/43方法封存，保决定与mirror/entry分离、失败撤旧WIRED、缓存不保ephemeral proof、两主题持久可再开详情及手动只读重查。原3/2红保；43修后/AGP/包/设备仍待验。**原`awaitPageMode(15_000L)`与独立`refreshSuState` Job尚留本Fast Debug**，父线先交包；整页10秒/单session/单飞/最终发布缺口明确保留。
- M05–M15：普通mode/status实际8/7业务红，编译/准备/依赖正常；红输入只多68B未使用statusRunner构造声明，去该声明后Client等于BEFORE、Protocol等于BEFORE、8测试与deadline红绿字节相同，机械核验不当新测试。green-r1因缺image-core真实nested class停K2，tests=null。31完整真实Java依赖已准备，后继green尚未执行，不由freeze文件名授绿。
- E01–E03：metadata只保SourceSupport API声明，reader/Gradle业务候选未应用；静态白名单拒绝source字段，sourceConfigBytes88。计划38项未执行；publisher可选1项是assumption，helper3字节synthetic ELF为准备问题。0JVM/0SDK/APK/0设备；source holder/RO-NX/early caller/Carrier/support放置仍缺。

深层Root合同仍待主线核：`captureOwnerScope`的`kernelRootVerified`筛选与`SuperuserControl.resolve`选择OwnerSdk相接，健康失败是否在原SDK详细回执前丢transport尚未结案。已证Ultra身份保留，撤无效能力并保原stage/code/receipt；旧`-19999`不据候选分支选唯一根因。

B04–B10为实际SDK构建终态：sourceSelection`aa9e282924087833d27d759ec9e88ecbb99da75f0497760928b744c454d8a933`稳定，4payload/helper/backend/wholearchive及keyless public compile/link已跑，260成员19,003,714B archive SHA`cc27b6a5f5198d73f8771c67e2992285cd1114fc17d850865959027b55a96d16`存在；完整gate实际**exit7/FAIL/29问题**，旧精确ABI被classifier当retired。B06预测与B10实际报告分开。raw member gate仍**177pass/83fail/260compared**，missing/extra/deferred0、203问题记录、allowlist0；即使后继精确compat门绿也保该原红，不把203记录当功能失败数。归档和29MB完整报告逐字节抓取，尚非SDK完整交付或两次clean。

source-binding验证单列六份历史资格的后继变化：SU23/0的Receipt、registry JNI、旧ABI manifest/m023/两私有头、Normal来源verifier、旧授权SelfWhitelist/Authorization、Home82/0的Probe。原收据副本有效，历史绿不授这些当前源；新JNI406/0与m023237各用新freeze，Receipt/最终消费者和完整verifier随统一实际执行另验。

## 真正boot、来源与原边界

旧正常A仍是5.2.0真正生产boot五读成功线索，A原APK/fullUID/完整固件及完整功能缺口保留；最早B精确失败镜像尚未绑定。T04/T05固定原boot/kernel：ramdisk0B、initramfs512B；BSS尾gap3744B/slot后3648B且在文件外，零区属于真实对象；`qualifiedProtectedSourceProducer=false`。真实reserve、RO/NX、持有清理及Builder/spec/applier/recovery长度闭环仍缺，support3212/2440连续容量亦独立。

B02/B03完整r2源码独立保全在`D:/MapleSU_Debug_20261128/r2/source-frozen-before-r3`：16415files、2289dirs、1995320100B，源前后和副本漂移空。原`r2/source`后继复用时明确记r3构建根，原APK/日志保留。下一Release和新设备结果未冻结，不从源码或旧包反填。

原`2026-11-27T18:15:46Z`平台中止记录及旧专用observer/procattr/SELinux诊断不复跑边界保持。精确下一条被中止命令未知。用户已在说明默认Root链后直接交办正常Debug安装、默认启动和功能验收，正常产品实测继续；该授权不重提旧专用诊断。

正式产物/实机段：待主线通知实际archive/APK/testAPK/必要镜像、来源选择/证书/fullUID/owner/boot、原日志与明确残留后追加。465完整原项仍按原文逐项结算，不由本候选晋升。
