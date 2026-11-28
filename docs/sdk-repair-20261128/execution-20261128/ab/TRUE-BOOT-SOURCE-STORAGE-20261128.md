# 固定真正 boot 的 source 存储、保留与映射候选核验

本轮承接 source metadata 修复，先验证 source producer 的真实位置。没有修改 Carrier、ResidentStorage、C 支持代码或任何镜像；没有启动 JVM、编译、设备或刷写。原 r2 源码及 app/testAPK 保留。下述结论只限制已经核验的候选，不宣称所有可能的载体设计均被排除。

## 当前未闭合的生产边界

`UltraKernelManagerClaimCarrier.connect()` 仍通过 `plan()` 把全部 runtime section 文件字节放入 text padding；`bootStart():367` 只提供 X0=anchor。它没有生产一个 source 地址、长度、RO/NX 映射或持有者。已有 source v5/v4 的 C 入口与新增 paired metadata 独立成立，并不补出该 source producer。

本轮没有将新增 `sourceSupport` 能力声明当成实际 source，也没有把 Unicorn 的 RO source fixture 接入生产路径。尚未达到 anchor5、descriptor4、X1/X2、source materializer、原能力和真实 boot 的端到端修复资格。

## 同一原 Image 的完整内存尾部

原恢复 boot 与 native Image 的 kernel 字节逐字一致：

- 原恢复 boot：`C:/MapleSU_Build_Preserve/20261128/user-release-r3/initboot-device-r1/true-boot-r3/build/generated-recovery/original.img`，100,663,296B，SHA `c07fd486b563c370d2294f580be02fb5b24feaf4966932d3111d6a61b219f243`。
- 对应 raw Image：`D:/Maple_Workflow/MapleSU/native-inputs/kernels/android15-6.6-346d51ea/Image`，36,661,760B，SHA `346d51ea1f63413ffa5d99c5c426806291af3573f0a1d66a7621c388e835880e`。
- 原 boot v4 header：kernel 36,661,760B，**ramdisk 0B**。本候选没有可直接复用的 boot ramdisk source；另造 ramdisk 的 bootloader/早期消费者资格尚无证据。

本轮重读实际 kallsyms 原地址表，保留文件外 BSS 符号；没有误用只包含文件内行的 TSV，亦没有把另一内核的 System.map 当本输入。

| 当前 Image 的真实边界 | Image 相对地址 |
|---|---:|
| 文件末尾 | 36,661,760 |
| `__bss_start` | 36,663,296 |
| `__bss_stop` | 37,265,760 |
| `init_pg_dir` | 37,269,504 |
| `init_pg_end` | 37,281,792 |
| `_end` | 37,289,984 |
| header `image_size` | 37,289,984 |

`UltraKernelResidentStorage.candidate():29` 的 publication slot 所在 BSS→page-directory 对齐 gap 总共 **3,744B**。64B slot 对齐后剩余 **3,648B**，也不是现有文件内字节。它不容纳此前 paired claim 的 232,847B runtime 文件内容；初始化 slot 的既有 wrapper 也不是 source producer。

把 232,847B 直接追加到现 raw Image 文件末尾，会覆盖原 `__bss_start..__bss_stop` 的初始内容范围。只增文件长度或 header `image_size`，并没有相应的真实 reserve、映射保护、source 持有和释放合同，不能据文件存在认定启动时 source 存活。

## 大片零内容不等于空闲存储

完整文件最大的连续零串为 360,440B，范围 `[34,865,816,35,226,256)`，实际位于 `_printk_rb_static_infos` 对象内部。它是有真实用途的内核数据，不是可写入 claim 的空洞。

`__start_rodata..__end_rodata` 中大于等于512B的零串共98个、宽松总量137,663B，最大2,703B。较大者属于 `devlink_linecard_get_do_nl_policy`、`devlink_rate_get_do_nl_policy`、`drm_ioctls`、`page_uni2charset` 等真实对象或其记录范围。所有零字节的更宽松扫描还会计入结构字段、指针和数组；本轮没有把这些有语义的零字段当作 padding。

另一个较大零区位于 `__idmap_text_end` 附近与 `__init_begin` 之间，59,296B，并含多个边界符号；没有从它取得完整 source 容量及持有证明。原 built-in initramfs 的实际 size word 为 **512B**，同样不足。

这些观察与原 text padding 106,612B 的宽松总上界分开。它们不放宽 text planner、BTF/真实访问器、CFI、section 或任何保护范围；不移除原功能以缩小 claim。

## source 生产实现仍需的具体工作

当前获证的现存区域没有给出完整 source。后续若采用 Image tail，生产改动至少要同时提供：

1. 由本次真实原图导出的 source 文件字节位置，避免旧 BSS、page directory 和既有对象；Boot Builder、spec/applier 与 original recovery 必须理解长度变化并可回读恢复。
2. 在该内存被普通内存初始化或分配复用以前建立真实保留；header 声明不单独充当内核内存保留的运行证据。
3. 与当前早期调用点配对的 source 映射及 RO/NX 保护事实，完整持有至 source materializer 正常、失败或 quarantine 返回；释放/保留责任与原错分别记录。
4. 之后才将 anchor5、descriptor4/header56、source-relative chunks、真实 source X1/X2 和本次 source materializer 入口接入 Carrier。support 自身3,212B/2,440B的连续放置问题仍独立存在。

这里列出需要配对的实际 producer/consumer，尚未选用或实现该新 tail 设计。没有自动选择 init_boot、KMI_BOOT_MODULE、小 retained claim、Manager 在线或手动 Key 作为 raw boot 修复替代。

## 可复现原件

只读运行：

```powershell
py -3.12 .scratch/sdk-complete-repair-20261128/ab/source-carrier-20261128/inspect_source_storage.py --out .scratch/sdk-complete-repair-20261128/ab/source-carrier-20261128/SOURCE-STORAGE-new.json
```

输出采用 exclusive create，已有原件不被覆盖。脚本绑定原 boot/kernel、完整原 kallsyms、六份生产/依据源 SHA，重复核对来源未变。r1 没有绑定 boot header；保留其原结果，r2增加 boot/kernel逐字绑定与0B ramdisk，不覆盖 r1。

- `D:/Maple_Workflow/MapleSU/.scratch/sdk-complete-repair-20261128/ab/source-carrier-20261128/SOURCE-STORAGE.json`：10,640B，SHA `836a8a5bc4271f2f02af4271a1de773b2b1e855c05c25a97043226fe3fa042d0`。
- `D:/Maple_Workflow/MapleSU/.scratch/sdk-complete-repair-20261128/ab/source-carrier-20261128/SOURCE-STORAGE-r2.json`：11,008B，SHA `62fd2cde2f0f7e559fee8fac1018b88c5179e92fd8eb3ef4e81d68904887dc19`。

本轮 production edits=0、image writes=0、JVM starts=0、compiler starts=0、device operations=0，`qualifiedProtectedSourceProducer=false`。没有完成 generator 回放、真实 boot 或任何完整原 ID 验收。原平台中止收据及旧专用诊断不重放边界保持。
