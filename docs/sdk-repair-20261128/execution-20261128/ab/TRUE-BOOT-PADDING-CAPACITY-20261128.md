# 固定真正 boot 输入的连续区与总容量补证

日期：2026-11-28。仅用 Python 读取原生产留下的恢复镜像、实际 kallsyms、原 APK 的 ELF 和当前 consumer 源码；没有启动 JVM、编译、设备命令或写镜像。公开记录使用稳定设备标签 `PLQ110本轮设备`，完整设备绑定继续引用原 preflight、slot/boot/事务原证据。

本证据关闭 `TRUE-BOOT-READINESS-20261128.md` 中尚待验证的“通过预留大 support 区、重排既有小 group 解决首错”候选：**固定原图在 recipe 分配前也没有足够连续区，且完整本代 claim 的文件字节总量还超过所有零/NOP空间的宽松上界。** 单独修支持代码的连续分配，尚不足以完成这条真正 boot 生产链。

## 实际输入与恢复链

原失败栈已明确经过 `UltraKernelFlow.prepareRetainedGenerated():207`，再对 `recovered.image` 调 `prepareGenerated():258`。原执行目录保留了该次生产恢复产物：

`C:/MapleSU_Build_Preserve/20261128/user-release-r3/initboot-device-r1/true-boot-r3/build/generated-recovery/original.img`

| 对象 | 实测身份 |
|---|---|
| 原输入历史 boot | SHA `afcabb30ff1573ff114fe2ee7d9734e5c67df048b0b8d2e4db63e540b79183a8`；不是当前设备 PRE |
| 该次恢复 boot | 100663296B；SHA `c07fd486b563c370d2294f580be02fb5b24feaf4966932d3111d6a61b219f243` |
| 该次恢复 kernel | RAW_ARM64；36661760B；SHA `346d51ea1f63413ffa5d99c5c426806291af3573f0a1d66a7621c388e835880e` |
| archived inverse 原身份 | `ultra-kernels/recovery/kernel-inverses/7a78d504d95c5768744fd264de862fc0166e2f2235d99d5d76ae2a13534e85e7.json` 的 originalKernelSha256 与上项相同 |
| Python 生产 kallsyms 解码 | 106142 条符号；`_stext=0x10000`，`_etext=0x1090000` |

这次没有把已修补的 `7a78d504…` raw kernel 当作未分配原图，也没有复跑恢复器或 generator。

## 连续容量的严格上界

先只扫描实际 `_stext.._etext` 中 4B 对齐的零字或 AArch64 NOP，不扣任何符号、保护区、profile、recipe 或 claim 占用。这是比当前 planner 更宽松的候选空间上界。再分别扣符号起点及实际 runtime/init区域：

| 扫描阶段 | 区间数 | 总字节 | 最大连续字节 |
|---|---:|---:|---:|
| 原 text 全部零/NOP，未扣任何限制 | 12859 | 106612 | **2124** |
| 再按实际符号起点截断 | 12823 | 106380 | **2120** |
| 再排 runtime patch 与 init区 | 1026 | 34416 | **2120** |
| 原生产失败日志，recipe之后 | 未输出完整列表 | 未输出 | **2120** |

最大的原区为 `[0x10697b4, 0x106a000)`，2124B。起点本身是实际符号 `__kprobes_text_end`，当前生产规则跳过符号起点的4B后为 `[0x10697b8, 0x106a000)`，2120B；下一个实际区段起点为 `__hyp_idmap_text_start` 等符号。该区没有被本次导出的 runtime/init 排除范围覆盖。

其他原区包括 1648B、1488B、1468B、1408B；其中 `[0x10230, 0x10800)` 的1488B位于实际 `__entry_text_start..__entry_text_end`，需继续排除。脚本按实际 PREL32 解码了7133条 jump table和29945条 alternative记录，没有猜偏移或放宽生产保护区。

