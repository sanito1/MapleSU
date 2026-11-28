# 当前构建配对检查

本记录对应本轮生产选源修复；源码、任务图、二进制、APK 与设备分别验收。两次 clean SDK 与设备功能尚未取得本轮证据。

## 首次分歧与生产修改

`manager/build.gradle.kts` 原先只从 `src/main/jniLibs/arm64-v8a/` 打包 Normal JNI；`ksu.cc` 修复后，常规 APK 构建仍会消费原来的二进制。实际 Gradle 执行 `:manager:externalNativeBuildRelease --dry-run` 返回任务不存在，原日志保留。

现启用 AGP `externalNativeBuild`，从 `third_party/kernelsu/applied/manager/app/src/main/cpp/CMakeLists.txt` 编译 `maplesu_ksu` 与 `adbroot`，固定 NDK 26.1、最低 API 31、arm64、静态 C++ 运行库及 16KB ELF 对齐。旧两份 JNI 仍保存在原路径；它们退出 APK 的 JNI sourceSet。`PackageNormalRetainedJni.packageLibraries()` 把其他现有 `.so` 原样复制到独立生成目录，再由 Variant API 接入 APK。因此每个 JNI 文件只有一个打包来源。

修后真实 Gradle Kotlin DSL 配置与 AGP 任务图通过，图中出现 `configureCMakeRelWithDebInfo[arm64-v8a]`、`buildCMakeRelWithDebInfo[arm64-v8a]` 与 `externalNativeBuildRelease`。`assembleRelease --dry-run` 也实际通过，构建图包含 native 编译、`packageNormalRetainedJni`、native 合并与 strip。实际执行的 retained copy 只输出 `libksud_ksu.so`、`libmaplesu_l3_su.so`；两份旧 JNI 仍留在原目录。

当前 Normal 三份 TU 已在独立目录通过完整 CMake `RelWithDebInfo` 构建，17.235 秒，输出两份 JNI，编译前后源码 SHA 一致。`normal-cmake-RESULT.json` 保存编译命令、对象、Ninja 依赖和二进制 SHA。该编译不是 AGP 正式包；当前记录尚未授 APK 或设备通过资格。

## Producer 与 consumer

| 阶段 | Producer / 输入 | Consumer / 输出 | 本轮资格 |
|---|---|---|---|
| 260 成员归档 | `runtime/maplesu-sdk/sdk/build.py` 的 `stage_manifest`、`stage_compile`、`stage_compose`、`stage_pack`；逐成员 manifest、当前源码、NDK | 独立输出 `out/libkernel_module_kit_static.a`，源与对象依赖收据 | r2 增量候选已实际完成；原历史 T/U 比较 177 绿、83 红保留；两 clean 待跑 |
| 六族 backend | `sdk/tools/source_backend.py::build_kernel_bundle` 与 `build_backend`，六族 Kbuild、实际 BTF/访问器合同 | 配对 `libmaplesu_policy_boot.*.so`、`policy-bundles.*` | 入口与本机输入已定位；无新六族通过结论 |
| helper | `sdk/tools/build_helper.py::build_helper`，`sdk/src/helper/manifest.json` 中真实 TU 与 backend 身份 | `autorun_bootstrap`、helper 来源和配对收据 | r2 同代源码构建已完成，设备待验 |
| 四 payload | `sdk/tools/build_payloads.py::build_all`、`build_program`，各 `program.json` 和同代 helper | `autorun_bootstrap.bin`、`su.bin`、`resetprop_file.bin`、`webui_loader.bin` | r2 四项源码构建，0 reference-copy；设备待验 |
| installer 嵌入 | `sdk/tools/gen_payload_headers.py::build`，本代 payload 清单与字节 | 本代头文件与四个 installer 成员 | 待 clean 对象闭包 |
| SDK staging | `scripts/stage-source-sdk.py::_stage_candidate` 与 `scripts/source_sdk_delivery.py` 验证 | 头、静态库、helper、backend、四 payload、`SDK-RELEASE.json`、`SDK-IDENTITY.cmake` | r2 原 staging 与 identity check 均 exit0；不授整包或设备资格 |
| Ultra JNI | `manager/build.gradle.kts::configureMapleSuRuntime/buildMapleSuRuntime`，显式 `maplesuUltraSdkDirectory` | `runtime/CMakeLists.txt` 的 `maplesu_ultra_bridge` 与本代 SDK 链接；`PackageMapleSuRuntime.packageExecutable` 打包 | r2 原 runtime 33/33 完成，首 Debug 包内身份/四 payload/私有 deadline 闭包已核；设备待验 |
| Normal JNI | 当前 applied CMake 的 `maplesu_ksu`、`adbroot` | AGP native 任务 → 合并 native libs → APK；保留库由 `PackageNormalRetainedJni` 进入 | 首 Debug 当前 3 TU→有效 Ninja 依赖/对象→link→AGP 输出→APK 已核，原 25 JNI 保留且新增 getCurrentInfo；正式 verifier 来源门已接入并实测本段，正式 Release 与设备另验 |
| 签名与最终包 | 现有 `MAPLE_RELEASE_*` 配置，`scripts/verify-release-apk.py::verify` | 固定签名、包内 SDK/helper/backend/资源与实际构建目录逐字节绑定 | 首 Debug 固定原签名与全部 20 native/127 原 main assets 已核；正式 Release 待构建 |

