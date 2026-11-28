# Full-chain repair continuation prompt · Complete English counterpart

Checkpoint: 2026-11-28. Final device facts have been collected. This document does not claim Root/authorization, release artifacts, real boot, or full original acceptance has passed. `REPO_ROOT` is the repository root and `TRANSFER_ROOT` is the extracted migration root. First read the final checkpoint and logical-key mapping in `docs/sdk-repair-20261128/MIGRATION-HANDOFF-20261128.md`.

First read the corrected limits in `docs/sdk-repair-20261128/MIGRATION-READONLY-UPDATE-20261128.md`. `UPDATE_ROOT` is the update-package root. Keep the 09ad base unchanged; latest main documents take precedence, with the update manifest/final receipt binding the new commit. r5 only repeats a read-only baseline and grants no new production or acceptance qualification.

The following text can be pasted directly to the next agent.

This main checkpoint is source-only. Compilation, package inclusion, and device acceptance of successor sources are accounted for separately; it is not a formal Release. Preserve unrelated historical uncommitted workspace state in the private transfer without overwriting it or including it in this repair commit.

## Actual checkpoint state

Start from the four distinct facts in `MIGRATION-HANDOFF-20261128.md`: one production SDK Root call returned id0; command23 UID-table read returned EAGAIN; command30 returned valid104-byte diagnostics but factory status-116 ESTALE, only initialized+registry gateway bound and not started/published; the 104-byte frame omits installation.host/active/revision/dev-inode, so insufficient active registration remains a source-assisted hypothesis; and independent ungranted testUID10499 reached a real standard-su exec with ENOENT. They establish neither that all Root is broken nor that it is fixed. Authorized target-app SU has not passed. The same-signer r4 main/test are installed: main SHA584076bff48e50dd799553b19799a862645944a6d6b5ca3f7a60f36ee8a2c5d1 and test SHA3cd2594c9172b2ab53bdb129a8b6b4853c2ce8bd3e9004b26a09f4d27c9c4abd. Cold launch was1402ms; boot was unchanged.

A successful original current-helper getter does not establish active registration or BEGIN. The original signed task is actually LITE/init_boot/REBOOT_REQUESTED/from a historical boot, not the current auto-SDK receipt. Use ordinary authenticated Owner command28/action1/232B to read the missing fields, then pair current xattrs/helper markers. Root/helper sessions are unsuitable; helper/vendor READ can enroll, write the host guard, or mark stale/revoke consumers and is excluded from observation. r4 lacks this JNI getter; the same-bridge test-only proposal remains NOT_IMPLEMENTED_NOT_BUILT_NOT_RUN and requires newly paired app/test artifacts. Investigate UNKNOWN_SUBMISSION without replay. Owner gate12/4→12/0 and loader15/3→15/0 are frozen-generation host qualifications only;219 remains NOT_RUN. Successor Refresh22/3→22/0 and UIr6 square card/outside buttons are absent from r4; the mirror candidate is unapplied. UI preflight found no deterministic 4/7 text-threshold mismatch; independent card/footer geometry, Ultra-failure Settings clicks, and the actual bottom bar/narrow-screen/font checks remain outstanding. Release, two-clean, real boot, and all465 full original acceptances remain pending.

## Complete execution requirements

**R01.** Continue the production repair directly. Read and understand the requirements, establish verifiable goals, and use a team with explicit file or responsibility ownership. Preserve other contributors' work in the shared workspace. Continue authorized work through concrete, reviewable delivery; a plan or a general claim that the issue is fixed is insufficient.

**R02.** Read the original entry docs/development/SDK-COMPLETE-REPAIR-DEVELOPMENT-20261128.md first. That path is absent; the verified original is docs/sdk-repair-20261128/SDK-COMPLETE-REPAIR-DEVELOPMENT-20261128.md. Do not create a same-named substitute. Then read docs/sdk-repair-20261128/README.md, docs/sdk-repair-20261128/CURRENT-STATUS.md, docs/sdk-repair-20261128/inputs/SDK-REFACTOR-REQUIREMENTS.md, docs/sdk-repair-20261128/inputs/SDK-REFACTOR-PROGRESS.md, docs/sdk-repair-20261128/inputs/DEVELOPMENT-MATRIX.json, docs/sdk-repair-20261128/inputs/REQUIREMENTS-LEDGER.jsonl, and the full originals they list. All these paths are relative to the repository root.

