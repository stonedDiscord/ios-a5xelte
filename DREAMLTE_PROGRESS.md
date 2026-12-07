## Branch comparison: IOSurface ABI lead — 2026-12-07

Fetched origin/build and upstream branches. A03 commit 220d75a fixes the iOS 16 IOSurface plane result layout: plane base 0x64 and bytesPerRow at 0x10. DREAMLTE shared code still used the old 0x68/0x08 layout, so added DREAMLTE overlay 0291 in commit f7a9f27. HEROLTE iOS 18 GPU/display patches are a different stack and were not copied. Goal is paused; no build, reboot, flash, or filesystem write performed.

## 0290 early console mute patch — 2026-12-07

Added commit 5d0bc88 to xnu/patches/0067-sweet-console-mute.patch. With sweetfb_noconsole=1, AppleCLCD now mutes video console output during start(), before userspace submits a framebuffer swap; persistent USB log append and panic visibility remain unchanged. This addresses the observed Apple logo being covered by continuing logs on 0289. No device write or build has been started. Next action is a single CI kernel build/package and BOOT-only trial after artifact verification; 0289 remains installed meanwhile.

## 0289 retained console confirms later daemon startup, no framebuffer swap — 2026-12-07

Read-only retained console research/dreamlte/ci47338885635/0289-latest-console.log
contains473864 bytes (SHA256 889e488c39075303939134443ea155e2cd69086a7d236778fa97e3e7eb0e103a). It confirms
backboardd and tccd each exec once, with no panic(cpu and no SWEET FB swap.
SpringBoard continues filesystem and service activity. HFS repeatedly reports
bad vnode launchd_cache_loader.log (cnid321322) and marks iOSRoot inconsistent;
no repair or redeployment performed. Current0289 runtime remains installed;
no further device write. Next action still requires physical screen state to
choose whether to retain this boot or run another controlled trial.

## 0289 capture completed; console overlay suppressed but GUI did not reach swap — 2026-12-07

Bounded600-second capture session77947 exited0, saved454696 bytes at
research/dreamlte/ci47338885635/0289-console.log (SHA256
9d3dcfb2a348d496b843ef27e70d744e1c32d95159f76611ae56b8a061d495ff). Boot reached SpringBoard and backboardd
exec once, with no tccd exec or framebuffer swap before capture completion.
No panic(cpu recorded. The sweetfb_noconsole=1 argument was accepted in
boot-args; absence of swaps means it could not yet mute the overlay in this
run. This does not invalidate0288's verified swaps; it shows0289 timing/user
space variation. No further flash or reboot yet. Keep0289 installed while
awaiting physical screen report; preserve completed log.

## 0289 installed; console-overlay suppression capture active — 2026-12-07

BOOT-only download reboot same-port verification passed. Checksum-guarded
Heimdall upload of0289 reached100% and process exit0; log
research/dreamlte/ci47338885635/0289-flash.log. No USERDATA or protected
partition writes. XNU USB returned; one bounded600-second capture now runs
via PID/session77947 to research/dreamlte/ci47338885635/0289-console.log.
0289 adds only sweetfb_noconsole=1, which keeps persistent USB/serial log
capture while muting framebuffer console painting after first GUI swap.
Follow this existing capture; do not duplicate, cancel or reboot it.

## 0289 console-overlay suppression package verified — 2026-12-07

User reports the Apple logo became obscured by ongoing console text while the
loading bar advanced. Existing AppleCLCD present() code supports
sweetfb_noconsole=1: after first GUI swap it mutes console drawing, retains
persistent log appends, and still prints panics. Prepared BOOT candidate using
same verified0288 kernel, preserved0287 ADT and exact0288 boot arguments plus
sweetfb_noconsole=1. Command is464 bytes (<608).
Candidate shim/out/dreamlte-xnu-0289-noconsole.img SHA256
a3b2cd75abf657ac493eb403650f8dfc3403b88582b8656600ebfcd942e63c88, 18487312 bytes. Payload
shim/out/dreamlte-0289-noconsole-payload.bin SHA256
ea8f11f73c9ce964cd82f03ce6274ac720cb489c746809c743d7ae0012966560.
S8 metadata/ramdisk/DTBH/loader/payload/USB/partition verifier PASS.
Phone still enumerates1209:0001 address74. Next BOOT-only trial of this
reversible console-visibility argument; no other partition writes.

## 0288 final SpringBoard sample resolved to display initialization — 2026-12-04

Decoded last captured SpringBoard27 sample against exact20H392 cache,
subtracting runtime slide0x1c288000. PC1a5c8bb5c resolves to UIKitCore
+[UIApplication displayManagerObserver]+4; LR1be918420 is FrontBoard.
Remaining frames include +[FBDisplayManager sharedInstance]+0x70,
_FBSystemShellInitialize+0x178 and SpringBoard _SBSystemAppMain+0x1370.
This differs from earlier synchronous preferences samples and supports
continued initialization, not a proven permanent preferences deadlock.
Frame submissions reached swaps2/3/4 in completed capture; they do not prove
visible SpringBoard. Await physical display report already requested.
Capture18874 completed naturally; phone0288 remains untouched. Next inspect
FrontBoard display initialization if physical interface remains unavailable;
do not assume absent accelerator alone blocks CPU framebuffer presentation.

## 0288 capture completed naturally — 2026-12-04

Original1200-second session18874 exited0, saved635240 bytes to
 research/dreamlte/ci47338885635/0288-console.log.
SHA256 7a47cee930b1cab91f6498abd051c6fe0fe1a66ebfc8d629e4308d73b275a038.
One tccd exec, named ops22/1 accepted; no tccd crash or panic(cpu in capture.
Framebuffer surfaces2/3 submitted1440x2960 BGRA stride5888. SpringBoard
continued into ControlCenterServices initialization. Visible interface still
unverified. Do not restart finished capture or reboot merely to extend it.
Phone remains0288; next inspect latest GUI samples and verify physical display
outcome before selecting another change. No new build or device write.

## 0288 framebuffer swaps observed — 2026-12-04

Original capture18874 records framebuffer swaps for surfaces2 and3,
1440x2960 BGRA, stride5888. Backboardd57 has therefore reached real frame
submission after opening AppleCLCD. Visible SpringBoard interface remains
unverified; swaps alone do not establish GUI completion. tccd38 named ops22/1
were accepted by explicit lab workaround; no tccd crash or panic(cpu in
621877-byte observation. Fourth UFS sample completed12601 requests, versus
2087/7238/10535 earlier, confirming storage progress. Capture still active
at19:05 elapsed; follow existing18874/PID128448 to natural completion.
No new build, reboot, flash or replacement capture.

## 0288 tccd named-profile operations verified at runtime — 2026-12-04

Original live capture18874 records tccd38 named op22 and op1 both accepted
without policy (explicit lab mode). This verifies exact-cache ABI handling
was exercised; it does not prove policy enforcement or sustained service
survival. Only one tccd exec and no tccd crash recorded at581535 bytes.
Backboardd57 opened AppleCLCD successfully and probes absent IOAcceleratorES
and Legacy services. No framebuffer swaps yet at that observation.
UFS second sample completed7238 versus2087 initially: storage progressed.
Continue original1200-second capture18874/PID128448 to natural completion;
no reboot, new capture or build. Visible SpringBoard remains unverified.

## 0288 first GUI sample decoded; original capture still active — 2026-12-04

First sample eventually completed: backboardd57 has1 thread, SpringBoard27
has2. Exact20H392 cache symbols with runtime slide0x1c288000 place backboardd
in dyld loading and SpringBoard main in mach_msg2/internal through libdispatch,
libxpc synchronous reply and CoreFoundation CFXPreferences connection setup.
These are transient snapshots, not proof of deadlock. Subsequent SpringBoard
syscalls and additional service execs demonstrate later userspace activity.
tccd has exec'd once; named-profile ops22/1 outcome remains unverified.
No framebuffer swaps or panic(cpu in latest inspected capture.
Original capture session18874/PID128448 remains active; keep phone0288 and
follow that capture to natural completion. No new build, reboot or capture.
Visible SpringBoard remains unverified.

## 0288 SpringBoard process launched; display pending — 2026-12-04

Live capture18874 reached exec SpringBoard[27] after successful corecrypto
FIPS tests, keybag load, usermanager early setup and featureflags startup.
At449051 bytes no tccd named operations, backboardd, framebuffer swaps or
panic(cpu were recorded. UFS sample seq2088 completed2087 shows SpringBoard
64KiB read in flight at sample time; this single sample does not prove a stall.
Capture remains active; continue existing session18874 without reboot or
replacement capture. Visible SpringBoard and0288 tccd workaround unverified.

## 0288 runtime reached mount setup and seputil — 2026-12-04

Existing capture18874 remains live. Root mounted as HFS iOSRoot; launchd
completed ignition, ran fsck/mount/mount_hfs and advanced to seputil.
HFS orphan cleanup logged cat_delete thread-record1432913 failure and
inconsistent reason2 caller0xfffffff00774d3cc, then removed3 orphaned files
and1 directory and continued boot. This is actual filesystem evidence;
not evidence that filesystem repair is required for the display blocker.
No speculative repair/redeployment performed. At426004 captured bytes no
panic(cpu, tccd named operation or SpringBoard/backboardd launch was present.
Continue existing1200-second capture18874; do not restart/reboot for silence.

## 0288 installed; USB returned and bounded capture active — 2026-12-04

USB download reboot acknowledged and same-port04e8:685d verified (address72).
Checksum-guarded Heimdall BOOT-only upload reached100%, exited0, rebooted;
log research/dreamlte/ci47338885635/0288-flash.log. Candidate SHA256 remains
 de54fe806cfb01a19eb285738613e1d9b51c28e81da32f58d3d2c68e2632ab09.
No other partitions written. XNU USB returned1209:0001 address73.
Single1200-second capture active, session18874:
 research/dreamlte/ci47338885635/0288-console.log.
Initial capture passed launchd ignition/shared-cache discovery; tccd named
operations and visible SpringBoard not yet verified. Follow this existing
session/log; do not duplicate or restart the capture, build or boot.

## 0288 BOOT package verified; loader comparison resolved — 2026-12-04

Candidate shim/out/dreamlte-xnu-0288-tccd.img is 18487312 bytes, SHA256
 de54fe806cfb01a19eb285738613e1d9b51c28e81da32f58d3d2c68e2632ab09.
BOOT verifier PASS for stock metadata/ramdisk/DTBH, loader, payload, USB
opt-in and partition fit. Preserves0287 ADT and command plus explicit
 dreamlte_sandbox_named=1 (444 bytes, below608-byte field capacity).
Full padded loader comparison against0287 PASS: only relative byte17 differs,
within arm64 Image image_size field (16613376 to16617472), expected from
packer payload-size rounding. Loader is18544 bytes; actual payload starts
at BOOT offset22528. Earlier first-magic search found a loader string at11570,
not the payload boundary; full loader comparison now removes that ambiguity.
No device writes or reboot yet. USB1209:0001 address71 still present.
Next check reboot capability, then authorized BOOT-only0288 trial and one
bounded capture to verify tccd named operations and display progression.
Visible SpringBoard remains unverified. No new build or cancellation.

## 0288 CI success and artifact verification passed — 2026-12-04

Run47338885635 completed SUCCESS for
cacc3a31749b1d83faac3e02fb22e785ac4ee75d. Downloads34126 (buildtree) and15852
(kernel) both completed exit0. Artifacts under research/dreamlte/ci47338885635.
Updated dreamlte-verify-ci.py content gate PASS:23 source hashes,15 linked
symbols,147 diagnostic markers, profile hashes and kernel checksum.
Kernel SHA256 1bd11c0e2b8bd09295df80c1871ffc5756018f767b3deeaa5819bfab3a5b975c.
Named-profile helper tests also PASS against actual archived sweet_amfi.c,
extracted privately as ci47338885635/archived-sweet_amfi.c. Runtime untested.
Next package0288 BOOT with preserved0287 loader/ADT/arguments plus explicit
 dreamlte_sandbox_named=1; check command length before packing and verify BOOT.
No device writes, new capture, duplicate build or cancellation. Phone remains
0287 with last reported loading bar; visible SpringBoard remains unverified.

## 0288 single CI run active — 2026-12-04

Pushed cacc3a31749b1d83faac3e02fb22e785ac4ee75d to dreamlte-bringup.
Push-triggered run47338885635 verified in_progress, job145061250530 on
macos-15-intel, dependency step active; full kernel build pending. No duplicate
dispatch/cancellation. Local host tests, ARM64 syntax/object compilation and
exact-source patch roundtrip passed. Updated manifest is committed. Next
follow this exact run, inspect logs/artifact hashes and run named-profile
host test against archived source before packaging a BOOT trial. Keep0287
running; capture81342 is terminal, do not restart it. Last display report is
loading bar; visible SpringBoard remains unverified. No device writes.

## 0288 ARM64 object and patch checks passed — 2026-12-04

Exact-source reverse/apply roundtrip with fuzz0 passed. Actual ARM64 object
compilation sweet_amfi.c passed; private object in0288-local-objs. Initial
object attempt failed only because output directory was absent; created it
and reran successfully. Updated artifact manifest sweet_amfi source hash and
explicit named-op lab diagnostic marker for0288. Profile generator includes
all DREAMLTE overlays automatically, including0288. Host helper tests and
syntax compilation previously passed. Full CI/link and runtime remain pending;
no CI dispatch, new capture, reboot or flash yet. Next inspect current Actions
state before pushing a single0288 build. Preserve running0287/loading bar;
visible SpringBoard remains unverified.

## 0288 named-profile host checks passed — 2026-12-04

Verified original tccd profile string at unslid0x100057849 is com.apple.tccd.
New tools/dreamlte-sandbox-named-test.py compiles and executes the actual
helper extracted from supplied source with modeled copyin/copyinstr faults.
PASS: both opt-in gates, caller/profile scope, NULL/faulting user memory,
64-byte nonterminated name rejection and unsupported parameter rejection.
This verifies helper behavior only; kernel integration/runtime still pending.
ARM64 syntax check previously passed. Next patch roundtrip/object check,
profile/manifest integration and single CI build before any BOOT trial.
No device changes, new capture or CI dispatch. Phone remains0287; loading
bar last reported, visible SpringBoard interface remains unverified.

## 0288 tccd named-profile lab workaround prepared — 2026-12-04

Added xnu/dreamlte/0288-dreamlte-tccd-named-profile-lab.patch; applied to
private fs0283-build source. Separate dreamlte_sandbox_named=1 option plus
existing dreamlte_sandbox_disabled=1 required. Only caller name tccd and
profile com.apple.tccd accepted for decoded ops22/1. Validates copyin,
copyinstr bounded64-byte profile, NULL name and unsupported parameters.
Explicitly acknowledges requests without installing/enforcing a policy;
compiled profiles/extensions/other operations remain unsupported.
Actual ARM64 syntax compilation sweet_amfi.c passed using saved CI command.
Host fault/gating/name/parameter tests, patch roundtrip, object/full build and
manifest verification still pending. No CI dispatched or device changes.
Do not enable on phone before validation;0287 remains installed/running.
Next implement meaningful host ABI checks and review exact tccd profile string
before building. Visible SpringBoard remains unverified.

## Exact-cache named Sandbox profile ABI decoded — 2026-12-04

Original tccd has one sandbox_init import call at unslid0x10001305c,
flags1 and error pointer on stack; nonzero branches0x10001333c into abort.
Exact20H392 shared cache sandbox_init0x1d1af5834 tail-calls
sandbox_init_with_parameters0x1d1af5470. Flags1 selects dynamically resolved
sandbox_compile_named. That function0x1d416f4d4 calls Sandbox op22 with
argument containing one user pointer to the profile name. Nonzero falls back
to file search0x1d416f39c; failure produces profile-not-found error.
Zero constructs a24-byte named-profile object (name pointer, two zero words).
sandbox_apply0x1d416f6a4 calls helper0x1d416f614. Named branch passes op1
with three user words: name pointer, optional parameter pointer, parameter
length. sandbox_apply supplies NULL parameters, so last two words are zero.
Compiled-blob branch instead uses op0; it remains a separate protocol.
These are static ABI facts, not observed syscall coverage for tccd. Existing
lab handler only accepts op2. Next prepare explicitly gated named-profile
compatibility for no-sandbox mode, validate bounded names/pointers and avoid
claiming policy enforcement; do not broaden unknown calls to success.
Need host checks and ARM64 compile before CI/trial. No new build, reboot,
flash or capture; installed0287 last reported Apple logo/loading bar.

## 0287 tccd abort reason recovered — 2026-12-04

Completed capture lines7771-7794 retain two explicit crash records:
tccd38 and104 SIGABRT6, reason namespace25 code0,
com.apple.tccd: profile not found. Later102 repeated corpse-limit crash
messages are not the only evidence; use these initial reason records.
Both abort stacks normalize to executable offsets0x12dd0 and0x13348.
Read-only original tccd disassembly at0x100012dbc sets namespace25,
code0 and calls an abort stub at0x100012dcc. This matches the abort path,
but the originating profile lookup/installation call is not yet resolved.
Current DREAMLTE sweet_amfi.c handler returns ENOTSUP for every Sandbox
operation except decoded scalar check2. This is a plausible compatibility
gap, not proof which operation caused tccd's profile error. Do not claim
missing on-disk files or blindly accept all operations. Next resolve tccd
startup imports/calls and exact libsandbox ABI before selecting a change.
Phone remains0287 with last reported loading bar; GUI completion unverified.
No device writes, new capture, build or reboot.

## 0287 capture completed normally — 2026-12-04

Capture81342 terminated naturally exit0 after1200s; do not resume/restart it.
Retained643439 bytes, SHA256
105f55fdf298d3d7d98b465a91607f8846d6fa5ea6989f6680ef381fd38da150.
Final output reaches4000 framebuffer swaps after migrationpluginwrapper,
chronod, osanalyticshelper and securityd launches. No panic(cpu or initFileURL
text in completed capture. User last reports Apple logo with loading bar;
visible SpringBoard interface remains unverified. Four UFS samples advance
completed2080 ->8033 ->9789 ->11556. Repeated tccd crashes remain unexplained;
latest tccd launch alone does not establish recovery. Next investigate crash
cause/migration completion using retained evidence; preserve running phone.
No build, cancellation, reboot, flash or filesystem repair in this milestone.

## 0287 loading bar and sustained presentation — 2026-12-04

User reports a loading bar after the Apple logo on0287. Same capture81342
now records SWEET FB:1000 swaps, alternating native-resolution surfaces2/3,
and launch of com.apple.migrationpluginwrapper and nanoregistryd. This is
sustained userspace presentation and additional boot progress, not a verified
SpringBoard interface. Loading bar may accompany migration; exact owner and
completion remain unproved. Capture child124859 revalidated live at19m17
of1200s. Preserve through natural completion; no restart/reboot/build/write.
Next collect terminal capture summary and inspect migration/display outcome.

## 0287 final sampler: GUI startup still advances — 2026-12-04

Fourth/final bounded sampler pass (begin3) records completed11556 UFS
commands, caller SpringBoard27 READ(10)8192 bytes. backboardd57 now has12
threads; main sampled in Foundation NSBundle/path resolution. Exact-cache
symbolization with slide0x23638000 resolves SpringBoard main through
CCSModuleRepository repositoryWithDefaults, CCSRemoteServiceProvider,
SpringBoard initializeSystemServicesBeforeApplicationDidFinishLaunching and
FBSystemShellInitialize. Another SpringBoard thread is in SQLite stat/file
work, with kernel wait frames. These are transient samples, not proof of a
permanent stall. Subsequent retained calls continue FrontBoard database and
container staging work. Original nil-path exception remains absent in checked
bytes. Need capture terminal summary and later startup/crash evidence;
do not assume tccd crash causality or add a dummy accelerator service.
No device writes or new build. Visible SpringBoard still unverified.

## 0287 userspace framebuffer swaps and Apple logo — 2026-12-04

User confirms Apple logo again with0287 installed. Live capture81342 records
backboardd57 creating IOSurfaces2/3 at1440x2960 BGRA, stride5888, then
SWEET FB swap1/2 for those surfaces. This verifies userspace presentation
submission; visible SpringBoard interface remains unverified. Repeated absent
IOAcceleratorES/Legacy matches did not prevent these swaps, so absence alone
is not the display blocker. Third UFS snapshot completed9789 commands, caller57,
READ(10)86016 bytes; storage continues advancing. tccd repeatedly crashes
(98 retained crash lines at614214 bytes); cause and display relation unknown.
No panic(cpu or initFileURL in this checked snapshot. Capture81342/child124859
revalidated live at17m32 of1200s; preserve through natural completion. Next
inspect later GUI samples/crash evidence before choosing another change.
No new build, cancellation, reboot, flash or filesystem repair.

## 0287 storage advances; backboardd reaches HID discovery — 2026-12-04

Capture81342 remains active. Second sampler pass records seq8034/8034,
completed8033 versus2080 at first pass:5953 further completed SCSI commands.
Active caller68 READ(10),110592 bytes,sleeps564/wakes563. This disproves
continuous lockup of the first observed request. backboardd57 has two threads;
main thread sampled waiting for UFS mutex, but later performs HID discovery
and IOAccessoryManager/IOHIDDevice matching. SpringBoard also advances into
wallpaper-cache/preferences setup. No visible GUI verified. No SwapEnd or
panic observed at this milestone. Missing earlier sampler output was delayed,
not proof of proc_transwait blockage; actual delay cause remains unknown.
Preserve the single1200s capture through normal completion. Next inspect
container query and display initialization outcome before choosing changes.
No new builds, reboot, flash or filesystem repair.

## 0287 first UFS snapshot followed by SpringBoard progress — 2026-12-04

Live capture81342/child124859 retained first UFS sample: seq2081/2081,
completed2080, caller SpringBoard27, READ(10)0x28,131072 bytes,
sleeps467/wakes466. This proves timer resumptions before that snapshot;
result0 belongs to prior completion while current command remains active.
Subsequent SpringBoard syscalls include Sandbox checks, resource lookups
and successful csops queries, so the first sample does not prove a stuck
request. No second sample yet. proc_iterate can wait in proc_transwait before
GUI callback because sampler omits PROC_NOWAITTRANS; actual wait site unproved.
Preserve capture to normal1200s completion. Next inspect new command samples
and backboardd/display evidence before selecting any change. No new build,
reboot, flash or repair. Visible SpringBoard remains unverified.

## 0287 USB returned; single console capture live — 2026-12-04

USB1209:0001 returned at host address71. Capture81342/child124859 is live,
1200-second bound, saving ci47331596463/0287-console.log. Revalidated at1m27.
HFS root mounted; launchd progressed through mount-phase/data-volume tasks,
MSUEarlyBootTask and into corecrypto FIPS testing. No UFS SAMPLE, SwapEnd,
initFileURL exception or panic(cpu in latest retained bytes yet. Preserve
same capture to normal completion; do not restart/reboot to extend observation.
Next inspect first diagnostic command sequence/completion/caller/sleep counters
and correlate GUI samples; startup alone is not visible SpringBoard proof.
No device writes or builds after recorded0287 BOOT flash.

## 0287 BOOT flashed; Apple logo reported on prior0286 — 2026-12-04

User reported an Apple logo while0286 Sandbox-check was installed. This is
physical display evidence, not proof of SpringBoard initialization. Download
reboot request had already been acknowledged before report arrived;21637
exited0 with same-port04e8:685d verification. No late0286 console captured.
Packaged0286/0287 loader bytes compare identical (raw loader differs by normal
packer header fields). Candidate checksum reverified. Heimdall28549 uploaded
only BOOT to100%, exited0 and rebooted. Installed0287 image SHA256
00d94d8e6b7dc304d519c724f73c2f7b51e02743827aed47371128292ac2b443.
No USERDATA or protected partition write. Next check USB return and start one
bounded0287 console capture, inspect UFS SAMPLE progress and display outcome.
CI source/harness failure remains documented; local content/harness/LSE checks
passed. No new build or cancellation. Visible SpringBoard still unverified.

## 0287 BOOT packaged and verified — 2026-12-04

Completed local skipped CI LSE scan: zero code hits. Packaged0287 kernel
with byte-identical0286 Sandbox-check ADT and608-byte command field.
BOOT verifier PASS for stock metadata/ramdisk/DTBH, loader, payload and size.
Candidate shim/out/dreamlte-xnu-0287-progress.img,18485264 bytes, SHA256
00d94d8e6b7dc304d519c724f73c2f7b51e02743827aed47371128292ac2b443.
Kernel checksum/source/symbol verification and corrected archived-source UFS
harness passed; CI remains failed from host extraction error, not kernel link.
Not flashed. Next compare candidate loader with installed0286 loader, check
USB state, then authorized BOOT-only trial and bounded diagnostic capture.
No device writes, new build or capture restart. Phone remains0286 Sandbox-check;
visible SpringBoard remains unverified.

## 0287 downloaded kernel contents verified — 2026-12-04

Artifact download91943 completed exit0. Updated dreamlte-verify-ci.py gate
PASS:23 source hashes,15 linked symbols,146 diagnostic strings, profile hashes
and artifact checksum. Kernel SHA256
 a16a0e4ffb659bbf8fdf2a19858d7500522cdf9a07bd3628b6633e4fc8e89ad9.
Corrected UFS harness also passes against actual archived compiled source.
CI47331596463 remains FAILURE from the original host extraction error;
local checks do not change that CI conclusion. Artifacts are private under
ci47331596463/artifacts. Next review remaining CI gates/logs and package
0287 with preserved0286 Sandbox-check ADT/loader/arguments only after checks.
No replacement build, cancellation, reboot, flash or filesystem repair.
Phone remains0286 Sandbox-check; visible SpringBoard remains unverified.

## 0287 CI terminal: host harness failure corrected — 2026-12-04

Run47331596463 completed FAILURE. Kernel Build passed; portable verification
failed because dreamlte-ufs-test.py extracted the new ufs_scsi wrapper but
omitted ufs_scsi_impl, observer state and caller-identity stubs. Corrected
harness to include actual wrapper plus implementation and extracted state;
current_thread/proc_selfpid are modeled. Existing transport/DMA/PRDT, guarded
writes/flush, fault/timeout lockout, device-init and GPT cases now pass locally.
Kernel/buildtree artifacts exist on this failed run; do not treat it as green
or flash without reviewing full logs and rerunning required host checks on
artifact sources. No replacement build dispatched, no cancellation/device write.
Next download this exact run's artifacts, verify contents and host harness;
choose whether a replacement CI is needed after assessing remaining gates.
Visible SpringBoard remains unverified; phone still0286 Sandbox-check.

## 0287 ARM64 object checks passed; same CI still building — 2026-12-04

Both changed units compile to ARM64 objects under private
ci47331596463/local-objs. UFS object exports dreamlte_ufs_sample;
no out-of-line atomic helper dependencies. New proc_selfpid dependency
is present in exact0286 linked kernel. Full0287 link remains pending.
Single run47331596463 revalidated in_progress at Build; watcher session19336
is live and follows that run every30s. Preserve watcher; do not dispatch or
cancel another run. Next resume19336 or inspect the same CI, then verify
artifacts with updated source manifest. No device or filesystem changes.
Visible SpringBoard remains unverified.

## 0287 CI running; artifact checks extended — 2026-12-04

Run47331596463 verified in_progress, job145036343133 on macos-15-intel,
Build step active. Updated local artifact verification manifest with exact
0287 UFS and sweet_amfi source hashes, linked dreamlte_ufs_sample symbol
and UFS SAMPLE marker. Previous manifest omitted sweet_amfi entirely.
Use this updated manifest against completed artifacts; source hashes and
symbols establish build contents, not runtime progress. Snapshot never
reads controller registers or dereferences its recorded thread address;
active SCSI caller is not proof of mutex ownership outside that command.
No duplicate build, cancellation, capture restart or device write.
Next inspect this same run to completion, download and verify before BOOT.
Visible SpringBoard remains unverified.

## 0287 CI queued — 2026-12-04

Pushed dcf480014f5f577a9e428ac0a46dbff5d6225ed0; single push-triggered
xnu run47331596463 verified queued on stonedDiscord/ios-a5xelte.
No duplicate dispatch or cancellation. Next follow this exact run, inspect
compiled0287 source/kernel before packaging. Phone remains0286 Sandbox-check;
its capture28100 completed normally and must not be resumed/restarted.
No device writes. Visible SpringBoard remains unverified.

## 0287 storage progress diagnostic validated locally — 2026-12-04

Sandbox trial capture28100 finished naturally exit0 after1200s,467466 bytes,
SHA256 fb30dafb7bf3606a6663527819e10912f1766b374ffdc9d274533dcef6cf7a1f.
Four sampler passes total; last three retain identical GUI stacks/times.
No initFileURL, XPC reply sample, SwapEnd, panic(cpu or timeout marker.
This stalled boot does not establish that Sandbox fixes container startup.

Added0287 UFS command snapshot: command sequence/completion, caller PID and
thread address (never dereferenced), opcode/size/result, absolute start/now,
sleep/resume counts. Existing bounded four-pass GUI sampler prints snapshots
without acquiring the UFS mutex. Atomic fields prevent data races but the
snapshot is intentionally non-coherent; equal sequence values alone do not
prove every field belongs to one command. No storage semantics changed.
Both changed C units pass actual ARM64 syntax compilation using saved CI log
and XNU_CI_DXB=/Users/runner/work/ios-a5xelte/ios-a5xelte/dxb. Exact-source
reverse/apply roundtrip passes. Full CI/link and runtime remain pending.
Latest three CI runs completed successfully before preparing this overlay.
Next push one build, inspect artifacts, then BOOT-only trial. No capture
restart, reboot, flash or filesystem repair. Visible SpringBoard unverified.

## Sandbox trial: repeated storage-lock wait localized — 2026-12-04

Capture28100/child122464 revalidated live at17m59 of1200s; preserve it.
Three sampler passes show identical backboardd57 and SpringBoard27 stacks
and CPU times. Exact0286 kernel symbols resolve backboardd kernel frames
through lck_mtx_lock_contended to dreamlte_ufs_strategy+0xd0, then
spec_strategy/buf_strategy/VNOP_STRATEGY. Source acquires dreamlte_ufs_lock
before synchronous bounce-buffer I/O. SCSI polling may sleep while retaining
this mutex; command deadline exists. This localizes a storage-lock wait,
but does not identify its owner or prove deadlock. Next inspect lock-owner
progress and timer wakeups before changing I/O semantics. No nil-path crash,
XPC reply sample or SwapEnd in latest retained tail; GUI remains unverified.
No build, cancellation, reboot, flash or filesystem repair in this milestone.

## Sandbox trial USB returned; policy checks verified — 2026-12-04

USB1209:0001 returned at address69. Single1200s capture session28100,
child122464, saves ci47320879475/0286-sandbox-check-console.log.
Runtime confirms Sandbox policy registered0 and successful scalar op2
checks for launchd, fsck and mount. Boot arguments confirm explicit
 dreamlte_sandbox_disabled=1. Last reviewed stage is mount; backboardd and
visible SpringBoard outcome remain pending. Preserve this capture until
normal completion; previous40901 is terminal and must not be resumed.
No new kernel build or device write after the recorded BOOT-only trial.
Next compare container connectivity, nil-path exception and display setup
against original0286 capture. Scalar check success alone is not GUI proof.

## 0286 Sandbox-check BOOT flashed successfully — 2026-12-04

Compared candidate with original0286 image: loader prefix identical, payload
outside command field identical, ramdisk/DTBH/second/header cmdline/tail
preserved. USB capability status passed; download request65685 exited0 and
verified04e8:685d. Heimdall18696 uploaded only BOOT to100%, exited0 and
rebooted. Installed candidate SHA256
930a7dc4e85ea0a995bb91741751d63fbc76edefa083893dc587afdbb75fa161.
Only appended dreamlte_sandbox_disabled=1; same0286 kernel/ADT. Runtime
result pending USB return and new bounded capture; previous40901 completed
normally before reboot. No new kernel build or USERDATA/protected partition
write. Do not equate flashed diagnostic option with repaired container or GUI.
Next verify policy registration/op2 copies and backboardd/display outcome.

## 0286 Sandbox-check BOOT trial packaged; not flashed — 2026-12-04

Existing portable helper harness passes scalar check result copying, faults,
unsupported operations and bounded logging. Packaged same0286 payload with
only command field changed: appended dreamlte_sandbox_disabled=1. Asserted
all payload bytes outside608-byte command field identical. Kernel/ADT unchanged.
Candidate shim/out/dreamlte-xnu-0286-sandbox-check.img SHA256
930a7dc4e85ea0a995bb91741751d63fbc76edefa083893dc587afdbb75fa161;
BOOT verifier PASS for stock metadata/ramdisk/DTBH, loader, payload and size.
Not yet flashed. Need compare embedded loader against installed0286 loader
before trial, then use authorized BOOT-only procedure and collect runtime
Sandbox registration/check evidence and backboardd outcome. This tests one
compatibility option, not a proven container/display repair. No new kernel
build, device write, capture restart or filesystem repair. GUI unverified.

## Container connection service names and launch modes resolved — 2026-12-04

Exact-cache1c4c2e044 uses xpc_connection_create_mach_service1d1bed7d0,
then xpc_retain1d1be1c70, set_context1d1bee4c4 and resume1d1bedd30.
Selects com.apple.containermanagerd.system only for mode1 with enabled
containermanagerd/user_system_split; otherwise com.apple.containermanagerd.
NULL creation returns internal status0x13; wrapper allocation failure returns
0x49. These are static internal statuses, not observed POSIX errno values.
Original launch plists publish both services, with system daemon conditional
on the same feature flag. Main plist switches normal/global versus agent/proxy
modes using that flag.0286 log confirms main daemon65 starts; does not prove
system-service registration or feature-flag state. Private disassembly saved
ci47320879475/container-connection-acquisition.txt. Next trace query outcome
before extended-error extraction; do not assume absent key means success.
No capture, CI build, flash, reboot or filesystem change. GUI unverified.

## Container helper confirms errors outside extended-reply coverage — 2026-12-04

Read exact-cache container-request-reply disassembly after0286 completed.
Helper1c4c3cb60 can return without synchronous send: connection acquisition
result at1c4c3cc74 branches directly to1c4c3cf50 when NULL. Other entry modes
construct errors locally at1c4c3cf58/1c4c3cfa4. After a send, XPC object-type
and transport-error branches1c4c3cc8c..1c4c3cd70 bypass ReplyErrorExtended;
only the normal branch with an error out pointer extracts that key at
1c4c3cdd8..1c4c3cde8. Final1c4c3d000..d02c synthesizes an error when status
is not1 and no extended object exists. These are static alternatives, not
observed runtime outcomes.0286 literal-key matching cannot distinguish them.
Next resolve connection-acquisition/error status boundary or add bounded
coverage accounting before another trial; widening string search alone
would still miss locally synthesized/transport failures. No new build,
capture, reboot, flash or repair. Phone remains0286; GUI unverified.

## 0286 capture completed; nil-path crash persists — 2026-12-04

Existing session40901 completed normally exit0 after1200s, retaining
817466 bytes, SHA256 b416ec048d7124df3d75b663120fa3d4daac405aa71a3d334f4c5e9860f84d4a.
No DREAMLTE XPC reply sample, SwapEnd, panic(cpu or catalog-invalid submission
marker in retained capture. 24 initFileURL text occurrences are not a distinct
crash count. Repeated backboardd nil-path exceptions precede display setup;
SpringBoard still restarts. Observer did not identify container query error.
Next investigate local query failure and receive coverage rather than infer
successful query or IOSurface causality. Capture is finished; do not restart
just to extend observation. No new build, flash or filesystem repair.
Visible SpringBoard remains unverified. Private summary saved alongside log.

## 0286 nil-container-path crash reproduced without reply sample — 2026-12-04

Existing capture40901/child120889 revalidated live at16m29 elapsed.
0286 backboardd57 now raises NSURL initFileURLWithPath nil-string exception;
throw stack includes1a0898ee4/1a0898f20 and100fa1858, matching the prior
pre-render-server path. Subsequent backboardd launch repeats the exception.
No DREAMLTE XPC reply sample in checked log. This is diagnostic coverage
failure/inconclusive observation, not evidence that the container query
succeeded. Common successful Mach receive and continuation reach the patched
completion. Source check: proc_name_address returns p_comm; the separate
proc_longname_address returns p_name. Both target names fit p_comm, so this
does not by itself explain the missing sample.
Still need examine actual transport/error and sample gates before a new build.
Latest containermanager paths include Backup/SystemContainers and mobilegestalt
system-group cache; missing paths alone do not identify the query error.
Preserve1200s capture until normal end. No new build, flash, reboot or repair.
Visible SpringBoard remains unverified; IOSurface causality is not proved.

## 0286 backboardd startup observed; capture remains live — 2026-12-04

Revalidated session40901 and child120889 live at12m05 elapsed of the
existing1200-second capture. Retained log is520694 bytes at this check.
backboardd57 and containermanager65 have started; backboardd first sample
has one thread, pc/lr1b70ffd08. Latest output includes notifyd91 startup.
No ReplyErrorExtended sample, initFileURL exception, panic(cpu or SwapEnd
in retained bytes yet. This does not establish a successful container query
or display initialization; observer coverage is bounded and boot ongoing.
Preserve the same capture until normal completion. Next inspect new bytes
and decode any XPC reply before selecting a fix. No build, cancellation,
reboot, flash or filesystem repair. Visible SpringBoard remains unverified.

## 0286 USB returned; live console capture active — 2026-12-04

USB1209:0001 returned at host address67 after0286 BOOT flash; earlier absence
was temporary and does not establish a boot regression. Single console follower
session40901 is active with1200-second duration, saving private
research/dreamlte/ci47320879475/0286-console.log. Preserve until normal end.
Observed launchd boot args include dreamltexpc=1; HFS root mounted, boot passed
mount-phase-2, MSUEarlyBootTask, crypto self-tests and usermanagerd early setup.
SpringBoard PID27 has started. No matching XPC error sample, panic(cpu or
SwapEnd in checked portion yet; no visible GUI verified. Absence of a sample
is inconclusive due to bounded observer coverage. Next inspect new capture
bytes and decode matching replies if emitted. No new builds or device writes.

## 0286 BOOT flash succeeded; USB return not observed — 2026-12-04

USB reboot capability query passed. Download-mode request session32050
completed exit0 and verified04e8:685d on the same physical port. Heimdall
session92246 flashed only BOOT with verified0286 image, reached100%, exited0
and requested reboot. No USERDATA or protected partition write performed.
Subsequent host enumeration checks did not show the XNU gadget or download
mode, so no0286 console capture has started. This does not identify a panic
or establish the boot stage. User has been asked for currently visible
screen text; reply pending. Do not claim0285 remains installed: BOOT now
contains0286. Next recheck enumeration and capture if available; otherwise
use screen evidence to choose recovery/diagnosis, without speculative flash.
Visible SpringBoard remains unverified. No new build or cancellation.

## 0286 packaged and verified; BOOT trial pending — 2026-12-04

CI47320879475 completed SUCCESS at1b8c2e38d896e214870a61ff7d6492ab468664c1.
Artifact download76868 completed exit0. Existing verifier PASS22 sources,
14 symbols,145 markers. Additional observer check confirms exact compiled
mach_msg.c matches locally syntax-checked source SHA256
87cb534e39cef8aec608274cea9fe24eda8de7a3541027b1316b3246ae21b62f;
linked kernel includes dreamltexpc, ReplyErrorExtended and both capture markers.
Kernel SHA256a5b8f1f4b679733b6a136c6564c5b3fbb58898f77924e3163a1c249435088572.
Packaged shim/out/dreamlte-xnu-0286-display.img, SHA256
7dd2a87021e453e97a9dad007b8cc6a98d23b239a79128beafe7254f9142844a.
BOOT verifier PASS; retained0285 ADT/loader/cmdline plus dreamltexpc=1.
No device flash yet. Last USB check showed1209:0001 XNU gadget, not download
mode. Next establish supported transition to download mode, BOOT-only flash,
then bounded console capture. No USERDATA repair or redeployment authorized
by this milestone. Visible SpringBoard remains unverified.

## 0286 CI queued after local validation — 2026-12-04

Pushed1b8c2e38d896e214870a61ff7d6492ab468664c1 to dreamlte-bringup.
Single push-triggered xnu run47320879475 is queued on stonedDiscord/ios-a5xelte.
Prior runs were completed; no cancellation or duplicate dispatch. Eleven
host parser/framing fixtures pass. Overlay reverse/apply roundtrip reproduces
patched mach_msg.c SHA25687cb534e39cef8aec608274cea9fe24eda8de7a3541027b1316b3246ae21b62f.
Local ARM64 syntax already passed. Next poll this exact CI; inspect full
compile/link artifacts and overlay source before packaging. Observer requires
dreamltexpc=1 in future BOOT args. No new flash or device write; phone remains
0285. Runtime container error and visible SpringBoard remain unverified.

## 0286 full Mach receive source syntax compile passed — 2026-12-04

Local ARM64 syntax compilation of patched osfmk/ipc/mach_msg.c passed with
/usr/bin/clang via tools/xnu-cc.py and saved ci47293346030/build.log against
fs0283-build. Initial sys/proc.h inclusion conflicted with Mach clock/dev
internal typedefs; replaced it with proc_is64bit extern declaration beside
existing proc_name_address convention. Regenerated0286 overlay with fix.
Private fs0283-build source now has0286 applied. Not a full link/runtime
validation. Next review copyin recursion/overhead and patch roundtrip, run
host fixtures, then stage one CI build. No CI, reboot, flash or device write;
0285 remains installed and visible SpringBoard still unverified.

## 0286 receive observer overlay created; compile pending — 2026-12-04

Added xnu/dreamlte/0286-dreamlte-xpc-reply-observer.patch. Dry-run applies
cleanly to fs0283-build/xnu; source tree remains unchanged. Observer runs
after successful put_to_user using saved userspace addresses, gates on
explicit dreamltexpc=1 and64-bit backboardd/SpringBoard, adjusts linear
stack vectors, checks address overflow and walks bounded descriptors.
Matches ReplyErrorExtended in first2048 bytes of inline/OOL segments,
logs hex under16-report atomic budget, preserves original receive result.
This overlay is NOT compiled or runtime verified and must not be flashed.
Next review recursion/copyin overhead, compile with actual ARM64 headers,
exercise malformed descriptor fixtures and validate patch roundtrip before
one CI build. Parser tests previously passed11 synthetic fixtures. No new
CI, reboot, flash or partition write;0285 remains installed, GUI unverified.

## Receive capture helper drafted privately — 2026-12-04

Private ci47310710513/receive-error-capture-draft.c contains an unintegrated,
uncompiled receive observer draft. It walks bounded Mach64 descriptors,
samples inline and OOL memory separately (2048 bytes each), matches literal
ReplyErrorExtended and emits hex with a16-report atomic budget. It does not
alter receive buffers or results. NOT ready for CI or flashing: needs boot
argument/process/64-bit gates, pointer-overflow checks on the message base,
vector-stack adjustment at caller, recursion review and local compilation.
Coverage limited to first2048 bytes per segment; absence would be inconclusive.
Next finish these guards, turn draft into0286 overlay, then compile and test
before deciding on a single build. Phone remains0285; no new CI, flash,
reboot or device write. Runtime container error and GUI remain unverified.

## Host Mach64 descriptor splitter implemented — 2026-12-04

Added split_mach64 to tools/dreamlte-xpc-error.py using current XNU
message.h user layouts:24-byte header,12-byte port descriptors,16-byte
64-bit OOL/ports/guarded descriptors, common type byte at offset11.
Separates inline bytes using msgh_size (excludes trailer), bounds descriptor
count and extents, rejects unknown types, and reports OOL metadata without
following addresses. Eleven synthetic tests pass, including mixed port/OOL,
all OOL descriptor truncations and unknown type rejection. No live payload
captured or decoded; XPC envelope offset still needs runtime/static proof.
Next implement bounded receive capture with separately labelled inline/OOL
samples and explicit vector-stack relocation; preserve syscall results.
No device changes, new CI or flash;0285 remains installed, GUI unverified.

## Mach vector receive address adjustment verified — 2026-12-04

Inspected current ipc_kmsg_put_vector_to_user and common receive completion.
The saved ith_msg_addr is the actual message buffer for ordinary vectors,
but linear-vector receives with MACH64_RCV_STACK relocate the message to
base + max_msg_size - copied_message_size - copied_aux_size. Copied message
size includes trailer; linear aux follows that message/trailer. A receive
observer must account for this relocation or explicitly skip that mode;
reading unadjusted base could silently capture unrelated bytes. Scalar and
vector functions free kmsg before common completion returns. Next implement
bounded user-buffer observation with explicit mode coverage and OOL handling;
never dereference kmsg after put_to_user. No kernel overlay implemented yet.
No device changes, new CI or flash;0285 remains installed, GUI unverified.

## Strict host XPC subset decoder implemented — 2026-12-04

Added tools/dreamlte-xpc-error.py for serialized payloads beginning at the
verified magic/version, supporting nested dictionaries, signed/unsigned
64-bit integers and length-prefixed strings. Enforces payload, depth, entry,
extent and padding bounds; rejects duplicate keys, trailing bytes and all
unsupported tags, including descriptor-backed data. This is deliberately
a subset decoder, not a Mach-message parser or a runtime error observation.
Seven synthetic fixture tests pass, including every truncation of a nested
ReplyErrorExtended example, malformed extent, duplicate key, unsupported
type, unterminated string and trailing bytes. Command:
python3 -m unittest discover -s tools -p test_dreamlte_xpc_error.py
Next verify Mach inline/OOL framing and implement bounded receive capture;
no live reply has been decoded. No new build, flash or device write.
0285 remains installed; visible SpringBoard still unverified.

## Dictionary serializer length convention verified — 2026-12-04

Exact-cache serializer1d1bf25dc emits tag0xf000, reserves a32-bit length,
writes a separate32-bit entry count, then serializes entries. It backfills
length as end minus reserved-word position minus4 (1d1bf2670..268c).
Thus the declared length excludes the tag and length word and includes
the entry count and encoded entries. Private disassembly saved under
ci47310710513/xpc-dictionary-serializer.txt. This closes the previously
unknown dictionary length convention; Mach framing and descriptor-backed
payload observation remain unimplemented. Next implement a bounded host
parser for this verified subset with truncated/malformed fixtures, then
connect bounded receive capture once transport layout is verified.
No device changes, new build or flash;0285 remains installed. Runtime
container rejection and visible SpringBoard remain unverified.

## Dictionary framing helper resolved — 2026-12-04

Exact-cache dictionary method1d1bf272c forwards to1d1be652c, which consumes
one32-bit word through the bounded raw reader. Dictionary traversal then
consumes a separate32-bit entry count. The first word is not the count;
its precise length convention still needs serializer comparison. Traversal
1d1be9150 confirms nested dictionaries recurse through1d1be8c68 and maintains
a separate nesting-depth counter through1d1be2a6c/1d1be2a8c. Do not confuse
that counter with a byte offset. Private disassembly saved under
ci47310710513/xpc-container-length-reader.txt. Next compare serializer to
establish length convention, then verify Mach framing/OOL before capture.
No device changes, CI or flash;0285 remains installed and GUI unverified.

## Exact-cache string and data readers verified — 2026-12-04

Continued read-only analysis of the installed iOS16 cache. String reader
1d1bf6e8c reads a32-bit length, rejects zero, obtains padded bytes through
1d1be2660 and requires the last declared byte to be NUL. Primitive tag9000
therefore has an explicit length including the terminating NUL. Readers
for3000/4000/7000 consume8 bytes;5000 consumes8 bytes as a double.
Data reader1d1bf0684 has a separate descriptor-backed path when stream mode
is1 and declared size exceeds0x4000; assuming all values are inline would
misdecode such messages. Private disassembly saved as
ci47310710513/xpc-string-and-container-readers.txt. Dictionary method at
1d1bf272c forwards to1d1be652c; its framing remains to inspect. This is
static format evidence only, not a captured container error or display fix.
Next inspect that framing helper and Mach inline/OOL transport before adding
bounded receive observation. Phone remains0285; no build, capture, flash,
reboot or partition write. Visible SpringBoard still unverified.

## XPC wire-reader constraints and Mach receive lifetime checked — 2026-12-04

Private exact-cache disassembly now includes xpc-sync-reply.txt,
xpc-serialized-traversal.txt, xpc-dictionary-traversal.txt and
xpc-wire-reader-helpers.txt under ci47310710513. Serialized traversal tests
root tags0xe000/0xf000;0xf000 enters dictionary traversal. Dictionary reader
reads a32-bit count and bounded key strings. Key helper1d1be29d4 advances
by (bounded_strlen+4)&~3; raw-data helper1d1be2660 rounds sizes to4 bytes
and rejects reads larger than remaining buffer. Header helper1d1be2604
consumes8 bytes, compares format magic via a table and requires version5.
Do not yet claim a complete wire decoder: primitive type sizes, container
length boundaries, message framing and out-of-line payload location remain
to verify against exact code/fixtures before any live reply interpretation.
XNU mach_msg_receive_results_kevent copies message to userspace via
ipc_kmsg_put_to_user, which frees kmsg. Any diagnostic after that call must
use saved user address/size, never the freed kmsg. Vector receive and OOL
payloads need explicit handling. No observation patch implemented yet.
Next finish framing/type verification and implement bounded reply capture
for backboardd/container errors, preserving Mach return values and buffers.
Phone remains0285; no follower, new build, flash, reboot or partition write.
Visible SpringBoard remains unverified. AGENTS.md changes excluded.

## Container synchronous XPC and extended-error schema verified — 2026-12-04

Resolved request import1daca1520 encoded pointer201d1bee000 to exact cache
symbol1d1bee000 _xpc_connection_send_message_with_reply_sync. Query helper
therefore receives an XPC reply rather than a sendto datagram. Parser
1c4c3062c expects ReplyErrorExtended dictionary fields ErrorType, ErrorCategory,
ErrorPath, ErrorPOSIXErrno (strings1c4c541b4/1be/1cc/1d6). Parser passes
category/type/path/POSIX errno to constructor1c4c30c24; runtime values unknown.
Private parser disassembly saved ci47310710513/container-extended-error-parser.txt.
Next develop bounded observation of synchronous XPC reply/error fields or
its serialized Mach reply, retaining original return values. Need verify XPC
wire layout and observation boundary before implementation; do not treat
this static schema as evidence of any particular runtime rejection.
0285 remains installed; capture18720 completed normally. No new build,
flash, reboot, capture or host partition writes. GUI remains unverified.

## Container reply-error boundary located — 2026-12-04

Exact-cache query execution1c4c42c18 calls request/reply helper1c4c3cb60
at1c4c43030. Helper calls synchronous request import1c4c53d5c at1c4c3cc84,
classifies XPC reply/error types, and separately extracts `ReplyErrorExtended`
(string at1c4c55a14) at1c4c3cdd8..cdef0 via error-object parser1c4c3062c.
Transport failures and service reply errors follow different branches;
runtime values remain unknown. Private disassembly saved under
research/dreamlte/ci47310710513/container-{query-execute,request-reply,sync-request-helper}.txt.
Next resolve import pointer1daca1520 and error-object parser layout, then
choose bounded observation of reply/error preserving results. Do not infer
service rejection, missing entitlement, or transport failure from this
static control flow alone. General os_log traversal reached libdispatch
runtime implementation selectors and did not establish the transport.
Phone remains0285; capture18720 completed, no new CI/build/flash or repair.
Visible SpringBoard remains unverified. AGENTS.md changes excluded.

## Container query logging coverage checked — 2026-12-04

Exact iOS16 cache disassembly saved privately in
research/dreamlte/ci47310710513/container-error-log-and-single-result.txt.
container_system_path_for_identifier block calls class12 query helper;
failed container_query_get_single_result propagates query error via x7
out pointer (helper1c4c4b964..b994). container_log_error1c4c3de7c uses
os_log_type_enabled and __os_log_impl, not a guaranteed sendto path.
0285 failed-send payload coverage therefore does not establish that the
container query error was logged or captured. Runtime error remains unknown.
XNU syscall533 log_data is NOT the general userspace os_log path: actual
bsd/kern/sys_generic.c:2420 checks task_is_driver and returns EPERM for
ordinary processes. Do not instrument it expecting backboardd query errors.
Next trace libtrace __os_log_impl transport or capture the exact query error
at its userspace boundary; preserve semantics and avoid speculative success.
Capture18720 already completed normally. Phone remains0285; no new kernel
change, CI, capture, reboot, flash, or host partition writes this milestone.

## 0285 capture completed normally; diagnostic inconclusive — 2026-12-04

Controller18720 exited0 after1200s; child116328 is absent. Saved795848 bytes,
SHA256 a67ebafec9bf732b248b25b0e2ca3575198ecde056280ab5b1f0aa05a929fa9e.
Private summary saved beside0285-console.log. All3 failed-send payloads contain
only Libnotify notify_register_coalesced_registration code9/line2949.
23 nil-string text occurrences are not a distinct crash count. No SwapEnd,
panic(cpu, or HFS catalog-invalid submission marker in the retained log.
Backboardd nil-path crash and SpringBoard restart loop remain unresolved;
0285 did not expose the system-container query error. No follower remains
from18720; do not poll it as live or restart merely to extend observation.
Next investigate exact container query result/error propagation and logging
path, using the existing userspace disassembly before another kernel change.
Phone remains0285; no further build, reboot, flash or host partition writes.
Visible SpringBoard remains unverified. AGENTS.md changes excluded.

## 0285 backboardd nil-path crash reproduced — 2026-12-04

Capture18720/PID116328 confirmed live at16m27. backboardd57 successfully
opened AppleKeyStore and SweetHIDTouch, then raised NSInvalidArgumentException:
NSURL initFileURLWithPath received nil. Subsequent backboardd launches repeat
the exception; SpringBoard repeatedly crashes/restarts. No SwapEnd observed.
Only one failed-send payload captured so far: the previously recorded
libnotify registration error, not a system-container query error. Thus0285
verifies payload capture but has not exposed the missing path's cause.
Same persisted HFS CNID321364 diskcacherepository.plist168bytes/0blocks was
rejected; no causal link to display startup established. Preserve1200s
capture18720 until normal completion, inspect remaining payloads, then
follow exact container query/error path if diagnostic remains inconclusive.
No new build, reboot, flash, filesystem repair, or host partition writes.
AGENTS.md user changes excluded. Visible SpringBoard remains unverified.

## 0285 first failed-container-send payload captured — 2026-12-04

Capture18720/PID116328 revalidated live at11m35. First bounded0285 report
from containermanager65 fd3: errno55,203 bytes; printable payload contains
`Libnotify: notify_register_coalesced_registration failed with code 9 on line 2949`.
This verifies the diagnostic captures logging text. It is a libnotify
registration error, not yet the system-container query failure behind the
backboardd nil path. Do not equate notify code9 with syscall errno55 or
container-service error codes. No nil-path exception or SwapEnd captured yet.
Preserve the same1200s capture; inspect subsequent bounded payloads and
backboardd outcome before choosing another change. No new build or flash.

## 0285 USB returned; capture verified live — 2026-12-04

After the verified BOOT-only upload, XNU USB returned and controller18720
started one1200s capture, child PID116328, at
research/dreamlte/ci47310710513/0285-console.log. Revalidated controller
and child live at8m27 elapsed. launchd reached Early boot complete at221s;
SpringBoard27 continues executing startup syscalls and daemon launches.
No CONTAINER send-failed diagnostic, backboardd outcome or display swap
in the inspected portion yet. These absences do not establish success or
failure of the diagnostic. Preserve capture18720 until normal completion;
next inspect container reports and backboardd/render-server startup.
No new build, reboot, duplicate reader, filesystem repair or host partition
write. Visible SpringBoard remains unverified. AGENTS.md changes excluded.

## 0285 BOOT upload successful — 2026-12-04

CI47310710513 succeeded at aaf3d99; download90697 completed normally.
Host verifier PASS:22 source hashes,14 symbols,145 diagnostic markers.
Kernel SHA2567de76ca74902440d467644176803e78ba15d21a62a10d8abf3dcf3f0cbbb49c4.
Packaged shim/out/dreamlte-xnu-0285-display.img SHA256
7939b55b0901ad98f57e3566dc8fce636085eefd042bcb6ebac38e46abb9fd35.
Preserved0284 ADT bytes and bootargs; BOOT verifier repeated before trial.
No console follower was active. USB download request acknowledged and
same-port04e8:685d verified. Heimdall23242 exited0: BOOT100%, upload
successful, reboot. No host USERDATA/GPT/protected partition writes.
Next verify XNU USB return and start one0285 console capture for container
failed-send reports. Runtime display success remains unverified.

## 0285 CI launched on build fork — 2026-12-04

Pushed aaf3d99d6def6427d26c164c9618d91a2c675f54 once to
stonedDiscord/ios-a5xelte dreamlte-bringup. Push-triggered xnu run47310710513
was verified in_progress at that exact commit. No competing run or cancel.
Use explicit -R stonedDiscord/ios-a5xelte: gh default resolves to donor
wardevsa/ios-a5xelte and its empty run list was misleading.
Next poll47310710513, download only after success, then verify exact0285
compiled sources/profile/kernel and preserve0284 loader/ADT/bootargs in
BOOT packaging. Phone remains0284; initial and extended captures completed.
No new flash or USERDATA host write. User AGENTS.md changes excluded.

## 0285 container failed-send diagnostic activated locally — 2026-12-04

Moved prepared0285 overlay from pending into active DREAMLTE profile.
Exact verifier now includes systemcalls.c SHA256
cae109b0f3e0f72768b11a3dfb6b9383c5b9c8fef426cf6f925079e0dc1c6097
and linked CONTAINER send-failed marker. ARM64 systemcalls.c local compile
passed0/1 failures. Bounded16 reports of up to384 printable bytes preserve
syscall results; actual payload usefulness remains unverified.
No CI run launched yet; gh run list returned empty and needs repository
identity verification before push/build. Phone remains0284, captures complete.
Next verify remote/repository, commit/push once, observe resulting single CI.
AGENTS.md user changes remain excluded.

## 0284 extended capture complete; container diagnostic next — 2026-12-04

Capture41802 exited0 normally after600s, saving816997 bytes.
SHA256 cb62103ae37b27ebf5e20857b403831b474c15813d79e9092444a081483cbb5a.
Repeated backboardd nil-path exceptions and SpringBoard display-monitor
failure reproduced; no catalog-invalid submission, panic(cpu, or SwapEnd
marker captured. Text occurrences are not distinct crash counts.
Private capture summary saved alongside log. No follower remains from41802;
do not poll it as live or reboot merely to extend observation.
Next activate locally validated pending0285 container failed-send diagnostic,
verify exact source hashes/profile and launch one CI build. It may expose
the missing container-service error; it is not itself a display fix.
Phone remains on0284. No USERDATA repair or host partition writes.

## 0284 backboardd nil-container-path failure reproduced — 2026-12-04

Extended capture41802/PID114206 reproduced backboardd NSInvalidArgumentException:
NSURL initFileURLWithPath receives nil. This follows successful AppleKeyStore
and SweetHIDTouch/SweetHIDButtons client opens. SpringBoard repeatedly crashes
at its previously symbolicated FBSDisplayMonitor initialization. These are
observed startup failures; IOSurface causality remains unverified. Earlier
exact-cache investigation places the nil path in BaseBoard system-container
library/cache resolution before render-server setup. Persisted CNID321364
diskcacherepository.plist168/0 is rejected again, without a catalog-invalid
submission marker. Do not equate that rejection with an unclean-volume flag
or infer it caused the display failure. Capture41802 remains preserved.
Next assess complete capture, then stage pending0285 failed-container-send
diagnostic if no actual container error is exposed. No new build/reboot/flash.

## 0284 reproduces SpringBoard display-monitor crash — 2026-12-04

Extended capture41802 remains active after initial capture completed.
SpringBoard27 trapped SIGTRAP5 at runtime1d2640ca8, slide36cd8000.
Exact shared-cache symbolication: FBSDisplayMonitor
_initWithBookendObserver:transformer:+0x488; caller chain includes
FBDisplayManager sharedInstance, _FBSystemShellInitialize, _SBSystemAppMain.
launchd then execs SpringBoard again. This confirms progress beyond the
earlier sampled HFS wait and reproduces display discovery failure, without
establishing IOSurface or filesystem as its cause. No catalog-invalid
report or nil-path exception in the inspected extended capture yet.
Preserve capture41802 to normal completion; inspect backboardd outcome.
No new build, flash, reboot, repair, or host USERDATA write.

## 0284 initial capture completed normally — 2026-12-04

Controller28611 exited0 after600s, saving452814 bytes. Later SpringBoard
syscalls and additional service execs prove progress beyond its sampled
HFS wait; that sample does not establish a deadlock. backboardd second
sample remains in dyld loading. No display success is established.
Started a separate600s extended console capture only after28611 completed,
to ci47301728729/0284-extended-console.log. No build/reboot/flash or USERDATA
host writes. Next inspect later backboardd outcome and display-client calls.
Persisted malformed fork rejections are distinct from an unclean-volume
flag; their causal relationship to display startup remains unproven.

## 0284 startup sample locates HFS synchronization wait — 2026-12-04

Capture28611/PID113676 confirmed live at7m28 and451713 bytes; USB reboot
status read succeeds, console advances. No reboot or duplicate capture.
Exact0284 SpringBoard sample slide36cd8000 is inside libxpc bundle service
discovery during libSystem initialization. Kernel stack includes
hfs_vnop_lookup+0x254 -> hfs_systemfile_unlock+0x160 ->
hfs_btsync+0x44 -> msleep+0x7c. This is a sampled HFS synchronization wait,
not evidence by itself of deadlock, corruption cause, or display failure.
backboardd sample is still dyld loading. No catalog-invalid report yet.
Need later samples/continued progress before changing synchronization.
Existing600s capture preserved; next poll28611 and inspect late/new records.

## 0284 early boot complete; existing malformed files reproduced — 2026-12-04

Live capture28611/PID113676 reached4m38,445931 bytes. launchd reports Early
boot complete at221s. Same persisted CNIDs321320 prng.seed32/0 and321322
launchd_cache_loader.log375/0 are rejected again. No catalog-invalid marker
in retained capture yet. This does NOT prove malformed metadata bypassed
cat_update on this boot: these files already existed from earlier boots,
so reading them need not issue a new catalog write. Need a newly generated
bad record or boundary report before assigning cause. No repair/bypass.
Exact0284 sorted symbols saved privately kernel-symbols-sorted.txt:
cat_update fffffff00774d2e0, hfs_update fffffff007783c30,
hfs_prepare_fork_for_update fffffff0077890f0. Preserve ongoing600s capture;
no new build, reboot, or console reader. Next inspect new runtime catalog
boundary events and backboardd outcome. Visible GUI remains unverified.

## 0284 USB returned; capture active — 2026-12-04

Controller28611 verified same-port XNU USB return and started600s capture
ci47301728729/0284-console.log. Child PID113676; USB1209:0001 address63.
First read420462 bytes at12s capture elapsed. Preserve capture/controller;
no further flash or reboot. Catalog-boundary diagnostics and userspace
outcome still pending. This proves USB return after verified0284 BOOT,
not GUI or repaired filesystem. Next inspect0284 catalog-invalid reports
and rejected-vnode timing, symbolicate against exact0284 kernel.

## 0284 CI verified and BOOT upload successful — 2026-12-04

CI47301728729 completed success atbc04b4a581cee8e1a29f64e4b4c11545e745fdd4.
Artifact84708 and packaging11822 completed normally. Full exact-profile
verification PASS:21 source hashes,14 linked symbols,144 diagnostics.
Kernel SHA256423e5ca531bd78e3222c190402be7bd946f85d149f970c5d940b0985cc8a6db7.
BOOT verifier PASS, preserved loader/0274 ADT/exact0283 bootargs. Image
shim/out/dreamlte-xnu-0284-display.img SHA256
e1bf60dd97cc63a44102d3ed777dfe448de245246dcc7310ccd8f89a0cf91a1d.
Controller28611 repeated both verifiers, confirmed original phone identity
and no active follower, got download acknowledgment and04e8:685d same-port
enumeration. Heimdall BOOT upload100%, success and reboot. No USERDATA/GPT
or protected partition host write. Controller28611 now waits up to120s for
same-port XNU USB then starts600s0284-console.log. No repeat flash/reboot.
USB return and runtime catalog-boundary evidence pending. Poll28611 only;
no new CI run or competing capture. Pending0285 remains outside profile.

## Exact0284 verified BOOT trial controller queued — 2026-12-04

Controller28611 now waits for packaging11822's boot-verification.txt. Then
rechecks CI47301728729 completed/success at exactbc04b4a581cee8e1a29f64e4b4c11545e745fdd4,
reruns full source/profile/kernel and BOOT verification, matches image hash
to saved report, checks no console follower and unchanged pinned0283 USB
bus/port/address61, then requests download and flashes BOOT only. Waits up
to120s for same-port XNU USB, then600s capture to ci47301728729/0284-console.log.
No automatic repeat flash on failure. One-hour package wait. Do not start a
duplicate trial/reboot or change profile inputs while queued controller lives.
Read-only reboot capability status verified; no active capture at queue.
Current CI is still Build/in_progress. Artifact84708 and packaging11822
remain active. All three sequential controllers target same run; no new CI.
No phone reboot/write has occurred at queue time. Next poll28611/84708/11822.
Goal remains visible SpringBoard, not merely service launches or green CI.

## Container daemon sandbox calls decoded — 2026-12-04

Exact0283 retained trace has containermanager Sandbox calls0x10 and0x0f
returning103 ENOPOLICY. Caller string222c2fe66 minus slide4eac0000 resolves
1d416fe66 in /usr/lib/libsandbox.1.dylib, not libsystem_sandbox.dylib.
Exact libsandbox wrappers show sandbox_set_user_state_item_with_persona
selecting0x10/0x0f and sandbox_user_state_item_buffer_send issuing0x0f.
These calls therefore are user-state operations, not demonstrated file
extension issue/consume failures. Earlier generic extension suspicion is
not established. Actual container query return/error remains uncaptured.
Private sandbox-ops15-16.txt records disassembly. No fabricated user-state
success or sandbox extension implementation added. Current bootargs leave
lab sandbox stand-in disabled, explaining ENOPOLICY but not yet proving
causality for container failure. CI47301728729 still in_progress; existing
artifact84708 and packaging11822 controllers preserved.0283 capture41128
already completed; no live console follower or new build. Next use exact
0284 verified artifacts when available, then BOOT-only trial.

## 0283 extended capture finished normally — 2026-12-04

Session41128 completed exit0 after600s with1201316 bytes saved in private
ci47296695260/0283-extended-console.log. PID103470 absent, no active console
follower. Phone remains0283 USB1209:0001 address61. No capture cancelled.
Full retained capture has75 occurrences of nil string parameter (includes
repeated annotations, not75 distinct crashes), AppleCLCD registration once,
no captured framebuffer/surface client open lines and no panic(cpu line.
Three distinct rejected runtime records remain prng.seed32/0,
launchd_cache_loader.log375/0 and diskcacherepository.plist168/0 size/blocks.
No visible GUI proof, no causal connection between HFS and display proved.
CI47301728729 still Build/in_progress. Exact-run artifact controller84708
and packaging-only controller11822 both re-polled live; observer78006 also
belongs to same run. Do not duplicate. Capture completion now removes the
capture dependency for an authorized BOOT-only0284 trial, but artifacts must
first pass source/hash/profile and BOOT package verification. No new CI run,
phone write, integrity bypass, USERDATA reset or repair this milestone.
Next poll84708/11822 and use their exact verified output; current goal is
still unachieved because SpringBoard display has not been established.

## 0284 pinned packaging controller queued — 2026-12-04

Packaging-only controller11822 waits for controller84708's successful
ci47301728729/host-verification.txt, rechecks kernel checksum and fixed
loader/ADT/stock0283-payload hashes, preserves exact0283 bootargs, packages
shim/out/dreamlte-0284-display-payload.bin and dreamlte-xnu-0284-display.img,
then saves boot-verification.txt. It performs no phone actions. One-hour
bounded report wait; stop on changed inputs or existing destination.
Known0283 BOOT verifier rerun PASS, image hash stillab7a45df...15065.
Capture41128 confirmed live at8m11,1134228 bytes. Retained evidence still
shows AppleCLCD registration and backboardd AppleKeyStore/HID opens, but no
framebuffer open/swap evidence. Do not infer successful userspace surfaces.
CI47301728729 still in_progress. Poll existing84708/11822/41128 rather than
duplicate controllers. Once packaging passes and capture ends normally,
reverify image before authorized BOOT-only trial. No USERDATA changes and
no new CI run. User AGENTS.md remains unstaged.

## 0284 artifact verification queued on exact run — 2026-12-04

Single controller84708 observes CI47301728729 until terminal. On success
only, downloads artifacts into research/dreamlte/ci47301728729 and runs
current dreamlte-verify-ci.py, saving host-verification.txt. It performs no
phone actions, flash, reboot or new build. On non-success stops; transient
status failures retry the same run. Do not start a duplicate download.
Observer78006 is also live (read-only gh run watch of same run).
Capture41128/PID103470 remains active and must finish normally before any
BOOT trial. Current0283 reproduces backboardd container nil-path exception;
actual container service error remains unknown. Review of allocation and
catalog serialization did not identify a justified corrective change.
No USERDATA repair, integrity bypass, or new CI push. Next poll84708 and
41128; package0284 only on verifier PASS, then existing authorized BOOT-only
trial after capture exits, preserving exact loader/ADT/bootargs.

## 0284 build watch and 0283 extended capture live — 2026-12-04

Authoritative CI47301728729 remains Build/in_progress. Existing-run watcher
session78006 only observes that run; no replacement build or cancellation.
Capture41128/PID103470 confirmed live at4m11 with965116 bytes; preserve its
600s completion before any reboot. The0283 backboardd crash is reproduced
with slide0x4eac0000, same NSURL nil-path exception. Kernel registrations do
not establish a usable display. Exact container request helper0x1c4c4b6ac
uses container query class12, get_single_result, then sandbox extension
activation for a new object. Actual query error is still needed; this
static call sequence alone does not identify the fault.
Pending0285 syscall diagnostic additionally passed clean git apply check
and exact reverse/apply byte roundtrip against working0284 syscall source;
local ARM64 compile passed previously. It stays outside profile glob and
has not been built or flashed. No USERDATA changes. Next poll capture41128
and watcher78006; download/verify0284 only after successful CI, and do not
interrupt capture for the BOOT trial.

## 0283 container crash reproduced; pending failed-send diagnostic — 2026-12-04

Extended read-only capture is active: session41128, PID103470,
ci47296695260/0283-extended-console.log,600-second bounded follow. Preserve
until normal completion; do not reboot while it runs. At803825 bytes it
reproduces backboardd NSURL nil-path exceptions and container daemon
sendto errno55. Actual container API error is still unobserved.
Exact container-system-path block0x1c4c4cabc requests class12 via helper
0x1c4c4b6ac, obtains container_object_get_path, and calls container_log_error.
The logger uses unified os_log; this is not automatically visible in USB
console. A possible evidence route is the failed daemon datagrams.
Prepared xnu/dreamlte/pending/0285-dreamlte-container-failed-send-diagnostic.patch:
DREAMLTE-only, dreamltecrash_log=1, at most16 failed containermanager sendto
samples,384 printable bytes each, separate budget from general startup
trace. Copyin only; preserves original syscall results/arguments and data.
May reveal error logs; content/destination unknown until trial. Local full
ARM64 systemcalls.c syntax compile passed (0/1 failed). Pending directory
is deliberately outside profile glob so0284 verifier remains exact.
No CI push or new build. CI47301728729 rechecked Build/in_progress.
Next complete existing capture, verify/trial0284, use catalog evidence;
only stage pending diagnostic for a later build if error still missing.

## 0283 late capture and exact resources-path dependency — 2026-12-04

Read-only USB capture completed normally: 588820 bytes in private
ci47296695260/0283-late-console.log. Phone still enumerates 1209:0001,
address61. No reboot, partition write, competing build or cancellation.
New rejected runtime record CNID321364 parent321362 diskcacherepository.plist
has mode100644, logical size168, blocks0, fork0. Thus observed malformed
metadata is not restricted to the two earliest seed/log records. Cause
remains unproved; no repair or bypass justified by this observation.
Exact20H392 BaseBoard libraryPath calls
BSSystemSharedResourcesDirectoryForCurrentProcess, whose dispatch-once block
at0x18dd9eb3c calls0x18dd9eb98. That calls
BSSystemSharedDirectoryForIdentifier0x18dd9e990, then appends a component.
The shared-directory function invokes container_system_path_for_identifier
0x1c4c2df28 through stub0x1948ee074. This confirms the previously inspected
container error branch is on the actual libraryPath dependency chain,
not merely a similarly named API. Actual runtime return/error remains
missing; do not infer entitlement denial or IOSurface failure. Private
container-resources-initializer.txt preserves exact dispatch block targets.
CI47301728729 rechecked Build/in_progress; preserve it. Next validate0284
when complete and collect catalog-boundary evidence. Display investigation
still needs actual container API failure before a corrective change.

## 0283 capture complete; 0284 verification expanded — 2026-12-04

Controller88813 completed normally:461715 bytes captured for600 seconds in ci47296695260/0283-console.log. Phone remains0283 with working USB, no active console follower. No GUI/display success proved. CI47301728729 still Build/in_progress. Verifier now requires exact patched hfs_catalog.c SHA and linked catalog-invalid diagnostic in addition to0283 HFS sources. Source review did not establish root cause: delayed allocation reserves blocks; catalog preparation trims unsafe logical size; need actual catalog-boundary evidence before modifying this logic. No flag clearing or data reset. Next poll exact CI and validate artifacts, then authorized BOOT-only0284 trial.

## 0284 CI47301728729 active — 2026-12-04

Exact0283 archived-source git apply --check PASS. Push bc04b4a581cee8e1a29f64e4b4c11545e745fdd4 started single xnu run47301728729, in_progress. Prior0283 run completed before push; no cancellation or competing build.0283 capture controller88813 still active near600s completion. Next poll capture normally and exact0284 CI, verify catalog source and diagnostic string before BOOT trial. git diff --check warnings came from unified-diff context lines stored as patch data, not failed patch application or compilation. User AGENTS.md remains uncommitted.

## 0284 catalog-boundary diagnostic locally validated — 2026-12-04

Original catalog scan confirms rejected CNIDs321320/321322 are absent; parent307174 is db and307221 is com.apple.xpc.launchd. These are runtime-created records, not imported files at those CNIDs. Prepared0284 bounded24 reports in cat_update when nonempty fork size exceeds allocated blocks, logging CNID/fork/size/blocks/virtual blocks/caller before unchanged update. Exact modified catalog source local ARM64 compile passes. Overlay generated against archived0283 source. Not built in CI or flashed yet; no new run started. Current controller88813/0283 capture remains live; preserve it. Next assess capture and catalog-boundary diagnostic before repairing files; no integrity bypass or USERDATA redeployment.

## 0283 identifies nonempty zero-block runtime files — 2026-12-04

XNU USB returned address61; controller88813 now follows0283-console.log
for600s, child PID102056. Preserve existing capture; no further reboot.
Actual bounded rejected-vnode evidence at boot216s:
CNID321320 parent307174 name prng.seed mode100600 type1 blocks0 fork0
size32 blocksize4096 flags0; both load/store failEINVAL.
CNID321322 parent307221 name launchd_cache_loader.log mode100644 type1
blocks0 fork0 size375 blocksize4096 flags0, repeated.
This identifies failing predicate ceil(size/4096)>fork_blocks. Normal file
types; not oversized symlink or static vnode-type mapping. Both runtime
files have nonzero logical size and no allocation recorded. Original image
audit was clean and prng.seed absent there. Cause not yet proven: inspect
write/extension, delayed allocation and catalog update coherency before
repairing affected files. Do not accept malformed metadata or clear flags.
Exact hfs_prepare_fork_for_update returns original fork immediately when no
unallocated blocks and no invalid ranges; it otherwise trims size to real
allocated blocks. Determine how nonzero size/zero blocks reached catalog.
Early boot complete reached221s. GUI still unverified.0283 source and BOOT
verification preserved from prior entries; no new CI run required yet.

## 0283 BOOT upload successful; USB return pending — 2026-12-04

0282 extended capture29616 completed normally after900s:1215569 bytes saved
to ci47293346030/0282-extended.log. No capture was cancelled. Controller
88813 then reverified fixed0283 image SHA256 and full BOOT verifier PASS,
received download reboot acknowledgement and04e8:685d enumeration. Heimdall
BOOT upload reached100%, reported success and rebooted phone. Image SHA256
ab7a45dfe99efc13581f31f53e7a7d83b4ff52753b6da146cf2f0a48ddc15065.
Controller88813 now waits up to120s for XNU USB, then starts600s0283 capture
at ci47296695260/0283-console.log. Poll same handle; no duplicate flash or
capture. Only BOOT host write; no USERDATA/GPT/protected partition write.
No GUI success claimed. Next inspect bounded HFS bad vnode file/predicate.

## Render-server ownership confirms display dependency — 2026-12-04

Exact IPSW backboardd launch plist owns com.apple.CARenderServer with
ResetAtClose true. Combined with CADisplay client population RPC this
strengthens hypothesis that backboardd pre-window-server container exception
leaves SpringBoard without display data; still do not call causal repair
proven until backboardd stays up and displays populate. Exact configuration
saved privately container-render-launch-config.json with both container
service plists. System container daemon feature gated user_system_split;
current feature resolution/service error remains unverified.
Extended capture29616/PID101013 live at10m51,1060539 bytes. Queued controller
88813 re-polled live waiting for normal capture exit then verified0283
BOOT-only trial and600s console capture. No duplicate controller or flash.
Next poll88813; no additional build required. Keep goal active: no GUI.

## CADisplay list comes from render-server RPC — 2026-12-04

Exact20H392 +[CADisplay displays] calls initializer0x188312f20, which invokes
population0x1882acb80. Population gets CARenderServerGetServerPort(NULL)
0x18830e524 then sends Mach RPC0x188353080, receives serialized data and
decodes display dictionaries into client CADisplay objects. Thus lack of
SpringBoard IOMobileFramebuffer matching logs is not itself evidence that
the kernel registry matching failed: this client path uses render server.
Backboardd container-path crash before window-server creation is a plausible
upstream explanation for empty list, not yet a proven causal relationship.
Private exact disassembly saved cadisplay-initialize-disassembly.txt,
cadisplay-populate-disassembly.txt, cadisplay-render-server-rpc.txt.
Controller88813 still waits for capture29616; no duplicate trial or build.
Next poll queued controller, then use0283 rejected-file evidence.

## 0283 BOOT trial queued after existing capture — 2026-12-04

Session88813 is a live sequential controller waiting for exact capture
PID101013 (0282-extended.log) to exit normally. It sends no signal. After
exit it rechecks fixed0283 image SHA256 and BOOT verifier, requests download
mode, flashes BOOT only, waits up to120s for XNU USB and captures0283 for600s
to ci47296695260/0283-console.log. Do not duplicate flash/reboot/capture while
controller is live. Poll session88813 and capture29616. Wait bounded1000s;
identity change or missing USB stops sequence instead of retry flashing.
Phone is still0282 at queue creation. No new CI run or USERDATA deployment.

## Original data/resource fork audit clean; capture preserved — 2026-12-04

Read-only audit of both data and resource forks across184093 original saved
image file records found no logical size exceeding allocated blocks or
missing resident blocks when final resident extent is empty. Private
ci47293346030/original-fork-sanity-audit.json. This narrows original-image
input defects only; does not validate current device or runtime structures.
Reference hakios MiniIOMobileFramebuffer also publishes disp0 and registers
IOMobileFramebuffer; no evidence supports copying its different-version ABI
over current driver. S8 IOCoreSurfaceRoot registration is present in0282
console, but userspace surface operation remains unproven.
Extended capture29616 re-polled live.0283 verified candidate remains ready
for BOOT-only trial once capture completes normally. No rebuild, phone
write or repair this turn. Preserve USERDATA and original logs.

## 0282 backboardd container-path exception reproduced — 2026-12-04

Extended capture29616 remains live; PID101013 elapsed4m28 at latest check
of900-second capture. Do not flash until capture finishes normally.0283
verified BOOT candidate remains ready, not flashed. No new build needed.
0282 now repeatedly logs backboardd NSURL initFileURLWithPath nil string
exception after AppleKeyStore/HID opens, before framebuffer setup evidence.
Example stack0x1a1e70ee4/0x1a1e70f20 minus slide0x140c4000 resolves exact
BaseBoard BSSystemContainerForCurrentProcessPathProvider libraryPath+0x2c
and cachesPath+0x10. Confirms0281 container failure persists on0282.
containermanager syscall133 err55 is sendto ENOBUFS (POSIX namespace), NOT
container return55 NOT_ENTITLED_FOR_OPERATION. Destination and actual
container service return code still uncaptured; do not infer entitlement
rejection or IPC causation from this unrelated namespace. Metadata caller
remains known, precise rejected file awaits0283 hardware diagnostic.

## 0283 artifacts and BOOT image verified, not flashed — 2026-12-04

Download62609 completed normally. Tightened dreamlte-verify-ci.py PASS:
20 exact source hashes including both HFS files,14 linked symbols,143
linked diagnostics, all overlay/profile hashes and kernel checksum. Kernel
SHA256529b2a5a020bf0f13e50f56e5f160565d5180d44f6dd02833f6e36679c01c58d.
Packaged0283 with0282 bootargs, same tested loader and0274 ADT. Independent
BOOT verifier PASS. Image shim/out/dreamlte-xnu-0283-display.img SHA256
ab7a45dfe99efc13581f31f53e7a7d83b4ff52753b6da146cf2f0a48ddc15065.
Prepared only: phone still0282, extended capture29616 active900s. Finish
that existing capture normally before authorized BOOT-only0283 trial.
No active download remains. Next reboot download, flash only verified BOOT,
wait for USB and capture first HFS bad vnode report around boot215s.
No USERDATA changes or integrity bypass authorized by this preparation.

## 0283 CI successful; 0282 display assertion reproduced — 2026-12-04

CI47296695260 completed/success for3650171855b161fde20d8fcbc6760457dafd07c8.
Artifact download session62609 is live into research/dreamlte/ci47296695260;
poll same handle, do not duplicate. Validate tightened manifest and linked
metadata string before packaging0283 with tested loader/0274 ADT/0282 args.
0282 extended capture session29616 remains live900s. It now contains actual
SpringBoard crashes: pc0x1afa2cca8 minus reported slide0x140c4000 gives
0x19b968ca8, same exact FBSDisplayMonitor assertion site as0281 (empty main
CADisplay). Backboardd reaches AppleKeyStore and HID notifications; no
framebuffer discovery success established. Earlier absence of crashes in
600s capture was timing, not resolution. Preserve full extended capture.
No phone/root writes this turn; no build cancellation or replacement.

## 0283 compile gates passed; artifact packaging active — 2026-12-04

CI47296695260 advanced past Build and DREAMLTE profile verification to
Package build tree for local compiles at latest authoritative poll. Full
workflow success still pending. Early named kernel download found no artifact
yet; no duplicate download remains running. Poll exact run then download
artifacts after upload. No other CI run started/cancelled.
0282 linked iftovt_tab at0xfffffff007b59940 equals expected16-entry vnode
type mapping, ruling out a static linked table mismatch, not runtime memory
changes. IOK trace markers/names/bootarg confirmed present in linked kernel.
New read-only extended capture session29616 runs900 seconds, private
ci47293346030/0282-extended.log. Previous600s capture finished normally before
starting this; do not interrupt active capture merely to flash new build.
Phone remains0282; latest snapshot488950 bytes, no framebuffer user-client
evidence yet. Await0283 metadata diagnostic for exact failing file.

## 0282 capture completed; original vnode sanity audit clean — 2026-12-04

Session89909 completed normally:472488 bytes captured in600 seconds, private
ci47293346030/0282-console.log. Read-only subsequent snapshot saved476915
bytes as0282-postcapture.log; XNU USB control reads still succeed. Current
0282 retained trace has no framebuffer matching trace or CADisplay/nil-path
exception yet; lack of those messages is not successful GUI initialization.
Do not poll session89909 as live or claim0281 failures are already observed
in0282. CI47296695260 remains Build/in_progress at latest authoritative poll.
Read-only original32GiB HFSX catalog audit checked184093 file records:
181765 regular,2328 symlinks, none VBAD, none logical data size exceeding
allocated fork blocks, none symlink size greater than1024. Private result
original-vnode-sanity-audit.json. Scope is original saved image only, not
current-device metadata, resource forks or all filesystem invariants.
Next use0283 actual rejected-file diagnostic before choosing repair.

## 0283 verification tightened; current work preserved — 2026-12-04

Commit bfe62aa extends artifact verifier manifest to exact patched HFS
hfs_cnode.c/hfs_vfsops.c hashes and both linked diagnostic strings. These
checks are local and do not start another build. CI47296695260 remains
in_progress at latest authoritative poll; no replacement/cancellation.
0282 follower session89909 remains active with472488 bytes captured.
FirstMatch callback classifies default primary framebuffer without an
IOSurface allocation in that callback; this does not prove renderer or
surface setup works later. Expected actual userspace matching result remains
missing. Next finish capture normally and verify0283 artifact with tightened
manifest once exact CI completes. Preserve USERDATA and user AGENTS.md edits.

## Display list discovery gates decoded read-only — 2026-12-04

Exact20H392 IOMobileFramebuffer refresh0x1af224108 uses class matching string
IOMobileFramebuffer with IOServiceFirstMatch notification. Callback
0x1af22b9b8 iterates matched services, classifies primary/external/DFR and
increments discovered framebuffer count. Once initializer counts ADT display
nodes separately, waits for counts to agree, with30s timer fallback warning
FB still not enumerated. Saved exact disassembly under ci47293346030 as
display-list-refresh-disassembly.txt, display-firstmatch-disassembly.txt and
display-service-callback-disassembly.txt.0282 ADT has expected disp0 node;
no actual runtime discovery result yet, so do not synthesize CADisplay or
attribute missing display to HFS/IOSurface. Current capture still live at
last session89909 poll; CI47296695260 Build/in_progress. No phone writes,
new builds or cancellations during this investigation.

## 0283 CI active — 2026-12-04

Push3650171855b161fde20d8fcbc6760457dafd07c8 started xnu CI47296695260;
GitHub reports in_progress. No other build started or cancelled.0282 phone
capture session89909 remains live. Next poll this exact run/capture; validate
0283 compiled hfs_cnode.c and linked metadata diagnostic before packaging.

## 0283 rejected-vnode metadata diagnostic validated — 2026-12-04

Prepared0283 bounded first16 reports at exact failing hfs_getnewvnode sanity
check: file CNID/parent/name, mode/type, total blocks, fork blocks/size,
allocation block size and flags. Preserves original inconsistency mark and
EINVAL rejection. Full patched hfs_cnode.c local ARM64 syntax compile passed
against exact0282 CI tree/log using /usr/bin/clang and corrected CI_DXB path
/Users/runner/work/ios-a5xelte/ios-a5xelte/dxb. git apply --check passed.
The saved0274 ADT used by0282 contains /arm-io/disp0 with device_type
 display-subsystem and1440x2960 canvas; source presence does not establish
userspace IODeviceTree iteration succeeds. Existing0282 capture session89909
remains live; preserve it until normal completion. Next CI build0283, then
verify exact source and diagnostic before a later BOOT-only trial.

## 0282 runtime caller resolves to vnode metadata sanity check — 2026-12-04

XNU USB returned without cable replug at address57. Read-only console follower
session89909 is active for600 seconds, writing private
research/dreamlte/ci47293346030/0282-console.log; do not cancel/restart it.
AppleCLCD registered1440x2960 and boot reached prng_seedctl around215 seconds.
First ten bounded diagnostics all show reason0 caller0xfffffff007752368.
Exact0282 nm/disassembly resolves hfs_getnewvnode+0x108, immediately after
call to hfs_mark_inconsistent at0xfffffff007752364; return EINVAL22 follows.
Exact archived hfs_cnode.c sanity check rejects VBAD, insufficient total or
fork blocks for file size, or oversized symlink. This is an active vnode
metadata rejection, not just stale unclean-unmount flag. Actual file and
failing predicate still unknown; next bounded diagnostic should report
CNID/name/mode/type, attribute blocks, fork size/blocks and allocation size
at that check, retaining rejection. No repair or flag clearing justified.
Private exact source/disassembly/symbols saved alongside capture.
Separately, exact20H392 IOMobileFramebufferCreateDisplayList once initializer
at0x1af229980 opens IODeviceTree:/arm-io and examines child device_type for
display-subsystem/ext-display-subsystem (plus compatible paravirtual GPU).
Saved display-enumeration-disassembly.txt. This is a discovery gate to verify;
empty CADisplay list still does not prove IOSurface failure or HFS causation.

## 0282 verified HFS caller diagnostic flashed BOOT-only — 2026-12-04

CI47293346030 completed successfully for1837e6f61ea7495a05ce2606e84b0eb0ac155570.
Download session80505 completed normally. Exact DREAMLTE profile/all overlay
hashes, kernel checksum,18 compiled source hashes,14 symbols and141 linked
diagnostics passed; exact archived hfs_vfsops.c includes board header and
bounded caller trace, also present in linked kernel. Kernel SHA256
679b7760aa60f380b8fa469f2b41a30adf8a9597ef1f199acde79242177a09d4.
Packaged with0281 bootargs, same loader and0274 ADT. BOOT verifier passed;
image shim/out/dreamlte-xnu-0282-display.img SHA256
371c523490f6c070e4fb5af57362c78fa1d12d32832643b27666eb7b663190dd.
USB download reboot acknowledged; Heimdall BOOT upload reached100%, success
and reboot. USERDATA and protected partitions were not written by host.
Runtime capture/caller symbolication pending. Treat display discovery as a
separate investigation: empty CADisplay list does not establish IOSurface
failure, and no evidence yet connects HFS warnings to missing display.
Source confirms Runtime corruption detected text comes from runtime
HFS_INCONSISTENCY_DETECTED, not simply checking an unclean-unmount flag.
No integrity bypass or repair performed. Preserve existing CI runs.

## Container failure logging branches decoded — 2026-12-04

Exact BaseBoard path initializer compares returned container code0x37 at
0x18dd9ea18. That branch logs source text0x18ddd7e85: Error getting shared
system container - not entitled (requires system-container entitlement).
Other failures log text0x18ddd7f14: Error getting shared system container for
bundleID: %{public}@: %llu. Neither message is in completed0281 retained
console; os_log visibility cannot distinguish the branches. Private decoded
messages saved ci47288944011/container-path-log-messages.json. Do not treat
absence of not-entitled text as successful authorization. Actual container
error remains missing; next diagnostic must capture return/error or metadata
failure without synthesizing success. CI47293346030 rechecked in_progress,
no new build or phone writes this turn.

## CORRECTION: runtime DER blob matches source length — 2026-12-04

Earlier entries calling csops operation0x10/header0xfade7172 XML, and claiming
an entitlement length discrepancy, are incorrect. codesign.h defines XML
operation7/magic0xfade7171 and DER operation16/magic0xfade7172. Exact IPSW
backboardd signature has slot5 XML length0x1e33 and slot7 DER length0x1317;
runtime0281 operation16 returns DER length0x1317, matching source format/
length. No version/blob mismatch established. OpenSSL read-only ASN.1 parse
of source DER also contains com.apple.security.system-container BOOLEAN true.
This verifies source DER payload, not byte-for-byte runtime contents or
container-manager peer authorization. Prior hypothesis of differing binary
based on XML/DER lengths is withdrawn. Next obtain actual service error and
HFS caller rather than modify entitlements on this false premise.0282 CI
still active at last server poll; no phone writes during correction.

## Backboardd entitlement blob length mismatch identified — 2026-12-04

Read-only signature parsing of mounted20H392 IPSW backboardd and original
saved HFSX /usr/libexec/backboardd both finds XML blob length0x1e33 and
com.apple.security.system-container=true. Runtime0281 csops for backboardd
instead returns length0x1317. Exact0281 SweetEntitlements.cpp copy_xml uses
memcpy of saved original XML, no dictionary reserialization. Therefore
source blob content must not be assumed identical to runtime blob from
length/header evidence alone. Cause remains unproven (runtime backing file,
blob selection/loading or parsing path); obtain current-device bytes/blob
before claiming version mismatch or missing entitlement. No file modified.
CI47293346030 remains active at latest check; preserve it.

## Runtime backboardd XML entitlement blob delivery observed — 2026-12-04

0281 log shows backboardd57 csops syscall170 operation0x10: first408-byte
buffer returns ERANGE34 and length0x1317, then0x1317-byte buffer returns0
with little-endian printed header7271defa/17130000 (=big-endian magic
0xfade7172, length0x1317). Thus XML blob is delivered successfully at runtime;
absence of any blob is ruled out. This does not verify the needed boolean,
audit-token peer lookup or container-manager authorization. Saved kernel
handler requires CS_VALID/CS_DEBUGGED and nonnull parsed entitlements before
copying this blob; do not bypass authorization based on container code55
hypothesis. CI47293346030 remains in_progress at final check. Next use0282
HFS caller evidence and actual container-service error to choose repair.
No new image/phone writes or CI cancellation.

## Container error namespace decoded; runtime code still missing — 2026-12-04

Read-only exact20H392 container_get_error_description at0x1c4c31160 indexes
144-entry table0x1d9bedb90. Private decoded table saved under
ci47288944011/container-error-descriptions.json. Container code55 is
NOT_ENTITLED_FOR_OPERATION (not POSIX55). BaseBoard path initializer's
special compare0x37 therefore handles entitlement failure, but current
runtime return code is not captured and this does not prove that branch ran.
Other discriminators:12 READ_METADATA,29 INVALID_METADATA,34 WRITE_METADATA_DICTIONARY,
108 CORRUPT_METADATA,132 LIBRARY_DIRECTORY_CREATE_FAILED. Next obtain actual
container error before choosing entitlement versus metadata repair; presence
of source code-signature entitlement alone does not verify runtime delivery.
CI47293346030 rechecked Build/in_progress; no replacement or cancellation.
No phone or source-image writes during analysis.

## 0281 full1200s capture complete — 2026-12-04

Session18137 exited normally:856121 raw bytes saved to private
research/dreamlte/ci47288944011/0281-console.log. Parsed241 IOK-containing
lines; no framebuffer matching/open or arm-io child-enumeration trace.
103 Runtime corruption detected messages and31 nil-string exception text
occurrences (not unique crashes) observed. Backboardd repeatedly opens
AppleKeyStore/HID before container path exception; SpringBoard's main CADisplay
assertion persists. No GUI/frame evidence. Host made no filesystem write or
new reboot during capture. CI47293346030 for1837e6f61ea7495a05ce2606e84b0eb0ac155570
rechecked live/in_progress. Next verify0282 caller diagnostic in compiled
kernel, then scope integrity/container investigation from its real caller.
No active console follower remains; do not poll old PID as live.

## 0282 local diagnostic checks pass; full CI compile next — 2026-12-04

Rechecked complete0282 patch git apply --check against exact0281 HFS source:
PASS. ARM64 Darwin freestanding/mgeneral-regs-only caller-address diagnostic
fragment compiled with Wall/Wextra/Werror: PASS. This is not a full HFS object
compile; board-header/KPI integration remains a CI gate.0281 follower97606
still live at18:38; do not terminate it. No new flash or root modification.
Push0282 for full DREAMLTE CI; next verify exact build and diagnostic string
before hardware trial. Preserve all current traces and filesystem safeguards.

## HFS caller diagnostic prepared locally — 2026-12-04

Prepared0282 overlay against exact0281 hfs_vfsops.c: first16 existing
hfs_mark_inconsistent calls print reason and return address under DREAMLTE.
Includes ARM64 board header explicitly so board guard is available in HFS
KPI build. No flag clearing, error suppression or repair changes. Initial
exact-source application PASS; ARM64 compile still required before CI.
Not pushed/built/flashed. Current0281 capture18137/PID97606 still active
at17:05, backboardd nil-path crash repeats with no framebuffer enumeration.
Next validate diagnostic compile and completed capture before next build.

## 0281 trace: backboardd crashes before framebuffer enumeration — 2026-12-04

At live follower elapsed15:33, IOK records successful AppleKeyStore path/open,
HID first-match notifications and SweetHIDTouch/SweetHIDButtons opens. Missing
ApplePearlSEPDriver/pearl-sep and usb-drd,t8027 notification also observed.
Then repeated backboardd NSURL nil-path exception occurs, with no arm-io
children enumeration, IOMobileFramebuffer matching/open or swap trace before
it. This supports investigating system-container initialization before more
framebuffer property changes; missing Pearl is not proven causal. Exact iOS
BaseBoard container initialization calls container_system_path_for_identifier,
handles NULL via error logging and returns nil later consumed by libraryPath.
Existing1200s follower97606/session18137 remains live. Next complete capture
and investigate container API returned error/provisioning and HFS failing
call site. No bypass of exception/path output and no device write.

## 0281 first live IOK trace and recurring SpringBoard trap — 2026-12-04

At follower elapsed13:16 (PID97606/session18137 still live), actual trace
appears: IOK backboardd path IODeviceTree:/arm-io/pearl-sep -> none.
This confirms runtime filter/logging works; missing pearl-sep is observed,
not established as display root cause. SpringBoard27/94 SIGTRAP repeats:
PC0x1d4f2cca8 minus slide0x395c4000 =0x19b968ca8, same previously decoded
"failed to find the main CADisplay" assertion. No display service matching,
framebuffer open or swap evidence yet. Continue existing1200s capture to
terminal, then inspect all IOK operations and late backboardd exception.
No new build, reboot, filesystem repair or host device writes.

## 0281 backboardd exec; trace code verified in binary — 2026-12-04

Live1200s follower PID97606/session18137 rechecked at elapsed10:21.
backboardd57 exec observed; userspace continues through CommCenter/powerd.
No IOK lines or CRASH lines yet at that check. Kernel strings independently
confirm path/children/open/matching trace formats and sweetiolog exist in
exact0281 binary, so source guards alone are not the only trace evidence.
Absence of trace still does not identify a matching failure or prove no
future registry activity. Keep current follower alive; next inspect later
capture for first registry operations and backboardd container crash.
No new build, reboot or filesystem modification by host.

## 0281 fsck task explicitly skips OS check — 2026-12-04

Live0281 console records exec fsck followed by "fsck: not booting main or
diagnostic OS. Skipping fsck on OS container". Initial mount and successful
writable remount/container skeleton therefore do not establish an integrity
repair. Source IPSW contains /sbin/fsck_hfs, but no invocation of it is
observed. Need investigate actual checker dispatch before claiming next
mount repairs HFS; do not clear flags or blindly invoke repair on mounted
root. FIPS_POST later passes all tests and keybagd boot task starts.
Existing1200s capture PID97606/session18137 remains live; no new boot,
filesystem writes by host or CI run. Next inspect IOK traces when GUI tasks
start, and plan an unmounted integrity inspection if HFS warnings recur.

## 0281 BOOT flash complete; USB and initial root mount returned — 2026-12-04

Reverified prepared0281 image hash987a186e1632f8858a9234872764ab80517b3bfb6ed49841ba8f45658ccea08e
with dreamlte-verify-boot.py PASS. USB download request acknowledged,
Samsung04e8:685d ataddress54 confirmed; BOOT-only Heimdall upload100% and
reboot successful. XNU1209:0001 returned address55. Started1200s capture
research/dreamlte/ci47288944011/0281-console.log, exec session18137.
Initial HFS mount succeeds and launchd bootstrap begins; this does not prove
fsck completion or repaired integrity. Next inspect remount/fsck, any HFS
warnings and IOK path/matching/open lines before interpreting CADisplay.
No USERDATA redeployment, protected partition write, dirty-flag bypass or
new CI run.0281 now installed. Keep live follower running to completion.

## 0281 CI success; verified diagnostic BOOT packaged — 2026-12-04

CI47288944011 completed SUCCESS for10c33f581139f580ea7dd18cdd0870d2ee35a307.
Downloaded kernel/buildtree; DREAMLTE profile,0281 overlay hash and all seven
compiled IOUserClient diagnostic guards verified;400-line budget retained.
Kernel SHA79309547a7071ef9a9d898abb6ec332e3e6d05329bfd4a837cb6bc82b3788d76.
Packaged shim/out/dreamlte-xnu-0281-display.img using unchanged0274 ADT,
loader and0280 bootargs. BOOT verifier PASS; image SHA
987a186e1632f8858a9234872764ab80517b3bfb6ed49841ba8f45658ccea08e.
Not flashed yet.0280 remains installed; no new build/cancellation or device
write. HFS runtime inconsistency and nil system-container path remain real
blockers; next boot must retain normal fsck behavior and capture integrity
results, not bypass checks. Exact0281 image ready for scoped BOOT trial.

## PRNG warning path narrowed read-only — 2026-12-04

Exact source IPSW prng_seedctl strings identify /var/db/prng.seed. Catalog
lookup in original saved HFSX image finds neither /var/db/prng.seed nor
/private/var/db/prng.seed; /private/var exists (directory040755). Original
/private/var/containers/Data/System is absent as expected before boot repair.
This suggests inspecting runtime-created records/metadata, but does not prove
the current phone's seed path or HFS failing caller. No phone/raw-image write.
Generic HFS warning lacks call-site data; several branches have accompanying
specific messages absent from capture, so do not infer a bad volume header
or B-tree node from this warning alone. CI47288944011 rechecked in_progress
for exact10c33f581139f580ea7dd18cdd0870d2ee35a307. Next exact0281 artifact
verification and runtime call-site/container failure investigation.

## Read-only catalog audit; HFS warnings precede UI crash loops — 2026-12-04

First0280 HFS inconsistency messages occur during prng_seedctl boot task,
with seed load/store EINVAL, before early boot complete. This contradicts
an assumption they arise only after daemon crash loops. Exact HFS caller
still unproven. Read-only scan of saved32GiB source HFSX catalog examined
184093 file records: no zero CNID, unsupported file type, logical fork size
exceeding allocated blocks, or short resident extents with unused last slot.
Private report ci47140347525/offline-catalog-audit.json. This limited audit
covers the original local image, not current phone state or full B-tree/
extent/attribute consistency; it does not establish filesystem health.
No source image/phone writes. CI47288944011 remains active at latest poll.
Next obtain runtime HFS call-site evidence and container-manager failure
outputs; preserve pending0281 diagnostic build.

## 0280 extended capture terminal; 0281 verified CI wait — 2026-12-04

Session94382 completed normally after600s,811878 bytes retained at private
research/dreamlte/ci47140347525/0280-display-extended.log. Repeated backboardd
nil system-container libraryPath/cachesPath exceptions, SpringBoard display
assertions and HFS inconsistency warnings persist. No framebuffer swaps
observed; HID user-client opens do not prove display operation. Source review
finds17 HFS_INCONSISTENCY_DETECTED call sites, including invalid CNID and
hardlink catalog checks; exact caller cannot be determined from generic text.
Do not clear the inconsistency flag or assume hardware I/O corruption solely
from that message. Investigate container provisioning/metadata and exact HFS
caller before further root modifications. CI47288944011 for10c33f5 rechecked
live/in_progress after capture completion. No cancellation, replacement run,
new flash or offline filesystem mutation.0280 remains installed.

## 0280 extended: container-path crash persists; HFS flags inconsistency — 2026-12-04

Live extended capture now shows backboardd57 SIGABRT/NSInvalidArgumentException:
NSURL initFileURLWithPath nil string. Exact slide0x426c000 subtraction maps
0x192018ee4/0x192018f20 to BaseBoard libraryPath+0x2c/cachesPath+0x10 of
BSSystemContainerForCurrentProcessPathProvider. Container skeleton success
did not establish valid container-manager returned paths. Repeated
hfs_mark_inconsistent Runtime corruption detected messages accompany daemon
crash loops; source maps this text to HFS_INCONSISTENCY_DETECTED, but caller
and underlying cause remain unknown. No offline repair, dirty-flag bypass,
USERDATA redeployment or additional flash performed. Treat filesystem integrity
as unresolved before next boot trial. Preserve log0280-display-extended.log.
CI47288944011 exact10c33f581139f580ea7dd18cdd0870d2ee35a307 remains Build
in_progress. Existing600s follower96267/session94382 still running at check.
Next inspect completed log, investigate HFS inconsistency callers/container
path failure and verify0281 artifact when available. GUI remains unverified.

## 0281 discovery trace prepared — 2026-12-04

Exact0280 IOUserClient.cpp retains donor IOKit tracing behind SWEET-only
preprocessor guards, so S8 has no path/matching/open trace. Added0281 overlay
to include DREAMLTE in all seven existing diagnostic guards, preserving the
400-line budget and backboardd/SpringBoard default filter. No IPC/matching
return behavior changed. Exact compiled source git apply check/application
PASS; seven guard-only replacements verified. Next CI compile, exact artifact
verification and BOOT-only trial to identify failing CADisplay discovery.
0280 remains installed; extended capture session94382 continues.

## 0280 SIGTRAP resolved: main CADisplay list is empty — 2026-12-04

Extended capture0280-display-extended.log now records repeated SpringBoard
SIGTRAP, PC0x19fbd4ca8 slide0x426c000 = unslid0x19b968ca8, same
FBSDisplayMonitor initializer+0x488 as0279. backboardd[57] exec is present,
but no framebuffer open/swap evidence. Geometry properties did not fix it.
Read-only disassembly of exact20H392 cache identifies the failed check:
0x19b9688f8 calls selector displays;0x19b968904 calls firstObject;
result stored self+0x10, checked nil at0x19b96891c ->0x19b968c58.
Assertion CFString at0x1d7162ef0 resolves to text0x19b98b641:
"failed to find the main CADisplay". Trap0x19b968ca8 is this assertion.
This is empty display enumeration, not FBSDisplayMode validity/scale.
Next trace CADisplay enumeration and IOMobileFramebuffer service matching/
registry attachment against the compiled0280 framebuffer and ADT. Keep live
extended capture session94382/PID96267 until terminal; no replacement build.

## 0280 ten-minute capture complete: backboardd launches — 2026-12-04

Existing600s follower/session67949 completed normally,480291 bytes saved in
research/dreamlte/ci47140347525/0280-console.log. Late capture now includes
exec backboardd after SpringBoard, with no CRASH lines. This improves the
observed milestone over0279, but does not yet prove display discovery or UI.
No IOMFB swaps/frame events observed. Sampler prints begin0/1 without task
snapshots; it does not establish a userspace stack. Started a separate600s
capture0280-display-extended.log to observe backboardd/display behavior.
No kernel rebuild or phone write during this observation. Next inspect live
extended follower, symbolize any crash and require actual frame/screen evidence.

## 0280 reaches SpringBoard; extended capture pending — 2026-12-04

Live0280 capture confirms AppleCLCD1440x2960, HFS root mount, successful
container skeleton checks/Temp creation and Early boot complete at221s.
SpringBoard[27], usermanagerd and keybagd exec observed. At capture follower
elapsed04:08 (PID95841/session67949), no CRASH, backboardd exec, IOMFB swap
or frame event yet; this is incomplete observation, not display success.
USB remains1209:0001/address53. Continue existing600s follower and inspect
terminal log before another kernel change. The added framebuffer geometry
properties remain an unproven hypothesis for the FBSDisplayMonitor trap;
donor invalid-scale evidence describes a different call path and does not
establish the current S8 root cause. No additional device writes.

## 0280 verified BOOT trial; runtime capture active — 2026-12-04

CI47140347525 completed successfully for 2d98836217bf61b0fa180c3f33e66fd4a4ee5ff1.
Downloaded kernel/buildtree; DREAMLTE profile, overlay SHA and compiled
SweetFramebuffer disp0/DisplayIntegrated/SurfaceWidth/SurfaceHeight checks pass.
Kernel SHA256 3f0a91d44fef9fa81f7625e8db116b1743521e114262629cde8bb01966c4fb73.
0280 BOOT SHA256 06f01bfc5c899b198ef59edbd101c4c5f2b0fa0b1978917d81fa0b9f07827f2b;
stock metadata/payload/USB verifier PASS. Same tested0274 ADT, loader and0279
bootargs retained. Authorized BOOT-only Heimdall upload100% and reboot completed.
XNU USB returned after delayed enumeration at address53; console readable.
Private capture research/dreamlte/ci47140347525/0280-console.log follows600s,
exec session67949. SpringBoard/display success still unverified. Next inspect
capture for root mount, SpringBoard trap, backboardd and frame events. No
USERDATA/protected partition writes, CI cancellation or replacement run.

## IPSW launchd inspection: backboardd job and binary are present — 2026-12-03

Read-only APFS-FUSE inspection of the local iPhone X IPSW OS image confirms
`/System/Library/xpc/launchd.plist` contains both
`com.apple.backboardd` (RunAtLoad/KeepAlive, `/usr/libexec/backboardd`) and
`com.apple.SpringBoard`; `/usr/libexec/backboardd` exists and is executable.
The earlier omission hypothesis is ruled out. Runtime 0279 instead shows
SpringBoard[27] SIGTRAP before any backboardd launch. The next repair must
identify the SpringBoard trap prerequisite using the exact 20H392 root/cache.
No phone or USERDATA writes occurred during this inspection.

## 0279 follow-up: SpringBoard SIGTRAP captured — 2026-12-03

The source IPSW is present at `iPhone10,3,iPhone10,6_16.7.16_20H392_Restore.ipsw`; its
BuildManifest identifies OS image `087-86698-044.dmg` for iPhone10,3. A fresh
read-only console snapshot after 0279 shows SpringBoard[27] eventually
crashes with SIGTRAP (signal 5, code 0x600000001), after repeated Sandbox and
missing preference lookups. mediaserverd also remains active with expected
missing hardware preference errors. This replaces the earlier conclusion that
SpringBoard merely remained alive without backboardd: SpringBoard now exits,
which explains the absent display client. No phone or USERDATA write occurred.

## 0279 BOOT trial: SpringBoard launches, display client still absent — 2026-12-03

CI47122830811 succeeded for commit0ff3c92. DREAMLTE profile and exact kernel
SHA256 b8ecf394e2f1ac867b535f6099ed1ca505f778e38efd320d620bc54478542cc3
matched SHA256SUMS. The compiled SweetFramebuffer source contains
`setName("disp0")` immediately before `registerService()`; packaged BOOT
sha256 is 9da83918bf7e927501a2f4e7f1e72250fdf3aae2eb66ca820d66ec00590ff50e
and dreamlte-verify-boot.py passed. Authorized BOOT-only flash completed and
XNU USB returned at address51; control transfers PASS.

Runtime capture shows AppleCLCD 1440x2960, HFS root mount, container skeleton
repair, launchd, keybagd, usermanagerd and SpringBoard[27]. No panic occurred,
but no backboardd exec, IOMobileFramebuffer selector, IOSurface display
surface, CADisplay, SwapEnd or frame-swap event appears. The remaining
blocker is after SpringBoard launch and before the display client becomes
active. No USERDATA or protected partition writes were made.

## 0278 corrected overlay CI retry — 2026-12-03

Commit eb9f04b1e19f081eea56a401b1099c13f57d0145 corrected overlay 0278
against the source recovered from failed CI buildtree 47118433494. The actual
AppleCLCD registration is at SweetFramebuffer.cpp line 251 in that tree;
`setName("disp0")` now precedes that service registration. Exact buildtree
patch dry-run passes. CI 47120779066 used BOARD_PROFILE=dreamlte but failed
before overlay staging/application: fetching the pinned donor dependency hit
HTTP 502 at patch 0020-stage-bearssl.sh. No kernel was produced and nothing
was flashed. Retry will preserve active runs; phone remains on verified 0277.

## 0278 display identity overlay prepared — 2026-12-03

Added committed overlay ed5342f (0278-dreamlte-display-service-identity.patch) to publish the AppleCLCD service as registry name `disp0` before `registerService()`. This matches the ADT display child and the hakios/IOMobileFramebuffer discovery identity. Host profile staging and patch SHA equality pass; loader build and USB control checks pass. XNU CI and BOOT-only hardware validation remain pending. No USERDATA or protected partition writes were made.

# DREAMLTE / Galaxy S8 SM-G950F — active handoff

## 0277 exact CI running; working0275 fallback restored — 2026-12-03

Committed remount-based repair as1d93eef47e88f3cea05b09aadd688225f7c64012,
pushed build/dreamlte-bringup. Exact CI47074578667 confirmed Build/in_progress.
Private prepare-ci0277.py/session70603/PID38569 live; log
fs0264-build/prepare-ci0277.log. Polls only this run/commit and verifies
artifacts/BOOT before prepared-boot.json. Guarded heimdall-display0277.py
prepared, not run. Preserve this CI; do not restart due to observation expiry.

0276 diagnostic follower PID38278 interrupted after preserving partial log
because mount retries could not reach launchd. Reverified existing0275 BOOT
against saved receipt/hash, then authorized BOOT-only fallback upload100%.
USB returned without replug, controls PASS; HFS mounted iOSRoot and exec
launchd logged. Phone now runs0275, not0276. Private
flash0276-fallback0275.log/session41506 follows600s via console PID38651 to
0276-fallback0275-console.log. Initial seed still skipped as expected;
0277 will seed only after the normal checked writable remount.
No userdata redeployment/dirty-flag bypass/Android restoration occurred.
Next exact0277 verification and hardware test; check all skeleton entries,
backboardd survival, CADisplay and real frames/screen. GUI still unverified.

## 0276 trial exposes dirty-volume restriction; 0277 defers repair — 2026-12-03

CI47070283846 SUCCESS atfdba2fded07cc3c1f8dad7891960d1fc77a28312.
Artifact PASS18 sources/13 symbols/142 diagnostics; kernel SHA256
51e0f2a84839ec1816f8ebb078fa5b2ea72b5cfd25965c367ad52c35eb3deadc.
BOOT18485264B SHA256
8afc14af2d54b990d2e2a20f0ed48067a5ff01eed4365e2678de97e72fbac5d3.
Verified BOOT-only flash100%, USB/control PASS without replug. Private
flash0276-display.log/session10846 and0276-display-follow-console.log.
Measured initial HFS RW opt-in takes effect, then HFS refuses:
"hfs_mounthfsplus: cannot mount dirty non-journaled volumes" (EINVAL22,
outer rootmount errno19). Phone retries mount; no launchd or seed writes.
Do not bypass the dirty-volume check or clear the flag offline.

Prepared0277 removes failed0276 early-RW overlay from active profile and
moves unchanged0275 directory repair from bsd_init into __mac_mount after
mount_common returns success, root vnode, MNT_UPDATE and writable flags.
Mount locks/VMOUNT cleanup already completed there. Helper retains opt-in,
ufsroot0/HFS/ufsrw checks and idempotent missing-directory creation.
This preserves initial read-only boot/fsck and runs after normal RW update.
ARM64 objects for bsd_init/vfs_syscalls compile PASS;0275 helper tests PASS;
actual remount hook384 cases PASS, including failed mounts, other/null
vnodes and flags; zero-fuzz apply/compiled-source/manifest equality PASS.
Manifest now18 sources/14 symbols; new exported seed links the hook.
Removed obsolete early-rootrw test with rejected overlay; git history keeps it.

0275 extended600s capture completed789451B; repeated backboardd nil NSURL
path and SpringBoard FBSDisplayMonitor assertion reproduced. Exact slide
0x12e5c000; private0275-display-springboard-crash-symbols.jsonl.
Plan return to verified0275 while0277 builds; no Android restoration,
USERDATA redeployment, or other partition writes. Goal remains active.

## 0276 exact build running; 0275 early boot complete — 2026-12-03

Committed corrected gate/test/manifest fdba2fded07cc3c1f8dad7891960d1fc77a28312,
pushed build/dreamlte-bringup. CI47070283846 confirmed in_progress/Build.
Private prepare-ci0276.py/session76096/PID36863 confirmed live, polls only
this run+commit then downloads/verifies/packages0276-display. Log
fs0264-build/prepare-ci0276.log; guarded heimdall-display0276.py is prepared
but not run. No replacement for this CI. Artifact preparation makes no
phone writes; verify receipt before authorized BOOT-only test.

Current0275 console now logs Early boot complete at~221s and exec SpringBoard.
Its pre-launchd repair was skipped on read-only mount; this does not test
whether the skeleton resolves backboardd. Session77443 still following600s.
Next0276 trial must observe initial HFS root RW opt-in plus all directory
checks/creates, then sustained backboardd/CADisplay/frames and actual screen.
Goal remains active; visible/sustained iOS UI still unverified.

## 0275 built/flashed; early repair correctly refused read-only mount — 2026-12-03

Exact CI47067114171 SUCCESS at e70c24b6fdec6580a22b9977ae9c978bf25be8cc.
Artifacts PASS17 actual sources/13 linked symbols/141 diagnostics; kernel
SHA25645f1cf851a08371e23dd82a13e0c289559a7a08a35ac20e1e4fc69227794882c.
BOOT18485264B SHA256
36c371267a22f2fb7b1b449c7ebc90dedde3e1f1090f16f323f1fe22ae512be0.
BOOT verifier PASS; authorized BOOT-only upload100%, reboot and USB without
replug/control transfers PASS ataddress39. Current phone runs0275-display;
private flash0275-display.log/session77443 follows600s to
0275-display-follow-console.log (429922B latest, boot through usermanagerd).
No container repair writes: "refused unexpected or read-only root" logged.
No GUI claim. Preserve this capture until complete or next verified trial.

Source explains refusal: initial vfs_mountroot clears MNT_RDONLY for
rootrw=1 only under ARM64_BOARD_CONFIG_SWEET; S8 uses A5XELTE config.
0274 reached writable root later through userspace mount phases. Thus the
pre-launchd0275 hook ran too early for the existing rootrw handling.

Prepared0276 separately enables initial writable HFS only with all exact
opts rootrw=1, ufsrw=1, dreamlte_containers=1 plus rootdevice=ufsroot0 and
HFS candidate. Existing driver verifies exact USERDATA geometry/signature
and guards each write. Default and other boards unchanged. No fake Sandbox
RPC outputs, no container path bypass, no root redeployment. ARM64 object
compile PASS; actual new gate harness864 cases PASS;0275 helper tests PASS;
zero-fuzz patch apply/compiled-source/manifest equality PASS (now18 sources).
Next build0276, verify artifacts and BOOT, then same scoped hardware trial.

Offline source-image UI prerequisite inventory also finds no migration,
SpringBoard or purplebuddy prefs and retains CommCenter launchd jobs.
Private0275-offline-ui-prerequisites.json. Potential later blockers only;
do not apply wholesale donor tuning before observing the current repair.

## 0274 full capture complete; 0275 verified wait — 2026-12-03

Previous turn was a verified wait on exact CI47067114171 and preparation
PID35513. Rechecked both live this turn: CI Build still in_progress at
same e70c24b, preparation elapsed06:29. No replacement run or phone write.
Guarded private heimdall-display0275.py prepared and Python syntax checked;
it requires the exact verified receipt/hash before BOOT-only upload.

0274 extended1200s follower completed normally1181195B; PID34292 is now
absent as expected. Output0274-display-extended.log confirms completion.
Repeated backboardd nil NSURL path exceptions persist through capture end;
no observed framebuffer swap establishes GUI. USB controls PASS ataddress37.
Read-only Mach-O signature inspection of source-image backboardd confirms
XML entitlement com.apple.security.system-container=true. This proves the
source blob contains the entitlement, not that runtime entitlement IPC works.
containermanagerd has its container-manager/proxy/repair entitlements too.
Private0275-container-entitlements.jsonl retains extracted evidence.
Continue exact CI/preparation handle, then0275 hardware trial. Goal active.

## 0275 exact CI running — 2026-12-03

Committed repair/test/manifest as e70c24b6fdec6580a22b9977ae9c978bf25be8cc,
pushed build/dreamlte-bringup. Exact CI47067114171 now in_progress, Build
step active, job144116865437. No replacement build dispatched.
Private prepare-ci0275.py (exec session75608, PID35513 confirmed live)
polls only that commit/run, downloads/verifies exact artifacts and packages
0275-display with dreamlte_containers=1 using unchanged0274 display ADT and
loader. Writes prepared-boot.json only after verification; performs no flash.
Log research/dreamlte/fs0264-build/prepare-ci0275.log. Revalidate this handle
and exact run next; then verify BOOT and perform authorized BOOT-only trial.
0274 remains running on phone. Do not equate prepared repair/CI with UI success.

## 0275 container skeleton repair prepared — 2026-12-03

Previous status turn recorded new crash evidence (progress). Current USB
control transfers PASS at address37; existing console follower PID34292
was confirmed live at10:12 elapsed. No reboot or phone write this turn.
Read-only catalog inspection of the deployed source image confirms all
/private/var/containers paths absent. Live0274 logs likewise show ENOENT
for Data/System and Shared/SystemGroup even after daemon setup attempts.
Donor scripts independently provision this skeleton, but no donor tuning
was applied wholesale.

Decoded libsandbox user-state RPCs: op0xf is
sandbox_user_state_item_buffer_send (buffer+length inputs); op0x10 is
sb_inspect_subsystem (buffer/capacity plus output-size pointer). They are
not mkdir calls; their role in this crash remains unproven. Preserve their
unsupported behavior instead of inventing output or returning fake success.
Private inspect-container0274.py/disassembly retain matching-cache evidence.

Prepared0275 opt-in dreamlte_containers=1 kernel VFS provisioning before
launchd: checks /private and /private/var then creates only seven missing
container skeleton directories (root:wheel0755). Existing contents/metadata
preserved; stop on failure, non-directory/symlink or foreign mount. Requires
writable HFS root named ufsroot0 and ufsrw=1; existing exact-geometry UFS
write gates remain. Default does nothing. No root image redeployment.

Actual helper host harness PASS for provisioning, preservation, type/mount
refusals, lookup/authorization/create failures, vnode cleanup, stop-on-error
and boot gates. Local ARM64 syntax/object compile PASS with gnu11; object
references real namei/vn_authorize_mkdir/vn_mkdir. Plain patch apply with
zero fuzz equals compiled source and updated manifest. Build/runtime still
pending; no claim this repairs backboardd or provides visible UI yet.

## 0274 build complete; repeated UI crashes isolated — 2026-12-03

Rechecked exact CI47055497154: completed/success at
41d47925afe96a1537b05c9ff7a9f5ef0ce8ecaf. No0275 build started.
0274 passed both root mount phases and logged Early boot complete; root
read/write works. Visible/sustained UI is still unverified.

Later private0274-display-extended-console.log supersedes the earlier
no-crash observation: backboardd repeatedly throws NSInvalidArgumentException
because NSURL initFileURLWithPath receives nil (latest observed pid287).
Matching-cache analysis resolves the caller to BaseBoard's
BSSystemContainerForCurrentProcessPathProvider libraryPath/cachesPath;
BSSystemSharedResourcesDirectoryForCurrentProcess reaches
container_system_path_for_identifier and yields no usable path.
SpringBoard repeatedly traps in FBSDisplayMonitor initialization; matching
cache disassembly shows the assertion "failed to find the main CADisplay".
The relationship between the two failures remains a hypothesis.

Next investigate the system-container path failure and containermanager
errors. Sandbox syscall381 operations0xf/0x10 return ENOPOLICY in this boot;
their causal role and required output protocol are not yet established.
Do not blindly return success or bypass the display assertion. No kernel,
filesystem or phone write made during this status check. Preserve the
current boot and capture; no repair for these crashes has been built yet.

## 0274 extended samples prove UI-daemon progress — 2026-12-03

Fresh exact-kernel/cache symbolication of active extended capture:
- SpringBoard first user stack is libobjc load_categories_nolock/load_images
  called by dyld ObjC initialization; kernel stack shared_region_pager_data_request
  /vm_fault_page/lck_rw_sleep. Second sample moved to UIKitCore
  __GLOBAL__sub_I__UIUpdateSequence.mm in dyld initializers, vm_fault wait.
- backboardd moved from one thread waiting on UFS mutex to two threads;
  main stack now libobjc realizeClassWithoutSwift, AttentionAwareness factory,
  CFPlugIn/IOHIDSessionCreate, BKHIDSystem init. Kernel vm_fault wait;
  second thread workq_unpark_continue. Thus no established fixed deadlock.
- CPU times increased between samples; daemon syscall/exec logs continue.
  Cache resolver checked matching symbols UUID and captured slide0xc11c000.
Private0274-display-{springboard-symbols,second-symbols}.jsonl and
0274-display-kernel-waits.txt retain results. Nearest symbols are diagnostic
approximations, not proof of exact containing functions for every frame.

Extended capture grew from455195 to>556KB. A mediaserverd SIGSEGV was logged
(reason namespace2/code0xb); no SpringBoard/backboardd crash or framebuffer
swap observed yet. USB controls still PASS ataddress37. Host follow process
34292 verified live;1200s capture continues. No boot/kernel/storage changes
made during this observation. GUI/sustained UI operation still unverified;
user screen question remains pending. More paging resources is only a
hypothesis: live DT upper bank is2GiB, but current loader deliberately caps
managed window at512MiB; do not silently enlarge ADT beyond loader bounds.

## 0274 display normal boot completed; GUI still unverified — 2026-12-03

600s follow finished normally455195B; USB controls PASS at address37 after
capture. Live phone remains0274-display. Normal boot again logged Early
boot complete at~221s; exec SpringBoard[27], later exec backboardd[57] and
many system daemons. AppleCLCD attached1440x2960/stride5760/PA0xcc000000.
No framebuffer swap or backboard display-on line in this capture; no
screen observation from user yet (async question pending). No panic line
or logged selected daemon crash. Do not equate exec/attachment with GUI.

Sampler begin0/1 observed. First backboardd sample has one thread waiting;
kernel backtrace symbolized against exact0274 kernel:
machine_switch_context -> thread_invoke -> thread_block_reason ->
lck_mtx_lock_contended -> dreamlte_ufs_strategy -> spec_strategy ->
buf_strategy -> VNOP_STRATEGY -> cluster_io -> cluster_pagein_ext.
This shows contention for the single UFS bounce-buffer mutex during paging,
not proof of deadlock. Other daemon exec/syscall logs continued afterward.
No storage timeout/error after initial expected unit attention was observed.
Private0274-display-extended-console.log now follows another1200s via
host process tools/dreamlte-usb-console.py; log0274-display-extended.log.
Revalidate that actual process/session before treating it as live. Next
compare growth/samples and actual screen observation; preserve running boot.

## 0274 display service attached; userspace capture running — 2026-12-03

Prior root-rw capture completed450592B and late snapshot was identical;
USB controls remained PASS. Same verified0274 kernel reused. Private
prepare-display0274.py adds disp0 via add_display(saved0274 ADT), preserves
/product bytes and UFS node through serialization. Removes -s, adds
 a5fb_perf=0 dreamlte_sample=1 dreamltecrash_log=1; other root/write/init args
unchanged. BOOT metadata/ramdisk/DTBH/payload/USB/fit verification PASS.
Display image18485264B SHA256
70e1303e6319a5abcc40958b59b8e138ef6d93652bc6b8db677491766d09b83d.
Software Download transition PASS; BOOT-only upload100%, reboot, USB without
replug and control checks PASS. Phone now runs0274-display normal boot.

Live private0274-display-follow-console.log confirms AppleCLCD1440x2960,
stride5760 at0xcc000000, default surface1, presented1440x2960;30Hz timer,
performance logs off. DREAMLTE SAMPLE start0. HFS mounted iOSRoot.
Service matching is verified; visible scanout/frame swaps are not yet.
Private heimdall-display0274.py/flash0274-display.log session84606 follows
console600s, now live. Wait for boot completion, SpringBoard/backboardd,
surface creation/swaps and process samples, then ask for actual screen
observation. No new kernel compile needed for this device-tree trial.
Goal remains active: full visible/sustained iOS operation not established.

## 0274 early iOS boot complete; SpringBoard executed — 2026-12-03

Exact CI47055497154 SUCCESS at41d47925afe96a1537b05c9ff7a9f5ef0ce8ecaf.
Artifact PASS17 sources,13 symbols,138 diagnostics. Kernel SHA256
16b08464782cf9f6443086b3874dcac60fe76877c3f2749ac665ac729086d67c.
Read-only probe18485264B SHA256
1531ac5243fdfb3689244ad8edbd5895abf8382d92c105fea534bb7abbf009d4.
BOOT-only upload100%, USB without replug, controls/416918B console PASS;
NOP/fDeviceInit/GPT exact USERDATA bounds/HFSX/probe done0 all PASS.

Gated writable-root package18485264B SHA256
3e1480286a26773577c6e81c5e09a19a2cfa1d0caa8380ec93608c5ea4dbf797.
Exact artifact and BOOT checks PASS. BOOT-only upload100%, USB without replug,
controls PASS. Root uses mode7, ufswait=1 ufsrw=1 rootrw=1 and iOS ignition/
cache/watchdog args; retains -s -v. Driver verified HFSX and enabled guarded
USERDATA FUA writes/flush. iOSRoot mounted read-write. Both mount phases
passed; seputil/keybag/usermanagerd and remaining boot tasks ran. All user
corecrypto FIPS tests passed. launchd_cache_loader sent unsecure cache;
at uptime~221s launchd logged `Early boot complete. Continuing system boot.`
Then kernel logged exec SpringBoard. This is the first S8 early-system-boot
milestone, beyond the prior mount[3] EROFS panic. Existing USERDATA is now a
live writable iOS filesystem; its original deployment SHA no longer denotes
current contents. No repartitioning/other partition writes were requested.

Private fs0264-build/0274-root-rw-follow-console.log is actively capturing
via session99610/heimdall-root0274.py (300s follow, started after USB return).
Phone currently runs0274 writable root. USB controls still pass after both
mount phases. No visible iOS UI or sustained SpringBoard operation proven;
current ADT omits disp0. Next inspect final capture/runtime and prepare
optional add_display tree for a BOOT-only display-service trial. Preserve
live filesystem and partition backups. Do not call full goal achieved yet.

## Exact mount panic supplied and symbolized — 2026-12-03

User supplied exact screen text:
`panic(cpu 0 caller 0xfffffff007ae52b0): mount[3] exited -- no exit reason available -- (signal 3, exit status 1)`.
llvm-addr2line against exact0273 kernel resolves caller to
proc_prepareexit.cold.2 (no line information). Source kern_exit.c critical
exit path formats this message; signal.h defines3=SIGQUIT. Therefore this
is a critical mount-process exit panic, not proof of a kernel page fault or
UFS transport exception. The exit-status field is printed alongside signal
bits; do not treat it alone as a normal-exit diagnosis or infer signal sender.
Independent captured retry console proves mount_hfs EROFS and mount / failed1
before capture stopped. Writable USERDATA support remains the evidence-based
next trial; no change to that plan from this supplied panic.
Exact CI47055497154 at41d47925afe96a1537b05c9ff7a9f5ef0ce8ecaf remains live
in Build. Fresh USB enumeration has neither XNU nor Download device; physical
Download-mode recovery request remains pending. No new device writes.

## 0273 mount failure captured; 0274 guarded writes prepared — 2026-12-03

User confirmed screen panic mount[3] exited and physically rebooted into
Download04e8:685d. Verified root-wait0273 package; BOOT-only upload100%, USB
without replug; continuous private0273-root-wait-follow-console.log retained
424330B before three USB timeouts. fsck ran and reported skipping OS
container; mount-phase-1 executed mount then mount_hfs. Exact final output:
GetMasterBlock: Error16 opening /dev/ufsroot0; mount_hfs error on mount();
mount_hfs: Read-only file system; mount: / failed with1.
Thus the concrete next blocker is the intentionally read-only block device,
not an established scheduler stall. Initial root mount and launchd still
pass; no full early-boot/GUI success. Phone on root-wait0273, USB unresponsive.
User's recovery resolved prior blocked condition; new runtime evidence obtained.

0274 preserves mode7 initialization and default read-only. Explicit ufsrw=1
requires mode7, exact USERDATA LUN0/bounds and HFSX header before enabling
writes. WRITE10 requires exact length/direction/reserved fields, FUA bit8,
ready/writable state and exact measured partition range, rechecked inside
transport as well as write helper. Writes outside USERDATA rejected; no
GPT/BOOT/other partition path. Exact no-data SYNCHRONIZE CACHE10 allowed
only in verified writable state. Partial4K writes use existing read/merge.
Timeout permanently disables further DMA. Actual-C model covers1..256-block
writes, last valid block, under/overflow/empty/oversize ranges, wrong LUN,
read-only/not-ready/wrong geometry, malformed CDB and timeout lockout.
ARM64 compile PASS. This prepares writable runtime needed by mount; no0274
hardware trial, no new USERDATA writes. Keep rootrw=1/ufsrw=1 opt-in for the
later runtime trial; read probe must still use default read-only first.

Build41d47925afe96a1537b05c9ff7a9f5ef0ce8ecaf pushed; exact
CI47055497154 is live. Private prepare-ci0274.py pins run/SHA, packages
read-only mode7 probe after success and artifact verification, never flashes.
prepare-root0274.py gates on0274 GPT/HFSX/default-read-only probe success,
then packages explicit ufsrw=1 rootrw=1 ufswait=1 root-rw boot. No writable
runtime trial yet. Requested Download-mode restart again because0273 retry
USB/software reboot timed out. Phone not yet recovered in host evidence.

## Awaiting physical S8 recovery — 2026-12-02

Third consecutive goal turn with the same hardware-access blocker: fresh
USB enumeration has neither XNU1209:0001 nor Download04e8:685d. Software
reboot and host USB reset have already failed. No live build/process is
pending; the next same-kernel ufswait=1 BOOT probe is packaged and its SHA256
was rechecked against67aeae242a03459531e476e148a778437ae0a20694f80cb501a0cd511d1f753e.
Offline fsck/helper prerequisites and incremental console capture are ready.
Further meaningful runtime diagnosis needs the user's physical restart into
Download mode. Goal is blocked pending that action, not complete: root
mount and launchd execution passed, full boot/GUI/writable runtime did not.
No additional BOOT or USERDATA write in this continuation.

## 0273 recovery recheck and fsck prerequisites — 2026-12-02

Phone did not enter Download mode. Rechecked controls and reboot capability:
both failed immediately with USB I/O errors. One reversible host USB reset
returned Entity not found; subsequent enumeration has neither XNU1209:0001
nor Download04e8:685d. This did not recover USB; physical Download-mode
restart remains necessary. Do not flash until the real Download device is
present. Existing async user request remains pending; no new BOOT write.

Read local deployed-image source catalog offline: /sbin/fsck(71008B,0555)
and /sbin/mount(91952B,0555) are plain ARM64 subtype0 executable Mach-O2.
/sbin/fsck_hfs and mount_hfs symlinks resolve to executable0755 plain ARM64
subtype0 Mach-O2 targets in /System/Library/Filesystems/hfs.fs (290480B and
72656B). Private root/fsck-prerequisites.json records exact metadata.
This rules out absent helper files or broken helper symlinks in the source
image; it does not identify the runtime stall or establish fsck completion.
Prepared private flash-root-wait0273.py verifies the exact root-wait image
SHA/package, requires04e8:685d, writes BOOT only and immediately follows
console for300s. Not executed. USERDATA unchanged.

## 0273 iOSRoot mounted and launchd running; fsck/USB stall — 2026-12-02

Gated read-only root-smoke package18485264B SHA256
4910ff3efe1de8fbbd53608cfa2796ff4832e4df8436d55d19d6ac0a2b374d5e;
exact0273 CI artifact and BOOT metadata/payload/USB/fit checks PASS.
BOOT-only upload100%, reboot, USB without replug and initial controls PASS.
Private fs0264-build/0273-root-smoke-console.log420213B and later
0273-root-smoke-later-console.log421935B confirm:
- HFS mounted iOSRoot on b(1,0); devfs and bsd_init completed.
- /sbin/launchd executed; ignition completed and found the dyld-cache directory.
- Shared-region warnings were followed by further launchd execution, so are
  not established as fatal. Darwin Bootstrapper7.0.0 entered ondemand mode.
- launchd started the fsck boot task and kernel logged exec fsck.

After that snapshot, standard USB controls, retained-console reads and a15s
header read timed out; software Download reboot also timed out. Device
remains enumerated1209:0001 but that alone does not prove it is running.
No early-boot completion, SpringBoard, GUI or durable writable runtime yet.
Media writes remain disabled; root smoke did not modify USERDATA.
Asked user to force restart into Download mode (Power/VolumeDown, then
Power/Bixby/VolumeDown, confirm VolumeUp). Await actual04e8:685d, no flash yet.

Prepared same-kernel root-wait retry: only new boot arg ufswait=1 enables
existing sleepable runtime UFS command waits. This tests a scheduling
hypothesis; the cause of the stall is not proven. Package SHA256
67aeae242a03459531e476e148a778437ae0a20694f80cb501a0cd511d1f753e;
private prepare-root-wait0273.py and prepare-root-wait0273.log. BOOT verifier
PASS. tools/dreamlte-usb-console.py --follow-seconds now appends new console
bytes every250ms and retains partial output on later USB errors. Syntax and
mock transport stall/preserved bytes check PASS. Next flash this BOOT only
from Download mode and immediately follow console to capture final output.

## 0273 first successful S8 disk reads — 2026-12-02

Exact CI46933740225 SUCCESS at ba003dc09280147e46717d0f25fdd2a8cb9f9465.
Artifact PASS17 sources,13 symbols,136 diagnostics. Kernel SHA256
4f2e5d8f5ad663c2c3db657d3978bb00336703b27c8073403c36d54d2f974cb7.
Probe18485264B SHA256
456aab5288cf2127969d860146f977d6efd1a617ea0fb5a6f901b92c88e663f0.
BOOT package/mode7/stock metadata/USB opt-in PASS. BOOT-only upload100%,
reboot, USB without replug, control transfers and418018-byte console PASS.
Private fs0264-build/0273-probe-console.log. Phone currently runs0273 probe.

Local connection verified; device NOP0, fDeviceInit SET0 and cleared after
one poll. LU0 first TUR unit attention06/29/00, then success. GPT reads found
USERDATA at exact first block0x141f80 and55844MiB; volume HFSX4858/version5.
Probe done(0). This is the first verified XNU disk-read milestone on the S8.
No root mount or userspace execution yet. Media writes remain disabled;
USERDATA unchanged. Next: gated prepare-root0273.py, BOOT-only read-only
root smoke with rd=ufsroot0, iOS execution/cache/watchdog args and -s -v.

## 0273 device-management initialization prepared — 2026-12-02

Samsung ufshcd_verify_dev_init/complete_dev_init sends NOP then SET_FLAG
fDeviceInit and bounded READ_FLAG polling before SCSI. Existing driver
skipped this handshake. Overlay0273 adds explicit dreamlteufs=7, retaining
startup/local connection but replacing mode6 W-LUN ACTIVE with management
initialization then existing LU0 TUR/GPT/HFS reads. Management UTRD type2,
slot0 nexus clear, LUN0/tag0; only NOP and READ/SET_FLAG IDN1 are allowed.
No descriptor/media writes. Responses validate OCS/type/tag/result and
query echo; command timeout permanently locks out further DMA. Flag polling
has a1.5s deadline and1500-iteration cap (an individual command can consume
its bounded5s timeout). Modes2..6 unchanged; routine USB stays quiet.
Actual-C model checks exact wire bytes/type/nexus, command order, response
faults, busy/opt-in/opcode refusal, stuck flag, timeout lockout and return
to SCSI nexus. Prior tests remain. ARM64 compile, incremental patch/source
equality and profile staging PASS. No0273 hardware result or root mount yet.

Build commit ba003dc09280147e46717d0f25fdd2a8cb9f9465 pushed. Exact
CI46933740225 is live in dependency setup; monitor same run, no duplicate.
Private prepare-ci0273.py pins that SHA/run and packages dreamlteufs=7
only after success and artifact verification; no automatic flash. Root-smoke
packager remains gated on successful GPT/HFSX probe. Phone stays0272.

## 0272 hardware result and USB logging confirmation — 2026-12-02

Routine SWEET USB and DREAMLTE USB/MUIC/CMU/PREREQ logging remains disabled
by overlays0265/0267 and is included automatically in subsequent S8 builds.
Confirmed in the417333-byte private fs0264-build/0272-probe-console.log:
zero occurrences of these prefixes;53 UFS messages remain. Explicit USB
failures/timeouts and failure register dumps remain enabled. Actual USB
source SHA256 matches the CI source manifest.

Exact CI46932178760 SUCCESS at ee04f44d8d5510156f891b7bdd35a9c26f200eb7;
artifact verification PASS17 sources,13 symbols,131 diagnostics. Kernel SHA256
89cc3f53c2aa4448f4b9279c79155792479c57479ca7c576af2cceba36fd65b4.
BOOT-only upload completed; USB controls and retained console retrieval
passed without replug. Phone now runs0272 probe. Local CPort connection
verified, but device W-LUN0xd0 TUR and all three ACTIVE attempts returned
sense05/25/00 (logical unit not supported), after initial06/29/00 unit
attention. Probe ended EIO(5); no successful disk read or root mount.
USERDATA unchanged. Next storage investigation: Samsung device-management
NOP and fDeviceInit ordering before another hardware trial; no0273 prepared.

## 0271 CPort connected, real NOT READY response; 0272 device ACTIVE — 2026-12-02

CI46929154218 SUCCESS at41ac1127953fb9014bab69c183fb699614f934b3.
Artifact PASS17 sources,13 symbols,129 diagnostics. Kernel SHA256
276ae37c3bcae36cf359c23864f90cb2918c941e3d844f364617ddcecd6c5893.
Probe18485264B SHA256
4949148f6da0ae2cf5bb7527e39fcf8899986f2580a2ea08dc596150857addec.
BOOT package/mode5/stock metadata/USB opt-in PASS. BOOT-only upload100%,
reboot, USB without replug, live controls and416888-byte console PASS.
Private fs0264-build/0271-probe-console.log. Phone currently runs0271 probe.

All8 local DME SETs returned0; readback ID0/valid1/CPortCONNECTED1/peerID1/
peerCPort0/TC0/flags6 PASS. TUR now completes with response UPIU21/status2,
OCS7/response1. First sense UNIT ATTENTION06/29/00; next two NOT READY02/04/02
(initializing command required). No command timeout. This proves real
transport response after connection setup, not successful disk reads.
No root mount; USERDATA unchanged.

Prepared0272 opt-in dreamlteufs=6 retains startup/connection and sends device
W-LUN0xd0 TUR then exact START STOP UNIT ACTIVE CDB1b0000001000, following
Samsung ufshcd_set_dev_pwr_mode and matching donor NOT READY evidence.
Only this no-data command is newly allowed, only on W-LUN with mode6;
media writes remain forbidden. Bounded3 attempts, timeout lockout preserved,
LUN0 restored on all completion paths. Then existing LU0 TUR/GPT/HFS reads.
Model covers success, error/retry, timeout/no further commands, LUN restore,
wrong LUN/mode/length/data/direction and each altered CDB byte; prior tests
remain. ARM64 compile and incremental source equality PASS. Commitee04f44
pushed; exact CI46932178760 dispatched atee04f44d8d5510156f891b7bdd35a9c26f200eb7.
Monitor same run, no duplicate. Private prepare-ci0272.py verifies/packages
mode6 only after SUCCESS; no auto-flash. No0272 BOOT write yet.

## 0270 local CPort idle; 0271 guarded connection setup — 2026-12-02

Exact CI46926370030 SUCCESS at3939124cacfe1b3f07238855894865ddbb3f4fd3.
Artifact PASS17 sources,13 symbols,125 diagnostics. Kernel SHA256
6e357e36ce55c4b4fedf97882531c6c490434f67ccb6a7642bb905c80cd49484.
Probe18485264B SHA256
a4d1d0de893bff04af7c9833f79a4f6cb5619abfb4192fa948f66554e96e276b.
Package/embedded mode4/stock metadata/USB opt-in PASS. BOOT-only upload100%,
reboot, no-replug USB controls and415414-byte console retrieval PASS.
Private fs0264-build/0270-probe-console.log. Phone currently runs0270.

Link startup CNF0/HCSf after14 polls; all10 DME GET result0. Local N_DEVICEID
3000=0, VALID3001=0, T_CONNECTIONSTATE4020=0, PEERDEVICE4021=0, PEERCPORT4022=0,
TC4023=0, FLAGS4025=6; PA_PWRMODE1571=55, TX/RX connected lanes=2/2.
This measures an invalid local device ID and idle CPort despite completed
link startup. TUR with corrected tag0 still times out; transport80000000,
UniPro ERR90000, no response/reads/root mount. USERDATA unchanged.

Prepared0271 explicit dreamlteufs=5 local connection trial. Samsung pinned
establish_connt sequence gives local ID0/valid1, peer ID1/CPort0, flags6/TC0,
then CONNECTED1. Samsung normally skips this function at hw-rev4, so this
is an evidence-driven trial for the measured idle handoff, not a claim that
normal S8 Linux needs the old sequence. Exact measured idle preflight or
already-correct target required. Only seven local attributes/fixed values
allowed; no peer/PHY/clock/protector/reset or media-write commands added.
Every SET must complete successfully; all target values read back before
DMA. Any unknown state, timeout, command error or mismatch aborts. Existing
modes2/3/4 remain. Actual-C model exercises all8 SET failure/timeout positions,
already-connected skip, seven unknown-value refusals, ignored writes/readback,
attribute/value allowlist and prior transport/read-only/GPT constraints.
ARM64 compile and incremental patch/source equality PASS. Commit41ac112
pushed; exact CI46929154218 dispatched at41ac1127953fb9014bab69c183fb699614f934b3.
Monitor same run; private prepare-ci0271.py verifies/packages mode5, never
flashes automatically. No0271 BOOT write yet.
Continuation: same0271 CI verified live. Minimal saved ADT has no disp0;
prepared optional mkadt_dreamlte --display/add_display(root) for later iOS
userspace trials. Matches built-in AppleCLCD via samsung,a5xelte-display,
canvas1440x2960; board header selects S8 framebuffercc000000/stride5760.
Default and current storage-probe trees unchanged. Saved product properties
preserved; option combinations/duplicate refusal checked. Userspace scanout
is unverified; no DECON/DSIM/GPU configuration added.

## 0269 link startup completes, TUR transport timeout; 0270 tag/MIB trial — 2026-12-02

CI46922653563 SUCCESS atf4a14779c7bc1dbbae748c9c90494cea9898c2e4.
Artifact PASS17 sources,13 symbols,124 diagnostics. Kernel SHA256
1181d7fef4db327c724f9366e9fefdc1c5e79f84dbfe20224b3eca27bf42747e.
Probe18485264B SHA256
f4b10c528c1ce2e7d8d799e3c79db74730add67644b4116500a27a6222aff649;
package/embedded mode4/USB opt-in/stock metadata PASS. BOOT-only Heimdall
upload100%, reboot, no-replug USB controls/console PASS.414694-byte retained
fs0264-build/0269-probe-console.log. Phone currently runs0269 probe.

DME_LINKSTARTUP direct CNF0, HCSf, IS404 after14 polls. PHY-adapter error
80000010 recurred; FSM1717. Subsequent TUR timed out, OCSf/no response,
transport layer80000000 and UniPro error00090000. No successful SCSI read or
root mount. Link-command completion does not establish transport operation.

Samsung ufshcd_queuecommand sets lrbp->task_tag=tag (hardware slot). Our
single slot0 path incorrectly incremented the tag. Prepared0270 fixes tag0;
model explicitly asserts both command and expected-response tag0. Also adds
10 bounded local DME_GET queries after startup: device ID/valid, CPort state,
peer IDs, traffic class/flags, PA power mode and connected lane counts.
No SET/peer query or configuration write. UIC timeout aborts before DMA;
unsupported attributes are logged and remaining queries continue. Ordinary
GET uses ARG2/ARG3 as Samsung does; direct CNF quirks apply to startup/H8.
Models test stale completion, GET timeout/result errors and prior transport,
read-only, startup and GPT constraints. ARM64 compile and patch/source
identity PASS. Commit3939124 pushed; exact CI46926370030 dispatched at
3939124cacfe1b3f07238855894865ddbb3f4fd3. Monitor same run, no duplicate.
Private prepare-ci0270.py will verify/package mode4; no auto-flash.
No0270 flash yet. USERDATA unchanged.
Continuation offline image catalog checks PASS: /dev exists root:wheel0555,
/var -> private/var, /tmp -> private/var/tmp with target01777; launchd/dyld/
SpringBoard are root:wheel0755 plain arm64 with expected Mach-O types2/7/2.
Private receipt root/root-smoke-prerequisites.json. This is image-layout
evidence only, not new device readback/runtime proof. Same0270 CI is live.

## 0268 Hibern8 exit rejected; 0269 explicit link startup prepared — 2026-12-02

Exact CI46918551654 SUCCESS at3f514bb7a3604fd70dc22f8c873cfb51cb363108.
Artifact verifier PASS17 sources,13 symbols,123 diagnostics. Kernel SHA256
e7e1edaa5486200b9d3a032159374c13a4354e90626f1bdc93c57311115d26c3.
0268 probe18485264 bytes SHA256
86865b0c16669c295195ac364ef4ca0294a93dc5182d8db321f39e96bf3845d0;
package/actual cmdline dreamlteufs=3/USB opt-in/stock metadata PASS.
Heimdall BOOT-only upload100%, reboot, USB without replug, controls and
414213-byte retained console PASS. Phone currently runs0268 probe.
Trace fs0264-build/0268-probe-console.log:
Inherited PA=80000010, DL/N/T/DME0; HOLD0 CLKSTOP0 FORCEde0 FSM0 ACG1.
UniPro FSM1717 FLAGS1 LINK0 ERR10 EXIT0/0. HCE enable1/HCSf.
Hibern8 exit IS400 ARG2=0 CNF1 IND0 after100 polls; no asynchronous bit5.
After-exit errors0, UniPro FSM0808 FLAGS0 LINK0 ERR0 EXIT1/0.
Probe errno60. No DMA command submitted; no disk read or root mount.
Direct-result checking prevented treating the zero ARG2 as success.

Samsung ufshcd_link_startup explicitly issues DME_LINKSTARTUP after host
enable, without using DP as a reason to skip it. Prepared0269 opt-in
`dreamlteufs=4` enables host then requests exactly one bounded LINKSTARTUP,
with idle queues, UIC-ready, inherited clocks running, direct hw-rev4 CNF7854,
completion and device-present checks. Modes2/3 remain. No reset, PHY/clock/
protector writes, media writes or automatic retry/reset path added. Removed
duplicate inline link-startup code in favor of the shared checked helper;
post-enable absent-DP path uses the same helper, mode4 never repeats it.
Actual-C model covers HCE0/1, stale DP, missing completion/stale flag, direct
error, absent device, stopped clock, busy queue/missing mapping and exactly
one startup; prior read-only/timeout/GPT checks remain. ARM64 compile PASS,
plain patch/source equality PASS. Commitf4a1477 pushed; exact CI46922653563
atf4a14779c7bc1dbbae748c9c90494cea9898c2e4 verified in progress.
Monitor same run, no duplicate; private prepare-ci0269.py packages mode4
only after SUCCESS and artifact verification. No0269 flash yet.

## 0267 quiet USB verified; UFS link error; 0268 wake trial prepared — 2026-12-02

Exact CI46912242763 SUCCESS at6e6871c9b11c4c071c67db6593ae550da280e11a.
Artifact verifier PASS17 sources,13 symbols,118 diagnostics. Kernel SHA256
878f42ab156fdb2b5023d427b0792eb1d82ecc85a069b7f7351f86c4bf8879b6.
Probe18485264 bytes SHA256
8906cb624c9a9c94294b5499dade4701720e3721cb39072fec263906c938f50c;
stock metadata/ramdisk/DTBH, payload/loader, USB opt-in and40MiB fit PASS.
XNU reboot endpoint entered Download; Heimdall uploaded BOOT only to100%
and rebooted. USB returned without replug; live controls and retained-console
retrieval PASS.413718-byte trace fs0264-build/0267-probe-console.log contains
no SWEET USB or DREAMLTE USB/MUIC routine messages. UFS diagnostics remain.

UFS still enables HCE1/HCSf, but TUR times out even with corrected SCSI type.
Timeout IS=00000004 (UIC_ERROR), OCS=f, response UPIU/tag=0; no completed
SCSI response or disk read. DBR0 was sampled after the timeout clear write,
so it does not prove hardware completion. Phone currently runs0267 probe.
Do not flash root variant until storage reads pass. USERDATA stays verified.

Prepared0268 records UIC layer errors, vendor clock/hold/FSM state and
UniPro direct results (skipping UniPro reads with APB clocks stopped).
Samsung hw-rev4 has GET_GENERRCODE_DIRECT/GET_UPMCRS_DIRECT quirks: use
UniPro LINKSTARTUP CNF7854 and Hibern8 EXIT CNF7874/IND7878, not ARG2/HCS.
Explicit dreamlteufs=3 trial enables HCE then attempts one standard bounded
DME_HIBER_EXIT before DMA, requiring idle host, ready UIC, running inherited
clocks, both command and asynchronous power completion, CNF0/IND1 and no
new UIC_ERROR. This tests a possible sleeping link; S8 Hibern8 is not proven.
No reset, PHY/clock/protector writes or media-write opcodes added. Failure
stops initialization without a doorbell. Mode2 keeps the previous behavior.
Actual-C model covers stale flags, missing completions, bad direct results,
clock/queue/refusal paths and retains descriptor/read-only/GPT checks.
ARM64 object and plain overlay/source equality pass. Commit3f514bb pushed;
exact CI46918551654 at3f514bb7a3604fd70dc22f8c873cfb51cb363108 queued.
Monitor same run; package0268 probe with dreamlteufs=3 only after SUCCESS
and exact artifact verification. No0268 flash yet.
Continuation: same CI verified live in compile step; phone stays0267.
Prepared private prepare-root0268.py for the later read-only root smoke test
with donor iOS execution/cache/watchdog args; it never flashes and must wait
for successful S8 reads. Storage recipe updated. No root mount claimed.

## Routine DREAMLTE USB diagnostics disabled for next build — 2026-12-02

User additionally requested disabling DREAMLTE USB logging now that USB is
working. Prepared0267 USB-local logging filter: routine USB/ATTACH, CMU,
PREREQ and MUIC route/preflight messages are suppressed; explicit failures,
refusals, timeouts and failure-only register dumps remain. Existing0265
SWEET USB routine suppression remains. UFS and other translation-unit logs
are unaffected. USB/MUIC source models pass, filter behavior checked with
actual extracted helper, and real ARM64 USB object compiles. Actual source
hash manifest updated; routine markers removed from required diagnostics.

0266 exact CI46911377574 at61370d14aea706a74161ebe5ff94f2a499df7c68
was dispatched immediately before this request. Supersede with combined0267
build after recording its status; no0266 BOOT write. Current phone remains
on0265 probe with working USB, HCE enabled but TUR timed out. USERDATA image
is fully deployed/verified; XNU disk reads/root mount remain unverified.
Commit6e6871c pushed; superseded0266 CI46911377574 cancellation requested.
Combined0267 exact CI46912242763 dispatched; poll same run, no duplicate.
Continuation audit: live0265 USB controls PASS; actual-C UFS and USB reboot
models PASS. CI46912242763 remains in the compile step. Storage reference
updated with observed0265 timeout and source-backed donor/S8 distinctions.

## 0265 HCE enabled, SCSI timeout; 0266 descriptor correction — 2026-12-02

Exact CI46905083908 SUCCESS at37c013b2dc1650def5c5f33401961f4e9f1d5905.
Artifact verifier PASS17 sources,13 symbols,156 diagnostics; kernel SHA256
7ee7637fcd7cdace2ca2e0b4eb5c0246f6adfcdeb257e617ea2472afac69f518.
0265 probe18485264 bytes SHA256
88b434d2f16debbd499cb7bfd2a21aa5a95262ea0eeb215633f825545e4ae013;
final package/USB opt-in/stock metadata/40MiB fit PASS. XNU reboot endpoint
entered Download; Heimdall BOOT-only upload100% and reboot successful.
USB returned without replug, controls PASS; retained420479-byte console at
fs0264-build/0265-probe-console.log. No routine SWEET USB messages remain.

UFS logs HCE0/HCSf, enables controller successfully toHCE1/HCSf after0 polls.
First TEST UNIT READY times out; command lockout prevents another doorbell,
probe returns errno5 and root waits. No successful disk/GPT read or mount.
Read-only data policy intact. Phone remains on0265 probe with working USB.

Pinned Samsung ufshci.h defines UTP_CMD_TYPE_SCSI=0 and native UFS=1;
ufshcd_prepare_req_desc_hdr places this field at bits31:28. The inherited
S7 donor source incorrectly used1 for the SCSI path. Prepared0266 sets0,
adds explicit model assertion on the actual built descriptor, and retains
the read-only commands, timeout lockout, UFS enable and quiet USB. Timeout
also logs HCE/HCS/IS/doorbell/list state and descriptor/response fields.
This is a source-backed bug fix, not yet proof of the hardware timeout cause.
Local actual-C UFS model passes; ARM64 object compilation passes. Next exact
CI and hardware read evidence are required before attempting the root image.

## 0264 UFS host evidence; 0265 enable and quieter USB prepared — 2026-12-02

Exact corrected CI46899692563 SUCCESS atbdad894e02d81f4b9b6f176978566a82e4bad20a.
Artifact verification PASS17 sources,13 symbols,150 diagnostics; kernel SHA256
84296383653211d6e8aa77c430cf80a00f2141d01754f08293f836d2d66635a5.
Packaged0264 probe/root variants preserve stock S8 metadata/ramdisk/DTBH,
loader/payload/USB opt-in and40MiB fit. Probe18485264 bytes SHA256
3a7308ccc09067e86c7e9652bbe4b41580201956e3aa206ec55fc108c8562e27.
Existing TWRP BOOT-only write to sda7, padded40MiB full-partition readback
SHA256367a5ac473987a79418259bbfa61a2bc4577f3e5084789e5d39049da3781e5d1
PASS. Previous0263 whole BOOT saved privately as fs0264-build/before0264-boot.img
and matched the protected-partition receipt before writing. No other write.

After adb reboot, XNU USB1209:0001 appeared without replug, controls PASS,
retained425101-byte console saved fs0264-build/0264-probe-console.log.
UFS CAP1303ff0f VER00000210 HCE00000000 HCS0000000f DBR0 RSR1;
vendor TXPRDT/RXPRDT0000000c NEXUS0000ffff.0264 refuses HCE0,
logs host-not-ready/probe errno6 and returns to Apple_HFS wait. No SCSI
command was submitted: this trial establishes readable inherited UFS host
state, not GPT/data reads or a root mount. Phone is running0264 probe.

Pinned Samsung hw-rev4 uses ufshcd.c __ufshcd_hba_enable: write HCE1,
wait1ms and poll5ms. Prepared0265 opt-in dreamlteufs=2: require exact
VER210, HCE0, all four HCS ready/present bits and idle transfer/task lists;
then write HCE1 and bounded poll. If HCE init clears device-present, issue
bounded DME_LINKSTARTUP only with UIC-ready. No device reset, PHY, clock or
protector writes added. Model covers HCE success/timeout, conditional link
startup success/timeout/error, UIC refusal and busy/wrong-version rejection.
Read-only command restriction and exact USERDATA bounds remain.

User requested next-build SWEET USB diagnostic suppression.0265 removes
routine S8 setup/event/frame/status chatter through a compile-time no-op,
retaining explicit USB errors and DREAMLTE/UFS diagnostics. Other board
profiles retain routine logs. Source models and ARM64 compile verification
PASS across13 USB/MUIC checks and the extended UFS model; ARM64 objects
compile. Final plain-apply/source equality PASS. Commit37c013b pushed;
exact CI46905083908 at37c013b2dc1650def5c5f33401961f4e9f1d5905 dispatched.
Poll same run without replacement. No0265 BOOT write yet. Phone runs0264
probe with working USB, deployed filesystem verified and all media writes
disabled in XNU. Next: exact artifact verification,0265 probe BOOT trial
with dreamlteufs=2, then rd=ufsroot0 only after successful read evidence.

## Verified iOS filesystem installed on S8 USERDATA — 2026-12-02

Existing TWRP3.7.0_9-0 deployment completed via new S8-specific writer.
All32768MiB passed chunk readback; independent complete on-device SHA256
matches the validated source:
35427cc9d9f40b6383afabf1b0f5370ebc4f85a42d3f079708b6548121dca3e7.
Receipt research/dreamlte/root/twrp-flash-20261202-retry1.json records
complete=true,34359738368 verified bytes, protected_unchanged=true and
gpt_unchanged=true. All23 named partitions other than USERDATA and mounted
CACHE match their pre-write hashes; primary/backup GPT match too. BOOT,
RECOVERY, bootloaders, EFS/CPEFS preserved. No Android restoration.

Read-only HFS parser over ADB independently lists installed/System/Library
and finds/sbin/launchd regular mode0755,541600 bytes. Extracted privately as
root/deployed-launchd, SHA256
12370e5ee35bf28ae479b6c4b4455f4f4693ab803e37c5eb3032537c18cac61c.
This establishes verified filesystem deployment and readback, not an XNU
mount or launchd execution. Current phone remains in TWRP with working0263
BOOT unchanged. Read-only UFS overlay0264 at13256fa is in exact CI46895937040;
await full success and compiled-source verification before a BOOT trial.

CI46895937040 kernel compilation succeeded, but its new host UFS test failed
on macOS's existing __unused macro (Werror redefinition). Guarded the test
macro; local model passes. Also made UFS init single-attempt per boot, so a
failed probe cannot re-zero a possibly device-owned DMA list on root lookup.
Driver ARM64 object revalidated. A new exact CI from the corrected commit is
required;46895937040 is not approved for a BOOT trial.
Corrected exact CI46899692563 dispatched atbdad894e02d81f4b9b6f176978566a82e4bad20a.
Poll this run without replacement; phone stays in existing TWRP on0263 BOOT.

## iOS USERDATA deployment through existing TWRP — 2026-12-02

User explicitly renewed authorization to replace USERDATA with the converted
iOS filesystem, superseding the previous AGENTS.md USERDATA-preservation
line. Existing recovery was entered physically without replacing BOOT or
RECOVERY. Live TWRP3.7.0_9-0 reports dreamlte/Galaxy S8;
`/dev/block/platform/11120000.ufs/by-name/USERDATA` resolves to `/dev/block/sda24`,
58,556,678,144 bytes and unmounted. Logical device blocks4096 bytes, LUN0;
USERDATA sysfs start10550272 and size114368512 in512-byte sectors.
Controller11120000.ufs, Samsung KLUCG4J1ED-B0C1 revision0003, queue depth16.

Source32GiB HFSX image SHA256 revalidated:
35427cc9d9f40b6383afabf1b0f5370ebc4f85a42d3f079708b6548121dca3e7.
Fresh full read-only fsck passes. New `tools/dreamlte-flash-root.py` binds
writes to the verified S8 USERDATA alias/capacity, requires explicit --write,
checks source/uploaded chunk/device chunk hashes, then full device image,
all named protected partitions except mounted CACHE, and primary/backup GPT.
Source verification precedes any data write; receipts stay private.
First attempt stopped before a USERDATA write because recovery BusyBox lacks
stat -c; protected/GPT hashes unchanged. Corrected to wc -c and verified
recovery gzip/hash/dd/fsync tools. Retry is active in
research/dreamlte/root/twrp-flash-20261202-retry1.{log,json}.
No deployment success or XNU mount claimed until verification completes.
The unchanged0263 kernel still has no S8 UFS root provider.

Prepared overlay0264: separate read-only S8 UFS root/probe driver, correct
standard11120000/vendor11121100 banks and fixed uncached low DMA94000000
outside the current upper-bank XNU allocations. Live DT first DRAM bank
80000000..bc800000 and reserved-memory reviewed; no intersection at the
104000-byte DMA range. Driver allows only TUR/READ10, requires idle ready
firmware host and4KiB PRDT setting, permanently refuses commands after a
timeout, and exposes only exact measured USERDATA geometry. Actual C host
model PASS:256 PRDT sizes, rejected data-out/opcodes, completion/tag errors,
timeout lockout, host preflight and malformed/mismatched GPT. ARM64 objects
for driver and IOKit root hook compile with linked public symbols present.
No hardware UFS read or XNU root-mount result yet.
Commit13256fa pushed to build/dreamlte-bringup. Exact full CI46895937040
at13256fa8ef4a4decc55febe678a447575036904d is building; do not dispatch a
duplicate. USERDATA retry has verified all32768MiB chunk-by-chunk and is
now hashing the complete on-device image before protected/GPT comparison.

## 0263 USB without replug verified across four reboots — 2026-12-02

Audit found the original0263 payload omitted `dreamlteusb=2` (and
`startup_debug=1`). The probe defaults disabled and returns before its first
USB diagnostic. Thus the original0263 silent USB, replug failure and media-wait
observations did not exercise the USB or MUIC change. Earlier suggestions of
a route-ordering regression were unproven; no new kernel overlay is needed
to correct this packaging error.

Repackaged the exact verified CI46855883771 kernel with the saved0249 ADT and
the established command line: `debug=0xc serial=3 cpus=1 keepsyms=1
-enable_kprintf_spam -noprogress startup_debug=1 dreamlteusb=2`.
Candidate `shim/out/dreamlte-xnu-0263-enabled.img`,18466832 bytes, SHA256
a8353eaf6cbb6dab773fb42a5638d4bdb9f45f3522998e44f52ac6514acb54e6.
Verified the final image's actual embedded command line, payload, loader,
stock header fields, ramdisk, DTBH, and40MiB partition fit. Re-ran exact CI
artifact verifier: PASS13 sources,11 symbols,145 diagnostics. Direct Heimdall
BOOT-only upload completed100% and rebooted. No other partition specified.

Host sees XNU1209:0001 bus1/address52 without replug; live control transfers
PASS. User independently reports many SWEET USB events without replug.
Retained427659-byte console in `research/dreamlte/0263/enabled-no-replug-console.log`
shows CONTROL1 read00, retry rearm, verified89, route-write PASS, then host
reset and high-speed connect. The125second untouched-cable observation
retained address52 throughout (`enabled-untouched-usb-poll.log`).
All four subsequent normal reboots returned on the same physical port at new
addresses53,54,55,56 without replug. Each passed live descriptor/configuration/
status control transfers and retained console retrieval. Each retained trace
again shows00->89 route verification and high-speed enumeration. Results:
`research/dreamlte/0263/enabled-reboot-validation.log` and
`enabled-reboot-{1,2,3,4}-console.log`. A final live check at address56 passes.
The fourth retained console is426009 bytes. This establishes automatic USB
enumeration and working control/console transfers on the corrected0263 image
for the initial BOOT trial and four normal reboots. No claim is made about
iOS root mounting or an iOS GUI; those are outside this USB goal.

Added `tools/dreamlte-verify-boot.py` and corrected the packaging recipe to
require the USB opt-in in the actual final BOOT image. The verifier passes
the corrected package and rejects the original0263 package for its missing
USB opt-in. The requested no-replug USB goal is verified for these trials.

## 0263 AP USB route selection prepared — 2026-12-02

The retained0262 post-replug console logged MAX77865 CONTROL1=`0x00` through
the guarded GPIO-I2C probe. This routes both USB data pins open. Samsung's
pinned MAX77865 driver selects `COM_USB_AP=0x89` for AP data mode. This is
direct device evidence plus a source-backed route value; it does not yet prove
that applying the route will cause host enumeration.

Overlay0263 keeps the guarded route read at retry entry. After the gadget
rearm, if that read succeeded and the route differs from`0x89`, it writes
only CONTROL1=`0x89` over the same GPIO-I2C pins, restores inherited GPIO
state, reads CONTROL1 back, and logs verification. Failed preflight, transfer,
or verification is reported and does not prevent the USB retry from returning.
The host route model checks all256 route values, transaction sequencing,
NACKs, stuck-bus cleanup, GPIO preservation and write/readback. The actual
retry model also checks route-read ordering and that route writes happen only
after pull-up rearm; failed reads and an already selected AP route skip writes.
The incremental0263 patch exactly reproduces its reviewed C source.

CI USB/MUIC models and supplementary preflight, clock, PIPE, prerequisite and
resource-wake models pass on the0263 source; the console model also passes.
The route model includes write NACK and readback mismatch failures. Exact CI
46855883771 SUCCESS at commit870175ac6cab4c8cccb4f68babff04b931e3fddc.
Artifact verifier PASS:13 sources,11 symbols,145 diagnostics; kernel SHA256
a632e7197c946416ca437908cb63aded3caa9514eb95125d666a81d71d129ab0.
The candidate `dreamlte-xnu-0263.img` preserves the stock S8 header, ramdisk
and DTBH and fits the40MiB BOOT partition; size18466832, SHA256
a1a9dd2e77d92e30d04c4d667d5f0e31e55fd09fb58e3479b91bda31ed0526f9.
Heimdall detected Download mode04e8:685d, read the PIT, uploaded only BOOT
to100%, and rebooted. The untouched-cable observation started11:05:25 UTC
and completed125seconds without XNU1209:0001 or Download04e8:685d; log:
`research/dreamlte/0263/untouched-usb-poll.log`. Automatic enumeration still
fails. Need the visible 0263 console line to determine route-write/readback
status. Do not flash again before collecting that evidence. Protected
partitions were not written.

After the 0263 failed cold attach, the user replugged and saw no USB logging
or host identity. The user then twice reported the same visible lines:
`bsd_init: calling setconf`; `Waiting on IOProviderClass IOMEdia Content
Apple_HFS`; `Failed to write boot picker bringup reason to NVRAM`. This proves
the kernel reaches bsd_init and waits for the unfinished media/root provider,
but gives no USB attach or CONTROL1 route result. The user is force-rebooting;
await the next screen state before another write.

After the force reboot the user reported the same three lines again and then
returned the phone to Download mode; Heimdall detects04e8:685d. No new USB
identity or USB log was obtained after replug. Since `sweet_usb_probe()` runs
before the later `setconf` media wait, this screen does not establish whether
the 0263 route retry ran. Do not reflash unchanged0263; the next BOOT trial
needs an earlier or persistent USB diagnostic change.

## 0262 route-read BOOT trial — 2026-12-02

Exact CI46848168649 SUCCESS at source aac13c9b392bda2d2083215202856b985c6a3af1.
Compiled USB source matches reviewed0262 exactly (SHA256
e6878bdbe0863d806e303085695bf6ace872925fd1a3afdd75b93aaee855de89).
Artifact verifier PASS:13 sources,11 symbols,144 diagnostics; kernel SHA256
ae2ea12e5aa1c94701c4595d7c5e99fb4e8a6efc70d975bc2ba516e30a864611.
Candidate shim/out/dreamlte-xnu-0262.img preserves stock S8 header, ramdisk,
DTBH and fits40MiB; size18466832, SHA256
62c587f72528bb83165e518cbcf3f15f200cb69a35f2817a15fe4c4ac3caa108.
0261 reboot endpoint entered Download; direct Heimdall BOOT-only flash reached
100% and rebooted. No other partition specified.

The cable-untouched observation completed125seconds with neither XNU nor
Download identity. Automatic enumeration still fails. User reported link U3;
the host poll stayed empty. Need one replug to recover 0262 control transfers
and fetch its retained route diagnostic before any additional BOOT write.
The diagnostic reads only MAX77865 CONTROL1 if GPIO/clock preflight permits,
restores GPIO pins and does not alter route. Build/flash success is not USB
success.

## 0261 retained trace: retry succeeds, host reset still required — 2026-12-02

After the user reported the device appeared, host check PASS: XNU1209:0001
bus1/address47; retained console captured to ignored file
`research/dreamlte/2026-12-02-0261-post-replug-console.log` (429513 bytes).
Trace shows initial full-speed reset then U3. The 5-second retry successfully
clears DP, clears LINK forced-valid bits, holds session off, verifies UTMI
wake, power-cycles PHY, restores session, rearms endpoints, and restarts
DWC3. Thereafter it returns to U3 and remains there through several poll
samples. A later host bus reset is followed by high-speed connect and EP0
traffic. Since this trace was retrieved after the user's requested replug,
it does not demonstrate automatic cold enumeration. The corrected0261 code
fixed the0260 stopped-controller regression but did not solve host attach.
The console's MUIC preflight also showed SDA/SCL GPIO states unchanged from
boot; HSI2C control/timing registers read zero. These are not CONTROL1 route
measurements, hence the new guarded read-only probe.

Following the user's charging/data-mode hint, overlay0262 adds a one-shot
read-only MAX77865 CONTROL1 register measurement before the retry. It uses
open-drain GPIO bit-banging on live-DT GPE5-6/7, reads only address0x25
register0x19, logs the route nibble, and restores inherited GPIO state. It
never writes the MUIC route. Host model exercises all256 values, address and
repeated-start sequencing, ACK/NACK, STOP, clock stretching, timeout, stuck
bus cleanup and unrelated-field preservation. All eight prior USB/MUIC
models and the new route model pass; incremental patch matches tested source.
Exact CI/build and hardware measurement are pending. Current phone is running
0261 with control transfers restored after replug; no new flash yet.
Exact CI46848168649 dispatched at source aac13c9b392bda2d2083215202856b985c6a3af1
on build/dreamlte-bringup; currently in progress. Do not dispatch another.
Current USB1209:0001 bus1/address47 works; it can enter Download via XNU's
reboot endpoint if CI and artifact checks pass.

## 0261 verified BOOT-only flash and cold-attach trial — 2026-12-02

Exact CI46843109056 SUCCESS at source8b2965f949fbfd40ff3e72fbaa6bca39fd19934f.
The compiled USB source exactly matches overlay0261; SHA256
 d7a85352827e66c91d7adae179cfe2330d11ce8d6b03791d861cd837ad46388e.
Exact artifact verifier PASS:13 sources,11 symbols,142 diagnostics; kernel
SHA256f18529ef97a11734e6afefbd76312065c09d6053540a217cd276c3da8851bffd.

Candidate `shim/out/dreamlte-xnu-0261.img` retains stock S8 BOOT header,
ramdisk and DTBH, appends the verified payload and fits the40MiB partition.
Size18466832, SHA256
781e29c53ec10e17178f363def2e7e48ba3fbbfd73f4b498d7865c9429503ff2.
Manual Download session was visible04e8:685d bus1/address46. Direct
`heimdall flash --BOOT shim/out/dreamlte-xnu-0261.img` succeeded: PIT read,
BOOT upload100%, reboot. No other partition was specified.

Untouched-cable observation began08:55:46 UTC and is saved to
`research/dreamlte/0261/untouched-usb-poll.log`. The125second untouched-cable poll completed without either XNU1209:0001 or
Samsung Download04e8:685d; automatic enumeration failed again. User observed
`DREAMLTE USB ATTACH: type=3 link=3 info=0003` (U3), consistent with no host
reset/connect before the test ended. The console remains on screen but cannot
be fetched until USB recovers; request the full last attach poll line after
this failed trial. Do not flash again before obtaining diagnostic state.

## 0260 screen evidence and 0261 wake ordering fix — 2026-12-02

User transcribed: `DREAMLTE USB ATTACH: poll t=43416234303 event=00000000
DSTS=00120000 DCTL=00000000 DCFG=00000000 UTMI=00000463 LINK=00000180`.
This proves XNU polling continued while Run/Stop was clear and UTMI
FORCESLEEP/FORCESUSPEND remained set. It explains why cable replug alone
could not restart this controller. It does not identify the exact reset or
restore command that failed. Full retained log is still inaccessible.

0261 ends the500ms session-off interval by clearing UTMI bits1:0, waiting
500us and verifying readback, then restoring session-valid BEFORE PHY/core
reset. Removed0259's second sleep/suspend assertion during endpoint rearm.
Thus ordinary later failure returns no longer leave those bits asserted.
Invalid MMIO or a failed wake readback still aborts with a diagnostic; there
is no claim to recover unresponsive hardware. No MUIC or clock writes added.

New host model executes the actual retry with modeled MMIO and injected
helper failures, asserting awake PHY at power/reset/endpoint commands and
on ordinary failure exits. It is included in CI. All eight local USB/MUIC
checks pass. Compiled-kernel and physical no-replug results remain pending.
User asked to enter Download manually because the USB reboot endpoint is
unreachable. Only BOOT is authorized for the corrected trial.
Exact CI46840474473 failed profile verification: kernel build succeeded; the
new host test collided with macOS Xcode16's bzero macro. Corrected extracted
call, verified local model and dispatched exact CI46843109056 at source
8b2965f949fbfd40ff3e72fbaa6bca39fd19934f. This run completed SUCCESS: kernel build, DREAMLTE profile verification
(including the actual-retry harness on macOS), and ARMv8.0 compatibility
passed. Exact artifact download/source verification is underway. Download mode remains available at04e8:685d; no flash
until this build and exact artifact checks pass.
CI46840474473 completed: kernel compilation succeeded, but the DREAMLTE
profile verification failed in the new host retry harness because macOS Xcode
16 expands bzero as a secure macro and rejects the harness function name.
This is a harness compile failure, not a kernel compile or device result. The
first rename attempt still left the extracted retry calling bzero; corrected
the test to rewrite that extracted call to test_bzero. The local actual-retry
model now passes. Retry CI from the corrected source before any flash.
User entered Download mode; host confirms04e8:685d bus1/address46.
No Heimdall handshake or flash was started while CI builds. Incremental0261
patch application exactly matches the tested source; the new retry model
rejects0260's suspended-reset ordering and passes0261. Await this same CI
run, verify exact artifacts, then directly flash BOOT without a prior PIT
session. No further user action is required while Download remains present.

## 0260 physical replug did not recover USB — 2026-12-02

User reports replugged, then that the phone still does not appear. Host
`lsusb` confirms neither XNU1209:0001 nor Samsung Download04e8:685d;
USB control check finds zero gadgets. Retained0260 console is unavailable.
This differs from0259 and earlier trials, where replug recovered access.
Asked for the exact last visible display line before any reboot/flash.
Host kernel journal had no entries available and dmesg access was denied;
neither supplies evidence of phone signaling.

Review identifies a possible0260 regression, not yet a diagnosed runtime
failure: session_off() asserts UTMI sleep/suspend before core reset and the
retry clears those bits only after endpoint rearm. Reset/restore failure
returns can leave the PHY suspended/session invalid. The helper host test
covers its register writes/rollback, not successful core reset or retry error
cleanup. Recover the display evidence first; do not assume a normal boot or
repeat cable cycling. BOOT remains0260; no further device writes were made.

## 0260 verified and flashed BOOT-only — 2026-12-02

Exact CI46832769020 SUCCESS at source
bcb425074f468180883b503c1fd3e4b283693ec7. All13 compiled sources match the
reviewed inputs, including USB source SHA256
6958fa89439580f716dd444b05dbcd92f66e3fa25e4045d24301e8a24e680d33.
Exact artifact verifier PASS:13 sources,11 symbols,140 diagnostics. Kernel
SHA2564b50977d8731126d16003caa8bda051f0ea1b69c37761973b53103ceef662b59.

Packaged `shim/out/dreamlte-xnu-0260.img` from the verified kernel and saved
0249 ADT, retaining actual stock S8 BOOT metadata, ramdisk and DTBH. Payload
suffix/header/40MiB partition-fit checks PASS; size18466832, SHA256
09988560bcdf29e203ed345f21434502973be1d0c8a3f88a53ccd73b1eff2ad1.
XNU's reboot endpoint entered Download without cable movement; Heimdall
protocol/PIT and BOOT upload succeeded100%, then rebooted. No other
partition was specified. 0260 is now installed.

A single monotonic untouched-cable observation started at07:50:27 UTC,
saved to `research/dreamlte/0260/untouched-usb-poll.log`. Runtime automatic
enumeration is pending; do not equate the successful build/flash with the
USB goal. Keep the cable attached until the observation completes.

The observation completed125seconds after its start with neither1209:0001
nor04e8:685d detected. The last periodic sample at120.2seconds was empty;
the loop continued through its125second deadline. Automatic enumeration
failed this trial. A physical replug is needed to recover the retained0260
console and check session-off/restored readbacks before the next change.
No second flash or retry process was started.

## 0260 full session-off retry prepared — 2026-12-02

Review of pinned Samsung CAL disable() identified a missing session-invalid
transition:0250–0259 kept LINK FORCE_BVALID/FORCE_VBUSVALID asserted throughout
the retry. Overlay0260 clears LINK bits8:7 and UTMI external-VBUS bits10:9,
asserts UTMI suspend/sleep bits1:0 and holds500ms before the existing PHY/core
reset. Existing vbus() restores the session before endpoint setup. Readbacks
log both session-off and restored states; mismatched off readbacks roll back
the original register values and abort the retry. No clocks, MUIC routes or
partitions are added to the write scope. This is a test of session handling,
not a claim that software has produced an electrical cable disconnect.

New executable helper test checks unrelated-bit preservation and rollback for
four injected read faults across65535 register patterns, plus retry ordering.
All seven local USB/MUIC models pass. Added the session test to S8 CI. Kernel
build, artifact verification and BOOT-only device test remain pending.
0259 remains installed with working post-replug USB.

CI46832769020 is building source bcb425074f468180883b503c1fd3e4b283693ec7
on the exact build/dreamlte-bringup ref. Do not dispatch a duplicate build.
User suggested tracing charging-only/data-mode switching. Source review in
`docs/dreamlte-usb.md` separates gadget unbind/rebind from MUIC charger/data
routing. Confirmed live DT SDA=GPE5-6/SCL=GPE5-7 and inherited GPIO outputs
high; a bounded read-only GPIO-I2C probe may avoid the unresolved HSI2C clock
assumption. No probe or route write has been made.

The read-only GPIO-I2C draft is now saved privately at
`research/dreamlte/muic-gpio-probe/probe.c`, with executable host model
`test.py`. The model checks all256 returned bytes, exact address/pointer
sequence4a/19/4b, repeated START, final NACK and STOP, all three transmitted
byte NACKs, delayed clock release, clock-stretch timeout, preflight refusal,
and stuck-bus cleanup. It checks preservation of other GPIO fields and no
active high drive during ownership. A stuck-low bus is left in input mode
instead of forcing the inherited high outputs. It is not staged into0260,
not compiled as kernel code and has not run on hardware. No MUIC route write
is implemented. Evaluate it for a diagnostic0261 only if0260 still fails.

## 0259 BOOT trial: replug still required — 2026-12-02

0259 was flashed BOOT-only successfully following exact CI46676628349
(source ac3880fcff94d5806590ee0cd0470e143e99edd5). No automatic USB
enumeration was observed during the untouched-cable trial. After the user's
physical replug, host control transfers PASS on XNU1209:0001, bus1/address44.
Retained console saved to the ignored local file
`research/dreamlte/2026-12-02-0259-post-replug-console.log` (682557 bytes).

The retry logged PHY TEST `00000000->0000000c->00000000`, successful
STARTCFG/resource assignment, and restart at DSTS=00020001 after0ms. It then
reported link states0,5,3 (U0, RX_DET, U3), remaining at DSTS=008e0001 until
the replug produced bus resets, high-speed connect (speed0) and EP0 requests.
No endpoint-restore failure was logged. The trace does not include readbacks
of the transient0259 UTMI bits1:0, so it proves completion of the retry path,
not the physical signaling or the transient force-suspend state.

Automatic USB recovery remains unresolved. The earlier entries describing
0259 and0258 as unflashed are superseded by this evidence and the preceding
trial handoff. Review the retry against Samsung's complete disconnect/session
handling before another hardware change; VBUSVLDEXT bit9 readback alone does
not establish an electrical disconnect. Also review retry EP0 configuration,
event-buffer coherency/acknowledgement and failure cleanup. The phone remains
on0259 with working post-replug USB. No additional flash was made during this
capture; protected partitions remain intact.

## 0259 PHY force-suspend holdoff prepared — 2026-12-01

The0258 console shows DP holdoff, PHY cycle and gadget rearm all complete, but
the host still did not reset. Samsung's PHY CAL uses UTMI FORCESUSPEND and
FORCESLEEP bits (1:0) for PHY low-power control; an electrical disconnect was not established. Overlay0259 asserts
those bits with DP off, then clears them immediately before Run/Stop and DP on.
All six local USB source models pass. CI and BOOT-only trial are pending.
Corrected exact CI46676628349 passed. Artifact verification passes13 source files,11 linked symbols and137 diagnostics; kernel SHA256 is3caea3c3e81b88004bfba5b16f98f2a55e04c1adb8b7f1e5d114c048b6b312a1. Packaged shim/out/dreamlte-xnu-0259.img, SHA256e3facf43cf0f9fa0033c5152b89f14cf281d254d7f5d3c58e1de6473c5438062, size18466832. Candidate is unflashed.

## 0258 DP holdoff ordering prepared — 2026-12-01

The0257 console proves the PHY power cycle completed, but the retry's
`dreamlte_usb_vbus()` call reasserted the DP bit during controller rearm.
Overlay0258 immediately clears DP again after restoring session-valid, keeping
the physical disconnect until event and endpoint setup finish. All six local
USB source models pass. CI and BOOT-only trial are pending.
Corrected exact CI46667742523 passed. Artifact verification passes13 source files,11 linked symbols and137 diagnostics; kernel SHA256 is5993dd0c76637adaf038e4fdaae7d15310c6961ee3e11a94fcc2aec33f168f32. Packaged shim/out/dreamlte-xnu-0258.img, SHA256e2a652ace44034a8b786d4136525314639ea39fb08c277f236eb1542d052ebf5, size18466832. Candidate is unflashed.

## 0257 PHY power-cycle retry prepared — 2026-12-01

The0256 retained console proves the DWC3 CSFTRST, PHY wake, event ring,
resource assignment and EP0 rearm all completed, yet the host still did not
reset until a physical replug. Overlay0257 adds Samsung's USB PHY power-down
bits (TEST 0xc), a bounded delay, and the existing verified PHY power-up path
before the DWC3 reset. All six local USB source models pass. CI and BOOT-only
trial are pending.
Corrected exact CI46661295224 passed. Artifact verification passes13 source files,11 linked symbols and136 diagnostics; kernel SHA256 is8873d0d81051cd091b29e3e1bddc044ed4ee11a2a97467232a74fb7d4e46cb30. Packaged shim/out/dreamlte-xnu-0257.img, SHA2569ad892b1ebfc118d9bacdb70566252187235e01f94a2d5ef06fd14a3be13cfb7, size18466832. Candidate is unflashed.

## 0256 full controller reset prepared — 2026-12-01

The0255 retained console showed RX_DETECT still left DWC3 at DSTS=00020001
and did not cause a host reset. Overlay0256 replaces the retry pulse with an
internal DWC3 CSFTRST, restores PHY wake/timing and VBUS state, reinstalls the
event ring, endpoint resources and EP0 setup, then restarts Run/Stop and the DP
pull-up. All six local USB source models pass. CI and the BOOT-only trial are
pending.

Corrected exact CI46647465506 passed from commit636d683. Artifact verification passes13 source files,11 linked symbols and133 diagnostics; kernel SHA256 isfd49c6e625ea2ebe966b30acb3b1129cd69c87fc0915dd01a754242b14a00398. Packaged shim/out/dreamlte-xnu-0256.img, SHA256ff71f925605a3bcc92d49929dd8019f4de62d52e919acb294475254b568f91a1, size18466832. Candidate is unflashed.

## 0253 timeout continuation prepared

## 0255 RX_DETECT retry prepared — 2026-12-01

The0253 trace showed the balanced pull-up retry completing at DSTS=00020001 while the host still did not issue a reset. Overlay0255 requests DWC3 TRGTULST_RX_DET during the detached retry before restarting Run/Stop, matching Samsung's documented low-level state request. All six local USB models pass.
Exact CI46634918075 passed. Artifact verification passes13 source files,11 linked symbols and130 diagnostics; kernel SHA256 is79b589bb1998db4ad0641105a8a443204a97e51107fcf990d730144da47797e7. Packaged shim/out/dreamlte-xnu-0255.img, SHA256dd4e3308ba0618ce326e05f753814a9b25ce3e6100b3564f2110688c33684049, size18466832. Candidate is unflashed.
 — 2026-12-01

0254 adds a500ms dwell after clearing the DP pull-up, before Run/Stop, to let USB hubs observe the detached state. All six local USB models pass.
Exact CI46626987820 passed. Artifact verification passes13 source files,11 linked symbols and130 diagnostics; kernel SHA256 is66e12f1c8eb17257cd952620976008562b1e465f1d8e4a0f01ff63274604a798. Packaged shim/out/dreamlte-xnu-0254.img, SHA25676aceecbaec5234afca4aae20814ceb76fd70ebf46d44af7a0ff24828f7b4c90, size18466832. Candidate is unflashed.

Exact CI46621082747 passed from commit34b4bbd. Artifact verification passes13 source files,11 linked symbols and130 diagnostics; kernel SHA256 is cba55db86383f532dac9c932e857a00e02e7c947c23e4808febde89552d16d58. Packaged shim/out/dreamlte-xnu-0253.img, SHA256 d7424d7a4439a18c33cfa5737ccb5b3909f412ce41217f2c030bb8f16b81af0, size18466832. Candidate is unflashed.

0253 was then flashed BOOT-only after entering Download through XNU; Heimdall reported PIT and BOOT upload success. With the cable untouched for125seconds after reboot, neither1209:0001 nor04e8:685d appeared. Automatic enumeration remains unresolved; recover by physical replug and retrieve retained console.
After the user replugged, XNU returned as1209:0001 and USB control transfers passed. The retained console is saved as `research/dreamlte/2026-12-01-0253-post-replug-console.log`; it shows `cold retry halt timeout; continuing DSTS=00120001`, then `cold retry restarted DSTS=00020001 after 0 ms`. The balanced retry completed, but the host still did not enumerate before replug.


The 0252 retained console showed `DSTS=00120001` at the retry halt timeout. The old failure branch immediately restarted Run/Stop and returned, leaving the retry path without its explicit pull-up reassertion. Overlay0253 records the timeout but continues through the bounded delay, Run/Stop restart and pull-up reassertion. All six local USB source models pass. CI and a BOOT-only trial remain pending.

## 0252 CI verified and candidate packaged — 2026-12-01

The 0251 retained console showed that its five-second DWC3 Run/Stop retry
executed while the DP pull-up remained asserted, so the host saw no detach and
still required a physical replug. Overlay0252 adds Samsung's DP-pull-up
disable before the retry's Run/Stop pulse and reasserts it after restart;
failure readbacks are logged. The patch applies incrementally after0250 and
0251. USB host, endpoint, resource, reboot, DP and MUIC source models all pass,
and `git diff --check` passes. No device flash has been made for0252.

Exact CI run46611495158 passed from commit2d92ebd, including DREAMLTE profile
verification and ARMv8.0 compatibility. Exact artifact verification passes13
source files,11 linked symbols and130 diagnostics. Kernel SHA256 is
565405224951590d3a8474bd8c64ce6e130207da3a4cb2d5f5da8019e84ad811.
Packaged shim/out/dreamlte-xnu-0252.img with the retained stock S8 BOOT
metadata; size18466832, SHA256
5dc1745c57d250786f8c161846482b4d5f14756a6bd0e653acc6428d70128d1b. Header,
payload and40MiB partition-fit checks pass. It has not been flashed.

Next use the XNU USB reboot endpoint to enter Download, flash only BOOT, leave
the cable untouched and test for automatic1209:0001 enumeration. Recovery,
bootloaders, EFS/CPEFS and USERDATA remain untouched.

The authorized 0252 BOOT-only flash then completed successfully: Heimdall PIT
read and BOOT upload reached100%, followed by reboot. With the cable untouched
for more than100seconds, the host saw neither1209:0001 nor04e8:685d. Automatic
enumeration is therefore still unverified and this trial is not a success
claim. Recover the USB session with a physical replug, then retrieve the
retained console before deciding whether another overlay is warranted.

After the user replugged, XNU returned as1209:0001 and USB control transfers passed. The retained console is saved as `research/dreamlte/2026-12-01-0252-post-replug-console.log`; it proves0252 executed the DP pull-up sequence, then logged `cold retry halt timeout DSTS=00120001`. The retry did not reach the DWC3 halted state before the physical replug recovered enumeration.

## 0250 delayed cold attach retry prepared — 2026-11-30

## 0251 retry guard corrected — 2026-12-01

CI46600076397 passed build, DREAMLTE profile verification and ARMv8.0
compatibility. Exact artifact verification passes13 source files,11 linked
symbols and128 diagnostics after updating the manifest to the compiled0251
source hash. Kernel SHA256 is
2fc4b0ebefaa77e9b4b8f246927feb6c3a4bc463b980f930610aa1c9f45c8f1b.
Packaged shim/out/dreamlte-xnu-0251.img with stock S8 BOOT metadata; size
18466832, SHA25667a3722f7331508c372bd746035cca7561492a326ffc185bcb441985cc62e632.
Metadata, payload suffix and40MiB partition-fit checks pass. The image is
not flashed yet.

The 0250 trial supplied decisive evidence: retained console showed an initial
full-speed USB reset/connect followed by U3, no configuration, and
`cold retry skipped reset=1 configured=0`. The reset flag was therefore the
wrong guard. Overlay0251 keeps the one-shot five-second DWC3 Run/Stop pulse,
but retries whenever `ud.configured` is still false, regardless of an earlier
USB reset. This matches the observed failure and preserves the skip once ECM
configuration has completed. Incremental patch application after0250 passes;
USB host, reboot, DP and MUIC modeled checks pass locally. Profile stages172
patches. The current S8 is running0250 and was recovered over USB after the
user replugged; no0251 build or flash yet.

Next commit/push, run exact DREAMLTE CI, package and flash BOOT-only, then
verify that the five-second retry causes enumeration without cable movement.
Protected partitions remain untouched.

## 0250 BOOT trial — 2026-12-01

The fresh Download session accepted the verified candidate directly:
Heimdall reported PIT download success, BOOT upload 100%, BOOT upload
successful, and reboot. Flash command was `heimdall flash --BOOT
shim/out/dreamlte-xnu-0250b.img`; no other partition argument was supplied.
Host observed Download disconnect at08:06:28. During the resulting boot the
user retained `DREAMLTE USB: cold retry skipped reset=1 configured=0`, meaning
the event thread saw a USB reset before the five-second retry deadline and
correctly did not pulse Run/Stop. However, the host has not seen either
1209:0001 XNU or04e8:685d Download re-enumerate several minutes after the
reboot, and no cable movement occurred. This trial therefore does not prove
the goal and currently suggests the 0250 boot stopped before USB gadget
enumeration or the reset was from a transient host event without follow-up
attach. No protected partition was written; BOOT now contains0250.

Next recover the phone's state from its display or a fresh Download restart,
then retrieve any retained console if XNU appears. Keep the goal active.

Follow-up: user restarted into a fresh Download enumeration (host address21).
PIT read succeeded. The agent then incorrectly attempted a new protocol
handshake after print-pit --no-reboot instead of immediately using --resume;
the handshake failed, and a subsequent --resume timed out at BeginSession.
No upload began. This establishes a host session-handling mistake, not a
failure of0250. On the next fresh Download enumeration, directly run
heimdall flash --BOOT shim/out/dreamlte-xnu-0250b.img, without a prior PIT
session. The known S8 BOOT partition name and candidate are already verified.
User has been asked to restart Download mode again, leaving USB connected.

Read the current retained console while the S8 enumerated as XNU after the
user's earlier cable replug. Its startup again reached the normal USB gadget
path, emitted initial U0/RX_DET/U3 link events without a bus reset, and later
enumerated only after the host reset the port. This matches the 0249 cold
attach failure; the current capture is post-replug evidence and does not prove
automatic attach. The first five seconds are a reasonable bounded retry point
because the observed cold startup otherwise remains without reset or EP0
traffic for much longer.

Prepared overlay0250: restore Samsung's documented DP-pull-up-disabled
ordering before DWC3 RUN_STOP (reverting 0249's failed VBUS-valid preassertion).
If the event thread has seen neither a USB bus reset nor device configuration
after five seconds, it performs one DWC3 Run/Stop disconnect for100ms and
restarts with all other DCTL fields preserved. If reset/configuration has
started, it skips the pulse. This tests a host-visible software reconnect
after the bootloader-to-XNU handoff without changing MUIC routes, clocks,
protected partitions or endpoint state. The draft HSI2C route helper remains
unused: its arbitrary clock-rate assumption and GPE5 pin switching are not
safe for hardware use without first reading the effective PERIC1/USI13 clock
configuration.

Local patch apply/check PASS against 0249 source; resulting file matches the
prepared candidate. DREAMLTE USB host source harness PASS, DP/startup source
checks PASS, and MUIC preflight modeled checks PASS (23,328 combinations).
Profile stages171 patches. The S8 is currently enumerated as XNU on the
0249 BOOT after its earlier cable replug; 0250 has not been flashed.
CI46441108865 compiled the kernel successfully, then profile verification
failed because the existing reboot-test C model did not declare the new
reset-tracking flag. Added the missing model state; reboot and cold-attach
checks now pass locally. This was a harness failure, not a kernel compile
error. CI46444911105 then passed build, DREAMLTE profile verification and
ARMv8.0 compatibility. Exact artifact verifier PASS with13 source files,
11 linked symbols and128 diagnostics; kernel SHA256
22767e7fddec357f11834739feb44096865d7313414482dd81fa37ff155da234. Updated
the local verifier source manifest for the actual 0250 USB source and added
the cold-retry diagnostics; exact-source verifier now passes.

Packaged shim/out/dreamlte-xnu-0250b.img from the CI kernel, saved S8 ADT and
stock BOOT header metadata. Candidate size18466832, SHA256
3660f9c44208f12ceafe2ea7729695ca8417d47a131e11c5f55bab13af964304; it fits
the40MiB BOOT partition. Packaging checks confirm stock ramdisk, second,
DTBH, addresses, page/name/cmdline metadata are preserved and the payload is
the kernel suffix with startup_debug=1 dreamlteusb=2. Next use the XNU USB
reboot control endpoint successfully entered Download mode and the host saw
04e8:685d without cable movement. Heimdall detects the handset, but its initial
bulk protocol transfer times out before PIT or partition upload begins. A
fresh Heimdall attempt and host USB port reset produce the same result. No
image bytes were written; BOOT remains0249. The handset currently identifies
as Samsung "Gadget Serial" Download mode. Next the user needs to power-cycle
the S8 back into Download mode, as the current bootloader USB session is not
responding to Heimdall. Once PIT communication works, flash only BOOT and
verify the 0250 cold attach without moving the cable after boot. No protected
partition was touched.

## Automatic USB cold attach investigation — 2026-11-30

The current active goal is to enumerate XNU USB after reboot without a cable
replug. All four 0248 boots reached XNU runtime, but each required a replug.
Their retained traces share the same sequence: before RUN_STOP, PHYUTMI is
0x460 (VBUSVLDEXT bit9 clear); the initial connection completes at full speed
(DSTS speed1), enters RX_DET then U3, and receives no EP0 setup requests. After
the cable replug, the host resets the controller, connect-done reports
high-speed (speed0), and EP0 enumeration proceeds. This is direct runtime
evidence; the explanation that cold PHY signaling causes the fallback remains
a hypothesis.

0249 attempted to set PHYUTMI.VBUSVLDEXT bit9 before DWC3 RUN_STOP. Exact
CI46429530007 SUCCESS at source commit5dd92755ba687233cb1d57573cc5fbea72b22406. Exact-source verifier PASS for13 source files,
11 linked symbols and123 diagnostics; kernel SHA256
7d41a195dadff0aec6695d878c6a7998264557d522aec5f84c59bcfd4b28e2df.
Original-header candidate shim/out/dreamlte-xnu-0249.img passed header,
append and partition-fit checks; size18466832, SHA256
8ce8765ace3f31f2469d5798e3dd6ec5b1f35e50a1982f502c60f615ac20ddb4. The
image was uploaded BOOT-only; Heimdall reported100% and reboot. With the
cable untouched for60seconds the host saw no USB identity; Samsung Download
ID04e8:685d appeared for22seconds, then disconnected. One diagnostic replug
restored1209:0001. Retained console
research/dreamlte/2026-11-30-0249-post-replug-console.log proves0249 reached
BSD and USB gadget startup. Before replug it emitted link U0, RX_DET and U3,
then remained in U3 without reset/connect or EP0 requests. After replug it
received USB reset, connect-done at high speed, and EP0 setup; host USB
control transfers, three pings, and identifiable XNU UDP console text pass
in research/dreamlte/2026-11-30-0249-post-replug-live.log.

The 0249 signal hypothesis is disproved: setting VBUSVLDEXT before RUN_STOP
did not produce host enumeration. Pinned Samsung gadget.c also calls
SET_DPPULLUP_DISABLE before RUN_STOP in gadget_pullup(true), which clears this
bit. Do not repeat0249's startup change. Next investigate why the host/MUIC
path does not generate reset/connect until replug. Existing passive HSI2C
register snapshots are zero and do not reveal MAX77865 CONTROL1 route; no I2C
transaction has been attempted. The same trace reads GPE5 CON=11000000, so
pins6/7 are in function1 while the live hsi2c32-bus pinctrl source calls for
function2. This is a new route-probe lead, not yet proof of the wrong pinmux:
before making a change, verify the PERIC1 USI13 rate mux and gate, then use a
bounded read-only MAX77865 CONTROL1 read with saved/restored pin state. Keep
the USB goal active; no protected partition was written.
Commits:5dd9275 (0249 change),3cc1593 (compiled USB source hash metadata).
0248 BOOT remains replaced by0249; no protected partition was written.

## 0248 reliability trial complete: four normal boots succeeded — 2026-11-30

CI46421286388 SUCCESS at source commit2835f3ad4a7f0e3b711d31aa915b69d89b50713b.
Exact-source verifier PASS: 13 source hashes, 11 linked symbols and123 linked
diagnostics. Kernel SHA256 039a2302a4c1751cd699ff8d1bf99c2d42d0df7cf1c4e3f2c2217b44ddb39ca1.
Original-header BOOT image shim/out/dreamlte-xnu-0248.img is18466832 bytes,
SHA256 2d0aae71e90c33e9f41b8cb5f2514ec800c3db79c95efccd8f2ae266dd12428d.
Header/load fields, payload suffix and partition-size check PASS.

Authorized BOOT-only upload completed100% and rebooted. Four consecutive
normal XNU reboots then completed without the observed VM hang. On the first
boot, the formerly hanging pmap expansion path actually ran the new early
allocation branch (`early pmap page allocated pa=882bff000`), then page-array
mapping completed; pmap_startup reported119704 free pages. Later boots also
completed page-array mapping and reached BSD/USB startup. User confirmed each
boot reached normal runtime; each required one physical USB replug before the
host could reconnect. After each replug, USB control transfers, three ICMP
round trips and identifiable UDP5140 XNU console data passed. Fourth boot
retained log: research/dreamlte/2026-11-30-0248-fourth-console.log; host
check result PASS. The separate automatic USB re-enumeration issue remains:
replug is needed after reboot. User accepts four successful reboot cycles as
good enough and declares this reliability goal done. No protected partition
was written.


## 0248 exact CI running; S8 held in Download mode — 2026-11-30

Commit2835f3ad4a7f0e3b711d31aa915b69d89b50713b is pushed to
build/dreamlte-bringup. Exact workflow run46421286388 is in_progress on
macos-15-intel; Build step active, no outcome yet. Preparation process8904
waits on this exact run, downloads kernel and buildtree, verifies all seven
compiled source hashes plus linked symbols/diagnostics, and packages the
original-header BOOT candidate without flashing. Local pmap_data.c ARM64
object compile succeeded; symbol check shows imports to pmap_next_page,
dreamlte_pmap_array_mapping and vm_page_stolen_count. New patch applies
cleanly. Device currently enumerates04e8:685d and Heimdall detects Download;
0247 hang report was `DREAMLTE VM: tt page alloc begin`. No0248 flash yet.


## 0248 early page-table allocation fix prepared — 2026-11-30

After the verified0247 USB boot, an authorized normal USB reboot was
acknowledged but did not re-enumerate within45s. User observed exact display:
`DREAMLTE VM: tt page alloc begin`; the phone remained there until the user
power-cycled to Download mode. Heimdall now detects04e8:685d. This places the
intermittent hang in kernel page-table expansion during vm_page-array setup,
before USB init, rather than in the USB attach loop.

Source ordering establishes the wait hazard: vm_page_bootstrap invokes
pmap_startup to map/initialize the vm_page array; pmap_steal_memory_internal
sets dreamlte_pmap_array_mapping while pmap_enter may expand its kernel pmap.
Normal pmap_pages_alloc_zeroed then calls vm_page_grab/VM_PAGE_WAIT, but free
queues are not populated until pmap_startup has finished this array setup.
The observed `tt page alloc begin` is immediately before this allocator call.
A successful 0247 trace shows the array completing and then reports119703
free pages; that later count cannot establish which free queues existed at the
failed checkpoint.

Prepared overlay0248: only while DREAMLTE is mapping the vm_page array, page
table backing now comes from pmap_next_page's bootstrap physical cursor,
which advances the same allocator used by the array mapping. The consumed
page is excluded from later managed-page initialization and added to the
stolen-page count. All other pmap allocations retain the normal VM allocator.
This is a source-backed fix for the observed early wait; runtime verification
is pending. Local ARM64 object compile PASS with 0 errors; object imports
pmap_next_page, dreamlte_pmap_array_mapping and vm_page_stolen_count. Overlay
applies cleanly to pinned XNU and matches compiled pmap_data.c. Profile now
stages169 patches. Next: commit/push, exact DREAMLTE CI verification, package
0248, BOOT-only trial from current Download mode, then verify USB and repeated
normal reboot outcomes. Protected partitions remain untouched.


## 0247 XNU boot verified over USB — 2026-11-30

Physical reconnect completed. Host enumerated1209:0001 as device012 at
13:04:54; kernel identified Sweet iOS (USB Ethernet). Fresh retained-console
read saved privately as research/dreamlte/2026-11-30-reconnect-console.log,
424695 bytes. It contains the 0247 MUIC inherited snapshot and poll:
BUS=00000010, PCLK/SCLK/GPIO=00200000, QCH=003f0003, SYNC=00200000,
GPE5 CON=11000000 DAT=000000c0 PUD=00000555, and I2C bank values all zero.
This confirms 0247 accepts the Samsung automatic-gating state and reaches
peripheral reads. The same log shows VM pmap/frame initialization, IOKit
lockdown, BSD initialization, USB link events and ongoing ECM frame counts.

Independent host verification PASS from tools/dreamlte-usb-check.py:
USB control transfers, ECM endpoints, three ICMP request/reply exchanges,
and 694 bytes of identifiable XNU UDP5140 console text from192.168.7.2.
Live console capture saved privately as research/dreamlte/2026-11-30-
reconnect-live-console.log. This is direct evidence that XNU booted on the
Galaxy S8 and is communicating over USB. Objective requirements are met;
retain BOOT-only image and protected partitions. Remaining MUIC route values
are zero/unknown and do not invalidate the verified XNU USB boot.


## 0247 reconnect blocker revalidated — 2026-11-30

Current lsusb and Heimdall checks still find no phone. Kernel journal has no
USB events after the 12:10:20 host power-cycle failures; no process or device
session remains live to poll. This is the third consecutive check after the
0247 BOOT upload with the same missing physical USB enumeration. Host-side
commands cannot identify whether the phone is powered, in Download, or running
XNU while it does not enumerate. User needs to physically reconnect the cable
(or power-cycle the S8) to restore evidence. Preserve installed BOOT; do not
restore Android. On return, immediately classify1209:0001 versus04e8:685d.


## 0247 USB boot verification waiting on physical reconnect — 2026-11-30

Revalidated after the previous turn: host lsusb has no phone; kernel journal
ends with USB port power-cycle and repeated enumeration failures (-71) at
12:10:20. No Heimdall or USB recovery process remains live. The authorized
0247 image was uploaded to BOOT, but the handset has not enumerated since
host usbreset, so no claim that 0247 ran is supported. Preserve the completed
BOOT write; next verify fresh USB identity after physical cable reconnect.
If1209:0001 appears, recover EP0 retained console and ECM traffic; if
04e8:685d appears, inspect Download mode and boot the already-installed BOOT
image using a validated reboot path. Do not infer state from the old0246 log.

0246 retained log explains the specific0247 fix: SYNC=00200000 means
CG_VAL=1, MANUAL=0, AUTOMATIC_CLKGATING=0; 0246 rejects because it demands
MANUAL=1. 0247's Samsung-source-backed predicate accepts CG_VAL=1 with
MANUAL=1 or automatic gating disabled. Expected hardware evidence is new
GPIO bank configuration and bounded I2C status/config reads, or a more precise
refusal. Route and automatic USB attach remain unknown until that trial.


## 0247 BOOT uploaded; USB recovery needed — 2026-11-30

Recovered current0246 retained console (425695 bytes) after udev permissions
became effective. It proves VM pmap startup, frame initialization, zone and
vm_object bootstrap, IOKit initialization/lockdown, BSD initialization and
running USB ECM traffic. Later polls show DSTS link/speed values and repeated
MUIC refusal despite BUS=10, all three PCLK/SCLK/GPIO gates=00200000,
QCH=003f0003 and SYNC=00200000. The screenshot era's VM-stall concern does not
apply to this boot; guarded route inspection remains unresolved.

Exact CI44745843078 at e184ca877437071381f2e813e3f61ad23421690e reports
success. Only xnu-kernel-macos-15-intel artifact exists; buildtree artifact
is absent, so local dreamlte-verify-ci could not complete its source-hash
check. GitHub's DREAMLTE profile verification step passed. Downloaded kernel
matches artifact SHA256 e357fbb51ef710bdd1f4a5442397c33eae0b4e671d8a951f7f18bb19e3d8942e;
profile says dreamlte. Rebuilt loader and packed shim/out/dreamlte-xnu-0247.img
with exact stock BOOT header fields preserved, payload suffix and 40MiB fit
PASS; image is 18466832 bytes, SHA256 eea40e4ebdbe1f2426a218573334330fe11af363f4656db45288fb1f62efa02b.

USB reboot/download protocol verified; Heimdall detected Download mode.
BOOT-only Heimdall upload reached100% and printed BOOT upload successful.
It was issued with --no-reboot, leaving phone in Download mode. Subsequent
resume/reflash handshake attempts failed. A host usbreset then left the S8
unresponsive to enumeration (kernel -71); no evidence yet that0247 executed.
No other partition was written. Next: physical cable replug; detect XNU or
Download; recover retained console if XNU or restart by flashing the same
verified BOOT image with normal reboot if still in Download. No Android
restore. Automatic attach/MUIC route fix and successful0247 execution remain
unverified.


## USB permissions rule prepared — 2026-11-30

Fresh host journal and unrestricted lsusb confirm XNU gadget1209:0001
on the connected S8. Direct retained-console and USB-check reads fail with
EACCES; no new runtime console recovered and no phone write performed.
CI44745843078 is now confirmed completed/success at exact e184ca877437071381f2e813e3f61ad23421690e.
Artifact preparation resumed, but download/verification/packaging completion
is not established; inspect its process and private output before restarting.
User says sudo is unavailable to the agent and will apply a udev rule.
Prepared tools/70-dreamlte-usb.rules for workstation user s, scoped to
XNU1209:0001 and Samsung Download04e8:685d. Next: user installs/reloads and
triggers the rule; verify device permissions, recover current retained
console, finish exact0247 artifact validation, then authorized BOOT trial.
Boot reliability and automatic USB attachment remain unverified.


## 0247 exact CI active — 2026-11-20

CI44745843078 in_progress at e184ca877437071381f2e813e3f61ad23421690e;
push completed and remote head matched before dispatch. Private
prepare-0247.py waits for this exact successful run,verifies artifacts and
packages original-header BOOT without flashing. Device091/0246 remains live.
Both goal requirements remain unresolved. Next recover passive peripheral
configuration from0247 before attempting any bounded source-backed I2C read.

## 0247 passive gate correction prepared; 0246 restart trace recovered — 2026-11-20

0246 first boot recovered after replug as device090:425057 retained bytes,
EP0,3/3ping and163bytes identifiable XNU UDP PASS. Normal USB reboot was
acknowledged;090disconnected14:31:49local. User reported
`DREAMLTE USB ATTACH: type=3 link=3 info=0003`; requested same-boot replug
completed. Device091 now enumerates;425177 retained bytes recovered in
ci-44741740589/normal-replug-retained-console.log. EP0,3/3ping,163bytes
XNU UDP PASS (normal-replug-usb-check.log,normal-replug-live-console.log).
Both boots completed page-array mapping; neither exercised expansion markers.
Normal restart trace: initialU0/reset/full-speed1/RX_DET5/U3suspend3,three
suspended polls with DCTL80000000,UTMI660,then replug high-speed0/config.
Automatic attachment and sporadic VM startup stalls remain unresolved.

Both traces capture BUS10,PCLK/SCLK/GPIO/SYNC00200000,QCH003f0003.
Pinned Samsung3cfb914 cal-if/ra.c ra_get_gate uses CG_VAL when MANUAL=1,
otherwise !ENABLE_AUTOMATIC_CLKGATING. Thus00200000 is enabled;0246's
manual-only predicate was overly strict,not evidence of an off/unstable clock.
0247 accepts CG_VAL21=1 with MANUAL20=1 or AUTOMATIC28=0; rejectsffffffff.
Keeps all stable-bus/mapping guards and passive configuration-only reads;
no clock/pin/controller writes or I2C traffic. Refusal wording corrected.
Actual helper23328cases PASS across every gate-bit combination/invalid/busy/
unmapped banks; five USB suites PASS; ARM64 syntax+real object PASS.
Plain git apply to exact0246 reproduces source;all12hashes PASS;168patches.
Device091 remains live for authorized USB Download transition after exact
CI verification and original-header packaging. No0247 flash yet.

## 0246 passive probe refusal observed on screen — 2026-11-20

User exact screen report:
`DREAMLTE MUIC: bus not held stable/on; peripheral banks not read`.
This establishes execution of0246 USB probe/poll helper after the earlier VM
startup stages. It is the guarded refusal for invalid/busy BUS mux or
reset-sync gate not manually held on; screen line alone does not identify
which condition or establish actual clock instability. Peripheral banks were
not read on this invocation; no route state measured and no writes made.
Host still absent; journal ends at089disconnect14:28:03. Observer20462
confirmed live at latest poll. Requested same-boot five-second replug only
if repeating USB loop reached; otherwise exact unchanged last-line report.
Need retained clock values and timed trace; both fixes remain unverified.

## 0246 verified and BOOT flashed; screen checkpoint pending — 2026-11-20

CI44741740589 SUCCESS at fd94fa0be41ec570c243d03a6055cc3b25807007.
Preparation93473 exit0:12source files,11symbols,122diagnostics/profile PASS;
original BOOT header/components,payload and partition fit PASS.
Kernel SHA256:db7bb021e3d417cce7909719145a2ad9f1b58dd78fdda0a4957a9217b7eb9db5.
BOOT shim/out/dreamlte-xnu-0246.img,18,466,832bytes,SHA256:
addf825f83631309ab3eaafd8803300b5e50da8e88c0cc589b051ce9e9a218c6.
Live0245 USB Download transition PASS without buttons to device089.
Heimdall BOOT-only upload100%,exit0,rebooted;089disconnect14:28:03local.
Initial host observation sees no XNU USB; requested exact last screen line
with cable left attached before restart/replug. Preserve this boot pending
physical evidence; bounded read-only120second observer logging privately.
Logs/preparation manifest under ci-44741740589. No VM or automatic USB fix
claimed. Next: new VM marker if stopped,or same-boot timed MUIC preflight
trace after controlled replug if USB loop reached without enumeration.
Correction of earlier BUSC clock lead is documented below; use PERIC1/USI13.

## 0246 exact CI and preparation active — 2026-11-20

CI44741740589 in_progress at fd94fa0be41ec570c243d03a6055cc3b25807007.
Push completed and remote head matched before workflow dispatch. Private
prepare-0246.py(session93473) waits exact successful run,checks content and
packages original-header BOOT; never flashes. Keep0245/device088 live for
USB Download transition only after verified packaging. No new phone write.
Both goal requirements remain open; new diagnostics are not fixes.

## 0246 passive MUIC preflight and VM expansion checkpoints prepared — 2026-11-20

Correction to earlier clock lead: live DT hsi2c@10970000 uses
rate_hsi2c0x121=UMUX_CLKCMU_PERIC1_BUS and gate_hsi2c0x110=GATE_USI13.
BUSC HSI2CDF is not this MUIC bus; earlier BUSC offset suggestions must not
be used. No registers from that incorrect lead were programmed.
Pinned Samsung3cfb914658ab077aef9ed500aa4a583782971fbf sources identify
PERIC1 CMU10800000: BUS user mux100,USI13 PCLK20cc/SCLK20d0,
GPIO PCLK2028,reset-sync BUSP2044,QCH USI13 3068. GPE5 bankc0
in GPIO10980000 uses pins6/7,function2 per live hsi2c32-bus.

0246 adds inherited/first-three-poll passive clock/configuration snapshots.
GPIO/I2C reads require stable BUS mux and reset-sync plus respective gate
CG_VAL21+MANUAL20 set,automatic28 clear; otherwise log refusal. No clock,
pin,controller or MUIC writes; no I2C traffic, FIFO, IRQ or TRANS_STATUS read.
No live CONTROL1 measurement or routing fix claimed. Added scoped page-array
pmap expansion checkpoints after caller unlock, shared/exclusive locks,
TT free list/page/PTD allocation, PTE initialization and publication.
VM lock/allocation semantics unchanged; extra logging can affect timing.

ARM64 syntax and real object compilation PASS for both modified sources.
Five USB host suites PASS (host harness includes actual new helper).
Actual passive-helper6912cases PASS: unmapped,gated,unstable paths refuse
peripheral reads; every read offset allowlisted. Plain git apply on exact0245
artifact reproduces compile input; all12source hashes PASS;167patch profile.
Private validation files under research/dreamlte/0246-*. Installed0245 USB
still enumerates device088; preserve for next BOOT transition after CI passes.
Neither sporadic VM startup stalls nor automatic USB attachment is fixed.

## 0245 same-boot replug trace and data checks recovered — 2026-11-20

User completed controlled replug. Host enumerates high-speed1209:0001
as device088 at13:55:16local; interface192.168.7.1/24 present. Read-only
retained console retrieval PASS:424,892bytes in private
ci-44735061683/restart-replug-retained-console.log. EP0 checks,3/3ICMP
request/reply exchanges,and163bytes identifiable XNU UDP5140 text PASS;
see restart-replug-usb-check.log and restart-replug-live-console.log.
Observer99471 completed before reconnect; its no-device result is superseded
by the subsequent authoritative enumeration and transfers. No reboot/flash.

Trace proves0245 initialU0 handler enabled PHYUTMI460->660 with successful
readback before reset; RX_DET also executes its action. Nevertheless boot
then connects full-speed1 and enters U3/suspend3,remaining there through five
poll snapshots with DCTL80000000 and UTMI660. No wakeup captured. Replug
produces high-speed0 connection,subsequent reset/high-speed reconnection,
and configuration DCFG00080938. New link actions ran but did not fix this
observed automatic-attachment failure. Final configuredUTMI660 reflects
U0 re-enabling bit9 after high-speed conndone cleared it,as pinned Samsung
source requests. Do not label readback failure or stopped controller.

Next USB investigation: external MUIC routing versus DWC3 reconnect sequence.
No live MUIC CONTROL1 measurement exists; historical Android80->89 remains
only a lead. Pinned clock source additionally identifies BUSC+2108 reset-sync
gate besides+2050/+201c/+2018; CG_VALbit21,MANUALbit20,automaticbit28.
BUSC+120 mux busybit7/selectbit4;QCH+3020 enablebit0/requestbit1.
Need source-backed clock/pin checks and bounded I2C read of CONTROL1 before
assuming a route value or writing the switch. No I2C/route writes attempted.
Keep installed0245/device088 live for the next authorized BOOT transition.
VM stall near expansion remains separate and unresolved; the following
comparison boot reached USB. Both original goal requirements remain open.

## 0245 comparison boot reaches USB suspend — 2026-11-20

Following the requested comparison restart, user reports exact screen line:
`DREAMLTE USB ATTACH: type=3 link=3 info=0003`.
This boot passed VM startup far enough to handle USB link-state events;
link3 is suspend. Fresh host lsusb and kernel journal still show no device
or enumeration attempt since Download087 disconnected. The0245 event change
has not established automatic attachment on this comparison boot. Need the
retained trace to verify whether its new DP actions ran and read back.
Requested five-second cable unplug/reconnect once, preserving the current
boot, to retrieve its startup trace. No new firmware or partition writes.
The earlier pre-USB expansion-checkpoint stall and this USB suspend are
separate observations; neither issue is fixed. Read-only bounded observer
session99471 started for the requested reconnect; inspect its handle.

## 0245 physical VM checkpoint reported — 2026-11-20

User's exact last screen report: `DREAMLTE VM: pmap pte missing: expand begins`.
Installed source emits `pmap pte missing; expand begin` immediately before
pmap_unlock and pmap_expand in pmap_enter_options_addr during page-array
mapping. Host still absent. This boot has not supplied evidence of reaching
USB initialization; do not count it as an automatic-attachment failure.
The marker does not prove entry into pmap_expand or identify a held lock.
Source review: expansion takes shared/exclusive pmap locks, may allocate a
translation table and wait for pages, initializes it and publishes its TTE.
No single branch is established as the cause by the last visible marker.
Requested one restart of installed0245 with cable left attached; exact last
line needed, and preserve any resulting USB loop before replug. No new flash.
Prior screen-evidence blocker resolved; comparison restart pending. Sporadic
VM failure reproduced observationally;0245 USB change remains untested.

## 0245 hardware diagnosis blocked on screen evidence — 2026-11-20

Three consecutive goal turns confirm the same checkpoint blocker: no host
USB device since087 disconnected; observer has terminated; exact0245 screen
report is pending. Latest lsusb/kernel journal and process inspection confirm
no new enumeration or live preparation/flash/observer process. No further
flash, restart or replug requested. Need current last screen line and whether
the cable was reconnected before selecting VM restart comparison versus
same-boot USB trace recovery. Both fixes remain unverified; goal blocked on
physical evidence, not complete. Handoff commit before this audit: d5f14af.

## 0245 host observation completed; physical checkpoint pending — 2026-11-20

Read-only observer8565 completed (exit0); its final private log records no
USB devices. Fresh lsusb/interface/kernel-journal checks still find no S8;
last phone event remains Download device087 disconnect13:40:07local.
User says “ok its back in”; this does not establish enumeration, current
screen checkpoint, or which physical action occurred. Requested exact last
screen line and clarification of cable reconnect, keeping this boot running.
Do not infer a VM stall or successful USB event handling without that evidence.
Neither automatic attachment nor sporadic VM startup reliability is fixed.

## 0245 verified and BOOT flashed — 2026-11-20

CI44735061683 SUCCESS at f7240e63a858b8c302f369a12373c7e277998a3c.
Preparation84497 exit0:12compiled sources,11symbols,94diagnostics/profile
PASS; original BOOT header/components/payload/partition fit PASS.
Kernel SHA256:9078242d4ea830b64a9a729ca781e83b365532590a7e4368cd5ff8ea0ac8ac3f.
BOOT shim/out/dreamlte-xnu-0245.img,18,466,832bytes,SHA256:
5193e66b2d68c1b0fb5291891514341d3d425083d78c2d9d707957d95265e736.
Live0244 USB Download transition PASS without buttons to device087.
Heimdall BOOT-only upload100%,exit0,rebooted;087disconnect13:40:07local.
Host still sees no XNU/Samsung; journal ends at that disconnect. Requested
exact physical last screen line before any restart/replug. Read-only USB
observer8565 completed without enumeration (see newer entry). Preserve this boot
before restart/replug. New event handling is hardware-unverified; no fix
claimed for either automatic USB or sporadic VM stall. Private logs and
manifest under ci-44735061683.

## 0245 exact CI and preparation active — 2026-11-20

CI44735061683 is in_progress at f7240e63a858b8c302f369a12373c7e277998a3c.
Private prepare-0245.py(session84497) waits exact successful run,downloads,
verifies compiled sources/linked diagnostics/profile and packages BOOT;
never flashes. Preserve live0244/device086 for USB Download transition.
Earlier dispatch44734724436 selected older8021b68 while push was still
running; detected head mismatch,cancelled and confirmed cancelled. No
artifact from it used. Exact remote head confirmed before correct dispatch.
Both sporadic VM startup stalls and automatic USB remain unresolved.

## 0244 timed trace recovered;0245 event handling prepared — 2026-11-20

Controlled replug enumerates high-speed device086 at13:15:22local. Retained
console424,677bytes saved privately in ci-44730637160/replug-retained-console.log.
Exact EP0,3/3ping and323bytes identifiable XNU UDP PASS. No restart after
0244 flash. Original pre-replug poll at t1761804261 actually records
DCTL80000000; the user's copied DCTL00000000 omitted the leading8. Retained
trace supersedes that register transcription,not the user's no-replug report.
RUN_STOP stays set in all post-start snapshots; no controller-stop cause.

Before replug: link eventU0(UTMI460),reset,full-speed connect(UTMI660),
RX_DET5,then U3/suspend3; five periodic snapshots remain suspended with
zero frames. After replug reset/high-speed connect and setup traffic recover.
No wakeup event captured. VM succeeded on this boot; no sporadic-stall fix.

0245 adds the pinned Samsung3cfb914 is_not_vbus_pad event actions missing
from current XNU: U0/RX_DET/RESUME set PHYUTMI bit9 through existing guarded
DP helper; wakeup clears it; U3/other states unchanged. Captured initialU0
arrives with bit9 clear,so the missing action is observable; causality and
successful automatic attachment still require a trial. No MUIC or VM change.
Five required USB host suites PASS; actual dispatcher replays all16states
and wakeup with modeled DP calls. ARM64 syntax and actual object compile
PASS; plain git apply on exact0244 source matches compile input; all12source
hashes match.166patch profile. Preserve live0244/device086 pending full CI.

## 0244 pre-replug poll snapshot — 2026-11-20

User explicitly confirms no replug yet and reports:
`DREAMLTE USB ATTACH: poll t=1761804261 event=00000000 DSTS=008e0001 DCTL=00000000 DCFG=00080800 UTMI=00000660 LINK=08000180`
followed by `SWEET USB: ue0 rx 0 tx 0 frames`.
DSTS decodes link3/suspend,speed1/full-speed,halt bit22 clear; UTMI bit9 set.
DCTL unexpectedly reads0 despite source setting RUN_STOP bit31 before poller;
this needs comparison with retained startup snapshots,not a causal conclusion.
Still no host enumeration. Controlled replug request remains pending; preserve
this running0244 boot and retrieve timed trace after attachment.

## 0244 physical link-state suspend before replug — 2026-11-20

User reports exact screen line:
`DREAMLTE USB ATTACH: type=3 link=3 info=003`.
This establishes USB device-event handling after VM startup on this boot;
link3 is U3/suspend. It does not prove why host attachment failed or fix
sporadic VM stalls. Host remains absent. Requested controlled five-second
unplug/reconnect without restart to recover this same boot's timed trace.
Preserve exact reported info spelling; source formats four hexadecimal digits.

## 0244 verified and BOOT flashed — 2026-11-20

CI44730637160 SUCCESS at e474689a7646ea4a6230fa83e90e87223f9a5881.
Preparation61685 exit0:12compiled sources,11linked symbols,92diagnostics
and profile PASS; original BOOT header/components/payload/partition fit PASS.
Kernel SHA256:8cb57e9cb52015fb91236b8f5a3a8fc236feaee9dbf1b2b41887d8bb1b408fde.
BOOT shim/out/dreamlte-xnu-0244.img,18,466,832bytes,SHA256:
3649adb3956f67bac91054691e90d7fa3c067bbc8d125345004cb51324d161c0.
Live0243 USB Download transition PASS to same port/device085 without buttons.
Heimdall BOOT-only upload100%,exit0,rebooted;085disconnected13:11:30local.
Initial host observation finds no XNU/Samsung enumeration; journal ends at
that disconnect. Requested exact physical last line before restart/replug.
Read-only120second observer session89157 records USB identity changes.
Preserve this boot for timed trace. No VM or automatic USB fix claimed.
Private logs under ci-44730637160.

## 0244 corrected CI and preparation active — 2026-11-20

Exact CI44730637160 is building at e474689a7646ea4a6230fa83e90e87223f9a5881,
including the corrected reboot host-model dependency. Private
prepare-0244-retry.py (session61685) waits for this exact run, verifies
artifacts and packages BOOT; it never flashes. Do not reuse the failed
44728041768 preparation. Host confirms installed0243/device084 still live.
Preserve it for USB Download transition after successful verification.
Both sporadic VM startup stalls and automatic USB attachment remain open.

## 0244 kernel compiled; CI model dependency corrected — 2026-11-20

CI44728041768 at14f999c compiled the kernel but FAILED profile verification:
the reboot host model extracts ud_event and omitted its new attachment
snapshot dependency. Preparation session94017 exited1 before downloads or
packaging; no0244 flash occurred. Updated the model to compile the actual
snapshot helper with modeled PHY and clock dependencies. All five required
USB host checks now pass locally(wrapper,endpoint commands,resources,reboot,
DP helper). Kernel patch/manifest/source inputs are unchanged. A new exact
CI run is required before BOOT trial.0243/device084 remains live; both goal
requirements remain unresolved.

## 0244 exact CI in progress — 2026-11-20

CI44728041768 is in_progress at14f999c5ef0caf676c7a9634560b2862fc15578d.
Private prepare-0244.py(session94017) waits exact successful run,downloads,
verifies source/profile/linked diagnostics and packages BOOT;never flashes.
0243/device084 remains installed/live after replug. Next: verify0244 then
BOOT-only trial,cable left attached,and recover timed attachment evidence.
Both goal requirements remain unresolved.

## 0244 USB attachment trace prepared — 2026-11-20

New0244 overlay enables Samsung DEVTEN link-state/wakeup bits3/4 and
captures the first64device events independently of endpoint tracing. Each
snapshot records mach_absolute_time,event,DSTS,DCTL,DCFG,PHY UTMI/LINK;
periodic30,000poll snapshots and before-RUN snapshot provide idle context.
No link-state/wakeup PHY action is added; no VM mapping/lock change.
Actual ARM64 syntax and object compile PASS. Exact0243 CI USB source plus
new patch applies with zero fuzz/offset and matches compiled/manifest input.
165patch profile staged. Preserve live0243/device084 until verified build
ready. Startup reliability and automatic attachment remain unresolved.

## 0243 controlled replug recovers USB; retained snapshot PASS — 2026-11-20

After requested five-second unplug/reconnect,user reports replugged. Host
XNU1209:0001 enumerates high-speed device084 at11:50:33local on port3.
Retained console saved:423,315bytes in private ci-44715311214/
replug-retained-console.log. Exact EP0,3/3ping and163bytes identifiable
XNU UDP console PASS; check log replug-usb-check.log. No reset/flash issued.

This0243 boot passes pai2bfd:raw=0,locked=0,acquired,PTE committed,
PV inserted status0,unlocked and pmap returned0. All188captured raw PVH
snapshots show locked=0. This successful boot cannot explain the earlier
0242 stall or establish repeated startup reliability. The diagnostics were
present in retained output even though no longer visible on screen.

USB trace again shows initial full-speed connection,then46zero-frame poll
reports before high-speed resets/connect and setup traffic. Trace lacks
per-line timestamps; do not assign an exact cable boundary. Host enumeration
followed controlled replug; automatic attachment is still unresolved.
Preserve live0243/device084 for subsequent evidence-backed trials. Next USB
step: bounded link-state/wakeup event capture before changing PHY behavior,
with external MUIC routing still a separate hypothesis. No VM fix claimed.

## 0243 reaches USB poller; host enumeration absent — 2026-11-20

User reports no raw/locked fields on screen,then gives exact last line:
`SWEET USB: ue0 rx 0 tx 0 frames`. This establishes that this0243 boot
passed VM startup and reached the USB polling loop; the current failure is
not the earlier pre-USB PVH checkpoint. It does not establish repeated VM
reliability. Host recheck still finds no XNU/Samsung device and no new USB
journal entry after083 disconnect11:22:26local,despite preceding user replug.
Requested a controlled five-second unplug/reconnect without restarting and
any new physical USB event/reset/connected lines. Retained log retrieval
requires enumeration. No host reset,flash or partition write performed.

## 0243 user replug; host still absent — 2026-11-20

User reports cable replug. Host lsusb still sees neither XNU1209:0001 nor
Samsung04e8:685d; kernel journal still ends at device083 disconnect at
11:22:26 local. No retained console can be read in this state. Exact0243
screen checkpoint,including any raw/locked fields,requested again because
no0243 screen report is recorded yet. The earlier paj=2bfd report belongs
to0242 and must not be attributed to0243. No host reset,flash or partition
write performed. Preserve current boot pending physical evidence; startup
reliability and automatic USB attachment remain unresolved.

## 0243 verified and BOOT flashed; physical checkpoint pending — 2026-11-20

CI44715311214 SUCCESS at e6e463fa5eb34448aba98a4b3eb250e98b0a7dc5.
12source files,11symbols,90linked diagnostics/profile PASS. Exact0242 CI
pmap source plus0243 patch matches compiled/manifest input,zero offset/fuzz.
Kernel SHA256:361b28ee53c52eee2b3085941d32dd2cbc3c9a48c2d7c3a9a9648a0992788efd.
BOOT shim/out/dreamlte-xnu-0243.img,18,466,832bytes,SHA256:
462b9ce89d827ca3adddd48ba7e4ff25d5ad1723556f367cc43f9c7b88b5930b.
Original header/components,payload/partition fit PASS. USB Download Mode
transition from0242 PASS without buttons to device083. Heimdall BOOT-only
upload100%,exit0,rebooted. Host journal083 disconnect11:22:26local; initial
25second observation sees no XNU/Samsung USB and subsequent journal still
ends there. Requested precise screen line including raw/locked fields before
any reset/replug. Preserve this boot pending that evidence. Private logs and
manifest under ci-44715311214. No VM or automatic USB fix claimed.

## 0242 comparison boot and replug: retained log PASS — 2026-11-20

After requested comparison restart,user reports cable replug. Host enumerates
XNU device082 on port3 at11:13:02local; host ECM address configured. Exact
EP0,3/3ping and198bytes identifiable XNU UDP PASS. Retained EP0 console
PASS,403,980bytes saved privately under ci-44711756509/restart-retained-console.log.
This boot passes pai=2bfd at attempt1295,PA0x882bfd000,VA0xfffffff02e3fd000:
pvh acquired,PTE committed,PV inserted,status0,unlock completed,return0.
Page-array mapping/frame initialization complete. This proves the same
physical-page lock can pass,not why the previous boot stopped.

USB trace shows reset/full-speed conndone then six zero-frame poll reports
before subsequent reset/high-speed conndone and setup traffic. Host had no
new enumeration until replug. Trace has no timestamps and cannot prove the
exact cable boundary,but captures the pre-enumeration idle period missing
from the previous0241 trace. Automatic attachment is not fixed. Preserve
live082 for USB Download Mode when verified0243 is ready; exact CI still
running. No reset or flash initiated by this host check.

## 0243 exact CI building — 2026-11-20

CI44715311214 in_progress at e6e463fa5eb34448aba98a4b3eb250e98b0a7dc5.
Private prepare-0243.py waits exact successful run,verifies and packages;
it never flashes.0242 remains installed; requested comparison restart and
screen/replug evidence pending. Both startup reliability and automatic USB
remain unresolved. New0243 trace is diagnostic only.

## 0242 physical stop at PVH lock acquisition;0243 snapshot prepared — 2026-11-20

User's exact last screen line: `DREAMLTE VM: pvh lock begin paj=2bfd`.
0242 source spells the field `pai`; preserve the reported spelling above.
This marker is immediately before pvh_lock(pai),with no acquired marker
reported. It narrows the stop to acquisition or its immediate surrounding
execution; it does not prove lock ownership,corruption or a WFE cause.
PVH bit61 is in each page's mapping-head entry; pmap data bootstrap zeros
that table. hw_lock_trylock_bit uses LL/SC and may WFE on a set bit. No raw
entry value was included in0242. The earlier1280 interval remains consistent
with this evidence,not an established exact call count for this boot.

Prepared0243 adds read-only slot/PA then raw-entry/lock-bit snapshots before
this call. It neither clears a held bit nor bypasses locking. Syntax and
actual ARM64 object compile PASS; patch zero-fuzz round trip PASS;164patch
profile generated. First object attempt lacked its output directory; after
creating it,the actual compile passes. No VM fix claimed.
Requested one restart of installed0242 with cable attached; if USB poller,
replug once and retrieve retained trace. No new flash yet. USB attachment
remains a separate unresolved failure; do not infer a USB cause from this
pre-USB stop. Screen report resolves the previous missing-evidence blocker.

## 0242 blocked pending screen checkpoint — 2026-11-20

Third consecutive post-flash observation confirms no XNU/Samsung USB;
port3 journal still ends at081 disconnect. No live build/preparation/flash
remains. Cannot retrieve retained console before enumeration or distinguish
VM stop from USB failure without the requested physical screen checkpoint.
Goal blocked pending that observation or restored USB,not complete. Preserve
installed0242/current boot; no further reset,replug or write issued.

## 0242 host follow-up; preserve current screen evidence — 2026-11-20

Host recheck still finds no XNU1209:0001 or Samsung04e8:685d. Port3
journal ends at device081 disconnect10:52:07local. Preparation and flash
processes are terminal; no build or transfer remains to wait on. No new
reset,replug or partition write. Last screen checkpoint remains pending;
without it,VM failure and USB attachment failure cannot be distinguished.
Preserve installed0242 and this boot until that observation arrives. Both
reliability requirements remain unresolved.

## 0242 verified and BOOT flashed; screen checkpoint pending — 2026-11-20

Exact CI44711756509 SUCCESS at583266032fdd7e97effb14e4904302ed671a4078.
12 source files,11 symbols,89 linked diagnostics/profile PASS.
Kernel SHA256:0024cc2cc0a8cbe65cec400130d6830419d3652a1d2ad1c09261924d26dcb689.
BOOT shim/out/dreamlte-xnu-0242.img,18,466,832bytes,SHA256:
c4e844d1421209943c83cffd516e8dfe4159ba1147f604e46f49483fe3f530e9.
Original header/components,payload and partition fit verified. Live0241
USB Download transition PASS without buttons to device081 on same port.
Heimdall BOOT-only upload100%,exit0; reboot/disconnect10:52:07local.
First25second host observation: no XNU/Samsung USB; journal ends at081
disconnect. Exact screen checkpoint requested before restart/replug.
0242 is diagnostic only; no VM or automatic USB fix established. Preserve
this boot pending screen evidence. Private preparation/verification/transition/
flash logs under ci-44711756509. User confirms0241 needed cable replug.

## 0242 exact diagnostic CI dispatched — 2026-11-20

CI44711756509 dispatched at583266032fdd7e97effb14e4904302ed671a4078.
Private prepare-0242.py waits exact run/head,verifies and packages;never
flashes.0241/device080 remains live; preserve connection for USB Download
Mode when the next verified image is ready. User confirms0241 enumeration followed a cable replug; automatic USB
attachment remains broken. No new reboot/flash this step.

## 0241 repeats1280 stop; restart retained console recovered — 2026-11-20

User reports the same last line again,verbatim:
`DREAMLTE VM: pmap enter count=1280 va=0xffffffff034fee000 pa=0x882bec000`.
This0241 boot stopped before USB; retained EP0 cannot recover it. User
acknowledges requested restart. A subsequent boot enumerates device080 at
10:29:16local. User subsequently confirms a cable replug was required;
automatic attachment is not claimed. Actual0241 retained
EP0 retrieval PASS,292,601bytes saved privately in ci-44707721507/
restart-retained-console.log. Exact EP0,3/3ping and163bytes XNU UDP PASS.
The successful restart maps5,745,696byte page array with contiguous physical
pages; count1280 VA0xfffffff0579ee000 PA0x882bef000,then1344 and mapping done.
USB inherited isolation0,REFSEL00080000,PHY CLK801b0049,UTMI00000060;
prerequisites/wake/endpoints pass. Trace contains resets/speed1 then speed0
and host setup; it has no timestamp proving when any cable action occurred.

Prepared0242 diagnostic: detailed stages for attempts1216..1407 plus first
entry,including PV insertion,PVH unlock and pmap unlock/return. No mapping
semantics changed; per-attempt logs distinguish the previous64-call interval.
Actual ARM64 syntax/object compile PASS; exact0241 pmap source plus0242
patch matches compiled input with zero fuzz/offset.163-patch profile staged.
VM cause and automatic attachment still unresolved. Preserve live080 pending
next verified trial; do not claim the new trace is a fix.

## 0241 host follow-up still awaits screen checkpoint — 2026-11-20

Rechecked current host state: no XNU1209:0001 or Samsung04e8:685d;
USB journal still ends at device079 disconnect after the0241 flash.
No new reset,replug or partition write. Previous turn made concrete progress
by installing verified0241; this follow-up cannot distinguish a VM stop from
USB attachment failure without the pending physical screen report. Preserve
installed0241 and its current boot. Both goal requirements remain unresolved.

## 0241 verified and BOOT flashed; screen evidence pending — 2026-11-20

Exact CI44707721507 SUCCESS at7cb2d6780f59bdfe59648f67df1728fbdfd8b797.
12 source files,11 linked symbols,84 linked diagnostics and profile PASS.
Kernel SHA256:4fa1d3ada6cbf4b3242f9530ca48b98b8c9dc1277376b0c02abb820d3cce8b25.
BOOT shim/out/dreamlte-xnu-0241.img,18,466,832bytes,SHA256:
3c31bf0c15e1d4eadc1f0d03d90c453c90b8600cf0155758f82d9535c10c5765.
Original header/components,payload and partition fit verified. Live0240
USB Download Mode transition PASS to same port/device079 without buttons.
Heimdall wrote BOOT only100%,exit0,rebooted at10:24:31local. First30second
host observation sees no XNU or Samsung USB; journal ends with079 disconnect.
Requested exact screen line before restart/replug.0241 now installed; preserve
this boot pending that evidence. Retained-console retrieval not yet physically
tested; no VM or automatic USB attachment fix claimed. Private preparation,
manifest,download-transition and flash logs under ci-44707721507.
Next: if USB poller,replug once then retrieve retained startup trace; if VM
stall,record its exact marker before requesting a comparison restart.

## 0241 pending; 0240 USB remains verified — 2026-11-20

Repeated live0240 check after replug: exact EP0 PASS,3/3ping PASS,
163bytes identifiable XNU UDP PASS. Device078 remains attached; no reset
or flash issued. Exact0241 CI44707721507 still building at7cb2d67.
Historical Android dmesg records MUIC CONTROL1 open0x80 followed by write
and reads0x89; live DT places MAX77865 on HSI2C0x10970000. This supports
investigating external data routing but does not measure the XNU switch
state. Pinned Samsung I2C source saved privately for reference; no I2C
transaction or switch write attempted. docs/dreamlte-usb.md records the
limits. Wait for exact0241 verification/package,then BOOT trial and retained
startup capture. Sporadic VM stops and automatic USB attachment unresolved.

## 0241 retained startup console diagnostic prepared — 2026-11-20

CI44707721507 dispatched at7cb2d6780f59bdfe59648f67df1728fbdfd8b797.
Private prepare-0241.py waits exact run/head,verifies and packages;never flashes.

Current0240/device078 remains live after replug: EP0,3/3ping and163bytes
XNU UDP PASS on repeat check. No new reset or flash. Added read-only EP0
requests52(metadata,DLOG+little-endian length) and53(explicit offset,1..512
bytes) to retrieve the reserved append-only2MiB startup console after a
replug. Independent offsets do not consume UDP state; these reads suppress
their own setup printf to avoid filling the trace. Host snapshots length
once and rejects short reads/invalid metadata. Arbitrary memory inaccessible.
Actual console readers/request helper pass full-buffer,64KiB offset and
invalid length/offset tests; reboot completion/cancellation suite PASS.
ARM64 syntax and actual object compilation PASS. This is diagnostic only,
not a VM or USB attachment fix. Next exact CI,verify/package and BOOT trial;
then retrieve full startup evidence after any required replug.


## 0240 cable replug restores verified USB — 2026-11-20

After reporting the USB poller on restarted0240,user confirms cable replug
without another restart. Host enumerates1209:0001 device078 on port3 at
09:32:08 local; existing host profile automatically supplies192.168.7.1/24.
Exact EP0 descriptors/status/configuration PASS,3/3ping PASS,and198bytes
recognized XNU UDP console PASS. USB reboot capability query returns exact
protocol1 normal/download response. No actual reboot command issued on0240
in this check. Private logs:ci-44695365296/restart-replug-check.log and
restart-replug-console.log. Console contains requested setup transfers and
ue0 rx47 tx88 frames. This isolates cable replug as attachment recovery on
this already-running boot; it does not fix automatic initialization.
Preserve live0240/device078 for further investigation. No new partition
write. Download transition was physically verified on0239;0240 capability
alone does not retest that transition. First0240 VM stall remains separate.

## 0240 restart reaches USB poller without host attachment — 2026-11-20

User confirms restarting installed0240,then reports
`SWEET USB: ue0 rx 0 tx 0 frames`.
This separate boot progressed beyond page-array mapping into the USB poller;
the earlier first-boot pmap stop did not recur on this restart. It does not
establish reliable startup or working USB. Host sees no1209:0001/noECM,
and no new port3 USB journal entries. Requested one cable replug without
another restart to isolate attachment recovery and obtain console evidence.
No new build,flash or partition write.0240 remains installed. USB Download
Mode passed on0239; automatic USB return after reboot remains unresolved.

## 0240 physical stop in later page-array pmap calls — 2026-11-20

User reports last visible line verbatim:
`DREAMLTE VM: pmap enter count=1280 va=0xffffffff034fee000 pa=0x882bec000`.
This supersedes the missing-screen blocker. The marker is printed on entry
to pmap_enter_options_internal every64 calls during freeable page-array
mapping; detailed first-entry markers therefore did not catch this later
stop. It narrows the unreported interval to entry counts1280..1343 or work
between entries,before USB initialization. It does not identify the failing
instruction or prove1280 mapped pages: the outer pmap wrapper retries
KERN_RESOURCE_SHORTAGE/KERN_ABORTED and increments this counter per attempt.
Host still has no XNU/Samsung USB. Requested one restart of installed0240,
keeping cable connected,to compare startup without a new flash. Await
screen/USB evidence. No mapping/USB fix inferred; no new partition write.

## 0240 blocked on physical screen evidence — 2026-11-20

Third consecutive post-flash check confirms the same blocker: no XNU or
Samsung USB,noECM; journal ends with077 disconnect. CI and preparation are
terminal; no flash process remains.0240 is installed and must be preserved
until its last visible screen checkpoint is reported. Without that evidence
we cannot distinguish a pre-USB VM stall from a USB attachment failure or
select a justified next trial. Routing source review yielded a hypothesis,
not a demonstrated fix. Goal blocked pending screen report or restored USB;
not complete. USB Download Mode passed on0239; automatic reboot attachment
remains unresolved. No partition writes or new reboot attempts this check.

## 0240 follow-up host check — 2026-11-20

Rechecked after flash: no1209:0001,no04e8:685d,noECM. Host journal still
ends at Download077 disconnect. No live CI/preparation remains. Previous
turn made progress:0240 was built,verified,flashed and committed. Current
physical screen report remains pending; no reboot/replug or new flash.
Pinned MUIC source review documented in docs/dreamlte-usb.md as a possible
USB routing lead,not a live register measurement or established cause.
Source COM_OPEN=0x80,COM_USB_AP=0x89,CONTROL1=0x19,MUIC7-bit address0x25.
No I2C writes attempted. Goal remains incomplete: USB Download Mode was
physically verified on0239; automatic USB return after reboot still fails.

## 0240 verified and BOOT flashed; screen evidence pending — 2026-11-20

Exact CI44695365296 SUCCESS at7ba1affe64c3141e9fca8bf18f4ae9eb614fae40.
12 source files,11 linked symbols,84 diagnostics and profile PASS.
Kernel SHA256:71d37b4134b68accedaded112e116a918eaffe00dca59fc9e2dcf2e6f1a488e3.
BOOT shim/out/dreamlte-xnu-0240.img,18,466,832 bytes,SHA256:
004d71e12d5720d5577508c9e4ebfebcc5a86635d15e15ea5ef5997b88c81126.
Original BOOT header/components,payload and partition fit verified.
Heimdall used Download Mode077,wrote only BOOT100%,exit0 and rebooted.
First25second host observation sees no XNU/Samsung USB or ECM interface;
journal ends with077 disconnect at08:47:20 local. Exact last screen line
requested; do not restart/replug before this observation.0240 installed.
New checkpoints are diagnostic only. VM reliability and normal-reboot
USB attachment remain unresolved. No live build/preparation/flash remains.

## 0240 page-array pmap diagnostics prepared — 2026-11-20

CI44695365296 dispatched at7ba1affe64c3141e9fca8bf18f4ae9eb614fae40.
Preparation research/dreamlte/prepare-0240.py waits for this exact run/head,
then verifies and packages; it never flashes. Process currently building.

Phone remains in Samsung Download Mode 077; 0239 is installed. Completed
partial local diagnostic edits: removed a duplicate declaration and verified
that the page-array mapping flag is cleared immediately after the mapping
loop. Only the freeable page-array allocation enables diagnostics. Detailed
checkpoints cover the first pmap entry; progress prints every 64 entries.
No mapping, allocator, USB or MUIC behavior is intentionally changed.
Overlay applies with zero fuzz to exact CI44550208083 sources and reproduces
the reviewed inputs byte for byte. ARM64 syntax checks and local object
compilation of pmap.c and vm_resident.c pass using system clang and exact
0239 CI compile flags. These checks do not establish hardware reliability.
0240 source hashes, linked diagnostic and symbol requirements updated.
Next: exact S8 CI build, content verification, preserved-component packaging,
and authorized BOOT-only trial. VM stall and USB automatic return unresolved.

## 0239 USB Download Mode verified; normal reboot still needs replug

After the first 0239 boot stalled during `pmap_startup` page-array mapping,
user restarted the same BOOT with the cable left connected. The screen then
showed these lines:
`SWEET USB: event 0x00000101`,
`DREAMLTE USB: DP pullup 1 UTMI=00000460->00000660`,
`SWEET USB: bus reset`,
`SWEET USB: event 0x00000201`,
`SWEET USB: connected, speed 1`,
followed by `SWEET USB: ue0 rx 0 tx 0 frames`, which keeps repeating.
User confirms no cable replug since the restart.

Before replug, the host saw no USB device on port 3. The user then replugged
the cable; device 075 enumerated and the host profile supplied
192.168.7.1/24. EP0 descriptors/status/configuration, three pings and XNU
UDP console text (163 bytes) passed. This demonstrates recovery after replug,
not automatic host attachment.

## 0239 flashed; first boot stalls during page array mapping

CI 44550208083 passed at 326cc843fddb6cfe059b141ffae6f1691c83a4ac.
Verified 11 source files, 9 symbols, 68 diagnostics and preserved BOOT
components. Kernel SHA-256:
`f2dc9955715e9c6067855594e3a6efa4959ba67d7b8e41f177269abd23194a71`.
BOOT image `shim/out/dreamlte-xnu-0239.img` (18,466,832 bytes), SHA-256:
`819b10f829954bd5fd3b03f23d378e01f5cfd8948b5b8111cb3d6913f6713e77`.
Heimdall wrote only BOOT from USB-requested Download Mode device 074 and
rebooted successfully. No host attachment or UDP console on this boot.

User reports the last visible line verbatim:
`DREAMLTE VM: page array map va=0xffffffff0666ee000 ppn=882aec`.
The checkpoint prints before `pmap_enter` every 2 MiB, so this narrows the
stall to page array mapping without identifying the exact call. It precedes
USB initialization; this boot cannot test the new pull-up sequence.
User initiated a restart of the same 0239 BOOT with the cable connected.
The first boot capture was empty; the restart is a separate observation.

USB normal reboot command on device075 was acknowledged. Captured XNU UDP
shows request40/51, then `DREAMLTE USB: reboot status ep=1 flags=c mode=1`.
Host logged disconnect at16:31:48 local and saw neither XNU nor Samsung
enumeration during the120-second same-port check; tool correctly reported
normal re-enumeration NOT verified. The cable was subsequently replugged,
restoring device 076 and the host address; EP0/ping/console checks passed
again (198 console bytes). This confirms the failure is specifically the
normal reboot's automatic USB return on this trial.

From that replugged 0239 session, `download --timeout 45` was acknowledged
and the same physical port enumerated Samsung `04e8:685d` device 077 in
Download Mode. This is a verified buttonless transition on 0239; no partition
was written for the mode transition. Host currently sees Download Mode 077.
Automatic USB attachment after a normal reboot remains unresolved. First
0239 boot also stalled in page-array mapping; a manual restart progressed
past that checkpoint on this trial, so the intermittent VM stall remains
unresolved as well.

## 0239 candidate matches Samsung DP pull-up sequencing — 2026-11-19

0239 exact CI44550208083 dispatched at326cc843fddb6cfe059b141ffae6f1691c83a4ac.
Preparation research/dreamlte/prepare-0239.py waits exact run/head and verifies
sources/profile/preserved BOOT components; never flashes. Download074 ready
from verified USB command. Ten USB suites and RAM console suite PASS.
0238 was installed at dispatch; later hardware outcomes are recorded above.



0238 USB download mode074 is physically verified above.0239 follows pinned
Samsung gadget_pullup/reset/conndone and CAL enable/disable_dp_pullup:
clear PHYUTMI bit9 after endpoints and before RUN_STOP, set after USB reset
address clearing, clear on high-speed connect. Only bit9 is changed, exact
readback required, all-ones/mapping failure refused. Session force-valid
setup before endpoints remains. No clock/PLL/CMU/port switch, timer retry,
watchdog or external MUIC programming. This is an unproven attachment fix.
Actual ARM64 compile, source-derived131072 field-preservation cases and
invalid/mismatch refusal PASS. Reboot event suite remains PASS. Exact0238
patch application equals compiled0239 input. CI and BOOT trial outcomes are
recorded above: Download Mode passes without buttons; normal reboot does not
restore host USB automatically. First boot intermittent page-array stall
also remains under investigation.

## 0238 USB Download Mode VERIFIED; normal boot attachment needs replug — 2026-11-19

User confirms USB normal command visibly restarted phone and new boot reached
SWEET USB ue0 rx0 tx0 frames. Host had no attachment, so normal reset works
but automatic attachment fails before enumeration. User then explicitly
replugs cable: same0238 boot appears1209:0001/073, automatic host IP/profile,
capability/EP0/3ping PASS.23366bytes of XNU console recovered privately as
ci-44540095593/normal-reboot-replug-console.log. It shows initial DSTS00920001,
zero counters then real bus resets/connected speed0/setup after replug.

Actual USB download command ACK, captured status ep1 flags=c mode2, and
same physical port enumerates Samsung04e8:685d/074. Host tool PASS. NO buttons,
no flash, no partition write for this transition. Download half of objective
is physically verified. Current phone is in Download Mode074; preserve for
next BOOT trial. Normal reboot auto-attachment and intermittent VM startup
remain unresolved; do not mark full goal complete.

Pinned Samsung gadget_pullup enables by clearing PHYUTMI.VBUSVLDEXT via
SET_DPPULLUP_DISABLE before RUN_STOP. USB reset handler enables that bit;
connect-done and wake handlers disable it again. Current XNU instead holds
bit9 high before RUN_STOP and leaves it high at reset/connect. This is a
source-backed startup/session difference worth a scoped BOOT trial; it is
not yet an established root cause. External MAX77865 MUIC/S2MM005 switching
also exists in live DT; no unsupported I2C programming has been attempted.

## 0238 normal USB reboot passes completion gate; return absent — 2026-11-19

User supplies resources assigned in16/out16 and running DSTS00920001 after0ms,
DMA882cb1000 from first0238 boot. Host subsequently sees1209:0001/072,
capability PASS, automatic192.168.7.1/24, exact EP0 and3/3ping PASS. Whether
user replugged before072 appeared is explicitly requested; do not infer
spontaneous startup or a replug requirement from this sequence alone.

Actual USB normal command receives successful status. Captured live UDP:
setup c0 50 0000 8895 len8; setup40 51 0000 8895 len0;
DREAMLTE USB: reboot status ep=1 flags=c mode=1.
This physically confirms IOC/LST nonzero success and0238 completion fix.
Host journal072 disconnected at15:35:50 local; no re-enumeration within
120seconds. Command correctly returns failure instead of false success.
Phone reboot screen/current last line requested to distinguish successful
reset with failed boot/link from an incomplete reset. No download command
tested yet; no full normal-reboot success. USB unavailable at latest check.
Private logs ci-44540095593/first-usb-check.log, normal-reboot-1.log and
normal-reboot-1-console.log.0238 stays installed; no new flash selected.

## 0238 reaches USB poller with zero traffic — 2026-11-19

User reports SWEET USB: ue0 rx0 tx0 frames on current0238. This proves
execution beyond pmap_startup into the USB poll thread; this boot is not
stopped at the previous VM entry marker. It does not prove electrical
attachment, enumeration or an operational USB link. Host still sees no
1209:0001/ECM; journal only Download071 disconnect. Requested preceding
running DSTS/bus reset/connect/setup messages before touching the cable.
Keep current boot for link evidence. No new flash/build/reset performed.
Intermittent VM issue remains separate;0238 checkpoints did not establish
a reliability fix. USB reboot completion fix awaits runtime verification.

## 0238 first boot no enumeration; internal VM marker requested — 2026-11-19

Bounded45second host check: no1209:0001 and no ECM; kernel journal shows
Download071 disconnect without subsequent connect. Current0238 screen
result requested: page array allocate/map or frame init line and numbers,
or exact earlier marker. Preserve this boot until physical result; do not
assume the0237 marker repeated. No new flash/build selected.0238 installed.
USB status completion fix remains hardware untested; intermittent boot
reliability remains unresolved. No startup success inferred from CI.

## 0238 verified and BOOT flashed — 2026-11-19

Exact CI44540095593 SUCCESS atc84a677953a719be67710fa9eae76321969b77c9.
11sources/9symbols/64diagnostics/profile PASS. Kernel SHA256
27095649263ec7ebee74d5c95be15a30f64b6fe4e34e63cf991a0d2f3d0f10fa.
BOOT shim/out/dreamlte-xnu-0238.img,18,464,784B,SHA256
a9eebc0fe007a1c538a6fb2fec13a31e36a64aebf2bf92fd19b54feb81541458.
Original BOOT header/components/payload/fit/hash verified. Fresh Download
Mode071 accepted BOOT100%; Heimdall exit0/reboot. Only BOOT written.
0238 installed. First USB observation pending; new status flag fix and
normal/download reboot remain physically unverified. New VM markers are
diagnostic, not a fix for intermittent startup. No live CI/flash/preparation.

## 0237 restart/reconnect works;0238 fixes reboot completion gate — 2026-11-19

User confirms0238 Download Mode ready; host sees fresh04e8:685d/071.
Exact CI44540095593 still Build in progress. Preparation32691 remains live
waiting for the same run. No flash until exact artifact verification.
Removing all DREAMLTE diagnostic blocks from old/new vm_resident.c yields
identical source, confirming0238 has no allocator behavior change.


0238 exact CI44540095593 dispatched atc84a677953a719be67710fa9eae76321969b77c9.
Preparation research/dreamlte/prepare-0238.py verifies exact run/head,
source/profile and preserved BOOT components; never flashes.0237 remains
installed, enumerated070. Fresh Download Mode requested for corrected image.
Normal reboot0237 acknowledged but120second same-port check failed; do not
repeat that installed command expecting a different result. Goal resumed
with physical evidence and new implementation progress; no VM fix claimed.


User reports last screen DREAMLTE VM: pmap_startup enter, then restarts0237
and reconnects USB. Host enumerates1209:0001/070; automatic MAC-bound host
profile supplies192.168.7.1/24 with no manual address/setup command. Exact
EP0 reboot capability PASS. Full checker EP0/3ping/198bytes XNU UDP PASS.
Actual USB normal reboot request acknowledged but no reset/re-enumeration
in120seconds; same070 still passes EP0/ping/199bytes XNU UDP. These private
logs are in ci-44533145336. No successful reboot command claimed.

Root source defect found:0237 requires XferComplete status==0. Pinned
Samsung core.h defines BUSERR bit0/SHORT bit1 and normal IOC bit2/LST bit3;
nonzero is not necessarily error.0238 accepts completion without BUSERR/
SHORT, prints current reboot completion flags, retains status-before-reset
and100tick delay/cancellation. Actual ud_event harness now tests all16 flag
combinations/both reboot modes/reset/disconnect and rejects old0237.
ARM64 sweet_usb.c and vm_resident.c compile PASS.

Intermittent pre-USB stop is still NOT fixed. New bounded DREAMLTE-only
checkpoints locate page-array allocation, mapping every2MiB, frame init
first/every32768pages and completion, instead of guessing a VM workaround.
No allocator logic, reset retry, watchdog or memory range policy changed.
Restart and reconnect both occurred, so neither is isolated as the recovery.
0237 installed;0238 CI/BOOT test next. All non-BOOT partitions preserved.

## 0237 restart/reconnect restores USB; reboot tests next — 2026-11-19

User reports failed0237 boot last visible DREAMLTE VM: pmap_startup enter,
then confirms restarting the same installed image and plans USB reconnect.
Host now enumerates1209:0001/070; exact EP0 capability query PASS protocol1
normal/download. Interface enp0s20f0u3 automatically has192.168.7.1/24,
without running host setup/address commands. This supersedes blocked state.
Restart and reconnect were both user actions, so do not isolate which was
required. Last screen marker does not prove the exact stall instruction.
Current USB console capture and actual USB reboot tests in progress.

## 0237 verification blocked on physical screen evidence — 2026-11-19

Revalidated across three consecutive goal turns: no1209:0001, no04e8:685d,
and no ECM interface. Latest journal ends at Download069 disconnect.
Previous continuation made no implementation progress. No live build,
preparation or flash can resolve this. Physical screen report is missing.
Preserve0237 until its last visible line is reported; no specific startup
fault is established. Both hardware gates remain unverified: automatic USB
after phone reboot and USB-requested Samsung Download Mode. Goal blocked
pending the physical observation or a newly available USB connection.
No new flash or partition writes. Resume from current0237.

## 0237 first boot: no host enumeration; screen report pending — 2026-11-19

Heimdall flash completed BOOT100%/exit0/reboot. Two bounded30second host
observations found no1209:0001. Kernel journal shows Download Mode069
disconnect and no subsequent USB connect attempt. No ECM interface exists;
this is earlier than host address activation, not evidence that the new
NetworkManager profile failed. Physical last screen line requested.
Exact0236/0237 compiled archives have identical VM/startup/BSD init sources,
and identical sweet_usb_probe and sweet_usb_gadget_start implementations.
New EP0 reboot logic cannot execute until a host request, but code-layout
or reboot-state effects are not ruled out. Do not attribute this boot to
the historical0235 pmap stop without the current screen evidence.
0237 installed; no live CI/preparation/flash. Preserve current boot until
its physical result. Goal remains active: neither reboot command nor
post-phone-reboot automatic USB has passed hardware verification yet.

## 0237 verified and BOOT flashed — 2026-11-19

Exact CI44533145336 SUCCESS at4eef21e2fc5ea34c48fc0c24ca79e1fe4e558e61.
11sources/9symbols/57diagnostics/profile PASS. Kernel SHA256
fb89c3a1cca9b61290217736b17f32b3dd1a4103ed3de7c584959b1df43261af.
BOOT shim/out/dreamlte-xnu-0237.img,18,464,784B,SHA256
381e53c469821250f4c3b36b72d6a9750a4d8978d877e9e500948de03114a9bd.
Original BOOT header/components/payload/fit/hash verified. Fresh Download
Mode069 accepted BOOT100%; Heimdall exit0/reboot. Only BOOT written.
0237 now installed. Initial host sample has no1209:0001; waiting for boot,
not evidence of a USB failure yet. Runtime capability, normal reboot and
Download Mode command remain untested. No live CI/preparation/flash.

## 0237 USB reconnect and buttonless reboot candidate — 2026-11-19

0237 exact CI44533145336 dispatched at4eef21e2fc5ea34c48fc0c24ca79e1fe4e558e61.
User confirms initial manual Download Mode; host sees fresh04e8:685d/069.
Preparation research/dreamlte/prepare-0237.py waits exact run/head, verifies
compiled source/profile and preserved original BOOT components; never flashes.
0236 remains installed. No0237 physical test yet; keep fresh Download Mode.


Previous goal turn established working0236 USB. This turn installs persistent
host networking and adds an EP0 reboot protocol. Host was still1209:0001/068,
with generic NetworkManager shared192.168.42.1 plus manually added7.1.
Installed DREAMLTE-XNU-USB profile, MAC-bound02:00:5e:77:ee:01, static
192.168.7.1/24, autoconnect priority100, no default route/DNS/IPv6. Actual
EP0 and3/3 ping PASS after activation. Reconnect selected the same profile;
full phone reboot recovery still requires physical verification. Console
helper no longer disables NetworkManager. Idempotent installer:
sudo tools/dreamlte-usb-host.sh

0237 adds strict device-vendor EP0 capability0x50/index8895 and reboot0x51:
value0 normal/value1 download, zero payload. Reset armed only after
successful EP0 status completion, delayed100 poll ticks; USB reset or
disconnect cancels. Samsung pinned3cfb914 sec_reboot.c/sec_ext.h supply
INFORM2=12345678 and INFORM3=12345670(normal)/12345671(download), offsets
808/80c; live reboot node PMU16480000; exynos_reboot.c SWRESET offset400.
Only volatile PMU writes, no partition writes. Omits Linux ACPM/DFD
coordination: successful hardware reset/bootloader mode is UNPROVEN.
Host tool checks capability first, then same-port re-enumeration:
sudo python3 tools/dreamlte-usb-reboot.py normal
sudo python3 tools/dreamlte-usb-reboot.py download
Use status for a read-only capability query.

Actual ARM64 compile, nine USB source-derived suites, RAM console sender
and UDP receiver suites PASS.0236 remains installed. One initial manual
Download Mode entry requested because0236 lacks the command. No new flash.
Preserve RECOVERY/bootloaders/EFS/CPEFS/USERDATA and all non-BOOT partitions.
Goal stays active until normal reboot restores USB automatically and USB
download command physically enumerates Samsung04e8:685d.


## 0236 WORKING XNU USB console verified — 2026-11-19

User reports prerequisites ISOL00000000->00000001 and
REFSEL00000000->01000000; SWEET USB running DSTS00920001 after0ms,
DMA882cae000. Host now enumerates1209:0001 device068 with CDC-ECM
interface enp0s20f0u3, expected MAC02:00:5e:77:ee:01 and verified USB parent.
Host initially had192.168.42.1; added192.168.7.1/24 and brought interface up
using available noninteractive sudo. No new flash or partition writes.

Actual sudo host checker PASS: device/config descriptors, status and active
configuration over EP0; exact ECM endpoints;3/3 ICMP replies from192.168.7.2
with0% loss;2373 bytes identifiable XNU SWEET USB event/setup text received
from192.168.7.2 on UDP5140 over30seconds. No USB-console success inferred
from build or ping alone: captured text includes GET_DESCRIPTOR/GET_STATUS/
GET_CONFIGURATION handling. Output log and full checker result remain private
at research/dreamlte/ci-44526044672/xnu-usb-console.log and
host-console-check.log; updated prepared-boot.json records log hash/results.

Working checkpoint0236 CI44526044672/sourcebf796ff, BOOT SHA256
7e1ec3f1e5da1a365302b894ebb0d1469126f32daad6fc2f78568cc0c0c1d36d.
Preserve this installed BOOT. Both missing prerequisite fields were corrected
in one trial, so success does not isolate their individual contributions.
The transport is USB Ethernet carrying kernel output, not CDC serial and
not an interactive shell. Host listener: tools/sweet-usbnet.sh LOGFILE
(configures192.168.7.1 and listens UDP5140; sudo required for interface).
Reverify: sudo python3 tools/dreamlte-usb-check.py --interface enp0s20f0u3
--console-seconds 30 --console-log <private-path>. Interface name may change;
match expected MAC and USB parent. Stop any other5140 listener before checker.
Goal completion gates enumeration/control/bidirectional data/XNU text PASS.
UFS mounting, iOS userspace and GUI are separate and remain unverified.


## 0236 verified and BOOT flashed; prerequisite-enable result pending — 2026-11-19

Exact CI44526044672 SUCCESS atbf796ffd38b3d065ad7e6da9d51ae761e32643cb.
11sources/9symbols/55diagnostics/profile PASS. Kernel SHA256
d56e41c899bf18364ea79f3597d8e6ef8beea10abad20d0dae00b580e1399703.
BOOT shim/out/dreamlte-xnu-0236.img,18,464,784B,SHA256
7e1ec3f1e5da1a365302b894ebb0d1469126f32daad6fc2f78568cc0c0c1d36d.
Original BOOT components/header/payload/fit/hash PASS. User confirms ready;
fresh Download Mode067 accepted BOOT100%, Heimdall exit0/reboot. Only BOOT
written. Exact artifacts/manifest/log research/dreamlte/ci-44526044672.
Immediately host has no1209:0001/ECM. Requested prerequisites ISOL/REFSEL
before/after and resources/running or failure/POLL; refusal/mismatch if
stopped earlier. New masked writes physically unverified; no USB success.
0236 installed, no live CI/preparation/flash. Keep this boot for evidence.


0236 CI44526044672 dispatched atbf796ffd38b3d065ad7e6da9d51ae761e32643cb.
Actual ARM64 compile; eight source-derived USB suites including new
prerequisite preservation/order/refusal checks; RAM reader/sender suite;
exact0235-source overlay equality PASS. Manifest11sources/9symbols/55strings.
Preparation research/dreamlte/prepare-0236.py verifies exact head/run,
source/profile and preserved BOOT components, never flashes. Fresh Download
Mode requested;0235 installed. New writes and USB operation untested.


## 0235 isolation/reference fields zero;0236 implements prerequisites — 2026-11-19

User reports DREAMLTE PREREQ inherited and prelog-exit both ISOL00000000,
REFSEL00000000. This supersedes the earlier apparent pmap-only stop as the
latest observed progress: USB probe and initial resource timeout path ran.
Do not infer how the earlier stop cleared or invent current POLL values.
Pinned Samsung PHY power-on releases PMU bit0; PHY init applies DT refsel
bit24 before CAL. Both measured prerequisite fields were missing.
0236 sets only PMU0x16480704 bit0 and selector0x10e5007c bit24 before the
existing PHY initialization, after exact ID/opt-in/stopped-core guards.
Reads both before writing, refuses all-ones, verifies isolation before
reference and exact reference readback before proceeding. No PLL/rate/
CMU/mux-policy tuning, endpoint reorder, timeout extension or retry.
Source-backed missing initialization, not proof of the cmd2 root cause.
0235 still installed; new hardware writes untested. BOOT-only trial next.


## 0235 last visible marker is pmap_startup entry — 2026-11-19

User reports DREAMLTE VM: pmap_startup enter and confirms it remains the
last visible line after30seconds. No USB/prerequisite line reported. Host
has no1209:0001 and no Download Mode. This locates the last observed output
before BSD USB initialization; it does not prove the exact instruction
that stopped execution or distinguish a VM stall from loss of output.
Exact0234/0235 compiled archives have identical vm_resident.c, arm_vm_init.c,
vm_init.c and startup.c.0235 code change is in sweet_usb.c, whose new
register reads execute later; no evidence those reads executed on this boot.
Image hash reverified. Next test: fresh restart of the same verified0235
BOOT to determine reproducibility before adding VM instrumentation or
attributing this to a USB register read. No new flash/build performed.
Preserve all non-BOOT partitions; console goal remains unachieved.


## 0235 verified and BOOT flashed; prerequisite readbacks pending — 2026-11-19

Exact CI44518477291 SUCCESS atc202064b5256360ee698b61d6bc9ebe71df1d19c.
11sources/9symbols/52diagnostics/profile PASS. Kernel SHA256
b387742111243afa2e59018df28c369426ac535dd67d4053bd6abbce10b08d60.
BOOT shim/out/dreamlte-xnu-0235.img,18,464,784B,SHA256
21c864542c8adf8fe47f251a7e8a76141d9adb6fb6d85400fed51d5cc94507b2.
Original BOOT components/header/payload/fit/hash PASS. Fresh Download
Mode066 accepted BOOT100%; Heimdall exit0/reboot. Only BOOT written.
Exact artifacts/manifest/flash log research/dreamlte/ci-44518477291.
Immediately afterward no1209:0001. Physical new reads unverified; requested
DREAMLTE PREREQ inherited and prelog-exit ISOL/REFSEL lines or last visible
line if earlier stop. No new clock/PMU/reference writes in this trial.
0235 installed; no live CI/preparation/flash. Working console unverified.
Keep this boot until physical report. CI took longer than0234 and had
transient API failures; same exact run completed without restart.


0235 exact CI44518477291 dispatched atc202064b5256360ee698b61d6bc9ebe71df1d19c.
Preparation research/dreamlte/prepare-0235.py verifies exact head/run,
source/profile and packages preserved BOOT components; never flashes.
Download Mode066 ready.0234 installed until verified0235 image is available.
Physical isolation/reference readbacks and USB console remain unverified.


## 0235 prerequisite probe prepared — 2026-11-19

0234 physical cmd2 timeout/POLL001b0048 all1000/wake0 is recorded.0235
adds read-only PMU USB isolation0x16480704 and PHY reference selector
0x10e5007c to existing clock snapshots: inherited before PHY setup and
pre-timeout before any framebuffer error printing. New line:
DREAMLTE PREREQ <stage>: ISOL=<value> REFSEL=<value>.
Expected fields from pinned Samsung/live DT: ISOL bit0=1 (isolation
released), REFSEL bit24=1. These readbacks are not clock measurements.
Mappings occur only after opt-in2/exact2.80a/stopped-core guards. No new
MMIO writes, command-order change, reset retry or active command reissue.
New read accesses untested on device. All seven USB source-derived suites,
RAM console suite, actual ARM64 compile and exact0234 overlay equality PASS.
Manifest11sources/9symbols/52diagnostics. Fresh Download Mode066 visible.
0234 installed; next exact CI and BOOT-only trial. USB console not working.


## 0234 physical result: quiet resource path still times out — 2026-11-19

User reports from0234:
    SWEET USB: ep0 cmd 0x2 timeout
    DREAMLTE USB POLL: first=001b0048 last=001b0048 exit=001b0048 n=1000 wake=0
    SWEET USB: endpoint 0 setup failed

Removing framebuffer output between STARTCFG and resource allocation did
not advance initial EP0 SETTRANSFRESOURCE. CLK31 remained clear at every
sample and pre-log exit, and no wake was attempted. This rejects the added
inter-command printing as a sufficient explanation/fix; it does not prove
all timing effects impossible or that clocks/PHY are electrically healthy.
No endpoint-resource progress or working USB console.0234 remains installed.
Result recorded; user asks for an explanation of last change, not a new
flash. Next evidence-based candidate is read-only PMU isolation/reference
selector sampling; no register write policy or next CI selected yet.


0234 bounded host observation completed:60 sysfs samples over120.14s,
no1209:0001 at any sample. Evidence saved privately in exact-run directory
host-observation.json. Current physical screen result still pending; no
reflash/new build. Goal active, not achieved. Next action depends on0234
resources/running or failed-command/POLL report already requested.


## 0234 host absent; remaining PHY prerequisite audit — 2026-11-19

Previous goal turn made progress:0234 source compiled, exact CI passed and
verified BOOT flashed. This continuation rechecked installed artifact/source
hash and host: no1209:0001/ECM and no Download Mode; no live build/flash.
Physical0234 endpoint/POLL result remains pending; do not replace its BOOT
before observing the timing trial. Host absence alone cannot locate failure.

Source audit: the exact0234 kernel maps CMUs and PHY, but never maps/reads
PMU USB isolation0x16480704 or PHY reference selector0x10e5007c. Pinned
Samsung phy_power_on releases PMU bit0; change_refclk applies the DT-selected
bit24 reference path before CAL initialization. Their current hardware state
is unknown; configured CMU gates do not prove either prerequisite. If0234
repeats resource timeout, read these two prerequisites before changing them;
do not blindly add PLL/reference or isolation writes. Corrected old map's
USB user-mux busy bit16 to bit7 per pinned cmucal-sfr.c; top mux busy stays16.

Reachability clarification: in exact0233/0234 source, CMU prelog-exit is
printed only after ud_epcmd times out and resource_clock is true; that
predicate requires ep0/cmd2/PAR0=1/PAR1=PAR2=0. Thus the user's0233 prelog-exit
lines imply this timeout path by code inspection. The raw0233 cmd/POLL
values remain unreported; this inference must stay separate from observations.


## 0234 verified and BOOT flashed; timing trial result pending — 2026-11-19

Exact CI44509055685 SUCCESS at560236930010a5b7b80065f17100b1bb60ba7248.
11sources/9symbols/51diagnostics/profile verified PASS. Kernel SHA256
fd856fbdb4477fea6813235a5ee4e93b1703e7c817058df5b7695691050615cc.
BOOT shim/out/dreamlte-xnu-0234.img,18,464,784B,SHA256
98805c1984e2e9fb281cf43a79422f6b0246be34db875ac8602887d1930ff037.
Original BOOT components/header/payload/fit/hash PASS. Download Mode065
accepted BOOT100%; Heimdall exit0/reboot. Only BOOT written.
Artifacts, manifest and flash log research/dreamlte/ci-44509055685.
Host immediately post-flash has no1209:0001 or ECM. Physical result pending.
Requested resources/running or current failed-command/POLL; keep this boot
visible. No new CI/preparation/flash live. No USB console success claimed.


0234 CI44509055685 dispatched at560236930010a5b7b80065f17100b1bb60ba7248.
Actual ARM64 compilation, wrapper/EP/resource/CSR/wake/clocks/PIPE/console
models and exact0233-source patch equality PASS. New resource regression
rejects pre-command console output. Manifest11sources/9symbols/51strings.
Preparation research/dreamlte/prepare-0234.py verifies exact run/head and
packages original BOOT components; never flashes. Download Mode065 ready.
0233 remains installed until verified0234 image exists. No USB success.


## 0234 removes framebuffer delay in resource setup — 2026-11-19

0233 PIPE change latched but endpoint setup still failed. Pinned Samsung
gadget.c and upstream v6.12 have no console output between STARTCFG and
resource allocation. XNU printed STARTCFG, three CMU lines and resource
entry there.0234 defers STARTCFG output until resources complete and
removes entry printing. Read-only entry snapshot, pre-timeout capture,
command values/order, one-issue rule and failure/POLL/CMU output remain.
This tests timing/interference; it is not an established root cause.
No new clock, PHY, CMU, reset or DMA policy. Hardware untested.
Host sees fresh Samsung Download Mode device065; no new flash yet.


## 0233 physical PIPE bit28 latches; endpoint setup still fails — 2026-11-19

User confirms PIPE config010c0002->110c0002. CMU prelog-exit unchanged:
BUSMUX10 USBMUX10 QCH003f0003; ACLK/REF/SUSP00200000;
TOPMUX2 DIV7 GATE00200000; endpoint0 setup failed.
DIS_RXDETP3 setting matches saved Android PIPE state but does not resolve
endpoint setup. These enabled clock-register settings still do not measure
oscillation/PLL lock or prove DMA. Current failed-command/POLL not included;
do not silently treat an earlier build's cmd2 result as a0233 observation.
Reverified exact0233 CI SUCCESS/source/profile11/9/52 PASS; host no1209:0001
and no ECM interface.0233 installed. No new build/flash selected pending
remaining source/command audit. Preserve current boot and protected partitions.


## Host console success gate added;0233 physical result pending — 2026-11-19

Previous goal turn made progress: verified0233 BOOT flash, exact image and
handoff committed. Current recheck still no1209:0001 or Download Mode;
EP0 checker reports zero gadgets. No current phone console text or PIPE
readback supplied. Do not infer0233 repeated0231's cmd2 failure, or reflash
before its physical result. No live CI/flash.0233 remains installed.

Enhanced tools/dreamlte-usb-check.py with optional bounded --console-seconds
and --console-log: requires exact ECM identity, EP0 checks, ping and actual
identifiable XNU UDP text from192.168.7.2. Real loopback tests PASS for split
markers, data equality, empty/foreign/unrelated packets and timeout; CLI
rejects invalid duration/missing interface. Host-only change; no new kernel
or hardware claim. Working USB console remains unverified and goal active.


## 0233 verified and BOOT flashed; PIPE trial result pending — 2026-11-19

Exact CI44503956468 SUCCESS at63349a0f3aae1f34cc282465b28748a9f7a4b193.
Preparation2652 finished;11sources/9symbols/52diagnostics/profile PASS.
Kernel SHA256ca505ccd8d0cd6e7ae69717a2384360b4c4366ee8218501c67be533d1ea194be.
BOOT shim/out/dreamlte-xnu-0233.img,18,464,784B,SHA256
1cc6b8bb73f31da1a90e41a1dc449a4487f1bd4ceff449ee78124e8f2fd23486.
Original BOOT components/header/payload/fit/hash PASS. Fresh Download
Mode064 accepted BOOT100%; Heimdall exit0/reboot. Only BOOT written.
Exact artifacts/reviewed manifest/flash log research/dreamlte/ci-44503956468.
Host post-flash no1209:0001 or Download Mode; EP0 checker fails absence.
Requested PIPE config before/after and resources/running or failed command/
POLL from this same boot.0233 installed; physical bit28/readback and endpoint
progress unverified. No USB console success. No live CI/preparation/flash.
Preserve current boot until physical result; no non-BOOT partition write.


User clarifies WHEN READY was a joke and confirms Download Mode.
Host sees fresh04e8:685d device064.0233 CI44503956468/head63349a0
still building; preparation2652 waits exact artifacts. No handshake/flash.


0233 CI44503956468 dispatched at63349a0f3aae1f34cc282465b28748a9f7a4b193.
Preparation research/dreamlte/prepare-0233.py waits exact run/head,
verifies11sources/9symbols/52strings and packages; never flashes.
User says WHEN READY: signal after image verification; do not assume phone
is in Download Mode.0232 installed; physical0233 effects remain untested.


0233 candidate matches pinned Samsung core.c dwc3_core_config:
for revisions>=2.50a set GUSB3PIPECTL.DIS_RXDETP3(bit28). Previously
reported firmware PIPE010c0002 lacks it; saved configured Android dump
PIPE110c0002 has it. This is a real source/state difference, not proof of
the cause of resource timeout. Apply only on exact measured2.80a ID with
DCTL.RUN/CSFTRST clear and PIPE reset clear; set only28, require exact
readback. Insert after existing device reset, before endpoint setup.
No CMU/PMU/PHY tuning, clock-rate change, reset retry or command reissue.
Actual ARM64 compile PASS; new source-derived PIPE preservation/refusal
suite and wrapper/EP/resource/CSR/wake/clocks/console suites PASS. Plain
patch from exact0232 compiled source equals reviewed source. Manifest
11sources/9symbols/52strings.0232 installed; full0233 CI next, untested.


## 0232 physical CMU gates enabled; endpoint setup still fails — 2026-11-19

User reports exact prelog-exit snapshot:
BUSMUX=00000010 USBMUX=00000010 QCH=003f0003
ACLK=00200000 REF=00200000 SUSP=00200000
TOPMUX=00000002 DIV=00000007 GATE=00200000
followed by SWEET USB: endpoint 0 setup failed.
Pinned cmucal-sfr.c decodes user mux bit4=1; USB mux busy bit7=0;
ACLK/reference/suspend and top gate CG_VAL21=1; Q-channel enable0 and
CLOCK_REQ1 both set. TOPMUX selector2 names DIV_PLL_SHARED2_DIV2;
divider field7 is present. These are configured/enabled readbacks, not
measurements of clock oscillation, PLL lock, actual rate or DMA activity.
No evidence here supports blindly enabling these already-enabled gates.
Current0232 failed-command number/POLL were not supplied in this report;
0231 cmd2 timeout must not be silently promoted to a same-boot0232 fact.
Host still no1209:0001 gadget.0232 remains installed; no new flash/build.
Next audit command/core initialization against pinned Samsung source;
preserve current boot and all non-BOOT partitions. USB console not working.


## 0232 verified and BOOT flashed; clock-tree readback pending — 2026-11-19

Exact CI44498181713 SUCCESS at06cbc9be260d56e6be65e042cd5e96ab151335b3.
11sources/9symbols/50diagnostics/profile verified PASS. Kernel SHA256
eac30f38bf278fef6e1fdb53064ca560170884b87bbd36fb02f65806c86ebbe5.
BOOT shim/out/dreamlte-xnu-0232.img,18,464,784B,SHA256
cfd6796ea3d702e22c53ef05719ebb1d9327c4774b7ae147aad677a1fc16b9c0.
Original BOOT components/header/payload/fit/hash PASS. Fresh Download
Mode063 accepted BOOT100%; Heimdall exit0/reboot. Only BOOT written.
Artifacts/reviewed manifest/log research/dreamlte/ci-44498181713.
0232 installed; no host1209:0001 or Download Mode after flash; checker
fails gadget absence. Requested three CMU prelog-exit lines, or last
persistent line if earlier stop. This trial adds read-only clock snapshots,
not a proven endpoint fix. Physical clock reads and USB console unverified.
Keep current boot visible. No live CI/preparation/flash; no Android restore.


User confirms fresh Download Mode ready; host sees04e8:685d device063.
0232 exact CI44498181713/head06cbc9b still Build in progress. Preparation
16096 waits exact artifacts; no handshake or flash yet. Preserve fresh mode.


0232 CI44498181713 dispatched at06cbc9be260d56e6be65e042cd5e96ab151335b3.
Preparation research/dreamlte/prepare-0232.py waits exact head/run,
verifies11sources/9symbols/50strings and packages, never flashes.
Fresh Download Mode requested;0231 installed, no0232 physical test yet.
0231 host watcher ended after20min with no matching ECM interface.


0232 adds read-only nine-register USB clock-tree snapshots from pinned
cmucal-sfr.c: FSYS0 BUS/USB user mux, USB ACLK/reference/suspend gates,
USB link Q-channel; top USB mux/divider/gate. Only after opt-in2, correct
DWC3 ID and stopped-core check are CMU windows mapped. Capture at resource
entry and before any timeout console printing; print saved values only.
No new clock/gate/PHY/PMU/reset writes or endpoint reissue. New CMU mapped
reads are source-supported but not yet tested on the phone.
Actual ARM64 object and new source-derived CMU offset/base/order/read-only
model PASS; existing wrapper/EP/resource/CSR/wake/console models PASS.
Plain overlay from exact0231 source matches reviewed source. Manifest
11sources/9symbols/50strings.0231 installed. Next full CI, then verified
BOOT-only trial; physical0232 snapshots/USB functionality untested.


## 0231 physical bus match; first resource cmd2 still times out — 2026-11-19

User confirms bus bursts22220001->22220009, then ep0cmd0x2 timeout.
POLL first=001b0048 last=001b0048 exit=001b0048 n=1000 wake=0.
The Samsung INCR16 setting latches but does not resolve first resource.
CLK31 stays clear across all1000 sampled polls and pre-log exit; no wake
was triggered. Stop treating later failure-dump bit31 as the sampled cause.
No1209:0001/ECM interface or working console.0231 remains installed.
Next read the pinned FSYS0/upstream USB clock mux/gate/Q-channel state
at resource entry and timeout before console output; no blind gate writes.
Do not request another identical full DWC3/PHY dump.


## 0231 exact CI passed; BOOT flashed; USB still absent — 2026-11-19

CI44493674078 SUCCESS at5b94db771f4c1404e3400cded1796cabd85466d9.
Exact11-source/9-symbol/47-diagnostic/profile verification PASS, including
linked RAM readers and UDP sender. Kernel SHA256
2e28df029b20dc6cea6c8d867de0dddb5918a98b589ed3526beeaaf94725a202.
BOOT shim/out/dreamlte-xnu-0231.img,18,464,784B,SHA256
780144a38c5e180c7014a777053c81e8cbffa2ebe4350daf94162cd5518f4222.
Original BOOT components/header/payload/fit/hash PASS. One buildtree TLS
transfer failed, preserved privately; exact-run retry verified successfully.
Fresh Download Mode062 accepted BOOT100%; Heimdall exit0/reboot. Only
BOOT written. Artifacts/manifests/flash log research/dreamlte/ci-44493674078.
0231 installed. Host post-flash no1209:0001 ECM gadget or Download Mode;
EP0 checker fails absence. Requested physical bus-bursts readback and
resources/running or command/POLL result. No working USB console claimed.
Host watcher11376 is bounded20min and captures only exact ECM identity;
its log research/dreamlte/check-0231-host.log. Assigning host IP may require
user sudo (host sudo-n unavailable); do EP0 check first if gadget appears.
Do not reboot current0231 before its physical result; no live CI/flash.


0231 CI44493674078 dispatched at5b94db771f4c1404e3400cded1796cabd85466d9.
Preparation research/dreamlte/prepare-0231.py waits exact run/head,
verifies11sources/9symbols/47strings and packages, never flashes.
Host confirms fresh Download Mode062; no handshake/flash yet.0230 remains
installed. Await exact build verification, then authorized BOOT-only trial.


## 0230 physical pre-log clock awake;0231 console/bus candidate — 2026-11-19

User reports exact POLL first=001b0048 last=001b0048 exit=001b0048
n=100 wake=0. Preserve n=100 as supplied; verified0230 code loops1000
samples, so count transcription differs and is not silently normalized.
CLK31 is clear at all reported pre-log samples; no in-command wake fired.
Thus later failure-dump bit31 is not evidence of suspend during the sampled
command. This trial does not establish the remaining clock tree or DMA.

0231 enables the previously excluded UDP5140 log sender using bounded S8
RAM-trace readers, without donor UFS/disk dependencies. Reader supports
empty/invalid/saturated cursors, bounded chunks, no printf or allocation.
Sender commits its cursor only after a full successful send; failed/short
sends retry the same chunk. Physical network delivery remains unverified.
Also applies pinned Samsung core.c dwc3_core_config INCR|INCR16 burst
setting after device reset: measured22220001 becomes22220009, matching
saved Android regdump. All AXI cache fields preserved. This source-backed
bus prerequisite is a hypothesis for resource progress, not a proven fix.
No new PHY/CMU/PMU/mux policy and no repeated reset/command reissue.

Actual ARM64 objects for both edited units PASS; nm confirms RAM-reader
exports and USB sender with no sweet_log/sweet_ufs imports. Actual reader/
sender model checks full/error/short transfers and byte equality; bus-bit
preservation, wrapper/EP/resource/CSR/wake models PASS. Plain overlay from
exact0230 compiled sources equals reviewed source. Manifest11sources/
9symbols/47strings.0230 stays installed; fresh Download Mode requested.
Full0231 CI next; no0231 flash or USB success yet.

## 0230 verified and BOOT flashed; pre-log POLL trace pending — 2026-11-19

Exact CI44486941058 SUCCESS at105d9746d00b514d1779bab9cecacbc89c5255f2.
Resumed exact preparation;11sources/6symbols/46diagnostics/profile PASS.
Kernel SHA25655f67792aaa1989cda7e7905ba1451b062a51b96c1c8d8fcbbce2f1e57f84644.
BOOT shim/out/dreamlte-xnu-0230.img,18,464,784B,SHA256
7fd09f38c3c4f1e8dd4e35794efdb0f1679d78975742e1369efa466e9d45a8e9.
Original BOOT components/header, payload, partition fit and hash PASS.
Fresh Download Mode061 accepted BOOT100%; Heimdall exit0/reboot. Only
BOOT written. First sandbox attempt failed before protocol/device open,
wrote nothing; authorized host-access retry succeeded. Logs and reviewed
manifest: research/dreamlte/ci-44486941058. Preparation resume log private.
Host post-flash no1209:0001 gadget or Download Mode. Requested new POLL
first/last/exit/n/wake line and any suspend/wake refusal, not old full dump.
0230 installed; physical effect/USB console unverified. No live CI/flash.
Keep this boot visible while waiting for its diagnostic evidence.

0230 CI44486941058 dispatched at105d9746d00b514d1779bab9cecacbc89c5255f2.
Preparation55579/script research/dreamlte/prepare-0230.py waits exact
run/head, downloads/verifies11sources/6symbols/46strings and packages;
never flashes. Log research/dreamlte/prepare-0230.log. Fresh Download Mode
requested; no more0229 trace needed.0229 installed;0230 hardware untested.


## 0229 full fault unchanged; active-wake outcome unreported — 2026-11-19

User reports cmd2 timeout/reg402/PAR0=1/PAR1/2=0; GCTL80e92004
GSTS3e800000 USB2=40102400 DCTL0 DSTS00520000 EN0;
CORE PIPE010c0002 HW3=10420085 BUS22220001/300; DCFG80800 HW1=0160c93b;
EVT82ca6000/000000008/80001000/0 (transcribed high word numerically8);
TEST0 PHYPIPE10 LINK08000180 UTMI660 CLK801b0048 Q7e00 SEL0.
No resource suspend/wake lines were included; do not infer they never ran.
User notes the same failure values repeated six times;0229 did not resolve
resource setup. Exact CI/source verification repeated PASS. Host no gadget.

Audit finds failure PHY reads occur after timeout print and eight snapshot
prints. Thus CLK31 at failure does not establish its value during polling;
console delay can separate those observations. ARM64 object retains actual
volatile CLK reads and bit31 branch. Next diagnostic captures first/last/
exit CLK and wake count before any timeout logging, prints one summary
after the fault dump. No new PHY policy/register write selected.0229 stays
installed until a verified BOOT-only next trial; preserve current boot.


0230 diagnostic captures first/last/exit CLK and sample/wake counts before
any timeout printing, emits one POLL summary after the fault snapshot.
Retains0229 one-shot wake policy; adds read-only observations, no new PHY
register policy. Source-derived model explicitly simulates bit31 changing
during timeout console output and verifies pre-log samples stay clear.
ARM64 object compile, wrapper/EP/resource/CSR/wake suites PASS; plain
patch/full-source equality PASS. Manifest11sources/6symbols/46strings.
0229 exact source manifest archived. Full CI next;0229 installed.


## 0229 partial physical trace: resource entry awake — 2026-11-19

User reports:

    DREAMLTE USB: post-reset wake CLK=001b0048->001b0048 PIPE=00000010
    DREAMLTE USB: resource-entry CLK=001b0048

Post-reset helper again makes no clock change; CLK31 is clear immediately
before first EP0 transfer-resource parameter/CMDACT writes. In this build
resource-entry occurs after STARTCFG returns success. No resource-suspend
poll, in-command wake, completion or timeout result has yet been supplied.
Do not infer those diagnostics absent, a hang, or a successful wake from
this partial report. Host recheck finds no1209:0001 or Download Mode.
Asked whether resource-entry is the final persistent line or what follows.
0229 remains installed/visible; no new build or phone write selected.


## 0229 verified and BOOT flashed; active-command wake trace pending — 2026-11-19

Exact CI44483460784 SUCCESS at168c141d7c3170de929f5f0242f2e79c7bea5d5c.
Preparation96832 complete;11sources/6symbols/45diagnostics/profile PASS.
Kernel SHA25692591f27bf78f4b5cef06bf57f60530391491ac61ef2f7d6020407e2d6c46ac3.
BOOT shim/out/dreamlte-xnu-0229.img,18,464,784B,SHA256
3057c7df5adad8230c597cd88500ffa186e549c2ae51c2a4d939775b0ebbc95f.
Original BOOT ramdisk/second/DT/header fields, fit and independent hash PASS.
Fresh Download Mode060 accepted BOOT100%; Heimdall exit0/reboot. Only
BOOT written. Exact artifacts/reviewed source manifest/flash log:
research/dreamlte/ci-44483460784. Private prepared manifest marked flashed.
Post-flash host no1209:0001 gadget or Download Mode device. Requested
resource-entry CLK, first suspend poll, guarded wake and resource/running
or timeout/failure PHY lines. Physical effect pending; no USB success.
0229 installed; no live CI/preparation/flash. Preserve current visible boot.
No Android, USERDATA or protected-partition write.


## 0228 complete fault: CLK31 returns after endpoint entry — 2026-11-19

User same-boot trace: STARTCFG reg9 completed; ep0cmd2 timeout/reg402;
PAR0=1/PAR1=0/PAR2=0; GCTL80e92004 GSTS3e800000 USB2=40102400;
DCTL0 DSTS00520000 EN0; CORE PIPE010c0002 HW3=10420085
BUS22220001/300; DCFG80800 HW1=0160c93b;
EVT82ca6000/000000008/80001000/0 (high word numerically8);
TEST0 PHYPIPE10 LINK08000180 UTMI660 CLK801b0048 Q7e00 SEL0.

CLK31 was clear at endpoint entry and set at the failure snapshot.
Thus0228 narrows the transition to after endpoint-entry; it does not
identify exactly when, which agent changes it, or prove it causes cmd2
failure. Clearing it only after DCTL reset did not resolve resource setup.
Next candidate will observe the first resource command and try at most
one guarded Samsung CAL bit31 clear while that same command is active;
never reissue an active command or loop controller reset. Preserve other
PHY fields and existing reset/mux/free-clock guards. No USB success.


0229 candidate observes first EP0 resource entry and each active-command
poll until first CLK31 assertion. At most once it calls the existing
post-reset wake helper (strict reset/mux/free-clock/all-ones guards,
clear only31,500us,exact readback), then keeps polling the same command.
It never reissues parameters/CMDACT or resets the controller. A failed
wake refuses immediately; repeated suspend does not cause repeated writes.
This is a causal experiment based on0228 transition, not a proven fix.
Actual ARM64 object compile, wrapper/EP/resource/CSR models and new
source-derived resource-wake suite PASS; plain overlay/full-source equality
PASS. New model tests immediate/delayed suspend, completion, persistent
readback/recurrent suspend, guards, unrelated endpoints and four command
writes only. Manifest11sources/6symbols/45diagnostics;0228 manifest archived.
0228 installed. Asked fresh Download Mode; full CI next. No new flash.


0229 full CI44483460784 dispatched at168c141d7c3170de929f5f0242f2e79c7bea5d5c.
Preparation96832/script research/dreamlte/prepare-0229.py waits exact
run/head, downloads, verifies11sources/6symbols/45strings and packages;
never flashes. Log research/dreamlte/prepare-0229.log. Fresh Download Mode
request pending;0228 installed. Physical0229 effect untested.

User confirms fresh Download Mode ready. Host sees04e8:685d at device060.
0229 exact CI44483460784/head168c141 still building; preparation96832
continues waiting exact run. No protocol handshake or flash yet. Preserve
fresh mode for verified BOOT-only upload when build/image checks finish.



## 0228 STARTCFG succeeds; first resource command times out — 2026-11-19

User follows the awake-clock checkpoints with exact text:

    DREAMLTE USB: STRATCFG completed reg=00000009
    SWEET USB: ep0 cmd 0x2 timeout

STRATCFG is the user's transcription; compiled marker is STARTCFG.
STARTCFG completes with reg9, then the first EP0 SETTRANSFRESOURCE command
still times out. CLK31 was clear at endpoint entry; the0228 failure-time
CLK/PAR/core snapshot has not yet been supplied. This rules out a stop at
the reset-wake guard or STARTCFG for this boot, not later clock gating.
No resources assigned or working USB established. Review command/core
initialization against pinned Samsung source;0228 remains installed.


## 0228 physical clock checkpoints — 2026-11-19

User reports from installed0228:

    DREAMLTE USB: pre-reset CLK=001b0048 PIPE=00000010 TEST=00000000
    DREAMLTE USB: post-reset wake CLK=001b0048->001b0048 PIPE=00000010
    DREAMLTE USB: endpoint-entry CLK=001b0048 PIPE=00000010 TEST=00000000

CLK31 remains clear at these three checkpoints, free UTMI clock stays
selected and TEST power-down bits stay clear at pre-reset/endpoint-entry.
The post-reset helper performs no CLK write for this sample: before equals
awake. Thus this report does not reproduce0227's later CLK31 reassertion
or show that the new clear fixed an endpoint. Endpoint-entry is printed
before STARTCFG; command completion, resources and USB remain unverified.
Host recheck sees no1209:0001 gadget or Download Mode device. Requested
following STARTCFG/resources/running or timeout/failure/PHY lines from this
same boot. Keep0228 visible; no new candidate, flash or partition write.


## 0228 verified and BOOT flashed — 2026-11-19

CI44477847371 SUCCESS at b7c84d8154cf734dfdb41fbfcf1b178e144690ab.
Preparation76070 complete;11 sources/6 symbols/42 diagnostics/profile PASS.
Kernel SHA256 c67861458b1e82317dd95e791763010a8c71fae4bb0359c7eecf3a0eb711cda7.
BOOT shim/out/dreamlte-xnu-0228.img,18,448,400B,SHA256
0092510b75f8b05e7ea1fc733d1d587a7d16b9e2ccf7309bf96f32084fceedfd.
Original BOOT components/header preserved; fit/independent hash PASS.
Fresh Download Mode059 accepted BOOT100%; Heimdall exit0/reboot.
Only BOOT written. Exact artifacts/reviewed source manifest/flash log:
research/dreamlte/ci-44477847371. Private prepared manifest updated.
Post-flash host: no1209:0001 gadget; lsusb also shows no Download Mode.
Physical pre-reset/post-reset wake/endpoint-entry clock and first command
trace requested, pending. No USB functionality established.0228 installed;
no live CI/preparation/flash. Next act on same-boot physical trace.
No Android or non-BOOT partition write.


## 2026-11-19:0227 free clock retained, link-controlled suspend returns

- User0227 physical: ep0cmd2 timeout/reg402/PAR0=1/PAR1=0/PAR2=0;
  GCTL80e92004 GSTS3e800000 USB2=40102400 DCTL0 DSTS00520000 EN0;
  CORE PIPE010c0002 HW3=10420085 BUS22220001/300; DCFG80800 HW1=0160c93b;
  EVT82ca8000/000000008/80001000/0 as transcribed (high word numerically8);
  PHY TEST0 PIPE10 LINK08000180 UTMI660 CLK801b0048 Q7e00 SEL0.
-0227 proceeds through the retention guard and power-up into endpoint
  setup. Free UTMI clock remains selected, power-down bits remain clear,
  but first resource command still active. No USB functionality established.
-CLK bit31 EN_UTMISUSPEND is set again at failure although clock helper
  requires it clear before returning. Exact point of restoration unknown:
  power-up, device reset or later hardware action. Source contains no later
  explicit CLK write. Next inspect/reassert only this Samsung CAL wake bit
  after device reset and add pre/post-reset snapshots to distinguish timing.
- No host gadget/Download Mode at inspection;0227 installed. No live CI,
  preparation or phone write. Preserve all non-BOOT partitions.


-0228 candidate clears only EN_UTMISUSPEND(bit31) after DCTL reset and
  existing core timing, preserves all other CLK bits, waits500us, requires
  exact readback. Refuses asserted port reset/nonprimary mux/missing free
  clock/all-ones registers. Adds pre-reset and endpoint-entry CLK/PIPE/TEST
  snapshots to locate restoration. No new reset/PLL/reference/mux sequence.
- Actual ARM64 object compile, wrapper/EP/resource/CSR suites and plain
  overlay/full-source equality PASS. Modeled bit31 restore cleared, all
  unrelated bits preserved; forced readback reassertion and reset/mux/clock
  refusal stop.11sources/6symbols/42strings.0227 own manifest archived.
  Fresh Download Mode059 confirmed; no handshake/flash. Full CI next.


- Full0228 CI44477847371 atb7c84d8 dispatched. Preparation76070/script
  research/dreamlte/prepare-0228.py waits exact head/run, downloads,
  verifies11sources/6symbols/42strings and packages; never flashes.
  Fresh Download Mode059 untouched. No physical0228 effect claimed.

## 2026-11-18:0227 verified and BOOT flashed; continuation trace pending

- Exact CI44331761587 SUCCESS atb11e4f62e81cfb01eeef11d27c1fce7244c473b9.
  Preparation15325 completed.11 sources/6 symbols/38 diagnostics/profile
  PASS. Kernel SHA256d0b770e5d09c70d287a7bd7c3d0a0ce101a3a940490e1e2bbd096430936a5ca0.
- BOOT shim/out/dreamlte-xnu-0227.img,18,448,400B,SHA256
  08c9565fdac4d803fdef4434e720d51c0ffe15f84479024d3d69f3ce00ff8dbb.
  Original BOOT components/header preserved; fit/independent hash PASS.
- Fresh Download Mode058 accepted BOOT100%, Heimdall exit0/reboot.
  Only BOOT written;0227 installed. Exact artifacts/source manifest/flash
  log research/dreamlte/ci-44331761587.
- Requested full clock/power/resource/FAIL trace. Predicted continuation
  after bit4 mismatch remains physically unverified; USB remains unverified.
  No live CI/prep. No Android/USERDATA/protected-partition write.

## 2026-11-18:0226 clock trial stopped at RETENABLEN readback;0227 continuation

- User reports only line PHY clock CLK=801b0049->001b0048
  PIPE=00000000->00000010, then no later USB output. The0226 function's
  exact after != awake guard rejects solely bit4 (RETENABLEN) not latching,
  so it returns before PHYTEST power-up/DWC3 endpoint setup. This report is
  not evidence of a cmd failure in0226.
-0227 retains all0226 writes and strict checks of port reset, common/ref SSP
  controls and free UTMI clock. It tolerates bit4 readback difference while
  logging it; preserves source-requested bit4 write. Thus tests whether the
  hardware can proceed through measured power-up/resource setup without
  weakening reset/PIPE checks. No additional clock/PHY register writes.
- Actual ARM64 object recompile PASS; wrapper models now explicitly simulate
  ignored bit4 and assert continuation, as well as the exact observed sample
  and existing refusal paths; EP/resource/CSR suites PASS. Plain patch/full
  source equality PASS. Manifest11 sources/6 symbols/38 strings.0226 own
  manifest already archived. Installed0226; request fresh Download Mode;
  no0227 CI/flash yet, no USB functionality claim.


- Full0227 CI44331761587 atb11e4f6 dispatched. Preparation15325/script
  research/dreamlte/prepare-0227.py waits exact head/run, downloads,
  verifies11sources/6symbols/38strings and packages; never flashes.
  Request fresh Download Mode; do not overwrite current physical evidence.

## 2026-11-18:0226 verified and BOOT flashed; clock trace pending

- Exact CI44324136923 SUCCESS at42d14a1dc97111ef63ee395158ff48e9e3ab60b7.
  Preparation44451 completed exact downloads/source verification/packaging.
  11 sources/6 symbols/38 diagnostics/profile PASS. Kernel SHA256
  b20ffad5cdf626b3166e24b46fa8214dab0b7e5539b696972f835eb3a1bbda5f.
- BOOT shim/out/dreamlte-xnu-0226.img,18,448,400B,SHA256
  a66f43216e55fbe89766809bcb1810cc065ee8d5c8d89e2417894274c93c2142.
  Original BOOT components/header preserved; fit/independent image hash PASS.
- User confirmed Download Mode; host fresh057 accepted BOOT100%, Heimdall
  exit0/reboot. Only BOOT written;0226 installed. Exact artifact/reviewed
  manifest/flash log research/dreamlte/ci-44324136923.
- Requested PHY clock before/after, PHY power, first resource command and
  failure CSR/PHY lines. Predicted CLK001b0058/PIPE10 remain unverified.
  USB functionality unverified; no live CI/preparation. No Android restore,
  USERDATA or protected-partition write.

## 2026-11-18:0225 power awake but cmd2 stuck;0226 common/free clock trial

- User exact0225: ep0cmd2 timeout/reg402, PAR0=1/PAR1/2=0;
  GCTL80e92004 GSTS3e800000 USB2=40102400 DCTL0 DSTS00520000 EN0;
  PIPE010c0002 HW3=10420085 BUS22220001/300; DCFG80800 HW1=0160c93b;
  EVT82cad000/000000008/80001000/0 as transcribed (extra high-word zero
  retained as text, numerically8); TEST0/PHYPIPE0; LINK08000180 UTMI660
  CLK801b0049 Q7e00 SEL0. Power clear alone did not advance first resource.
- Pinned Samsung8895 get_phyinfo selects version01.1.1,CLKCORE and
  common_block_disable=false. CAL ss_enable clears CLK bits31/0, sets
  RETENABLEN4/REF_SSP_EN19 and PHYPIPE free-clock bit4 under PORTRESET;
  outer enable waits10us then releases reset before power release.
-0226 applies these controls on strict observed primary mux/CLKCORE only,
  preserving reference selector/frequency, divider, PLL and SSC tuning.
  Adds500us settle and exact readbacks; predicts CLK801b0049->001b0058,
  PHYPIPE0->10. Does not map/write secondary banks/CMU/PMU or change mux.
  This is a source-supported hypothesis, not demonstrated clock readiness.
- Actual ARM64 compile; wrapper/EP/resource/CSR suites; plain patch equality
  PASS. Wrapper covers both layouts, unrelated bit preservation, physical
  sample, wrong reference/reset/mux/all-ones refusal. Manifest11sources/
  6symbols/38strings.0225 own reviewed manifest archived. Full CI next;
 0225 installed, physical Download Mode request sent, no new flash.


- Full0226 CI44324136923 at42d14a1 dispatched. Preparation44451/script
  research/dreamlte/prepare-0226.py waits exact head/run, downloads,
  verifies11sources/6symbols/38strings and packages; never flashes.
  Download Mode request pending. No physical0226 effect claimed.

## 2026-11-18:0225 PHY power release confirmed; exact endpoint fault pending

- User reports PHY power TEST0000000c->00000000 SEL00000000 and
  subsequent power snapshot TEST00000000 PIPE00000000, followed by
  endpoint0 setup failed. Thus targeted power-bit release physically
  succeeded and stayed clear through the reported failure snapshot.
- This does not establish PHY clock/PLL readiness or working endpoints.
  Current0225 failed command/status/PAR/core snapshot not yet supplied;
  requested exact ep0 command and USB FAIL lines from this same boot.
  Do not carry0224 cmd2 failure forward as an observed0225 command.
- Host currently no1209:0001/no Download Mode. No live build/preparation/
  flashing processes, new candidate or phone write. Installed0225.
  Continue pinned-source clock/reset review while awaiting exact fault.


- Reverified installed0225 exact artifact PASS:11 source hashes/6 symbols/
  36 diagnostics/active profile. Source review finds further CAL setup
  differences: ss_enable clears PHYCLKRST EN_UTMISUSPEND(bit31), applies
  version-dependent COMMONONN(bit0), enables RETENABLEN(bit4), and sets
  PHYPIPE PHY_CLOCK_SEL(bit4). Last measured CLK801b0049/PIPE0 differ, but
  these are coupled reference/reset-path controls, not proof of next cause.
  Do not apply an isolated clock-selection write before current command
  trace and required reference/reset sequencing are established.

## 2026-11-18:0225 verified and BOOT flashed; PHY wake trace pending

- Exact CI44316294206 SUCCESS at6943dd9061b0993cdcbd5917e9260547303e43b3.
  Preparation14190 completed downloads/verification/packaging.11 sources,
  6 symbols/36 diagnostic strings/active profile PASS. Kernel SHA256
  a97dc9b6b188ee9467c831f53c624f8934dfbbfb07c0c2133d08ab0c376e492b.
- BOOT shim/out/dreamlte-xnu-0225.img,18,448,400B,SHA256
  5e947432783858d583842bd83025cea68d7f3cebf30565bedddf72115aaebf79.
  Original BOOT components/header preserved; fit/independent image hash PASS.
- User confirmed Download Mode; host fresh056 accepted BOOT100%, Heimdall
  exit0/reboot. Only BOOT written;0225 installed. Exact artifacts/reviewed
  source manifest/flash log research/dreamlte/ci-44316294206.
- Requested PHY power TEST before/after plus resources/running or failure
  lines, or last3 if earlier stop. Predicted c->0 and endpoint progress not
  yet physically confirmed. No live CI/preparation remains; USB unverified.
  No Android restoration, USERDATA or protected-partition write.

## 2026-11-18:0224 PHY power-down confirmed;0225 primary wake candidate

- User supplies omitted0224 lines: DCFG00080800 HW1=0160c93b;
  EVT82cad000/00000008/80001000/00000000; PHY TEST0000000c PIPE00000000.
  Pinned Samsung header defines PHYTEST bits2/3 as POWERDOWN_HSP/SSP.
  Both asserted despite reset/sleep clear. This is a concrete missing
  prerequisite, not proof that clearing it alone solves endpoint execution.
-0225 follows exynos_cal_ss_power_down(info,1): clear only primary PHYTEST
  bits2/3, settle1000+500us, readback exact preserved fields. Supports only
  observed SEL lower6bits0; refuses other mux/reset selections/all-ones
  TEST. Existing QACT/link reset precedes power release; existing session/
  device reset follow. Post-reset power bits must remain clear or stop.
  No PLL/reference/port mux/CMU/PMU/secondary bank changes.
- Actual ARM64 object compile, wrapper/EP/resource/CSR suites PASS. Wrapper
  tests both register layouts, all32 unrelated bit preservation, observed
  c->0 and mux/all-ones refusal. Plain overlay/full-source equality PASS.
  Manifest11 sources/6 symbols/36 diagnostics;0224 own manifest archived.
- Installed0224; no host gadget or Download Mode. Asked user to return to
  Download Mode while full0225 CI builds. No new phone write yet.


- Full0225 CI44316294206 at6943dd9 dispatched. Preparation14190/script
  research/dreamlte/prepare-0225.py waits exact head/run, downloads,
  verifies11 sources/6 symbols/36 strings and packages; never flashes.
  Keep current physical evidence separate from predicted TESTc->0.

User confirms Download Mode ready; host sees fresh056/04e8:685d. No
handshake or flash before0225 verification. CI44316294206 still running.

## 2026-11-18:0224 event CSR and STARTCFG physically verified

- User reports0224 session LINK08000180/UTMI660 before endpoints; event
  CSR verified DMA82cad000/00000008,size80001000. This verifies register
  readback of owned event-ring setup, not bus-master DMA or host traffic.
- STARTCFG completed reg00000009. First EP0 SETTRANSFRESOURCE remains
  active00000402 with PAR0=1/PAR1=0/PAR2=0. GCTL80e92004 GSTS3e800000
  USB2=40102400; DCTL0,DSTS00520000,EN0; PIPE010c0002 HW3=10420085
  BUS22220001/300; PHY LINK08000180 UTMI660 CLK801b0049 Q7e00 SEL0.
  Initial ID5533280a/GCTL30c12004/DSTS00520004, PHYversion10000,
  CLK801b0049/UTMI60; link wake Q7e00/LINK08000000/SEL0;
  soft reset1ms/DCFG80804. Endpoint0 setup failed; no USB success.
- Submitted trace omits the new USB CSR and USB POWER lines between CORE
  and PHY. Requested those exact lines or explicit absence. Their values
  remain unknown; do not infer powered PHY from cleared sleep/reset bits.
- Installed0224; host no gadget/Download Mode at inspection. No live CI,
  new candidate or flash. Continue source review while awaiting missing
  readbacks; do not repeat identical diagnostic flash or change power blindly.


- Reverified installed0224 exact CI artifact:11 complete source hashes,
  6 symbols/33 diagnostics/profile PASS. Linked CSR/POWER strings and staged
  failure helper contain both requested lines. Their omission from submitted
  text does not establish absence on screen. Source comparison confirms
  Samsung start_config sends STARTCFG then SETTRANSFRESOURCE(param0=1,
  param1/2=0) before SETEPCONFIG, matching this trial. No basis to revert
  resource order or claim malformed parameters from the current trace.

## 2026-11-18:0224 verified and BOOT flashed; CSR/power trace pending

- Exact CI44308837527 SUCCESS at2c39e75540432a9fd362c9f605543a2224c96deb.
  Preparation87930 completed exact-run downloads, source verification and
  packaging.11 sources/6 symbols/33 diagnostics/active profile PASS.
  Kernel SHA256d3d0cce0dfd55ed54e5ff75b09840ee1d9a499dc4e65ba380a90984f829d019e.
- BOOT shim/out/dreamlte-xnu-0224.img,18,448,400B,SHA256
  973887c7ac074f6789f75bca5849865372ac3ab1400b617e00e98adbedad8c58.
  Original ramdisk/second/DT/header preserved; fit/independent hash PASS.
- Fresh Download Mode055 accepted BOOT100%, Heimdall exit0/reboot;0224
  installed. Only BOOT written. Private exact artifacts/reviewed manifest/
  flash log research/dreamlte/ci-44308837527. No live CI/preparation remains.
- Requested event CSR verified/mismatch, STARTCFG completed, USB CSR and
  USB POWER lines (or last3 lines on earlier stop). Physical outcome pending;
  USB functionality unverified.0223 session-valid retained but resource
  cmd2 stuck remains last physical USB evidence. No Android/USERDATA writes.

## 2026-11-18:0223 reaches USB; session-valid confirmed, resource still stuck

- User physical0223 trace reaches USB, superseding phase5 as the current
  visible stopping point. This does not explain0222's earlier phase5 report.
- ID5533280a GCTL30c12004 DSTS00520004; PHYversion00010000 CLK801b0049
  UTMI60; link wake Q7e00 LINK08000000 SEL0. Reset1ms/DCFG00080804.
  USB2CFG40102400/GCTL80e92004; EP0 resource cmd2 times out reg402,
  PAR0=1/PAR1=0/PAR2=0; GSTS3e800000 DCTL0 DSTS00520000 EN0.
  CORE PIPE010c0002 HW3=10420085 BUS22220001/00000300.
  Failure PHY LINK08000180 UTMI00000660 CLK801b0049 Q7e00 SEL0.
- Session-valid override bits physically retained through failure, unlike
  earlier LINK08000000/UTMI60. That ordering change alone does not resolve
  first transfer-resource command. STARTCFG returns; resource CMDACT stays
  set. No enumeration/control/data success. Installed0223; no new writes.
- Next compare remaining controller configuration/reset/clock prerequisites
  with pinned Samsung sources before selecting another narrowly tested trial.


-0224 diagnostic candidate verifies real event-ring address/size CSR
  readback before endpoint commands, stopping on mismatch without retry.
  Adds failure DCFG/HW1/event ring plus PHYTEST/PHYPIPE reads and completed
  STARTCFG register. No new clock/power/reset programming. Actual ARM64,
  wrapper, EP/resource/CSR guard suites PASS; plain patch/full source PASS.
  CSR tests cover32/64-bit addresses and each mismatch. Manifest11 sources/
  33 diagnostics;0223 own reviewed manifest already archived. Full CI next.


- Full0224 CI44308837527 at2c39e75 dispatched. Preparation87930/script
  research/dreamlte/prepare-0224.py checks exact head, waits same run,
  downloads each artifact into clean transfer destination on terminal
  errors, verifies11 sources/6 symbols/33 strings and packages; never
  flashes. Fresh Download Mode055 untouched. No USB success claimed.

## 2026-11-18:0223 verified and BOOT flashed; VM trace pending

- Exact CI44298522029 SUCCESS at d5f6472b35b456acbaa95c0716be23533066a2ea.
  Original preparation26124 exited terminally on TLS artifact download;
  retry70483 hit existing kernel-file collision after network errors.
  Narrowed buildtree-only preparation25298 completed; no replacement CI.
- Eleven actual sources/six symbols/twenty-eight diagnostics/active profile
  PASS. Kernel SHA25632291c02b546143bfc39bb61c09170afb2fbe9c94a44f14ab014282de659550f.
  BOOT shim/out/dreamlte-xnu-0223.img,18,448,400B,SHA256
  dd65dd0a0fa476de64c12ff15245383c6d7073fee94b73ecc2f8912c772e35ce.
  Original BOOT components/header preserved; fit and independent hash PASS.
- Fresh Download Mode054 accepted BOOT100%, Heimdall exit0/reboot.
  Only BOOT written;0223 now installed. Artifacts/own reviewed manifest/log
  under research/dreamlte/ci-44298522029. Requested last three visible lines,
  especially DREAMLTE VM markers. Physical result pending; USB unverified.
-0222 report remains persistent phase5/no later text, before USB.0223 only
  adds VM checkpoints, preserving0222 USB sequence. No Android restoration,
  USERDATA or protected-partition writes. No live CI/preparation remains.

## 2026-11-18:0222 persistent phase5 stop;0223 VM checkpoints

- User explicitly confirms last persistent line on0222 was
  kernel_startup_initialize_upto: reached phase 5, with no later text.
  Source marks completion of STARTUP_SUB_PMAP_STEAL within vm_page_bootstrap,
  before BSD/USB.0222 session-order change has no physical execution evidence.
-0223 adds bounded DREAMLTE-only kprintf checkpoints after phase5, around
  pmap_free_pages, bucket/lock allocation and initialization, vm_tag_init and
  pmap_startup. Enables existing VM stage logger, including boot-page retire.
  No allocator, memory-map, startup bypass or USB programming change.
- Both actual ARM64 translation units compile; all12 diagnostics present in
  objects. Plain overlay application equals reviewed complete sources.
  Reverified0222 artifact before archiving own reviewed-source manifest.
  Current verifier extends to11 complete sources/28 linked diagnostics.
- Installed0222; fresh Download Mode054 remains untouched. Full0223 CI next;
  build/physical outcome and USB success remain unproven.


- Full0223 CI44298522029 dispatched at
  d5f6472 (exact head is checked by preparation). Preparation26124/script
  research/dreamlte/prepare-0223.py waits exact run, verifies11 sources/
  6 symbols/28 linked diagnostics and packages preserved-component BOOT;
  never flashes. Log alongside; Download Mode054 still untouched.

## 2026-11-18:0222 verified and flashed; session trace pending

- Exact CI44285281557 SUCCESS at b4062f27e271a9b60f6c3d317868f27c51ef4012.
  Preparation24221/PID61310 handled transient GitHub TLS poll errors;
  download62796 and verification/packaging completed, no replacement CI.
- Nine complete source hashes/six symbols/sixteen linked diagnostics and
  active profile PASS. Kernel SHA256
  070715aeb2c711e17e516bbb2fc5c852df15bdb71e5faa58d34688c2416b39ab.
  BOOT shim/out/dreamlte-xnu-0222.img,18,448,400B,SHA256
  46d86841ccadddafc0c5da984b5fd73c6c696456641c847d7c6bef12e46eb57f.
  Original BOOT components/header retained; fit/independent image hash PASS.
- Fresh Download Mode053 accepted BOOT100%, Heimdall exit0/reboot. Installed
  BOOT0222; only BOOT written. Artifacts/manifests/flash log under
  research/dreamlte/ci-44285281557. Immediate host no1209:0001/no ECM.
- Requested session LINK/UTMI before endpoints, then resources/FAIL/CORE/PHY
  or running/events. Physical session-bit effect and USB success unproven.
  No live CI/preparation; no Android restoration or other partition writes.

## 2026-11-18:0221 wake retained;0222 corrects session-valid ordering

- User0221 physical report: ID5533280a/GCTL30c12004/DSTS00520004;
  PHYversion00010000 CLK801b0049 UTMI60; Q7e00 LINK08000000 SEL0;
  soft reset done1ms GCTL30c12004 DCFG4; post-timing USB2=40102400
  GCTL80e92004. First resource ep0cmd2 remains active402, PAR0=1/PAR1=0/
  PAR2=0; GSTS3e800000 DCTL0 DSTS00520000 EN0; PIPE010c0002 HW3=10420085
  BUS22220001/300; PHY LINK08000000 UTMI60 CLK801b0049 Q7e00 SEL0.
  Reset-order fix retained wake mask but did not solve command execution.
- Pinned Samsung CAL asserts LINK FORCE_BVALID/FORCE_VBUSVALID and UTMI
  VBUSVLDEXTSEL/VBUSVLDEXT during PHY init before DCTL/endpoint commands.
  Our existing helper ran after failed endpoint setup, so physical LINK/UTMI
  have no session-valid bits.0222 moves existing helper before DCTL reset,
  reasserts after reset before endpoints, prints session readback. No new
  power/PLL/clock writes; retained reset-wake and QACT changes. This is a
  source-derived ordering hypothesis, not demonstrated hardware root cause.
- Actual ARM64 compile, wrapper ordering/masks and EP/resource tests PASS;
  plain patch/full-source match PASS. Reverified0221 then archived own source
  manifest; promoted0222/current manifest16 strings.0221 remains installed,
  fresh Download Mode053 ready, no new flash. Full CI next.

- Full0222 CI44285281557 at b4062f27e271a9b60f6c3d317868f27c51ef4012
  dispatched. Preparation24221/script research/dreamlte/prepare-0222.py
  waits exact run, retries transient API poll failures, verifies nine sources/
  six symbols/sixteen linked diagnostics and packages BOOT; never flashes.
  Keep Download Mode053 fresh, no new write before verification.

## 2026-11-18:0221 verified and flashed; physical reset-wake test pending

- Exact CI44276126788 SUCCESS at3e18153bae65d8386c824e42cbb66a32b8968084.
  Original preparation58444 exited after GitHub poll failure, confirmed
  terminal before retry. Retry53993 added same-run poll-error handling,
  downloaded/verified and completed packaging; no replacement CI run.
- Nine complete source hashes/six symbols/fifteen linked diagnostics/profile
  PASS. Kernel SHA2561135da14873d81cba5a9e4dd573a9db9e04e022a41b979400b60b6a3ddf7afbf.
  BOOT shim/out/dreamlte-xnu-0221.img,18,448,400B,SHA256
  69d063af00bee0e864b94f9557f4559a991a6b91b8488b3f89864b4f31a193a3.
  Original BOOT components/header retained; payload/partition fit and
  independent image hash PASS before flash.
- Fresh Download Mode052 accepted BOOT100%, Heimdall exit0/reboot. Installed
  BOOT0221; only BOOT written. Exact artifacts/manifests/flash log under
  research/dreamlte/ci-44276126788. Immediate host no1209:0001 gadget.
- Requested USB2CFG post-reset line and resources/FAIL/CORE/PHY or events.
  Actual retention of40102400 and successful resource setup still unproven.
  No Android restoration or protected/USERDATA writes. Goal remains active.

## 2026-11-18:0220 QACT confirmed; reset restores USB2 low-power bits

- User0220 physical report: ID5533280a/GCTL30c12004/DSTS00520004;
  PHY version00010000 CLK801b0049 UTMI60; link wake Q7e00 LINK08000000 SEL0.
  Failure ep0cmd2 reg402 PAR0=1/PAR1=0/PAR2=0; GCTL80e92004 GSTS3e800000
  USB2=40102540 DCTL0 DSTS00520000 EN0; PIPE010c0002 HW3=10420085
  BUS22220001/300; PHY LINK08000000 UTMI60 CLK801b0049 Q7e00 SEL0.
- QACT changed as intended, but first resource command still active.
  USB2 now has ENBLSLPM/SUSPHY restored (0x140), unlike0219's40102400.
  Existing clear precedes new link reset and DCTL reset; reapply afterward.
  This isolates a reset-order regression, not proof of sole USB root cause.
-0221 clears only USB2 bits8/6 immediately after link wake and again in
  post-DCTL-reset timing setup before any endpoint command. Preserves all
  other USB2 board fields and retains QACT/reset flow and failure snapshots.
  Actual ARM64 compile, modeled reset-default/all32-bit preservation, wrapper,
  EP and resource suites PASS; plain patch/full-source equality PASS.
 0220 exact artifact reverified, expected manifest archived before0221
  promotion/source hash update. No new flash;0220 installed, Download Mode052.

- Full0221 CI44276126788 at3e18153bae65d8386c824e42cbb66a32b8968084
  dispatched. Preparation session55332/script research/dreamlte/prepare-0221.py
  waits exact run, verifies nine sources/six symbols/fifteen diagnostics then
  packages preserved-component BOOT; never flashes. Log alongside. Keep
  Download Mode052 fresh until prepared-manifest/hash checks pass.

## 2026-11-18:0220 verified and BOOT flashed

- Exact CI44270585173 SUCCESS at a1ea67a281f8009de43e974490a974927ef4a8ca.
  Preparation96056/PID56313 and download57495 completed. Nine complete
  source hashes/six symbols/fifteen linked diagnostics/profile checks PASS.
  Kernel SHA256b0f0724bcf1584fbc81fce66b5eb8fb407635cbd085a0a15cdbfa82215958b88.
- BOOT shim/out/dreamlte-xnu-0220.img,18,448,400B,SHA256
  918a116e78dd148c5d5727ff396c16d7ddb86e9720f7ee143c916d9cd92f7df0.
  Original ramdisk/second/DTBH/header retained; payload/partition fit and
  independent manifest/image hash PASS before write.
- Fresh Download Mode051 accepted BOOT100%, Heimdall exit0/reboot. Installed
  BOOT now0220. Private artifacts/manifests/flash log ci-44270585173 under
  research/dreamlte. Only BOOT written; no Android restoration/other write.
- Immediate host zero1209:0001/no ECM interface; journal shows051 disconnect
  10:19:39 CET, no new enumeration in observed window. Requested link-wake
  Q/LINK/SEL, resources-assigned and FAIL/CORE/PHY or running/event lines.
  Physical0220 sequence effect pending. No USB success inferred from CI.

## 2026-11-18:0220 CI success; artifact transfer live

- Exact CI44270585173 at a1ea67a281f8009de43e974490a974927ef4a8ca
  terminal SUCCESS. Preparation session96056/PID56313 remains live, child
  gh download57495 transferring artifacts. Observed rchar increased from
  19,208,157 to22,121,664 bytes; slow transfer is not a terminal failure.
- Phone remains fresh Download Mode051/04e8:685d. No handshake/flash yet.
  Installed BOOT still0219;0220 prepared-boot.json not yet produced. Wait
  for exact-source/symbol/15-string/package and independent hash checks
  before authorized BOOT-only flash. No replacement CI/download started.

## 2026-11-18:0219 physical PHY snapshot;0220 source-derived wake

- User physical0219 dump: ep0 cmd2 reg00000402; PAR0=1/PAR1=0/PAR2=0;
  GCTL80e92004,GSTS3e800000,USB2=40102400,DCTL0,DSTS00520000,EN0;
  PIPE010c0002,HW3=10420085,BUS22220001/00000300;
  PHY LINK08000000,UTMI00000060,CLK801b0949,Q00007c00,SEL00000000.
- STARTCFG completed; first OUT EP0 SETTRANSFRESOURCE now remains active.
  Thus changing resource/config order did not solve command execution.
  Q has DIS_ID0/VBUS/BVALID/LINKGATE bits set but FORCE_QACT(bit9) clear;
  SEL PIPE-clock bit3 clear selects measured primary bank. Reset/UTMI sleep
  bits clear do not prove functional link clocks. Host still no gadget.
-0220 follows pinned Samsung exynos_cal_usbphy_q_ch(enable=1): disable
  automatic QACT sources, force QACT after prescribed500us delays, pulse
  LINK_SW_RESET with10us delay, then existing DCTL reset. Retains unrelated
  Q bits, port mux, PLL/reference/tuning. Refuses secondary PIPE clock or
  preasserted link reset. Predicted Q7c00->7e00 is not yet physical evidence.
- Actual ARM64 translation-unit compile PASS; actual wrapper/EP/resource
  modeled suites PASS, both PHY register layouts, all32 Q-bit preservation,
  primary selection/refusal and physical sample covered. Plain patch/full
  reviewed-source equality PASS.0220 promoted, source manifest updated with
  fifteenth linked marker after archiving verified0219 manifest privately.
  No new hardware write;0219 remains installed. Full CI next.

- Full0220 CI44270585173 confirmed in_progress at
  a1ea67a281f8009de43e974490a974927ef4a8ca. Preparation session96056
  waits on this exact run, verifies nine sources/six symbols/fifteen linked
  strings and packages preserved-component BOOT; never flashes. Private
  script/log research/dreamlte/prepare-0220.py and .log. Fresh Download Mode
  requested. Keep live run unchanged; no hardware success claim.

## 2026-11-18:0219 post-flash host observation

- Rechecked actual USB devices and control-transfer checker after0219:
  no1209:0001 gadget and no Download Mode. Host kernel journal over the
  observed fifteen-minute window shows Download Mode050 disconnect at
  09:41:44 CET, with no subsequent enumeration/descriptor failure messages.
  This supports absence of a host-visible reconnect, not a proven PHY cause
  or physical kernel stopping point. Current0219 screen trace is still needed.
- CI44265115339 terminal SUCCESS; preparation53546 has exited after verified
  packaging. There is no live job to classify as a verified wait now. Last
  goal turn made progress via verified0219 BOOT flash. No new build, USB
  sequence change, flash or protected-partition write in this observation.

## 2026-11-18:0219 exact build verified and BOOT flashed

- Prior goal turn was a verified wait on live CI/preparation. This turn exact
  CI44265115339 SUCCESS at41f5575831f48c6796d71024d220915ae9b14587.
  Source/profile/symbol/string verification PASS: nine complete source hashes,
  six linked symbols and fourteen linked diagnostics. Kernel SHA256
  ea0a8e9d5678f4c3a39b7f92d60a750553cc73678d67b637c1e626cc0664cf40.
- Preparation65521/PID53546 completed; original BOOT components/header kept,
  payload/partition fit and independent prepared-manifest hash checked.
  BOOT shim/out/dreamlte-xnu-0219.img,18,448,400B,SHA256
  b555a272b1859e176944657ad896891be857d2cb17f4c1aaa1fbe4b6cb63c9d9.
- Fresh Download Mode050 accepted BOOT100%, Heimdall exit0/reboot. Only BOOT
  written. Exact artifacts/manifests/flash log research/dreamlte/ci-44265115339.
  Current installed BOOT0219 supersedes0218. Physical0218 trace not received.
- Immediate host no1209:0001; no physical USB success. Requested four USB FAIL
  lines, one USB CORE and two USB PHY lines, plus resources-assigned marker
  if present.0219 adds read-only failure snapshots, not functional PHY fix.
  No Android restoration or USERDATA/protected-partition write this trial.

## 2026-11-18:0219 diagnostics promoted for full build

- Prior goal turn progressed by preparing/test-compiling read-only PHY/core
  diagnostics and expanding command tests; no working USB claim. Current
  host still sees no gadget and0218 screen report is pending.
- Promoted0219 into active profile to prepare a verified next trial without
  waiting to start its build. No USB sequence change, clock/reset write or
  new map. Actual ARM64 compilation and all three modeled suites PASS.
- Archived0218 own expected source manifest with its private CI artifacts
  before updating current manifest to0219 and14 linked diagnostic strings.
  Staged source now0219.0218 remains installed; no new phone write.

- Full0219 CI44265115339 at41f5575831f48c6796d71024d220915ae9b14587
  confirmed in_progress. Preparation session65521 waits for this exact run,
  then verifies nine sources/six symbols/fourteen diagnostic strings, retains
  original BOOT components and packages0219; it never flashes automatically.
  Private script/log research/dreamlte/prepare-0219.py and .log. Active
  profile generator stages140 patches. Do not restart this live build.

## 2026-11-18: prepared read-only PHY failure diagnostics after0218

- Rechecked host after0218 flash: no1209:0001, so physical USB is still
  unverified. Screen report requested in prior turn remains pending. Prior
  turn made progress through verified full build/package/BOOT flash.
- Pinned Samsung CAL forces QACT and pulses LINK_SW_RESET during PHY enable;
  current firmware takeover does neither. This is a source difference only,
  not established cause. Prepared0219 outside active profile adds failure-only
  PIPE/HW3/BUS and already-mapped PHY LINK/UTMI/CLK/Q/SEL readbacks. No new
  mappings, writes, resets or retries. No replacement build/flash started.
- Actual0219 ARM64 USB translation unit PASS; active0218 source restored
  SHA2560382ae5a0ca1260ea41efba3048229de2b513a6012c53eab85e6408332749250.
  Plain patch equals reviewed full source; wrapper/resource tests PASS.
  Expanded EP command suite covers all32 physical endpoints, parameter
  writes/completion/status/timeout, missing PHY map and unchanged PHY words.
  Both active0218 and prepared0219 pass. Physical PHY state is not measured.

## 2026-11-18:0218 verified and flashed; physical result pending

- Exact CI44261810052 SUCCESS at94e4d744b76110d0f330544bc27ad6fef228a822.
  Nine complete sources/six symbols/eleven linked diagnostics and active
  overlay/profile hashes PASS. Kernel SHA256
  488e2b10493c7cee0643399e024222b77bd6ce506e657532741cffe823535c4f.
- Preparation session12913 completed. BOOT0218 size18,448,400B/SHA256
  70f47645eb7f5c0ba40a6d9384b4c3d4654d7e82cd1b24620111a99da2cb47d4.
  Preserved original ramdisk/second/DTBH/header fields and checked BOOT fit;
  independent manifest/hash check PASS. Wrapper/command/resource suites PASS.
- Fresh Download Mode049 accepted BOOT0218:100%, Heimdall exit0/reboot.
  Flash log and manifests: research/dreamlte/ci-44261810052. Only BOOT written.
  Immediate host checker finds zero1209:0001 devices; no enumeration or
  transfer success. Requested resources-assigned/failure lines or final
  startup lines. Current installed BOOT is0218;0217 is superseded.
- This trial tests Samsung resource-before-configuration ordering. A passed
  build/model test is not a hardware fix. Physical report remains pending.
  USERDATA unchanged by this trial; earlier deployment remains incomplete.

## 2026-11-18:0217 physical endpoint snapshot recovered

- User reports DREAMLTE USB FAIL: ep0 cmd1 reg00000401; PAR0=00000200,
  PAR1=00000500,PAR2=00000000; GCTL80e92004,GSTS3e800000,USB2=40102400;
  DCTL00000000,DSTS00520000,EN00000000. Exact values are physical reports,
  not readback through a working gadget. Host still sees no USB device.
- DEPCMD.CMDACT(bit10) remains set, so zero status bits are not a successful
  completion. PAR0 decodes64-byte packets; PAR1 enables expected completion/
  not-ready events for OUT EP0. GCTL device mode2, USB2 reset/SUSPHY/ENBLSLPM
  clear, GSTS CSR_TIMEOUT(bit5) clear. This excludes none of the unmeasured
  PHY clock/electrical dependencies. DCTL stopped/DSTS halted and no enabled
  endpoints are expected at this pre-RUN failed-configuration stage.
- Prior Android GHWPARAMS3=10420085 decodes16 IN/16 OUT endpoints;0218's
  bounded allocation covers that layout. Source review confirms Samsung
  clears RAMCLKSEL before setup; PIPE selection is later on SS connect,
  not evidence for changing the current USB2 pre-configuration clock mux.
- Keep live0218 CI44261810052 unchanged. Next hardware test is the already
  reviewed resource-before-config sequence, with0217 snapshots retained.

## 2026-11-18:0218 resource-order candidate promoted

- Reverified exact0217 artifact before changing manifest; archived its own
  reviewed hash manifest privately.0217 physical register report pending.
- Promoted source-derived0218 ordering into active profile: initial STARTCFG
  followed by one resource per implemented endpoint before SETEPCONFIG.
  Resource-count/failure-position and command tests pass on active source.
  Earlier actual ARM64 compile passed for identical prepared source. Added
  resource test to full CI and required linked resources-assigned marker.
  No new hardware write or enumeration claim;0217 remains installed.
- Full0218 CI44261810052 live at94e4d744b76110d0f330544bc27ad6fef228a822.
  Preparation session12913 waits for exact run then checks nine actual
  sources/six symbols/eleven linked diagnostics and BOOT packaging. Script
  research/dreamlte/prepare-0218.py and .log; no automatic flash.

## 2026-11-18:0217 diagnostics verified and flashed

- Exact CI44259521488 SUCCESS at a947a493d424c503224c594a3b9ba046b7967fc1.
  Artifact checks PASS: nine complete sources, six symbols, ten diagnostic
  strings and all active patch/profile hashes. Kernel SHA256
  7d1766187df0abb4f3fa322e1bd1ce0dfcf38ffbd743a537cdf1d881e75be3ea.
- Preparation session27807 completed. BOOT0217 size18,448,400B/SHA256
  9eef68eb87d3ea23b5e631a3d9e7256b7f6c6d81398eec75a642cba4aa33f0ad.
  Original BOOT components/header preserved, payload/partition fit checked.
- Fresh Download Mode048 accepted BOOT0217:100%, Heimdall exit0/reboot.
  Current phone now runs0217 candidate, not0215. Immediate host gadget check
  finds zero1209:0001. Requested four DREAMLTE USB FAIL register lines or
  last three startup lines. Runtime endpoint snapshot pending; no USB pass.
  Only BOOT written; no new USERDATA/protected writes or Android restoration.
  Private artifacts/manifests/flash log research/dreamlte/ci-44259521488.
  Prepared0218 remains outside active profile and not included in this trial.

## 2026-11-18:0215 reaches USB; exact command failure identified

- User now reports soft reset done after9ms, GCTL80c12004/DCFG00000004;
  USB2CFG40102400 and post-timing GCTL80e92004; ep0 cmd0x1 timeout; EP0
  setup failed; then Apple_HFS media wait. This supersedes the apparent
  earlier0215 display stop: IOKit/BSD reached USB and root discovery.
- Short-circuit EP sequence establishes DEPSTARTCFG(cmd9) completed, then
  first OUT EP0 SETEPCONFIG(cmd1) timed out; transfer-resource commands had
  not run. USB2 wake/timing writes are visible, not sufficient for USB.
- Pinned Samsung gadget.c differs in resource ordering: start_config sends
  DEPSTARTCFG then SETTRANSFRESOURCE to every implemented hardware endpoint
  before SETEPCONFIG. Donor currently configures before resource assignment
  and repeats STARTCFG for data endpoints. Candidate change requires actual
  sequence tests/full build; ordering is a source difference, not proven cause.
  Existing0217 CI44259521488 remains live; do not replace it.
- Prepared0218 outside active profile: GHWPARAMS3-derived IN/OUT counts,
  bounded/ECM capability guards, STARTCFG then one resource per implemented
  physical endpoint, before EP configuration. No repeated data STARTCFG.
  Actual resource helper tested across324 count combinations and every
  command-failure position; existing wrapper/EP command suites PASS. Actual
  ARM64 USB unit compiles; staged source restored to0217 hash f2420dd5...
  No cold PHY writes or hardware success inferred; full build still needed.

## 2026-11-18: startup trace reaches PE_lockdown_iokit;0217 checkpoints

- User reports last startup-trace line kernel_bootstrap: PE_lockdown_iokit.
  This demonstrates execution beyond the version banner. It does not prove
  the call blocks: next vm restrictions/kperf/BSD steps have sparse logging.
- Source PE_lockdown_iokit performs a scalar zone flag assignment then
  StartIOKitMatching; root matching allocates an IOWorkLoop/registers service.
  Added DREAMLTE-only checkpoints before/after matching, return, VM CPU
  restrictions, kperf and BSD entry; enables existing BSD init checkpoints
  and brackets throttle_init. No bypass of IOKit, scheduler or root logic.
- Promoted0216 failure-only endpoint snapshots alongside0217; no USB
  initialization sequence change. Four actual ARM64 translation units PASS
  (pe_init/startup/bsd_init/sweet_usb). Exact0215 artifact plus plain patches
  matches all four reviewed complete files. Both USB wrapper and actual
  endpoint completion/status/timeout tests PASS; new test added to CI gate.
- Current phone still has0215 startup_debug=1; host sees no gadget.0217
  requires full CI and exact artifact verification before a new BOOT trial.
- Code commita947a493d424c503224c594a3b9ba046b7967fc1 pushed. Full0217
  CI44259521488 dispatched and confirmed queued. Preparation session27807
  waits on this exact run then verifies nine sources/six symbols, preserves
  stock BOOT components and packages0217 with startup_debug=1/dreamlteusb=2.
  Private script/log research/dreamlte/prepare-0217.py and .log; never flashes.
- Continuation verified live CI44259521488/job134649187730 in Build and
  preparation session27807/PID49363. Phone absent from host USB; requested
  Download Mode ahead of next trial. No new flash. Consolidated active S8
  NOTES handoff to remove contradictory superseded statuses; byte-for-byte
  donor tail unchanged. Goal remains active; no USB completion claim.
- Added pre-flash linked-string gate for ten required0217/0216 checkpoint
  messages in addition to nine complete source hashes and six symbols. All
  ten strings present in actual local ARM64 objects; old0215 kernel lacks
  them. Exact0217 preparation will run updated verifier after download.
  CI44259521488 remains live/Build; no rebuild/replacement or phone write.

## 2026-11-18: framebuffer0214 boots to USB endpoint setup

- Fresh Download Mode session accepted verified framebuffer0214 BOOT:
  Heimdall upload reached100%, exited0 and rebooted. Log archived privately
  at research/dreamlte/ci-44119574729/heimdall-boot-0214.log. Installed BOOT
  SHA256 fa8b862c1eb4e054ca581d45cc5957f7327b8f4cfd3432375471d49aa85a14b3.
- User reports visible `SWEET USB: endpoint 0 setup failed`. This verifies
  physical framebuffer text and XNU reaching gadget EP0 setup, after DCTL
  reset. The combined failure message does not identify which EP command
  failed; preceding command/status or timeout line is still needed. Host
  sees no gadget. No USB enumeration/transfer or userspace success claimed.
- Android was not restored. Latest trial wrote only BOOT; converted USERDATA
  deployment remains unsuccessful as documented below.
- USB2 wake/timing0215 promoted into xnu/dreamlte at5439710; actual reviewed
  source hash updated. Full CI44256127913 at5439710 is in_progress (Build).
  Do not replace that run merely due to polling timeout.0215 is not flashed.

- Continuation classified as progress: added prepared0216 failure-only EP
  register snapshots outside active profile and actual-function EP command
  tests.0215/0216 command parameter writes, delayed completion, status error
  and bounded timeout pass across six physical endpoints; diagnostics add no
  MMIO writes.0216 USB translation-unit ARM64 compile PASS; staged0215 source
  restored and its df5d49b... hash rechecked. No new hardware trial claimed.
- Exact0215 CI44256127913 remains live/in_progress. Preparation session67425
  waits for that exact5439710 run, then downloads and verifies seven compiled
  sources/six linked symbols before packaging a separate0215 BOOT. Script
  research/dreamlte/prepare-0215.py; log prepare-0215.log; it never flashes.
  User's preceding EP command/status screen line remains pending.

- Additional physical report: Waiting on IOProviderClass IOMedia Content
  Apple_HFS, then Failed to write boot-picker-bringup-reason to NVRAM.
  Actual IOKitBSDInit.cpp confirms default Apple_HFS media matching and the
  latter message in BSD_BOOTFAIL_MEDIA_MISSING handling. This establishes
  execution beyond synchronous USB setup into root discovery, not a mounted
  filesystem. USB setup returns on error; root progress does not prove USB.
  No S8 UFS root provider exists yet and USERDATA deployment is incomplete.
  NVRAM failure is a secondary missing-media diagnostic, not a demonstrated
  cause of the EP0 setup failure. Host still has no gadget.

- Fresh host evidence on continuation: phone returned to Download Mode
  (04e8:685d), with no host reset required. Retried explicitly authorized
  converted sparse USERDATA upload using --no-reboot after checking sparse
  header, exact file size and32GiB expanded fit within measured partition.
  Protocol/session/PIT succeeded; first sequence confirmation failed at0%,
  then end-session failed. Heimdall exit1; log root/heimdall-userdata-sparse-
  fresh-20261118.log under private research/dreamlte. No BOOT/protected write
  in this retry. USERDATA may be partial; no deployment success claimed.
  Requested exact phone-side Download Mode error before any further retry.
- CI44256127913 at5439710 remains authoritatively in_progress/Build;
  preparation PID47387/session67425 remains live. No replacement dispatched.

- User reports no new text after failed sparse upload and will re-enter
  Download Mode. Host now sees fresh USB device046/04e8:685d. Exact0215
  CI44256127913 SUCCESS at5439710; preparation session67425 is downloading
  the exact kernel/buildtree, then verifying actual content before packaging.
  No further USERDATA attempt or BOOT write until candidate checks complete.

## 2026-11-18: USB0215 verified, flashed; runtime report pending

- New0215 physical report: last visible line Darwin Kernel Version22.6.8,
  much less output than0214. Host has no gadget. Do not classify0215 as an
  EP0 failure without its trace. Source startup.c prints version at entry
  to kernel_bootstrap, before scale_setup/vm_mem_bootstrap and much earlier
  than BSD USB probe. Visible stop is not proof of the precise CPU halt.
- Streaming comparison of every xnu/ file in exact0214 and0215 buildtrees
  finds only bsd/dev/sweet_usb.c changed; no added/deleted source files.
  ADTs byte-identical. USB changes execute after networking initialization,
  so they do not directly execute before the reported version line.
- Packaged same verified0215 kernel/ADT/loader with existing startup_debug=1
  to expose startup phases without source changes. Candidate
  shim/out/dreamlte-xnu-0215-startup.img,18,432,016B,SHA256
  6ddd75d186a5d8881a47d65bcc9266314e48ae5907c799b8455f338c1826cacc.
  BOOT component/header preservation and exact payload PASS; not flashed.
  Requested Download Mode re-entry.0216 remains prepared, not promoted.

- Fresh Download Mode device047 arrived. Startup-trace0215 BOOT above
  rehashed then flashed successfully:100%, Heimdall exit0/reboot. Exact log
  ci-44256127913/heimdall-boot-0215-startup.log. Current BOOT is now0215
  plus startup_debug=1; same verified kernel, no source/USB change in trial.
  Immediate host check finds no gadget; requested last three startup lines.
  BOOT only; no Android restoration or new USERDATA/protected write.

- CI44256127913 SUCCESS at5439710b649202ada57dbef4fd50e061d57f18ed. Exact
  artifact verification PASS: seven complete compiled source hashes, six
  linked symbols and all active patch/profile hashes. Kernel SHA256
  d0359a2566c1c9048c17f7c9f0d107ad10c428b5bc41870abb87ad35a790080a.
- Preparation session67425 completed0. Separate BOOT0215 is18,432,016B,
  SHA2565a484fa65b5e4ba3039562cd1bde43cea68faba732e19d4b7ba8391dd4fff17f.
  Original ramdisk/second/DTBH/header fields preserved and payload/BOOT fit
  verified; dreamlteusb=2. Exact manifests/logs in private ci-44256127913.
- Fresh Download Mode device046 accepted BOOT-only0215: Heimdall100%, exit0,
  upload/reboot successful.0215 now replaces0214. No USERDATA or protected
  write in this flash; no Android restoration. Host immediate check finds
  zero1209:0001; asked user for USB2CFG/reset/EP command and last screen line.
  Physical enumeration/transfers remain unproven; root deployment incomplete.


## 2026-11-13: base changed to HEROLTE

- User requested origin https://github.com/wardevsa/ios-a5xelte.git,
  branch herolte. Origin changed; local dreamlte-bringup branch based on
  ff2c55e19f1a66fb811ed85bd17a21de9fc727bf. Old main and S8 probe commits
  a50b31a/d857f24 remain locally. Donor NOTES.md is historical.
- The requested A8/iOS 12 investigation is superseded for immediate kernel
  bring-up by this explicit repository choice. HEROLTE uses XNU 8796 / iOS
  16 with a 4K kernel; do not claim an iOS 12 image has been prepared.
- Read HEROLTE_PROGRESS.md and docs/herolte-bringup.md for donor behavior,
  but do not apply S7 addresses or its userdata approval to the S8.

## Verified S8 device evidence

Android: LineageOS 15 userdebug, Linux 4.4.302-gfe8224c5a0ac-dirty.
adb root works; kexec_load returned ENOSYS (38). User authorized BOOT test
flashing. Preserve RECOVERY, bootloader, EFS/CPEFS and USERDATA.

The pre-Linux probe was booted twice, returning to Android both times.
Probe 0001 flashed with Heimdall 2.2.2; expanded 0002 via root ADB BOOT write.
0002 readback SHA256:
408a9b18ed9db01063e1a237d747146c0f7b17b593270642de9d159aa5f9a7a6

Recovered through /proc/cmdline:
- MIDR = 0x410fd034: Cortex-A53 r0p4.
- MPIDR = 0x80000100: affinity 0x100.
- CurrentEL = 4: EL1.
- SCTLR_EL1 = 0x30c5183e: MMU off.
- CNTFRQ_EL0 = 0: use verified DT clock 26 MHz.
- MMFR0 = 0x1122: 4K supported; 16K unsupported on boot CPU.

Live DT: main GICv2 GICD 0x10201000, GICC 0x10202000; virtual timer PPI11
(INTID27). PSCI SMC. RAM upper bank 0x880000000+0x80000000 has no live-DT
reserved-memory entry. Initial XNU window limited to first 512 MiB.

S8 framebuffer is only a candidate: cmdline 0xcc000000, Android fb0
1440x2960, stride5760. DECON_F=0x12860000. **No custom scanout verified.**
The loader is headless and XNU early console goes to RAM scratch rather
than making unverified S7 display writes.

## Backups / restore

Ignored backup/galaxy-s8-2026-11-13 contains original boot/recovery/efs/cpefs
images, verified SHA256SUMS, PIT and private device logs. Ignored dtb/
contains live trees. Never add these to git.
- BOOT /dev/block/sda7, 41943040 bytes, PIT ID7.
  SHA256 71fb593969288f3a5a5dc6c4c4da35a53b045650cc293c6e8e4028ac3a7982a5
- RECOVERY /dev/block/sda8, 48234496 bytes, PIT ID8.
  SHA256 a0db11153d9136648358f51e205943578263d0672932d22c8bd40e829fcbfe68
- USERDATA /dev/block/sda24, untouched.

Original BOOT restored and hash matched after 0002; Android rebooted,
sys.boot_completed=1. ADB returned to unprivileged mode.
Restore fallback: download mode, heimdall flash --BOOT <verified original>.
Samsung download mode uses VolumeDown+Bixby+Power (not S7 Home).

## New deliverables / checks

- shim/s8: known-working pre-Linux handoff probe and register reporting.
- shim/dreamlte: HEROLTE-derived XNU loader; Clang/LLD build passed,
  PC-relative objects, valid Image header. **Not device-tested.**
  Log page 0x8afff000; early console RAM sink 0x8b000000..0x8c1fffff;
  both outside initrd/FDT and upper-bank XNU RAM, with no DT reservations.
  Failure halts; no unverified PMU recovery sequence is executed.
- tools/mkadt_dreamlte.py: one A53, S8 GIC, upper 512 MiB, no UFS/display/
  GPU/touch/PMIC/Wi-Fi nodes; serialized and parsed assertions passed.
- tools/herolte-pack-boot.py: explicit --chip 8895 added, default remains
  8890; S8 DTBH and original ramdisk preserved byte-for-byte in packing test.
- xnu/dreamlte/0204-dreamlte-early-board.patch: modifies early display sink
  and marker addresses after 0203; dry-run passed on reconstructed headers.
- tools/dreamlte-build-profile.py: 128 patches (donor through 0203 + S8
  overlays 0204/0205). Excludes later S7 MMIO drivers. Build uses
  MACHINE_CONFIG=HEROLTE.
- Workflow xnu adds board_profile=dreamlte. This is kernel-only bring-up;
  no compatible rootfs assembled, no XNU boot yet, no GUI claim.

GitHub account authenticated, but upstream permission READ. Creating an
account fork for the CI build while preserving origin. Record exact CI IDs,
compile results, hardware observations and restore results below.

## CI / repository milestone

- Initial S8 implementation commit: d9e3b434b7462d0dc452aa11feef327b755f9888.
- Authenticated account has READ access upstream; created fork
  stonedDiscord/ios-a5xelte, remote build. Origin remains wardevsa/ios-a5xelte.
- Fork default branch set to dreamlte-bringup so workflow_dispatch is found.
- CI run 43434858911, job 131917216434 (macos-15-intel), profile dreamlte,
  machine config HEROLTE, DEVELOPMENT, commit d9e3b43. Started; result pending.
- No XNU flash performed. Loader-only packaging is a host test only.

## 2026-11-13: diagnostic recovery path verified

- Optional probe 0003 wrote `DREAMLTE pre-Linux last_kmsg probe 0003` into the
  Exynos snapshot kernel-log region before entering unchanged Linux.
- After reboot, root ADB recovered the exact marker from `/proc/last_kmsg`.
  This proves a pre-Linux loader can leave a small diagnostic marker for later
  recovery; it is not an XNU boot result.
- Restored the verified stock BOOT; readback SHA256 is
  `71fb593969288f3a5a5dc6c4c4da35a53b045650cc293c6e8e4028ac3a7982a5`.

## 2026-11-16: A03 progress reviewed and portable work adapted

- Reviewed build/a03-bringup at f1e16010e5a1b7d94657a867158a81bad0788682.
  A03 BOOT0069 deployment and0068 page-in mutex/CPU-time evidence are donor
  observations, not S8 results. No verified A03 home screen/input was recorded.
- Added S8 overlay0205 with bounded daemon/annotation/startup/IPC diagnostics,
  task snapshots including kernel waits/CPU times, opt-in iOS16 provisional
  replies, scoped scalar Sandbox API and entitlement-gated work intervals.
  All optional boot modes default off. Existing donor software providers are
  retained without registering A03 duplicates. Full scope/dependency map:
  docs/dreamlte-a03-port.md.
- Kept measured S8 4K/A53/EL1/GICv2 and upper512MiB RAM profile. No UNISOC
  MMIO, eMMC/GPT/root paths, USB download/reset sequences or A03 write
  authorization imported. USERDATA/protected partitions untouched.
- Staging produces128 patches and a hash/provenance manifest. CI now checks
  ARM64 and linked S8 diagnostics. Root tweaks use actual staged OS version;
  local compile helper supports fork-specific CI paths and clang override.
- Previous S8 CI43434858911 is now confirmed SUCCESS (not pending). Downloaded
  its exact build tree/log privately for validation; no new S8 boot evidence.
- Host regression suites PASS: actual-code Sandbox unsupported ops/user-copy
  errors, entitlement grant gates, bounded crash selection/annotations,
  HOST budgets and sampler process selection/four-pass timing.
- Local arm64 objects:13 initial translation units plus4 IPC/IOKit units
  compiled, zero failures, with -mgeneral-regs-only. Expected DREAMLTE trap,
  crash and sampler symbols present in the exception object. Plain git apply
  and whole-file comparison against pristine CI sources verified separately.
- Loader build and minimal ADT generation PASS. No phone flash/root write
  performed. Full updated kernel CI result will be recorded below.

- Port commit53686534f052c8bdf28764edff3ac4e259536e2e pushed to build fork.
  Full S8 CI run43879179527 (macos-15-intel, DEVELOPMENT/HEROLTE,
  board_profile=dreamlte) started; outcome pending.
  https://github.com/stonedDiscord/ios-a5xelte/actions/runs/43879179527
- Whole-overlay validation: plain git apply on pristine CI files produced
  all16 complete files byte-identical to the locally compiled source inputs.

- Also ported read-only root prerequisite inspection, matching-cache UUID/
  dependency verification and local/exported cache symbolication under
  tools/dreamlte-* names. Synthetic exported-symbol/redacted/bounds tests
  PASS without Apple data; no root image or installer deployed.

- Additional regression PASS:192 strict/provisional reply combinations
  exercise the actual patched predicate. Kernel-wait symbolication resolved
  an exact Mach-O object symbol for both continuation/frame and retained
  valid frames before a truncated log tail. No runtime claim from these tests.

### Full CI43879179527 failure and correction

- Run failed in ipc_kmsg.c4336: expected expression. The new bounded-log
  extern declaration preceded the existing empty statement after the
  invalid_reply label. Apple Clang16 rejects that placement; local Clang23
  accepted it as a language extension. Moved the extern after the statement.
- This was a compile failure, not a kernel/phone result. Retry required.

- Corrective commit527db60 pushed. CI retry43890925469 queued with the same
  S8 DEVELOPMENT/HEROLTE profile; result pending.
  https://github.com/stonedDiscord/ios-a5xelte/actions/runs/43890925469
- Corrected overlay plain-apply/full16-file equality PASS. All15 local C
  translation-unit checks PASS with explicit -std=gnu11 and
  -mgeneral-regs-only; two IOKit C++ objects passed the earlier check.

## 2026-11-17: caught up with Nov 16 A03 branch

- Fetched build/a03-bringup through ebb9eb4 (2026-11-16 23:31 +0100).
  BOOT0078 evidence is a physical iOS clock/lock-screen report and
  SpringBoard UIApplication event-loop samples, not an unlocked home or
  verified touch. analyticsd/backboardd remain in followup samples;
  ScreenTime vault assertion and PosterBoard crashes persist.
- A03 0145 USB/HID input candidate passed CI43969089570 and host action/touch
  tests. The latest committed handoff still queues BOOT0079; no provider,
  client or physical input delivery result is recorded.
- A03's 1GiB window is validated against its own live RAM/reservations;
  0142 local UID/GID UUID mapping matches its Libinfo; 0144 root metadata
  writer remained unstaged. These device-specific changes were not copied.
- Reviewed 0135–0145. Read-only VFS/credential probes depend on A03's USB
  command path; DREAMLTE still needs console recovery before those probes can
  be useful. Generic HID builder results do not test S8 touch hardware.
- Updated the adaptation map in docs/dreamlte-a03-port.md. DREAMLTE retry
  CI43890925469 succeeded: kernel build, profile marker checks and A53 LSE
  scan passed with zero LSE instructions. It built overlay0205 at527db60;
  no S8 boot/GUI test followed. CI:
  https://github.com/stonedDiscord/ios-a5xelte/actions/runs/43890925469

## 2026-11-17: persistent early XNU trace prepared

- Rechecked the connected SM-G950F: Android completed boot, ADB shell is root,
  and BOOT /dev/block/sda7 still matches the verified stock hash from Nov 13.
  RECOVERY, EFS/CPEFS and USERDATA remain untouched.
- The 20H392 IPSW is iPhone10,3/10,6 (d22ap), iOS 16.7.16. Its BuildManifest
  identifies OS image 087-86698-044.dmg and DeviceTree.d22ap.im4p. These are
  donor assets, not S8 runtime evidence. ReVa currently reports no open
  programs/project files, and the kernelcache import did not complete.
- Added draft overlay0206 to map only the two verified Exynos snapshot blocks
  and append loader/XNU early-stage text to the `last_kmsg` buffer. The trial
  reuses the previously verified 0x91200200 cursor and 0x91a00000..0x91c00000
  log area; no disk or protected-partition writes are added. Snapshot capture
  stops at XNU's existing stage-7 low-map teardown.
- Local validation: overlay applies to the exact CI43890925469 build tree;
  modified `start.s` and `sweet_early.c` compile with zero failures using the
  recovered CI commands. DREAMLTE profile stages129 patches. Loader rebuild
  and minimal ADT generation pass. ReVa imported and analyzed the loader ELF;
  its snapshot writer checks the verified buffer bounds and persists through
  the ARM data cache. ReVa cannot import the kernelcache/IMG4 file formats.
- Full S8 profile CI44047499178 SUCCESS (DEVELOPMENT/HEROLTE,
  board_profile=dreamlte, commit da1a8b1). Kernel build, DREAMLTE checks and
  Cortex-A53 LSE scan passed. Kernel artifact SHA256 is in its private
  `SHA256SUMS`; it is kept outside Git at `/tmp/dreamlte-ci44047499178`.
- Packaged BOOT candidate `shim/out/dreamlte-xnu-0206.img`, SHA256
  `7635350bc14ee2cbcb983f668e6f53d34d3c6ad5a7ce7ba01c23b054ca4efca8`;
  18,423,824 bytes, within the 41,943,040-byte S8 BOOT partition. S8 chip
  8895 DTBH, stock ramdisk, empty second stage and DTBH are preserved. This is
  a kernel-only XNU entry test; no rootfs is assembled.
- BOOT-only trial flash succeeded via Heimdall 2.2.2. The phone rebooted from
  download mode, then stopped enumerating over USB (neither Android ADB nor
  Heimdall download mode is currently visible). The screen is unobserved and
  no XNU entry marker has yet been recovered; treat boot progress as unknown.
  The next required hardware action is VolumeDown+Power forced restart, then
  VolumeDown+Bixby+Power to re-enter download mode, restore the original BOOT,
  boot Android, and read `/proc/last_kmsg`. Do not attempt another flash until
  the verified original hash is restored.
- Extracted the matching `DeviceTree.d22ap.im4p` to ignored
  `research/ipsw-x/d22ap.adt`. Inspection found its 66-property `/product`
  node reports iPhone X. The DREAMLTE ADT builder had been deleting this node;
  changed it to retain the donor's non-placeholder product properties for the
  eventual 20H392 userspace identity. This does not alter Exynos memory/GIC
  hardware data. Product-aware ADT round-trip and S8 RAM/CPU assertions PASS.
- Packaged a separate product-aware candidate at
  `shim/out/dreamlte-xnu-0207.img`, SHA256
  `9e48ccafd2d00e7e1ad3a4cd9c3cef785e72cf4f23c19f28ecf0a7acd0001ce4`.
  Stock Samsung ramdisk, second stage, and DTBH match byte-for-byte; candidate
  fits BOOT. The connected phone returned to rooted Android after 0206;
  `/dev/block/sda7` matched the original BOOT hash before the next trial.
- Recovered 0206 `/proc/last_kmsg` to ignored
  `backup/galaxy-s8-2026-11-13/last-kmsg-0206.txt`. The XNU trace shows entry,
  platform setup, CPU topology, CPU bootstrap, startup bootstrap and CPU init;
  its last marker is `entering arm_vm_init`. This is evidence of reaching
  `arm_vm_init`, not of it returning. The phone's next Android boot confirms
  the trial returned to Android; the exact failure point inside VM init is
  unknown.
- Flashed 0207 to BOOT only with Heimdall 2.2.2. PIT/session completed and
  Heimdall reported `BOOT upload successful`; after its reboot the phone is
  currently absent from both ADB and Heimdall. 0207 XNU progress is unknown,
  and its `/proc/last_kmsg` has not yet been recovered. The latest known stock
  BOOT hash was verified immediately before this flash. No RECOVERY,
  bootloader, EFS/CPEFS or USERDATA writes were made.
- Next: force-restart with VolumeDown+Power, enter download mode with
  VolumeDown+Bixby+Power, restore the verified stock BOOT and verify its hash,
  then boot Android and capture 0207 `/proc/last_kmsg` before another trial.
- Download mode returned. Restored stock BOOT with Heimdall 2.2.2, booted
  Android, and verified `/dev/block/sda7` SHA256
  `71fb593969288f3a5a5dc6c4c4da35a53b045650cc293c6e8e4028ac3a7982a5`.
  Captured ignored `backup/galaxy-s8-2026-11-13/last-kmsg-0207.txt` (47,375
  bytes). Its final XNU marker is also `entering arm_vm_init`; it has the same
  platform/CPU milestones as 0206 and no VM-init return. Thus preserving the
  donor `/product` identity did not advance the observed kernel boot.
- Added draft overlay0208 to keep the S8 RAM logger active beyond stage7,
  mark VM window/page-table setup and `arm_vm_physmap_init`, then disable it
  immediately before the TTBR0 switch. This distinguishes a stall in physmap
  setup from a failure during translation-table replacement. Patch dry-run
  passes against the exact 0206 CI build tree. Profile stages130 patches.
- Full S8 profile CI44057485509 SUCCESS (DEVELOPMENT/HEROLTE,
  board_profile=dreamlte, commit 0f083da). Profile checks and Cortex-A53 LSE
  scan passed. Kernel artifact SHA256 is in its private `SHA256SUMS`, kept
  outside Git at `/tmp/dreamlte-ci44057485509`.
- Packaged BOOT candidate `shim/out/dreamlte-xnu-0208.img`, SHA256
  `94eadeea8a7fe7af5168558af83acdfc4768f442e17c2633db96c0e890c5799d`,
  18,427,920 bytes, within the 41,943,040-byte S8 BOOT partition. Kernel
  strings contain all four VM milestones. Stock ramdisk, second stage and
  DTBH match byte-for-byte; DTBH identifies chip8895. The stock BOOT hash was
  verified immediately before flashing.
- Flashed 0208 to BOOT only with Heimdall 2.2.2; it reported
  `BOOT upload successful`. After reboot, neither ADB nor Heimdall currently
  detects the phone. Screen and XNU progress are unknown; 0208 last_kmsg is
  not yet recovered. Next: force restart (VolumeDown+Power), enter download
  mode (VolumeDown+Bixby+Power), restore original BOOT and verify its hash,
  boot Android, and retrieve `/proc/last_kmsg` before planning another trial.
  RECOVERY, bootloader, EFS/CPEFS and USERDATA remain untouched.
- Download mode returned. Restored verified stock BOOT with Heimdall 2.2.2,
  booted Android, and confirmed `/dev/block/sda7` hash
  `71fb593969288f3a5a5dc6c4c4da35a53b045650cc293c6e8e4028ac3a7982a5`.
  Captured ignored `backup/galaxy-s8-2026-11-13/last-kmsg-0208.txt` (47,554
  bytes). After the 0208 markers for completed VM window/page tables,
  `arm_vm_physmap_init` entry, and `physmap ready; switching TTBR0`, there is
  no post-switch marker. The trace does not establish whether the fault is in
  TTBR0 replacement or in the logger's deliberate shutdown before it.
- Added draft overlay0209 to relocate the bounded RAM logger and early output
  pointers through `phystokv()` after the TTBR0 switch, then use existing
  stage10-13 markers through `pmap_bootstrap`. Patch dry-run passes against
  the exact CI44057485509 source tree. Profile now stages131 patches.
- Full S8 profile CI44071890093 SUCCESS (DEVELOPMENT/HEROLTE,
  board_profile=dreamlte, commit 908e843). Profile checks and Cortex-A53 LSE
  scan passed. Kernel SHA256 `e5781fcec2d37436317c91167c7426c41eaacf66d1e9e8f30dd6fca64d5913f4`,
  stored outside Git in `/tmp/dreamlte-ci44071890093`.
- Packaged candidate `shim/out/dreamlte-xnu-0209.img`, SHA256
  `1ac1f91771e2e4fffe8535ee2d5338114309be248a6e3e57c2a03188ec3be347`,
  18,427,920 bytes, within the S8 BOOT partition. Kernel strings include
  post-TTBR markers; stock ramdisk, second stage and DTBH match byte-for-byte.
  Android reported boot complete and `/dev/block/sda7` matched the stock
  hash immediately before the trial.
- Flashed 0209 to BOOT only via Heimdall 2.2.2. It reported
  `BOOT upload successful`. The phone is currently absent from ADB, USB and
  Heimdall after reboot; screen and XNU progress are unknown. Next: return to
  download mode, restore and hash-check stock BOOT, boot Android, and collect
  `/proc/last_kmsg` before deciding the next kernel change. Protected
  partitions and USERDATA remain untouched.

## 2026-11-17: DWC3 logging probe 0210

- Restored stock BOOT after 0209, verified its SHA256 as
  `71fb593969288f3a5a5dc6c4c4da35a53b045650cc293c6e8e4028ac3a7982a5`,
  booted rooted Android and captured its 47,578-byte `/proc/last_kmsg` over
  ADB USB. The XNU trace still ends at `physmap ready; switching TTBR0`.
- Android reports Exynos DWC3 at `0x10c00000`, Samsung PHY at `0x10e00000`,
  and high-speed UDC mode. The donor A03 console uses a different MUSB PHY;
  its PHY init/reset sequence is not portable. Existing SWEET DWC3 EP0 code
  is a reference for a future S8 transport. A full DWC3 gadget/stream is not
  implemented by this probe.
- Added a guarded, read-only DWC3 register snapshot to the DREAMLTE loader
  trace (`GSNPSID`, `GCTL`, `DCTL`, `DSTS`, `DCFG`) and an ADB USB helper for
  retrieving `/proc/last_kmsg` after Android returns. The helper was tested
  against the current phone. No DWC3/PHY writes were added.
- Loader build passed. Candidate `shim/out/dreamlte-xnu-0210.img` is
  18,427,920 bytes, SHA256
  `f0cf2d324e00813bed697b9d4bf857fcc290c2de054a5f93eeec2f9166fc1cd1`.
  It contains the existing 0209 kernel payload; stock ramdisk, empty second
  stage, DTBH and Exynos8895 entry match byte-for-byte. It fits the 41,943,040
  byte BOOT partition.
- After verifying the stock BOOT hash, flashed candidate 0210 to BOOT only
  with Heimdall 2.2.2; upload succeeded. The phone stopped enumerating after
  reboot and remained absent from ADB and Heimdall for 45 seconds. Heimdall
  then detected download mode; restored stock BOOT and confirmed
  `/dev/block/sda7` SHA256
  `71fb593969288f3a5a5dc6c4c4da35a53b045650cc293c6e8e4028ac3a7982a5`.
  Android completed boot, and the 47,726-byte trace was captured with the
  ADB helper to ignored `last-kmsg-0210.txt`.
- 0210 trace reports `GSNPSID=0x5533280a`, `GCTL=0x30c12004`, `DCTL=0`,
  `DSTS=0x00520004`, and `DCFG=0x00080804`, then the same XNU milestones as
  0209, ending at `physmap ready; switching TTBR0`. These raw loader-time
  DWC3 reads confirm access to the controller block, not USB enumeration or
  stream operation. RECOVERY, bootloaders, EFS/CPEFS and USERDATA remain
  untouched.

## 2026-11-17: correct snapshot mappings after TTBR0 (0211)

- Revalidated rooted Android boot complete, stock BOOT hash and recovered
  0210 trace (47,726 bytes). This continuation makes source progress; the
  previous trial also yielded new DWC3 register evidence.
- Found a concrete diagnostic bug in0209: `phystokv()` rejects the snapshot
  cursor/buffer and RAM framebuffer sink, which are below `gPhysBase` and
  outside the managed upper-bank RAM. Its illegal-PA path calls panic.
  Thus the missing stage10 cannot establish a TTBR hardware failure.
- Overlay0211 installs two explicit WB/XN kernel block aliases for the
  already-used snapshot regions before physmap initialization. Relocation
  uses these aliases, never phystokv on low RAM. DREAMLTE putc now appends
  every character (stage numbers, newlines, panic formatting included) and
  skips the unverified framebuffer sink. Donor behavior remains unchanged.
- Validation: dry-run against exact0209 source passes; profile stages132
  patches; both modified translation units compile to ARM64 objects with
  gnu11/general-register-only flags. Actual mapping-helper host check passes
  for both descriptors, cursor/buffer offsets and preserved neighbor slots.
  Loader rebuild passes. Full CI and device test remain required.
- Phone remains in Android with verified stock BOOT; no new flash performed.
- Fix commit660745e pushed to build fork. Full S8 CI44085718513 is queued,
  job134047808756 (macos-15-intel), exact head
  660745e28657cd55e51d69a37b8a22dd0e1e1951. Live watch session87525.
  https://github.com/stonedDiscord/ios-a5xelte/actions/runs/44085718513
  Superseded dispatch44085601704 used0210; do not use its kernel for0211.
- Rechecked Android USB: UDC10c00000.dwc3 reports high-speed/configured.
  This is Android's transport; bare XNU USB enumeration remains unverified.
- During CI, captured the live Android debugfs DWC3 regdump privately and
  reviewed Exynos8895 Linux PHY/wrapper source at3cfb914658ab. Recorded
  measured core state, DMA upper-address evidence, Exynos VBUS override,
  PHY version-dependent register-base adjustment and next transport gates in
  docs/dreamlte-usb.md. No PHY or controller writes were performed.
- CI44085718513 re-polled by GitHub API: job134047808756 is in progress,
  Build active; dependency/setup steps succeeded. Watch33999 subsequently
  hit a network timeout, not a terminal build result. Continue polling this
  exact run rather than dispatching a replacement. No new BOOT flash yet.

## 2026-11-17: opt-in S8 ECM transport candidate0212

- Previous turn made progress through measured USB/source evidence; exact
  CI44085718513 remains live in its Build step (not a failed/stale job).
- Added0212: reuses the donor DWC3 ECM endpoint/network code under DREAMLTE,
  substitutes S8 core mapping and Exynos PHY VBUS setup, and hooks BSD network
  startup before root discovery. No donor UFS or disk log startup is called.
  Default dreamlteusb=0 does nothing; =1 reads core state; =2 attempts takeover
  only for the measured ID and stopped core/awake PHY. Cold clock/reset PHY
  bring-up remains necessary if those firmware-state preconditions fail.
- Actual staged wrapper host test PASS for opt-in/read-only paths, invalid ID,
  running core, PHY reset/suspend refusal, version-dependent register layout,
  device-mode selection and preserved-bit VBUS writes. Both modified BSD
  translation units compile to ARM64 objects with gnu11/general-register-only
  flags. USB object has no unresolved donor sweet_log symbols. Profile stages
  133 patches. These checks do not prove endpoint/PHY/DMA operation on S8.
- 0212 is not in CI44085718513 (which intentionally builds0211). Keep its
  result/artifact separate; test0211 first, then build0212 for a USB trial.
  Phone is still on stock Android; no new BOOT flash in this continuation.

## 2026-11-17: 0211 BOOT trial

- CI44085718513 SUCCESS at exact660745e: kernel build, DREAMLTE profile
  verification and Cortex-A53 LSE scan all passed. Downloaded exact kernel/
  buildtree and full log privately under /tmp/dreamlte-ci44085718513.
  Kernel SHA256 d6fed9f8a40695d70226f4c58bea6970fb0e0c826c5674faff83c19a1d4c1bbd.
- Packaged shim/out/dreamlte-xnu-0211.img, 18,427,920 bytes, SHA256
  3cf785959bfd645bdcc7edfa2554c6a84dca475f1058076be0ed35172f7034c0.
  Exact profile contains0211 and excludes0212; kernel checksum verified.
  Stock ramdisk/second/DTBH match byte-for-byte; chip8895 and BOOT fit pass.
- Root Android boot complete and stock /dev/block/sda7 hash verified
  immediately before adb reboot download. Heimdall2.2.2 BOOT-only upload
  succeeded and rebooted. ADB, Heimdall and USB enumeration are now absent;
  no runtime0211 marker recovered yet. Screen unobserved.
- Requested physical forced restart/download mode so original BOOT can be
  restored, hash-checked and Android last_kmsg recovered before another trial.
  No RECOVERY, bootloader, EFS/CPEFS or USERDATA writes performed.
- ECM candidate0212 committed9f90d9f/84f0922 and pushed; pristine artifact
  plain-apply and whole-file comparison match locally compiled BSD sources.
  It is not yet full-CI/device tested. Do not confuse it with this0211 trial.

## 2026-11-17: recovered0211; caught silently skipped overlays

- User reports Samsung logo during0211, then returned phone to Download
  Mode. Restored stock BOOT with Heimdall, booted Android solely to retrieve
  diagnostics, rooted ADB and verified stock /dev/block/sda7 SHA256. Captured
  47,734-byte last-kmsg-0211.txt privately; final marker still TTBR0 boundary.
- CRITICAL correction to prior claims: extracted actual CI44085718513 source
  does NOT contain0209 or0211. Its manifest lists staged patches, not applied
  patches. The compiler used0208-era logger, which explains missing digits/
  newlines. Thus this trial did not execute0211; its green CI/profile checks
  were insufficient proof of the intended patch set. Earlier0209/0210 also
  need to be interpreted as0208-era kernel diagnostics.
- Reproduced0209 rejection with the build system's actual git apply --check.
  Its short-context hunks worked with GNU patch (including fuzz) but failed
  git apply. Regenerated0209 with full context from exact artifact source;
  now plain git apply accepts0209,0211 and0212 in sequence. Four resulting
  sources match local ARM64 compile inputs (after normalizing logger indent).
- CI now fails immediately if a DREAMLTE overlay cannot apply, requires
  linked snapshot/USB symbols plus actual mapping helper in compiled source,
  and runs the wrapper host test against staged USB source. Embedded workflow
  Python and modified dxb bash syntax validated. This closes the false-green
  gate before any further phone trial.
- Cancelled obsolete0212 run44090286065 (997a740) because it could silently
  skip the same logger fixes. A corrected combined logger+USB CI is next.
  No new flash until that verified build; stock BOOT is restored. Android is
  a diagnostic recovery checkpoint, not the target runtime. User explicitly
  emphasized progressing to running XNU with USB.
- Corrective commit5ac173d pushed; combined logger/USB CI44091780583
  dispatched at exact5ac173d (DEVELOPMENT/HEROLTE, dreamlte, macos-15-intel).
  https://github.com/stonedDiscord/ios-a5xelte/actions/runs/44091780583
  Poll this run; inspect actual sources and linked symbols before packaging
  the next candidate with dreamlteusb=2.

## 2026-11-17: persistent console and correct4K alias range (0213)

- Prior goal turn made source/build-gate progress. Revalidated exact combined
  CI44091780583 live in Build and Android connection; no new flash performed.
- Found snapshot alias used VM_MIN_KERNEL_ADDRESS, which differs from
  LOW_GLOBAL_BASE_ADDRESS in the actual4K non-large-memory kernel. The
  latter's L2 tables are initialized and its8MiB range is VM-reserved. Changed
  0211 alias to LOW_GLOBAL_BASE_ADDRESS+2MiB (cursor) /+4MiB (buffer), avoiding
  an uninitialized L1 slot. The former host model assumed ARM_LARGE_MEMORY;
  it did not validate this actual build layout.
- Added0213: keep bounded snapshot output active through stage20 and normal
  kernel lifetime, register it as serial output without framebuffer writes.
  This closes the diagnostic gap between pmap and BSD USB startup.
- Five modified translation units compile to ARM64 objects (gnu11/general
  regs only). Plain git apply on fresh exact CI source plus full five-file
  comparison to compile inputs PASS. USB wrapper host checks still PASS.
  Profile stages134 patches; CI also checks linked snapshot serial provider.
- Added host live-USB checker for real EP0 descriptors/status/configuration,
  ECM interface identity and optional three ping replies. Help/syntax and
  missing-device reporting checked; no hardware pass claimed.
- Cancelled44091780583 before flashing because this address/console fix is
  needed for the meaningful USB trial. Corrected combined build follows.
- Corrected combined logger/USB/serial commitfe42384 pushed. CI44094150615
  dispatched for DEVELOPMENT/HEROLTE dreamlte on macos-15-intel.
  https://github.com/stonedDiscord/ios-a5xelte/actions/runs/44094150615
  Exact source/kernel inspection remains required before USB-enabled BOOT.
  Final Android boot-complete/stock BOOT hash check passed; all protected
  partitions and USERDATA remain untouched.

## 2026-11-17: USB0213 trial; new user direction and framebuffer0214

- User explicitly prohibits restoring Android again. Do not flash stock BOOT
  for log recovery. User additionally authorizes converting the local IPSW
  and flashing the converted iOS filesystem to existing USERDATA/sda24.
  Preserve partition table, RECOVERY, bootloaders and EFS/CPEFS. USERDATA was
  measured at58,556,678,144 bytes before leaving Android.
- CI44094150615 SUCCESS. Actual five complete source hashes and six linked
  symbols verified, matching reviewed0213 inputs (not just patch staging).
  Kernel SHA2564bb81128dbc81c320f53e20a1d2d6521f988bd446a75b2422364beb848976f5f.
  New reusable content verifier rejects older false-green artifacts.
- Packaged0213 with dreamlteusb=2, candidate SHA256
  3fdc26f35563267c167ed865bc6da99508dc4684857b53f27c147ea70b04ea1d,
  18,427,920 bytes. Stock header/ramdisk/DTBH preserved. BOOT-only Heimdall
  upload successful. User reports Samsung Galaxy logo; no host USB gadget.
  Runtime markers unavailable;0213 remains installed. Android NOT restored.
- Local IPSW iPhone10,3,iPhone10,6_16.7.16_20H392_Restore.ipsw identified,
  d22ap OS087-86698-044.dmg, SystemOS087-86593-047.dmg, AppOS087-86715-047.dmg.
  All extracted privately to research/dreamlte/root/assets. Built APFS-FUSE
  locally and mounted all three read-only; launchd and arm64 dyld cache exist.
  Conversion to HFSX/root staging and USERDATA flash remain unfinished.
- User requested framebuffer console based on kernel source. Reviewed
  Exynos8895 dpu decon_reg_set_trigger/regs-decon.h at3cfb914658ab:
  DECON_F0x12860000, trigger+0x70, HW enable bit0, mask bit4, auto-mask bit12.
  S7 trigger bits are not valid S8 enable sequence. Buffer0xcc000000 is
  supplied by live s3cfb.bootloaderfb; measured1440x2960/stride5760.
- Added loader fbtext and overlay0214: early framebuffer output until TTBR0
  retirement, then RAM-only gap until serial init maps scanout with
  ml_io_map_wcomb and mirrors normal output to both RAM and display.
  Loader builds; three affected ARM64 compile checks and plain git apply/
  full-source equality pass. Physical scanout still needs trial verification.
  No claim that source addresses alone prove displayed output or live USB.

## 2026-11-17: framebuffer bootstrap mapping correction

- CI44111718665 at ae6094f succeeded, but is NOT approved for flashing:
  review found0214 moved framebuffer from L1 slot2 to slot3 while0206
  still installed snapshot descriptors in the framebuffer L2. This loses
  snapshot low aliases after MMU enable. No phone write used that artifact.
- Corrected0214 to allocate a separate low-RAM L2 for snapshot cursor/log.
  The current profile fits the eight-page bootstrap allocation. Exact0213
  artifact plus plain git apply matches all seven reviewed complete sources;
  start.s now joins the mandatory source-hash check. Corrected actual start.s
  compiles to ARM64. Previous local start.s sandbox lacked0206; it was
  replaced with the actual artifact source before this check.
- Expanded USB source map through Exynos8895 CMU/FSYS0 gates, Q-channel,
  reference selector and PMU isolation; see docs/dreamlte-usb.md. No new
  PMU/clock writes or successful USB runtime claimed. Phone remains in
  Download Mode on0213 BOOT; no Android restoration performed.

## 2026-11-17: converted20H392 root passes host validation

- Corrected framebuffer full CI44115872187 dispatched at7e95994; now Build
  in progress. Poll that exact run;44111718665 is superseded. No new BOOT
  flash yet. Phone is visible in Download Mode; Android was not restored.
- Added userspace HFSX conversion tools. Patched private libdmg-hfsplus
  UTF-8 decoding and allocation offsets above4GiB; forced high-offset/Unicode
  smoke image passes fsck. Original full attempts were rejected before flash
  due to these issues and cryptex symlink traversal; final generator skips
  already-supplied symlink subtrees. No phone write used incomplete images.
- Final root image research/dreamlte/root/ios-16.7.16-20H392-hfsx.img is
  34,359,738,368 bytes, below measured58,556,678,144-byte USERDATA. Full
  read-only fsck PASS. Extracted launchd and all43 dyld-cache components
  match source SHA256 byte-for-byte (44 comparisons). Mode/UID/GID checks
  passed for launchd, logd markers and plaintext keybag. Root has both
  cryptexes; hard links are materialized as copies.
- Image is non-journaled; xattrs/BSD flags/timestamps are not preserved.
  These conversion limits are documented in docs/dreamlte-root-conversion.md.
  No claim of metadata-complete restore, runtime mounting or userspace boot.
- Heimdall2.2.2 source inspected:64-bit total-byte packet and64-bit host
  unsigned-long offsets handle this image size. USERDATA write is explicitly
  authorized; preserve PIT and all other partitions. Flash remains pending
  until final image checksum is recorded.

- Further0214 source review added required command-mode frame requests:
  DECON SHADOW_REG_UPDATE_REQ+0x60 bit31 before HW unmask at+0x70, matching
  decon_reg_update_req_and_unmask. Loader presents after drawing; early XNU
  maps DECON's L1 slot0 (seven of eight bootstrap pages total); normal serial
  maps DECON MMIO and presents each character. Three affected ARM64 files
  compile; all seven complete source hashes match plain apply to actual0213.
  CI44115872187 lacks this frame-request change and is superseded.
- Converted root SHA25635427cc9d9f40b6383afabf1b0f5370ebc4f85a42d3f079708b6548121dca3e7.
  Raw USERDATA Heimdall upload failed at its first sequence confirmation
  (reported0%); session end failed too. USERDATA may be partially written;
  do not claim deployment success or restore Android. USB still Download
  Mode. Requested phone-side error text; converting the same validated HFSX
  image to Android sparse format and checking expanded hash before retry.

- Final framebuffer CI44119574729 dispatched at9498204. This is the required
  frame-request+separate-L2 build; poll exact run without replacement.
- Android sparse image15,409,217,756B passed complete expanded-image SHA256
  equality to the validated32GiB HFSX. Sparse USERDATA retry with --resume
  failed to begin session (no payload sent). Asked for physical forced restart
  and re-entry to Download Mode to reset the failed raw-upload USB session.
  Pending user physical action; no Android restoration/other partition write.

- Additional read-only HFS-image cache prerequisite check PASS: all42 declared
  subcache UUIDs, mapping bounds, symbols UUID and required core dependency
  names; cache has2710 image entries. This supplements full content hashes
  without claiming signature/runtime verification.

## 2026-11-17: source-derived USB2 wake/timing follow-up

- Previous turn classified as progress (framebuffer fixes, validated root and
  attempted USERDATA transport). Re-polled exact CI44119574729 at9498204: now
  in_progress, Build active. No restart or replacement dispatched. Phone
  still enumerates Download Mode; physical session reset response pending.
- Further pinned Linux core.c review found existing takeover omits USB2
  ENBLSLPM/SUSPHY clear and post-reset suspend-clock scale. Prepared0215
  outside the active profile under xnu/dreamlte-next: guard core/USB2 PHY
  reset, preserve board config while waking USB2 before reset, set GCTL
  PWRDNSCALE=4125 for measured/live-DT66MHz after reset, clear vendor bits6/7.
- Actual wrapper host checks PASS for both0214 and0215, including all32 GCTL
  bit preservation cases and new reset refusals. 0x30c12004 becomes0x80e92004,
  agreeing with prior working Android dump. Plain apply/full-source equality
  PASS; modified USB translation unit ARM64 compile PASS (gnu11/general regs).
  These are host/source results, not S8 enumeration. No new phone write.
-0215 intentionally not part of CI44119574729 or current source-hash manifest.
  First test0214 display, then promote0215/update hashes/build if warranted.
  Next USB source SHA256df5d49b67402780ee2b3f347197b80c407a4c81598593cb8916082cda262770b.

## 2026-11-17: read-only Download Mode session recovery check

- Re-polled exact framebuffer CI44119574729: in_progress, Build active at
  job134168348363 (started16:06UTC). This is a verified wait, not a stopped
  build; no restart dispatched. Prepared0215 remains outside active profile.
- Tested a fresh read-only download-pit --no-reboot handshake to avoid
  unnecessarily requiring physical buttons. It failed sending the handshake;
  no PIT downloaded and no partition payload sent. Host PyUSB reset_device
  subsequently returned ENOENT/Entity not found; phone now absent from lsusb.
  These operations cannot establish a recovered flashing session. Existing
  physical Download Mode re-entry request remains necessary. No Android
  restoration or additional BOOT/USERDATA/protected partition write occurred.
- Host live gadget checker still finds no1209:0001. Objective remains
  unachieved: no verified framebuffer trial, XNU USB enumeration or transfers.

## 2026-11-17: exact-run artifact preparation waiting on CI

- Previous turn made new recovery evidence; current continuation revalidated
  CI44119574729 still in_progress/Build and phone absent from USB. No reset
  response yet. No new CI, firmware or partition writes.
- Started sequential host preparation session71698: wait for exact9498204
  CI44119574729 success, download kernel/buildtree under
  research/dreamlte/ci-44119574729, verify all seven actual source hashes and
  linked symbols, rebuild loader/ADT and package shim/out/dreamlte-xnu-0214.img
  with dreamlteusb=2. It writes prepared-boot.json only after all checks pass.
  It performs no flash. Preparation is waiting on the confirmed-live CI;
  do not restart due to an observation timeout. Watch session13877 also lives.

## 2026-11-17: exact framebuffer0214 candidate ready; hardware blocked

- CI44119574729 SUCCESS at9498204f7e3446d523d4420fcdef683f4e07f5d5.
  Build, profile verification and Cortex-A53 LSE scan passed. Preparation
  session71698 completed successfully; exact artifacts under
  research/dreamlte/ci-44119574729. Kernel SHA256
  2c76fa250cc0c9c38f17d17f75ac7b8470d74bb8580e2aebcd2760bea5bf4214.
- tools/dreamlte-verify-ci.py PASS for all seven actual compiled source
  hashes and six linked symbols. Packaged shim/out/dreamlte-xnu-0214.img,
  18,432,016 bytes, SHA256
  fa8b862c1eb4e054ca581d45cc5957f7327b8f4cfd3432375471d49aa85a14b3.
  Exact appended payload uses dreamlteusb=2. Independent comparison verifies
  stock ramdisk/second/DTBH and load/header fields unchanged, chip8895,
  fit within41,943,040-byte BOOT. This is prepared, NOT flashed/runtime proven.
- Phone remains absent from USB. The physical Download Mode/session-reset
  blocker has persisted across more than three consecutive goal turns.
  Fresh read-only handshake and host USB reset both failed; no new writes.
  All currently useful independent preparation is complete. Goal blocked
  pending user physical re-entry to Download Mode and phone-side error text.
- Next hardware actions remain authorized: sparse converted root to USERDATA
  with --no-reboot, then verified0214 BOOT (resume same successful session).
  Never restore Android. Verify visible loader/XNU text and actual host
  enumeration/control transfers/bidirectional data before claiming success.
  Prepared0215 stays outside the active profile pending diagnostic evidence.


0255 replug evidence: XNU returned as1209:0001 and USB control transfers passed. Console `research/dreamlte/2026-12-01-0255-post-replug-console.log` shows the RX_DETECT overlay still ended at `DSTS=00020001`; host enumeration required physical replug.

## 0277 capture: container repair succeeds, display client still undiscovered — 2026-12-03

Exact 0277 CI run 47074578667 completed successfully for commit
1d93eef47e88f3cea05b09aadd688225f7c64012. Prepared BOOT image
sha256 67dc86efac734d3c0487df551c9eeb523a48051eb1e6af1ca5aaf201c2f50aa0
was uploaded BOOT-only and USB control transfers remained available without
replug. The capture created all seven missing container skeleton directories,
reached Early boot complete, and launched SpringBoard and backboardd.

The 0277 capture extends past both launches without the earlier backboardd
nil-container-path exception or SpringBoard FBSDisplayMonitor assertion.
However it contains no IOMobileFramebuffer selector calls, IOSurface display
surface creation, SwapEnd, display power, or frame-swap evidence. AppleCLCD
registers at 1440x2960, so the remaining blocker is before framebuffer client
setup/service discovery. No visible UI is claimed. Preserve the verified 0275
fallback and do not alter USERDATA or other partitions.

## 0278 BOOT trial: loader reaches XNU jump, no post-jump USB yet — 2026-12-03

CI47096570387 completed successfully for commit980e2ab. Kernel artifact
SHA256 8d3566d41119cdfc52311e68eaf3d57b53b410323c10421b4f3113632aaaf682;
packaged BOOT image SHA256 7828ec58cec9d66cb3605a22e0956d6688c13c5f2d688c672fea5390e038f110.
BOOT verifier passed. Authorized BOOT-only upload reached 100% and rebooted.
User visually confirmed the S8 logo with top-left `DREAMLTE XNU loader entry
bootargs ... jump to XNU`, proving the loader accepted the image and transferred
control to XNU. The test gadget did not enumerate during the subsequent poll,
so post-jump XNU progress and SpringBoard remain unverified. No USERDATA or
protected partition was written.

## 0277 rollback A/B: early console and USB restored — 2026-12-03

After the user entered download mode, verified 0277 BOOT-only image was
restored successfully. The user confirmed the early framebuffer console and
XNU USB returned; control transfers pass at USB address49. Capture shows
AppleCLCD registration, keybagd and usermanagerd, with no early panic. This
proves the 0278 image regressed before the early console milestone, while
0277 remains a working early-boot baseline. No USERDATA or protected partition
writes occurred.