## 当前首个 Debug 实测代

主线最新顺序是先把当前修复构成可安装、同原签名的 Debug，在既有设备上核升级识别、Root 回传、Normal 当前身份读取及 UI，再继续正式同代与两次 clean。两次 clean 和 Release 没有取消；首个 Debug 不授这两项资格。产品默认启动和正常功能验收已获用户本轮明确继续，原 `2026-11-27T18:15:46Z` 专用 observer/procattr 诊断中止边界保持。

独立源码根为 `D:/MapleSU_Debug_20261128/r2/source`；13,574 个原冻结文件逐件核 SHA，新增 Manager 专用的 `patch-engine`、`module-policy`、`module-tools` 共 389 个文件由独立清单补齐，不改 SDK selection。`debug-r2/DEBUG-SOURCE-SNAPSHOT.json` 绑定最终 SDK transport DEBUG3、当前 Java/JNI deadline、安装消费者、身份生命周期、publication、Normal Gradle 接线及最终 Root/helper shared-stream/TLS 四源。SDK selection SHA 为 `b9d959c5f59e9e87bcb50f307b42cfc951228585c597e2e4402c332fa12804b4`。先前 pre-stream 的 r1 构建在 38.93 秒明确终止，源、selection、原日志和收据原样保留；r2 是采用已冻结最终四源的独立继承代。

首代调用原 `build.py --all --source-payloads`，独立 `r2/sdk-build` 编 archive、helper、backend 及四 payload，复用经本代原工具核验全部 3,245 输入的历史六族 policy bundle source；不是六族重编 clean。bundle SHA 为 `6e36c28fd4705e9ee9719b26c28b52c78e2fdd8f63c5c8a4bc4560a725f5ebf1`。随后必须经过原 `stage-source-sdk.py` 与 `sync-ultra-sdk-identity.py --check`，再由本代根的 AGP 源码编 Normal JNI 与 Ultra JNI；没有放宽来源门。

Normal 本代 ksud 与未变 L3 已复制到 `source/.debug/normal-jni` 并核原收据。ksud SHA 为 `0621dfc53ddbc17776ea95e7f9c6dbe3e5e5a79e43aff06ea4603321fd8aa690`；L3 SHA 为 `d3d760e20c1a0acac10860aea88852005b1d4c4b18f0e841d346e7eb8406a8f9`。Gradle 显式选择该目录；`maplesu_ksu` 与 `adbroot` 仍由本代 applied CMake 实际编译。首 Debug 的原 `src/main/assets` 及 boot/carrier/claim 组件继续保留并逐件记账，不授 fresh claim 或 Release；正式包仍需全 cohort 与真正 boot 验收。SDK、staging、Gradle、APK 和设备结果按原始执行收据逐项追加，不以此进度记录替代验收。

r2 SDK 实际执行于 `2026-11-28T09:03:51.498179Z` 至 `09:14:37.991329Z`，646.493 秒、exit0，source selection 前后相同。该结果表示原工具的当前 keyless ABI 和完整 archive link 合同通过；`r2/sdk-build/report/member-gate.json` 的旧参考符号比较仍为 177 绿、83 红、无缺成员或多成员，没有改 allowlist，也没有把历史 83 红结算为全 SDK 通过。原 staging 与独立 identity check 在 `09:14:45.761684Z` 至 `09:16:08.623959Z` 均 exit0。最终 archive 两个私有 deadline getter/setter 各唯一定义，真实 m023 成员为 `FUNC GLOBAL HIDDEN`；独立后验保存在 `deadline/sdk/member-gate-followup/deadline-archive-post/RESULT.json`，未覆盖先前对象时点的观察。

首个离线 Debug 在 `compileDebugAidl` 因固定 Compose `1.13.0-alpha01` 的 `ui-test-manifest`、`ui-tooling` 缺缓存而退出，74.126 秒；原仓库补齐同版本依赖后，online-r1 实际完成完整 Manager Kotlin、Javac 和 26 checks / 19 points 的 traceless gate，随后在 `buildJailbreakProviders` 因隔离根缺必需 Image 而退出，322.694 秒。两轮源前后漂移均为空，原失败分别保留。当前只新增七份原固定 `Image` 与七份 `symbols.tsv`，共 330,803,665 字节；每份 Image 核原冻结合同的 full SHA，源、目的与原件逐字相同，写 `MANAGER-NATIVE-INPUTS-r1.json`。该补充不改已完成 SDK 及原输入，下一轮沿现有 Gradle 增量继续 provider/native/APK，不删功能或跳门。实际 Kotlin transformed classpath 已由 `compileDebugKotlin` 的真实 libraries 输入导出为 `D:/MapleSU_Debug_20261128/r2/DEBUG-KOTLIN-COMPILE-CLASSPATH.json`。