**R03.** The final target is to restore environment detection and every original feature after flashing the real boot image: the old version worked, while detection continuously fails after the upgrade. Bind a genuinely working old A and a failing new B, locate the first divergence, restore the original capability in production source, and complete the paired SDK and Manager, same-generation release artifacts, and real-device acceptance.

**R04.** Handle every original ID from the two main documents, the original 80 items and 20 scenario groups, 119 main requirements, 90 feedback items, 142 acceptance items, 50 KPN items, and 64 continuing/additional requirements. Preserve the 29 atomic conditions within the 20 scenario groups. Preserve every originalRecord, matrixContract, requiredEvidence, procedure and expected result in the 465-row ledger. Summaries and scoped evidence do not replace original acceptance. Full original items accepted: 0; all 465 remain NOT_RUN.

**R05.** Audit the paired SDK chain segment by segment: patching/boot startup → early initialization → actual packaging of headers/libraries/helper/four payloads/backend/claim/JNI → install and upgrade migration → signature/fullUID/owner → session → current identity read → command/protocol/32–64 ABI → actual Root effect → pipe/FD return → cancellation and cleanup → bridge/Probe/Adapter/Resolver → Home/Settings → real SU/modules/WebUI. Record functions, producers and consumers, actual arguments, inputs and outputs, the first divergence, and the original receipt for every segment. Add no manual Key.

**R06.** Repair production source and every consumer while preserving all original features. Do not use delays, blind retries, repeated flashing, an online Manager prerequisite, swallowed errors, forced Ready, removed entry points, or test-only closure. Resolve comparable problems from the fixed KernelSU baseline's actual implementation and this project's real call chain.

**R07.** Final product identity may show only Ultra, Normal, each jailbreak mode supported by current evidence, or Not installed. Never show the identity label “未完成” (“Incomplete”), and add no abnormal identity labels. Internal diagnostics may describe component failures precisely; do not guess a product identity.

**R08.** A full round lasts at most 10 seconds and ends early when evidence is sufficient. Use one session, one in-flight round, and one final publication. Java, JNI, native code, queueing, actual IO, cancellation, and cleanup share the same absolute deadline. Prevent flicker and unbounded probing.

**R09.** Not installed requires reliable current exclusion evidence. For external Root, show Not installed only after confirming it is not a project mode. Busy, timeout, missing Key, missing owner, no response, and ERR_MODULE_NO_BOOT are not independent negative evidence.

**R10.** Caches, positive JNI caches, old boot/owner state, and history do not grant current identity or capabilities. Cached display may improve the first frame, followed by silent background verification. Keep cached presentation separate from current evidence and capability gates.

**R11.** Once Ultra is confirmed by current evidence, retain Ultra through Root, SDK, authorization, or module failures; revoke invalid capabilities and preserve the original stage/code/receipt. Connect each component failure to a real corrective action. Use a short Home summary and complete original errors in details. Missing evidence must not trigger guessed identities or unbounded probing.

**R12.** Keep explicit SDK install, restore, upgrade, and genuine retry available. Failure details remain readable without an owner. Add no blanket prerequisite for fresh state, Ready, Root, or a complete backup.

**R13.** For an unknown submission, inspect the original task and preserve its guard and receipts; do not replay automatically. Use the real boot/init_boot carrier for a minimal write set, readback, and restoration. Distinguish direct original-record reads from status APIs that may reconcile or write a journal. Transport exit 0 does not imply a successful file read.

**R14.** Before an ordinary app requests or receives authorization, introduce no visible global SELinux changes, mounts/namespaces, system properties, visible markers, or resident detection process. Validate authorized behavior separately. Keep original evidence for the ordinary-app baseline, first cold start, and authorized samples separately.

**R15.** Standard Ultra requires no RootKey, manual pairing, or online Manager. Preserve signatures, fullUID, protected provenance, event-driven targeted revocation, real in-flight lifecycles, and fresh legacy/carrier contracts. Do not claim that an observed installation identity provides zero-window linearization of PMS memory transactions.