本次没有将 nameBefore前缀规则、runtime profile、recipe/group/shifted原区及 claim 自身占用扣入后两项，因此这两项仍是实际可用空间的**上界**。即使不扣这些项，3212B bootstrap与2440B materializer都超过2124B。recipe只在同一原图中新增占用，其顺序变化不会创造更大的零/NOP区，所以这个固定输入上的“先留大区再放小group”候选已被排除。

原04:11失败没有输出该次完整 rendered.records/placement列表。现存历史 `k22-ultra-6.6.89.spec` 确有较小 cave group聚集于0x3fa80附近的布局，但它不是该次免Key generator的精确渲染记录，本证据没有拿它冒充该轮 after列表。上面的原图宽松上界已足够决定本次容量问题，无需据历史spec猜当前placement。

## 完整 payload 的第二个总容量缺口

原红例 APK `7851227e…` 中的 `assets/ultra-manager-claim/android15-6.6/claim.so` 为370856B，SHA `6ad85cd0ec08ba584030f58e73e50881b4ff41746f5c1d87b785d58c5633fd4e`。

按实际 `UltraKernelManagerClaimCarrier.parseElf():758–771` 的选择条件读取 ELF：SHF_ALLOC、非空、PROGBITS/NOBITS，并排除其列出的诊断/布局节。消费的16个 runtime section中：

| 项目 | 实际字节 |
|---|---:|
| `.text` 文件字节 | **216596** |
| 全部选中 runtime section 文件字节 | **232847** |
| 全原 text 零/NOP总量的最宽松上界 | **106612** |
| 仅 runtime/init与符号约束后的上界 | **34416** |
| runtime payload 对最宽松上界的缺口 | **126235** |
| runtime payload 对后者上界的缺口 | **198431** |

这些缺口尚未计入 bootstrap、materializer、permissions、continuation、descriptor、anchor、deployment和chunk table的占用。`.text` 一节自身就超过最宽松总量。runtime layout/profile绑定修改对应固定长度的数据节，未移除`.text`。

当前 `plan():572–580` 会将所有选中 section.file分块放入同一 padding池。分块能降低单次连续需求，不能降低总文件字节。即使支持代码分节和materializer源码拆分全部完成，这份完整本代claim仍有这个独立容量缺口；增加chunk次数或重排小group不关闭它。

## 对下一步生产修复的约束

支持代码分节仍是对3212B/2440B首错的有效修复方向之一，但本固定输入的完整真正 boot闭环必须同时解决payload的受保护来源与真实加载路径。当前C已有 source anchor v5、materializer v4和 `msu_manager_resident_boot_deployment_source()` 的长度/范围/CRC/生命周期合同；当前Kotlin raw claim planner仍生成v3内嵌chunk格式。本次没有查得一条已完成的raw boot生产consumer可直接宣称已接通这个source入口。

后续应依据实际生产早期初始化与受保护载体，核清source字节由谁装载、何时持有、何时释放，以及无Manager首次冷启和原能力全部保留。已有显式 `KMI_BOOT_MODULE` 可生成含kernel的boot载体，应与raw kernel patch路线分别记账；本次没有把它记作原raw路线修复成功，也没有因容量失败自动选择init_boot。禁止以小retained claim、删功能、扩大未证区域或增加重试掩盖本缺口。

## 新证据与验证边界

本次新文件均在独立目录：

- `.scratch/sdk-complete-repair-20261128/ab/true-boot-readiness-20261128/inspect_padding_capacity.py`
- 同目录 `PADDING-CAPACITY.json`：源镜像、kernel、实际符号、分级容量、前20个区间及其保护交集、生产源码SHA。
- 同目录 `inspect_payload_capacity.py`、`PAYLOAD-CAPACITY.json`：实际runtime ELF节、consumer选择行和总量缺口。

raw扫描含三层遍历、实际表解析和100MiB源SHA，5.621秒；ELF读取约0.9秒。原图、原APK、原捕获和生产源码均保持原字节。所有结论为源码/ELF/原始输入的静态容量证明，不代表新generator执行、编译、启动或实机验收通过。