补齐 native 输入后的 `native-inputs-r1` 于 `09:28:21.640052Z` 至 `09:37:55.887664Z` 实际运行 574.238 秒、exit1，13,979 项输入前后漂移均为空。原 provider、assets、Normal AGP CMake 及 Ultra/runtime 33/33 编译链接均完成；随后 `buildModulePolicy` 的原离线门报告独立根缺 `.deps/selinux`，原失败保留。依照本代 `module-policy/upstream/selinux-source.json` 的完整合同，工作树已有固定 commit `be1b39a657fee7faacfae548b75cb53302043a01` 的 1,837 项源码、共 31,958,451 字节，逐项 CRLF→LF SHA 全符原合同（合同 SHA `45dc807f4e277f0152a99e5a2a7814c32312a2cc93d9d7409837861f9d4379df`）。仅复制合同列出的这 1,837 项，不复制 `.git` 或构建产物，不访问网络；复制前后逐字 SHA 绑定至 `MANAGER-POLICY-INPUTS-r1.json`，SDK selection 保持。`policy-inputs-r1` 现从原 `assembleDebug` 离线入口增量继续，15,816 项输入数以该次原执行收据为准，不将准备完成当作 APK 成功。

`policy-inputs-r1` 已于 `2026-11-28T09:39:59.189681Z` 至 `09:43:18.073385Z` 实际完成，198.873 秒、exit0，15,816 项源码前后漂移均为空。原 `assembleDebug` 完成 provider、Normal/Ultra native、module-policy、module-tools、合并、strip、签名与 packageDebug。首包为 `D:/MapleSU_Debug_20261128/r2/gradle/manager/outputs/apk/debug/manager-debug.apk`，88,076,690 字节、SHA `6a4d38e6ffec07988f3ab9c350bd11b23fab7f5ccc7ece0428b058a760c725d3`；固定 `dev.maplesu.manager`、`5.2.1/50201`、证书 SHA `30bafb57e3604afe93da13a1285516e043feb82b56a861a157b53ccaa27c3506`。独立不可覆盖交付副本为 `D:/MapleSU_Debug_20261128/r2/deliveries/debug-r1/MapleSU-5.2.1-debug.apk`，字节相同；`debug-r2/DEBUG-DELIVERY.json` 绑定原构建与核验。

`debug-r2/apk-audit-r3/RESULT.json` 为首包本地核验 PASSED，收据 SHA `66124399ae5913af46845c1daceeee12bf2222048c4fd55e3b4bdb405b31c34f`。20 项实际 native 全与 AGP 最终产物相同，arm64/16KB LOAD/无共享 libc++；SDK archive/helper/backend/四 payload 与 Ultra JNI 实际嵌入配对；两个私有 deadline 符号各唯一定义且不动态导出，无 UND。Normal 3 项实际编译 TU 与冻结源码 SHA 相同，Ninja 对象依赖有效、链接输入正确，dry-run 无过期工作；当前 `libmaplesu_ksu.so` 保原 25 JNI 并新增 `getCurrentInfo`。当前 ksud 原样入包，L3 经 generated/merge 原字节后由 AGP strip；独立用同 NDK `llvm-strip --strip-unneeded` 重放，输出与 APK 相同。全部 127 原 main assets 逐项完全保留。

前两次独立 audit 的原失败保留：r1 初稿把 AGP strip 目录中被 arm64 ABI filter 排除的三份外部 androidx graphics native 也计为应打包集合；r2 初稿把 L3 的合法 strip 误按原样 copy 核对。r3 绑定实际 Gradle ABI filter、完整记账三项被过滤的依赖输出，并用原 strip 工具重放转换后通过；APK 从生成至三次 audit 与冻结副本 SHA 全相同，没有因此重编或改包。首包已交 UI 代理按正常产品路径安装/启动/实测，设备结果另记；本代理 0 deviceOps。配套 `assembleDebugAndroidTest` 已从相同 snapshot/SDK 原入口串行启动；首包冻结，两次 clean、fresh claim/bridge cohort 与正式 Release 仍后续独立验收。

配套 AndroidTest 于 `2026-11-28T09:46:46.119242Z` 至 `09:50:50.783032Z` 从同代根真实完成，244.655 秒、exit0，完整测试 Kotlin/Javac 通过，15,816 输入前后漂移均为空。`debug-r2/test-apk-audit-r1/RESULT.json` 已核 `dev.maplesu.manager.test`、目标 `dev.maplesu.manager`、`androidx.test.runner.AndroidJUnitRunner` 及固定原证书；DEX 包含 `RootModuleSnapshotAndroidTest#pairedSdkSnapshotPreservesLargeMetadataWithoutOpeningAStreamingShell` 与 `verifySdkSnapshot=true` 参数合同。冻结测试包为 `D:/MapleSU_Debug_20261128/r2/deliveries/debug-r1/MapleSU-5.2.1-debug-androidTest.apk`，2,655,711 字节、SHA `a9cae920565f36738dcf37f0617759785cf6448f6016c550ca9ab3d587a3684a`。首 app 原 output 与冻结副本 SHA 在 test 构建后仍相同。已交主线安排单次 Root 大元数据实测；包内具备用例与实机已执行/已通过分开结算，当前本代理仍 0 deviceOps。