**R16.** Prefer the fixed KSU baseline and actual BTF/accessor semantics. Add no invented ROM/framework/PMS barriers and guess no offsets. If a stronger contract than the fixed baseline is genuinely necessary, first explain the affected feature and necessity, then seek confirmation.

**R17.** Improve Home and Settings together, using the fixed KSU Home/Settings implementation as the reference. Improve information hierarchy, card proportions and spacing, typography, status colors, buttons, and feedback. Respect identity/evidence semantics and keep implementation details out of product flows unless they help a user make a meaningful decision.

**R18.** Preserve large-card, small-card, and three-card layouts and both Material/Miuix themes. Avoid duplicated two-line content. Preserve original authorization, hidden, pending, long and other original interface fields, and every capability gate. Keep manual install/restore reachable; do not hide features to make the interface look cleaner.

**R19.** Validate touch targets, scrolling, bottom navigation, font scaling, and narrow screens using original screenshots and actual clicks. Record and restore app preferences and system settings separately. Three frames do not prove continuous absence of flicker, and one duration does not establish a latency distribution.

**R20.** Latest UI addition: restore the square large card and move obstructed buttons outside the card, preserving entry points and usable touch targets. Account separately for source changes, compilation, inclusion in the current package, and device screenshots/clicks. Do not retroactively attribute successor changes to r4.

**R21.** Close the original Settings defect where an unknown component state suggested repair. Display confirmed Ultra separately from component failures and preserve the full original receipt. Details must not grow without bounds or be obscured by bottom navigation. A repair action requires current evidence and a matching real operation.

**R22.** Preserve the original SDK/ABI, native modules, 32/64-bit su, Panic, jailbreak/parasitic modes, all modules/WebUI, first cold start without Manager and with zero modules, and boot/uninstall scripts. Regress all 38 SDK/43 JNI interfaces, unchanged public APIs, old external symbols, numeric codes, formats, types/calling conventions, and lifecycles through real consumers.

**R23.** Preserve original images, packages, failures, other contributors' edits, logs, and pre-fix inputs. Account separately for production implementation, source selection, host tests, actual packages, signatures, images, and device effects. Narrow compilation or static peer review does not establish complete success or device side-channel/latency acceptance.

**R24.** Prioritize Root return, positive Normal native caches, and Manager regressions listed in CURRENT-STATUS. Reuse frozen scoped passes only while the relevant source binding still matches. After a change, revalidate the affected closure; do not mechanically rerun every historical test.

**R25.** Preserve the original platform-stop boundary at 2026-11-27T18:15:46Z. Do not automatically resubmit the blocked dedicated observer/procattr/SELinux action. The precise next interrupted command is unknown; do not invent it. Complete independent source, lifecycle, compilation, and documentation work first.

**R26.** The user has explicitly instructed normal product Debug installation, default startup, and feature acceptance; do not request that authorization again. Obtain actual installation/startup/interaction evidence from a usable Debug promptly, then repair the first divergence. Preserve authorization feedback and pending/long interface semantics. After a real grant, prove actual SU/Root effects in the target app; a durable decision, UID mirror, or Manager's own Root does not replace that proof.

**R27.** The user identified 5.2.0 as the working old A and reported that detection genuinely began failing after switching to init_boot. Bind the APK/SDK/helper/backend/boot/init_boot/signature/fullUID/owner and runtime originals precisely. If the earliest failing B is still unbound, record the gap rather than substituting a later failing candidate.

**R28.** The full loop remains A/B reproduction → first error and production repair → all consumer adaptation → necessary pre-fix failures, post-fix results, and unified formal regression → two clean SDK builds and same-generation source freeze → real boot and device acceptance for every applicable mode, feature/UI/environment → settlement of every original ID. Do not transfer acceptance between stages.

**R29.** Deliver production diffs, the per-ID matrix, interface/provenance/SHA inventories, original logs, same-generation SDK/signed APK/necessary images, and explicit remaining issues. Mark Release, two-clean, real-boot, or original acceptance work as pending when incomplete; do not mark the overall goal complete.

**R30.** The latest priority is to document the issues promptly and hand the full-chain investigation to the next agent. Do not delay handoff until Root is repaired or Release is complete. Clearly distinguish proven facts, the first divergence, fixes, pending validation, and next actions; provide more than a summary.