正式 `scripts/verify-release-apk.py` 已接入 Normal 当前来源门：当前 applied CMake、三 TU、Ninja 有效对象依赖、精确链接对象、AGP native output/merge/strip 与 APK 字节全部绑定；当前 JNI 保留原导出并要求 `getCurrentInfo`。Ninja 仍有待编译工作、当前源/对象/metadata/ABI filter 在核验期间变化，均按原错退出；不接受只有包内旧二进制相符。actual Gradle arm64 filter 同时绑定其源文件，并记录被该 filter 排除的依赖输出。生产修改与测试前像保存在 `build-pairing/formal-normal-audit-r1/before/`。11 项新增否定用例在原 verifier 全部复现缺门而失败，`tests-before-new-contract-r1/EXECUTION.json` 明确保存原 11 红；当前完整 66 项回归在 `tests-r3/EXECUTION.json` 全绿（12.844 秒，0 JVM、0 deviceOps）。生产 Normal 门又在冻结真实首 Debug 上运行通过，`live-debug-r2/RESULT.json` 保存当前源、对象、链接、原 25 JNI + `getCurrentInfo` 与最终包绑定。该结果只授此 Normal 来源段资格，尚未生成或核验正式 Release。

## r3 真实 SDK 构建与原代保存

为继续使用原绝对路径的实际 Gradle/CMake/Cargo 增量对象，先独立保存原 r2 source 与完整 Gradle 输出，均逐文件执行源 SHA → copy2 → 目标 SHA → 原源再 SHA。source 共 16,415 文件、1,995,320,100 字节，66.563 秒；Gradle 共 18,853 文件、1,245,218,317 字节，111.508 秒。两个完整保存收据均 PASSED、复制与源后漂移均为空。原件分别位于 `D:/MapleSU_Debug_20261128/r2/source-frozen-before-r3` 与 `gradle-frozen-before-r3`，清单收据为 `debug-r3/FROZEN-R2-SOURCE*.json` 和 `FROZEN-R2-GRADLE*.json`。原首 app/test APK、SDK archive/staging 与全部旧日志另保持原字节。此后 `r2/source` 明确作为 r3 复用构建根，原 r2 冻结资格绑定独立保存副本；原 `r2/gradle` 后继重编后也按该保存副本读取原 build 证据。

主线已逐件实核并核准 `debug-r3/SDK-OVERLAY-PROPOSED-r1.json`（SHA `859cf63c88f1006f33993fd6477462bcf63c23516c824445d3293721b2aba5c7`）的 25 项生产差异。它们精确绑定 legacy ABI freeze 与 typed UID native freeze，包含 m023/m053/m061、私有 request/UID 结果头、35 原 ABI 的显式 adapter 与公共转发头；共同覆盖的 canonical manifest 采用 UID 最终 `9cfdd7…` 字节。无额外测试、notes、`.i64`、原包、镜像、JNI 或 Manager overlay。25 项先独立 staging candidate/preimage，再按核准 SHA 应用。`prepared-sdk-r1/APPLIED-SDK-OVERLAY.json` 实际 PASSED，15,827 项有效源码输入后漂移为空。

新 source-selection 为 `.debug/SDK-SOURCE-SELECTION-r3.json`，2,323 项、SHA `aa9e282924087833d27d759ec9e88ecbb99da75f0497760928b744c454d8a933`。内容是原真实 compiler/helper/backend/payload 依赖闭包、当前 260 份 canonical metadata、全部公共头与已核准新增生产源；原粗 selection 所带的 JNI/Manager selected-only 行不作为本轮 SDK 编译来源。新编译继续用真实 depfile/precompile receipts 扩展并核闭包，没有绕过原 provenance、source staging、identity 或 gate。

完整原入口于 `2026-11-28T11:00:35.560522Z` 启动，`11:13:20.272803Z` 终态，764.712 秒、exit7，输出独立 `D:/MapleSU_Debug_20261128/r2/sdk-build-r3`。260 成员、280 TU 全部真实编译，compile failures 为空，helper/backend/四 payload 均完成且 4 built/0 reference-copy；完整 archive link 和 final archive stability 通过，source-selection 前后稳定。最终 archive 为 19,003,714 字节、SHA `cc27b6a5f5198d73f8771c67e2992285cd1114fc17d850865959027b55a96d16`。唯一失败是恢复旧显式 ABI 后原 keyless classifier 的 29 条冲突；原 full report 为 29,117,837 字节、SHA `ccbd035d8ed3da96c575ae5021d78258ba130e5e5ac6fd0f877019d550b43c62`，保原 exit7 和 `closure_complete=false`。实际原日志及执行收据为 `debug-r3/debug-sdk.log` 与 `DEBUG-SDK-EXECUTION.json`。因启动前实际可用物理内存仅 486,020 KiB，使用 `--jobs 2`；临时目录全部 D 盘，0 JVM、0 deviceOps。仍复用经原工具核验的历史六族 bundle source，因此本轮不授六族重编 clean、fresh boot/claim 或正式 Release 资格。

构建途中提前对完整来源门做了只读配对核验。`LEGACY-KEYLESS-GATE-PREFLIGHT.json` 使用冻结 35 exact symbol map 与原真实 keyless probe 调用当前生产 classifier，复现 29 条兼容合同冲突（8 项旧精确符号与 21 项参数签名）。原完整 SDK 构建继续，以保本轮实际 archive 与原 gate 结果；原 gate、allowlist 和 source-selection 均保留。此为恢复旧显式 ABI 与当前 keyless gate/`source_sdk_delivery.py` 消费者之间的待修配对，后继需同时验证精确 compatibility 来源、member/强定义/签名与标准 keyless probe 零 credential；不得仅删除旧门或把未知旧接口放行。

后继生产修复将 35 个旧 ABI 的精确 raw symbol/signature、m053 单强定义、原 compile/compose/object/member 以及 ARM64/ARMv7 原头和当前头 consumer 分开验证。标准 keyless consumer 继续禁止旧 credential/显式 ABI 依赖。新 `scripts/revalidate-source-sdk-gate.py` 对原已编译字节执行独立真实 gate，保原 full report；`source_sdk_delivery.py` 消费实际归档 nm 重放、六个 probe 对象和 nm、cxxfilt 完整输入/输出、两次 ARM64 strict link 与来源快照。`stage-source-sdk.py` 只在该独立收据通过后生成开发 staging；正式 `verify-release-apk.py` 拒绝以 `gateRevalidation` 获得正式 Release 资格，后继仍须完整当前入口和两 clean。

第一轮 `.debug/sdk-gate-revalidation-r4` 的真实 producer 全段 PASS，外层消费者在 Python 3.12 缺 `elftools` 的准备处失败（126.640 秒），原失败原件保留。用本机原有完整依赖 Python 3.14 对同实物只读核验通过后，采用已修合同读取稳定性和禁止二读未验证 JSON 的 R2 工具，在全新 `.debug/sdk-gate-revalidation-r5` 重新执行。该轮于 `2026-11-28T11:32:19.116079Z` 终态 PASS，93.752 秒，原 report/archive、2,768 项原 provenance 输入及五个新工具前后均保持原 SHA；独立收据 2,780 字节、SHA `9171bbaa2c0a48a6bb78a71a070e7ac4d29c2123a3c72de7cd0756d5ae234144`。该结果限定为原编译字节和新 gate 的开发再验证，`formalRelease=false/cleanReproducibility=false/freshClaim=false`，原 r3 exit7、历史 member T/U 差异与设备资格均未改写。

Fast Debug 已准确应用 49 项已核准 Manager/Normal/JNI/UI/测试消费者来源，含 UI r5 的 `UltraEnvironmentUpgrade` 单次实际读取接线；每项候选和前像分别保存于 `debug-r3/prepared-fast-debug-r1/`。`APPLIED-OVERLAY.json` SHA 为 `2b95a341bd97e02b4a1201cf7b95c38d69e7ddfcb10909afd5317e869efc4e74`；有效源快照 15,831 项、SHA `c1de395ff87d7704060eb15c22f2c48230c971c57b68644f92e6ee9a81d62aba`，SDK 2,323 项 selection 未改。之后 live workspace 的下一代修复与本 Debug 副本独立。C 盘空间不足时，原 Gradle 9.8.1 cache/native/android 的约 1.97GB 字节复制到 D 盘，逐件回读相同，C 原物不动；原依赖 cache 只读，Gradle/Android user home 和所有临时目录均 D 盘。staging、AGP、包内审计和设备结果各按后继原收据登记，尚不由该准备结算成功 APK。

r3 开发 staging 与随后独立 `sync-ultra-sdk-identity.py --check` 已于 `2026-11-28T11:34:22.196584Z` 至 `11:36:27.634408Z` 实际完成、两项均 exit0，原收据为 `debug-r3/SDK-STAGE-EXECUTION.json`。首次 Gradle r1 在 11.625 秒因 Android user-home 旧新环境变量路径语义冲突退出；仅修 scratch runner 的环境准备，保原记录。第二次 scratch CLI 参数被当 task 的 1.776 秒准备失败另存，修为首个非选项参数选 task。第三次正常 `assembleDebug` 于 `11:42:30.075590Z` 终态 exit1、202.839 秒，实际完整 K2 首错为 Home 详情 model 与 `SuExecResult.cleanupPending/cleanupFailure` 配套来源遗漏，15,831 项源码无漂移且 SDK staging 未变；该真实红保存在 `gradle-assembleDebug-r3/`。

主线准入后只补五项既有冻结生产依赖：HomeUiState `433a7983…`、HomeViewModel `b07074b6…`、UltraSuChannel `7bf7c934…`、sdk_call_scope.cpp `1997f9e2…`、sdk_call_scope.h `c78b20ed…`。每项准入 SHA 与原冻结清单实核一致，独立候选/前像/应用收据为 `prepared-fast-debug-r2/APPLIED-OVERLAY.json`（SHA `210a0002a71bb920181667dd6e5ecd9c57ec5bcd78e3e9a5b7c49d771220def9`），有效 15,831 项 snapshot SHA `6f0ea1d5c0d0f91739f4098705c86478248121162019d942b651df465ccea920`。54 项 overlay 总数含既有测试消费者；未混后继 SuperUser VM、StartupLoader 或 owner gate，未重编 SDK。第四次正常 `assembleDebug` 于 `11:52:12.472682Z` 从原增量 cache 启动，日志 `gradle-assembleDebug-r4/gradle.log`；成功包及 test APK 将分别追加原终态，不由本段预授。

本线 gate 消费者与 Release 拒绝开发再验证的生产差异及前像已冻结于 `gate-revalidation-r1/final-source-r1/SOURCE-FREEZE.json`（SHA `74fc13c595d9e8f38e07f89c00e2bba107abe6cb04e707725716e67872bd4147`），六项包含四个生产脚本与两个必要测试源。正式 verifier 新门在原实现真实复现 1 红，当前完整 67 项通过；对真实 r5 archive/probe 的消费者测试 10 项通过，原 report、archive、gate 与生产源前后同 SHA。来源/接口核验结果仍限定本段；当前 Debug、原 r3 exit7 和新 gate receipt 均不代替两 clean、正式包或设备验收。