**R31.** Commit and push the final changes to main without creating another branch. Add no tool attribution or promotional branding to commit messages, signatures, or new documents. Preserve other contributors' edits without resetting or overwriting original work. The final delivery receipt must prove the actual commit, push result, and remote main binding.

**R32.** Provide Git pull instructions and a migration ZIP containing every required file and document for another device. Use relative paths for repository files. Map external artifacts, original logs/screenshots/packages/failures/frozen sources and required tool inputs through logical keys in the migration manifest, then relocate through REPO_ROOT/TRANSFER_ROOT after extraction. Explicitly mark unknown or missing items as pending; do not claim that the ZIP is complete without evidence.

**R33.** Include every user requirement in the Chinese prompt and provide a complete English counterpart with matching item numbers, including all additions from this round. Preserve original IDs, full procedure/expected contracts, and hard constraints; an English summary does not replace the originals. New instructions must not require the other device to have the original host's drive letters or cache directories. Preserve raw originals byte-for-byte in the private migration package.

**R34.** Use minimal, surgical changes: trace every production edit to an actual requirement and first error while matching existing style. Reproduce and minimize first, change one variable at a time, and preserve reproducible inputs and pre-/post-fix evidence. When evidence conflicts, return to the earliest uncertain stage.

**R35.** Interpret evidence in this order: actual runtime → original network/IPC receipts → artifacts actually in use → current configuration → persisted state → generated output → repository source. Comments and dead code do not override runtime facts. Distinguish controlled source analysis, fixtures, compilation, real protocol behavior, and device effects.

**R36.** Pair command23 EAGAIN with the original Root/UID/close phase receipts and factory started/published/start/target first errors. Use child facts only when operationResultAvailable or a valid frame supports them. Keep I64/U64 as decimal strings, do not replace unknown values with zero, and do not print native handles. A current UID-list failure is not an empty table, denial, or proof of absence.

**R37.** Close each real-boot segment independently: protected source producer, early hold/release, RO/NX, carrier/resident storage, metadata consumer, contiguous support placement, and image length/restoration. Metadata or sourceSupport declarations do not establish usable production storage or real boot. Zero-filled bytes do not prove unused storage.

**R38.** Keep package generations distinct. Current r4 reuses the original cc27 SDK; explicitly list successor Owner Refresh or latest UI changes when they are absent from that package. Verify the main APK, test APK, fixture source, SDK archive/four payloads, signature, and device-installed SHA independently. A fixture-only change does not settle a product repair.

## Original IDs and complete acceptance text

All 465 original IDs are listed individually in `docs/sdk-repair-20261128/execution-20261128/requirements/ORIGINAL-ID-INDEX-20261128.md`, with exact lines in `REQUIREMENTS-EXECUTION.jsonl` in the same directory. The full ledger fields and every original text remain authoritative for acceptance. Start from the current first divergence; for affected original IDs, return to the complete original procedure/expected. Do not mechanically rerun every historical test merely to start investigating.

Original group counts: 119 requirements, 90 feedback, 142 acceptance, 50 kpatchNextFunctions, 20 constraints, 20 conditionGroups, 12 additionalConditions, and 12 currentWork. Preserve the original 80 items/20 groups/29 atomic conditions and 64 continuing/additional requirements. R01–R38 in this prompt map user instructions; they replace no original IDs.

## Starting work

1. Verify Git main against the migration manifest's commit/file SHA values, then read the small set of current entry points in the issue handoff. Preserve raw originals and do not execute historical argv directly.
2. Start from the last actual paired main APK/test APK/device results and locate the first divergence across command23/factory/Root/authorization. Root authorization is still not accepted.
3. Close one actual end-to-end branch before expanding to the complete SDK pairing chain. For unknown submissions, inspect the original task. Any explicit new submission must retain user intent and its genuine original receipt.
4. After production and consumer repairs, revalidate the affected dependency closure and preserve pre-fix/post-fix results; then continue unified regression, two-clean, same-generation release delivery, real boot/features/UI/environment, and every original acceptance ID.
5. Keep independent evidence for the old 5.2.0/init_boot first divergence, Owner/legacy/Normal, real-boot storage, modules/WebUI, and the ordinary-app versus authorized environments. Deliver explicit outcomes and remaining issues when finished.