第四次实际 Gradle 于 `2026-11-28T11:58:41.535930Z` 终态 exit1、389.051 秒。完整 Kotlin/Javac 已通过，provider traceless 26 checks/19 points 通过，随后 `buildJailbreakProviders` 在 L3 的原布局生成器报 `ULTRA_HOST_DEPENDENCY_MISSING:kotlin-stdlib`；provider 原 `build.json/build.log` 及 root/IR/L3 元数据分别保存于 `gradle-assembleDebug-r4/provider-before-r5/`。有效源码前后漂移为空、SDK staging 未变。本轮失败是 D 盘新 Gradle user-home 不带 `modules-2` JAR 的主机准备缺口，原 producer `tools/specgen/specgen/product.py::cached_jar` 只扫描该 user-home，不识别 Gradle 只读依赖 cache。

按项目 `tools/host-jvm-dependencies.json` 的固定 GAV、bytes/SHA，将原 C 缓存中七份原 JAR 精确复制到 D user-home 的原对应布局，总计 62,908,614 字节；源、目的与 lock 三方一致，源再读 SHA 保持，未修改生产源码或 C 原 cache。`GRADLE-USER-HOME-HOST-JARS-r1.json` SHA 为 `02d5620f2b01ba397e661573da06e3fb0275ac66059ce9b1e0116d430994f9ed`。随后 `gradle-assembleDebug-r5/` 从原 `assembleDebug` 与相同 `6f0ea1d5…` snapshot 增量继续；各 provider/原生功能及原门均保留，未重跑 SDK。本段记录不授 APK 或设备资格。

r5 已于 `2026-11-28T12:01:05.667272+00:00` 至 `2026-11-28T12:06:42.174597+00:00` 真正完成 `assembleDebug`，exit0、336.492 秒；15,831 项源码前后无漂移，SDK staging 未变。完整 K2/Javac 沿用本轮 r4 通过对象，原 provider/L3、Normal CMake、Ultra runtime、policy/tools 与所有打包阶段均经原任务图完成。不可覆盖交付副本为 `D:/MapleSU_Debug_20261128/r2/deliveries/debug-r3/MapleSU-5.2.1-debug.apk`，93,856,181 字节，SHA `4e8aeed4c65119e9df108846d8c09a02a4a03322d48556306e05401c8d1ffc97`，固定 `dev.maplesu.manager`、`5.2.1/50201`，证书 SHA `30bafb57e3604afe93da13a1285516e043feb82b56a861a157b53ccaa27c3506`。`DEBUG-DELIVERY.json` 保存真实 `apksigner` v2 验证及来源；快速核验 r1 对当前工具的 `V2 Signer:` 文案解析准备错误保留，r2 使用生产 verifier 同一双格式合同后通过，APK 字节全程未改。

`apk-audit-r1/RESULT.json` 已实际 PASS，SHA `a5adf8a624089925bae1ab956be445a64c79293d65b29faa8b37453ee833784a`。20 项实际 native 与 AGP 最终字节精确对应，均 arm64/16KB LOAD 且无共享 libc++；SDK archive/helper/backend/四 payload 实际配对；Normal 三 TU、有效 Ninja 对象/链接/merge/strip/APK 来源闭合，保原 JNI 并含 `getCurrentInfo`。原 127 main assets 全量逐字节保留。两个私有 deadline 符号在原 archive 各唯一定义、实际 m023 为 GLOBAL HIDDEN，JNI 中各唯一定义且不动态导出、无 UND。签名消费同一已真实验证且 SHA 相同 APK 的原加密验证日志，完整审计未再启动 JVM。`DEBUG-DELIVERY-AUDITED.json` 另绑快速交付、全面审计、实际构建、source snapshot 与七份外部 JAR 前后 SHA，不回写旧收据。

主包已立即交主线正常产品安装与实际设备验收；本构建子线 0 deviceOps，设备结果按主线原收据独立结算。同一 snapshot/SDK 的 `assembleDebugAndroidTest` 已从原入口串行启动，目录 `gradle-assembleDebugAndroidTest-r1/`；尚不由具备测试源结算实机执行。原 r3 SDK exit7、R5 独立开发 gate、两 clean、正式包、fresh claim 与真正 boot 继续分开记账。

配套 r3 `assembleDebugAndroidTest` 已于 `2026-11-28T12:08:24.782440Z` 至 `12:13:35.302244Z` 实际完成，exit0、310.506 秒，15,831 项来源前后漂移均为空，staged SDK 不变。测试包为 `D:/MapleSU_Debug_20261128/r2/deliveries/debug-r3/MapleSU-5.2.1-debug-androidTest.apk`，2,842,545 字节、SHA `0d23a73b5f57fa8989954a972553f94751644424e672eb3f4f25348b8eb4a4b0`；固定原证书、`dev.maplesu.manager.test`、目标 `dev.maplesu.manager`、`AndroidJUnitRunner` 均经实际工具验证。测试 DEX 保原 Root snapshot 用例，并含 `currentUidReadPreservesItsTypedReceipt`、`independentUidExecutesTheStandardSuPathOnce`。`test-apk-audit-r1/RESULT.json` 实际 PASS、SHA `8146107f0bc4a8b3f62adee1b92c01fc21de912996188d7a82d0adadaf62dd03`。test 构建后主 app output 与冻结副本 SHA 仍为 `4e8aeed4…`。

r3 统一交付索引为 `debug-r3/PAIRED-DEBUG-DELIVERY.json`，10,337 字节、SHA `0cd5b8c51dad5d68fe5c424a3a8916aac9d865c8f84798dbbcba77bcdab9b118`，绑定完整来源、SDK 原 exit7 与 R5、staging、原 K2/provider 红、最终 app/test 构建和核包。为继续复用原绝对路径的 native 增量目录，将 r3 全部实际 Normal/Ultra native 原证据保存到 `D:/MapleSU_Debug_20261128/r2/evidence/debug-r3-native`，97 文件、285,616,746 字节，复制前后均同 SHA。`R3-NATIVE-EVIDENCE-RETAINED.json` 收据 SHA 为 `960b0b3eb2d00330f6e1242b4bdb79e4cf0c4824215f8f073b942dae9cb868f3`。该保存与成对包交付仍不授设备功能、两 clean、正式 Release、fresh claim 或真正 boot 资格。

## r4 Root 诊断增量

统一窄回归已交回唯一 JVM 窗口后，r4 于 `2026-11-28T12:24:49.255226Z` 从原 `:manager:assembleDebug` 入口启动，日志和收据位于 `debug-r4/gradle-assembleDebug-r1/`。只应用已准入的 command30 四生产源与一个 AndroidTest、owner gate 单生产源，以及 VM deadline 两生产源；保存八项精确前像和候选。完整 VM freeze 的其余九项与 r3 源逐件相同，SDK 2,323 项选源交集变化为零，继续消费原 r3 staging/archive。有效快照仍为 15,831 项，`debug-r4/DEBUG-SOURCE-SNAPSHOT.json` SHA `af1d09fc4e5cd15dac7bab4c2760a18da530dab8f531c403ed767dd5964b798b`；应用收据 SHA `a12e205adc9c437302b9f2f564c1ce9693d979e3ca8d146958b457e8c4671f2d`。后继 Owner Refresh 属独立 SDK 修复，未加入本诊断代。主包、测试包、核包与设备结果按真实终态后续登记。

r4 主包已于 `2026-11-28T12:33:23.228814Z` 实际终态，exit0、513.962 秒。完整 Kotlin/Javac、原 traceless 26 checks/19 points、provider、Normal/Ultra native、policy/tools、DEX、签名和打包均由原任务图完成；15,831 项输入前后漂移为空，staged SDK 未变。冻结主包为 `D:/MapleSU_Debug_20261128/r2/deliveries/debug-r4/MapleSU-5.2.1-debug.apk`，97,879,018 字节、SHA `584076bff48e50dd799553b19799a862645944a6d6b5ca3f7a60f36ee8a2c5d1`；实际 `aapt2/apksigner` 验证固定原包名、版本与证书。`apk-audit-r1/RESULT.json` 实际 PASS，105,622 字节、SHA `98c812f8071baf54c1488e72485d8ef2af102bc0ad34306b25975a893a6ed7ca`，保 20 native、127 原 main assets、完整 SDK/helper/backend/四 payload、Normal 三 TU 与原私有 deadline 合同。新增 command30 JNI provider 实际唯一定义，Java DEX 消费方法、两项冻结 TU→Ninja 对象→bridge 链接均已绑定。`DEBUG-DELIVERY-AUDITED.json` SHA 为 `ae8baf51aa5f6462704bc2c39fbbb4f3d52e23607067de53a1eab898fc5e8866`。

r4 实际 native/来源证据保存于 `D:/MapleSU_Debug_20261128/r2/evidence/debug-r4-native`：121 项 current input 逐件核验，其中 91 项复用 r3 已保存且逐字节相同的原件，30 项新保存共 160,173,529 字节，单项复制前后漂移为零。原 r3 native、全部包和失败日志均保留。`R4-NATIVE-EVIDENCE-RETAINED.json` 为 77,198 字节、SHA `e4b3d9b7b365f88197bee9783bbab60a7b15fe3d190def8d2408741b5458a03f`。

主包 terminal 后，仅追加四份 AndroidTest 候选，采用 `manager-regression/current-delivery-overlay-r4-r2/SOURCE-MANIFEST.json` 的最终 SHA `e4cc6b8699dafa28ebdd8fed453a43a0e4dca23a6d66325f932413015b905229`；r1 `a824…` 原件保留且未应用、未编译。完整来源及四份前像在 `test-only-overlay-r1/`，应用收据 SHA `9ecd445149fe25861bcd396dc7fede9f2db706ff60885d55b8f16e294663722c`，后继 test snapshot SHA `50e05587520494ca83cbf1c97a618ee555793b8d5066939e8dedeab4115cea5b`。主包与 test snapshot 仅该四项测试源有差异，生产及 SDK 输入逐字节一致，主包原 `af1d09fc…` snapshot 保留。`assembleDebugAndroidTest` 于 `2026-11-28T12:36:49.372265Z` 实际启动，已复用主包 K2/Javac 的 UP-TO-DATE 对象；不以候选静态检查结算编译、包或设备通过。

r4 配套 test 已于 `2026-11-28T12:41:03.406512Z` 实际完成，exit0、254.025 秒，15,831 输入前后漂移为零、staged SDK 未变，main K2/Javac 实际 UP-TO-DATE。冻结测试包为 `D:/MapleSU_Debug_20261128/r2/deliveries/debug-r4/MapleSU-5.2.1-debug-androidTest.apk`，3,169,486 字节、SHA `3cd2594c9172b2ab53bdb129a8b6b4853c2ce8bd3e9004b26a09f4d27c9c4abd`。`test-apk-audit-r1/RESULT.json` 实际 PASS，7,191 字节、SHA `67930f8fcaa4abe62bb273928004625f7ffac94a54c927ee68a2aab8fb1e8de4`：原签名、目标包及 runner 正确，原 Root snapshot、当前 UID、command30、helper、原 task 读取和独立 SU 共五个诊断方法实际入 DEX；`SuLifecycleProbeActivity/Service` 与 `current-standard` 分支实际入 DEX/manifest。包内具备用例与设备执行继续分开，构建子线 0 deviceOps。

test 后主 app output 与冻结副本仍为 `584076bf…`，全部 121 项 r4 native/来源输入后漂移为空。`FINAL-INTEGRITY.json` SHA `ba097b81ac691bd3cc565aa8d75322e6b35df1c221148cd773ee795ae107f5bb` 绑定主/test 原包、两份真实 source snapshot、四项仅测试差异和 native 保存。最终统一索引为 `debug-r4/PAIRED-DEBUG-DELIVERY.json`，13,063 字节、SHA `b3eedac6303dd0d36564910d95df109bd806666f26f364bfece332dfbd512cbc`，完整绑定原日志、两包、SDK 归档和原 report/R5/stage、生产 diff 与全部准入/测试 overlay。后继 Owner Refresh SDK 修复和 UI r6 正方大卡/卡外刷新均明确未入 r4。全部 Gradle 与核签 JVM 已 terminal，唯一 JVM 窗口已交回；按主线接续交接要求，本线不再启动新构建或测试。两次 clean、正式 Release、Root/功能/UI 实机、fresh claim 与真正 boot 均未由本轮开发包结算。

## 两次 clean 的真实入口

使用 `scripts/verify-sdk-reproducible.py`，工作目录必须全新，来源选择文件必须对当前字节重新冻结。不能使用上代 selection 的旧 SHA；本轮只读核查的上代 selection 共 1694 个路径，均存在，但已有生产文件变化。

```powershell
py -3.14 scripts/verify-sdk-reproducible.py `
  --work-dir NEW_BUILD_DIRECTORY `
  --source-selection CURRENT_SOURCE_SELECTION `
  --kernel-source-618 .tmp/p1-kernel-six-source-r1/restore618/source `
  --kernel-objtree-618 .tmp/p1-kernel-six-source-r1/restore618/build-verification `
  --kernel-toolchain-618 .tmp/p1-kernel-six-source-r1/restore618/compiler/usr `
  --ndk "$env:ANDROID_HOME/ndk/26.1.10909125" `
  --cmake "$env:ANDROID_HOME/cmake/3.22.1/bin/cmake.exe" `
  --jobs 2 --minimum-free-bytes MEASURED_TWO_BUILD_BUDGET
```

该入口依次运行两份完整 SDK，不传 `--policy-bundle-source`；六族 Kbuild、helper/backend、四 payload、260 成员、对象依赖、源码快照及全部二进制比较均由原工具检查。临时输出走独立目录，原图、原包和失败输出保留。

## 原始证据与残留

Normal 的 27 补丁在独立非 Git 根 `D:/MapleSU_Build_Preserve/20261128/sdk-repair-normal-source-r1/` 实际重建成功，重建树与当前 applied 均为 `0130e64071ff7dadbde923204327def5cc7d7ebdc8c63104ac116cc181164435`。当前 `.applied.json` 和 `NOTICE` 取自该次真实重建，`gen_manifest.py` 随后实际成功生成当前源码描述；生产 applied 源码没有被清空或覆盖，前像保留在本轮 `before/`。旧 `ksu-payload.json` 保持原字节，其记录为 2026-11-17 的 24 补丁与 `bd6d70685ec7cef4bf9ad91b11b7fb7e5ef08bd6ef1c7a82a07beb22188a8c81` 树；旧 kernel/ksud/留存 JNI 不因此获得当前源码编译资格。

本机原日志位于 `.scratch/sdk-complete-repair-20261128/build-pairing/`：`normal-task-before*`、`normal-task-after*`、`sdk-env-check-r1/report/build-report.json`、`SDK-SELECTION-CURRENT-AUDIT.json`。首次 JVM errno 1455 准备失败另行保留，后使用小初始堆与 SerialGC 后真实进入 Gradle 任务选择；准备失败不记为产品失败。

最终仍需：当前源稳定后重新冻结；两次真实 clean SDK；用同代 SDK 完整编译、签名和校验 APK；Normal JNI 的当前 TU/对象/合并库/最终包来源绑定；真正 boot A/B 与全部适用模式、功能、UI 和环境验收。`docs/BUILD.md` 与 `docs/NATIVE_DEPENDENCIES.md` 尚有历史 `runtime/upstream-pro` 路径，实际生产使用 `runtime/maplesu-sdk` 与 `maplesuUltraSdkDirectory`；文档修订不授构建通过资格。原 2026-11-27T18:15:46Z 平台中止边界保持，本轮没有重提对应授权/SELinux动作。
