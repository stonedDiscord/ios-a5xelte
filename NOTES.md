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

## 0279 flashed: SpringBoard starts; display client absent — 2026-12-03

CI47122830811 / commit0ff3c92 produced the verified DREAMLTE kernel. The
compiled overlay publishes AppleCLCD as `disp0`; BOOT verifier passed and
BOOT-only Heimdall upload completed. XNU USB/control transfers returned at
address51. Capture reaches root mount, container skeleton, launchd, keybagd,
usermanagerd and `exec SpringBoard` with no panic. It still has no
backboardd, IOMobileFramebuffer, IOSurface, CADisplay, SwapEnd or frame-swap
lines. Keep this image installed while investigating post-SpringBoard display
client discovery. USERDATA and protected partitions remain untouched.
## 0278 overlay corrected; CI retry pending — 2026-12-03

Commit eb9f04b1e19f081eea56a401b1099c13f57d0145 fixes 0278 against the
actual failed-run buildtree: AppleCLCD `registerService()` at line 251, with
`setName("disp0")` immediately before it. Patch dry-run against archived
47118433494 source passes. CI47120779066 (BOARD_PROFILE=dreamlte) failed
before overlay application because pinned donor fetch `0020-stage-bearssl.sh`
returned HTTP 502; no kernel artifact and no flash. Workflow retry must set
`cancel-in-progress: false`; keep phone on verified 0277 until the exact
DREAMLTE artifact contains `setName("disp0")` and passes BOOT verification.
# iOS 16 on sweet (Redmi Note 10 Pro, SM7150) - working notes

## Active S8 handoff — 2026-11-19

## 0277 rollback A/B confirmed — 2026-12-03

Verified 0277 BOOT-only restore after user-entered download mode. Early framebuffer console and XNU USB returned (control transfers PASS at address49); capture reaches AppleCLCD, keybagd and usermanagerd without early panic. 0278 therefore regresses before the early console milestone. Retain 0277 as baseline; remove only the added mode metadata in the next overlay while preserving disp0 identity.


## 0278 BOOT trial: loader reaches XNU jump — 2026-12-03

CI47096570387 succeeded for commit980e2ab; kernel sha256 8d3566d4... and BOOT sha256 7828ec58... passed packaging/BOOT verification. BOOT-only upload completed. User saw the Samsung S8 logo and top-left DREAMLTE XNU loader entry/bootargs/jump-to-XNU text, proving loader-to-XNU transfer. No post-jump XNU USB gadget appeared during the wait, so kernel/UI progress is unverified. No USERDATA or protected partition writes.


## 0278 display identity overlay prepared — 2026-12-03

Added committed overlay ed5342f (0278-dreamlte-display-service-identity.patch) to publish the AppleCLCD service as registry name `disp0` before `registerService()`. This matches the ADT display child and the hakios/IOMobileFramebuffer discovery identity. Host profile staging and patch SHA equality pass; loader build and USB control checks pass. XNU CI and BOOT-only hardware validation remain pending. No USERDATA or protected partition writes were made.


## 0277 capture complete: daemons survive, framebuffer client undiscovered — 2026-12-03

Exact CI47074578667 for commit1d93eef47e88f3cea05b09aadd688225f7c64012
completed successfully; prepared image sha256
67dc86efac734d3c0487df551c9eeb523a48051eb1e6af1ca5aaf201c2f50aa0 was
flashed BOOT-only. 0277 created the seven container skeleton directories,
reached Early boot complete, and launched SpringBoard/backboardd. The extended
capture shows neither the previous container/display-monitor crashes nor any
IOMobileFramebuffer selector, IOSurface display surface, SwapEnd, power, or
frame-swap event. AppleCLCD registration is present. Remaining work is to
repair display-service discovery/property setup before attempting physical
backlight changes. GUI remains unverified; preserve 0275 fallback and all
partition safeguards.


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
Commit13256fa pushed; exact CI46895937040 at13256fa8ef4a4decc55febe678a447575036904d
is building. Do not dispatch a duplicate. USERDATA retry verified32768MiB
chunk-by-chunk; complete device SHA256/protected/GPT checks are now running.


## USB without replug verified — 2026-12-02

Latest: original0263 packaging omitted `dreamlteusb=2`, disabling USB before
any logging. Repacked exact CI46855883771 kernel with saved0249 ADT and the
established boot args including startup_debug=1 and dreamlteusb=2. Corrected
image `shim/out/dreamlte-xnu-0263-enabled.img`, SHA256
a8353eaf6cbb6dab773fb42a5638d4bdb9f45f3522998e44f52ac6514acb54e6,
flashed BOOT-only100%. Without replug, USB returned at bus1/address52,
control transfers and retained console PASS, stable throughout125seconds.
Trace proves CONTROL1 read00, write/verify89, then high-speed host connection.
User confirms USB events without replug. All four subsequent normal reboots
passed at new addresses53,54,55,56 on the same port, with live control transfers
and retained console retrieval. Each trace verifies00->89 and high-speed
enumeration. Final live check at56 passes. Logs are ignored under
research/dreamlte/0263/ (enabled-reboot-validation.log and
enabled-reboot-{1,2,3,4}-console.log). Added final-image USB opt-in verifier and
fixed the docs recipe. No new kernel change or CI is required. Earlier0263
silent USB failures were trials with USB disabled, not tests of the MUIC route.
The no-replug USB goal is verified by initial boot plus four normal reboots;
phone remains running the working corrected0263 image. Historical entries
below are superseded by this verified result. iOS storage/root remains a
separate unfinished task. Do not write protected partitions.

0262 retained console retrieved after replug: guarded MAX77865 CONTROL1 read
PASS=`0x00`, meaning both USB data pins were routed open. Samsung's pinned
driver selects AP data route `COM_USB_AP=0x89`. Prepared overlay0263 to write
only CONTROL1=`0x89` after gadget rearm when the guarded initial read is
successful and differs; it restores GPIO state and verifies by reading back.
Local USB/MUIC model suite and exact incremental patch reproduction pass.
Commit870175a is pushed to build/dreamlte-bringup. Exact CI46855883771
SUCCESS; artifact verification PASS13 sources,11 symbols,145 diagnostics;
kernel SHA256a632e7197c946416ca437908cb63aded3caa9514eb95125d666a81d71d129ab0.
The verified stock-header candidate is
/tmp/dreamlte-0263-package/dreamlte-xnu-0263.img (18466832 bytes), SHA256
a1a9dd2e77d92e30d04c4d667d5f0e31e55fd09fb58e3479b91bda31ed0526f9. Host
started in Download mode; Heimdall read the PIT, uploaded only BOOT to100%,
and rebooted. The125second untouched-cable poll in
research/dreamlte/0263/untouched-usb-poll.log found neither XNU nor Download;
automatic enumeration still fails. Get the visible DREAMLTE console line to
confirm route write/readback before another BOOT trial. Protected partitions
were not written. See the top DREAMLTE_PROGRESS.md entry.

The user replugged after the failed 0263 attach and saw no USB logging. The
screen repeatedly shows `bsd_init: calling setconf`, waits on
`IOProviderClass IOMedia Content Apple_HFS`, and reports failure to write the
boot-picker bringup reason to NVRAM. This is root/media-provider wait evidence,
not a USB route result. Await the force-reboot screen state before another
write.

After the force reboot the same screen returned, and the phone was placed in
Download mode again. Heimdall detects04e8:685d, but no USB identity or log was
recovered after replug. `sweet_usb_probe()` precedes the later media wait, so
the screen does not show whether the route retry ran. Do not reflash unchanged
0263; the next trial needs an earlier or persistent USB diagnostic change.

0262 exact CI46848168649 and artifact verification PASS13 sources,11 symbols,
144 diagnostics. Stock-header image shim/out/dreamlte-xnu-0262.img
(18466832 bytes), SHA25662c587f72528bb83165e518cbcf3f15f200cb69a35f2817a15fe4c4ac3caa108,
flashed BOOT-only successfully100% and rebooted; no other partition written.
Untouched-cable poll started09:31:14 UTC in research/dreamlte/0262/.
Poll completed125seconds without XNU or Download identity; automatic attach
still fails. User reported link U3. Replug restored USB access and the
retained log showed CONTROL1=`0x00`. 0262 itself never wrote MUIC CONTROL1.
See the top DREAMLTE_PROGRESS.md entry for0263.

0261 post-replug console now captured (429513 bytes), host EP0 PASS at
1209:0001 bus1/address47. Retry readbacks and core/endpoint rearm succeed;
DWC3 restarts, returns to U3, then a later host reset leads to high-speed
enumeration. This is post-replug, not proof of automatic enumeration.
0262 adds read-only MAX77865 CONTROL1 measurement via guarded GPIO I2C on
GPE5-6/7; it logs route, restores GPIO, and never changes route. All local
USB/MUIC tests pass. Exact CI46848168649 active at aac13c9b392bda2d2083215202856b985c6a3af1.
0261 remains installed with USB control transfers; can use its reboot endpoint
after verified build to enter Download. No flash yet.
See top DREAMLTE_PROGRESS.md.

0261 exact CI46843109056 and source/artifact verification passed. Stock-header
candidate shim/out/dreamlte-xnu-0261.img (18466832 bytes), SHA256
781e29c53ec10e17178f363def2e7e48ba3fbbfd73f4b498d7865c9429503ff2,
flashed BOOT-only successfully from manual Download: PIT read and BOOT upload
100%, then reboot. 0261 is installed. Untouched-cable poll started08:55:46
UTC; log research/dreamlte/0261/untouched-usb-poll.log. Poll completed125seconds without XNU or Download enumeration; automatic
attach still fails. User reports link state3 (U3). Request full last ATTACH
poll line before another change; console cannot be read over USB. Do not flash
again until diagnostic state is recorded. No protected partition was written.
See top DREAMLTE_PROGRESS.md.

0260 display evidence: DSTS=00120000 DCTL=0 DCFG=0 UTMI=463 LINK=180.
XNU polls but controller stopped and PHY sleep/suspend asserted.0261 clears
sleep/suspend and restores session before core reset; removes suspension
during endpoint rearm. Eight local USB/MUIC checks pass including executable
actual retry/failure model. CI/artifact/device validation pending. Asked user
for manual Download mode; USB reboot unavailable. BOOT-only trial authorized.
Exact CI46840474473 failed in new host test only (Xcode16 bzero macro); kernel compiled.
Run failed only in new host harness: Xcode16 treats bzero as a secure macro.
Kernel compile succeeded. Fixed harness helper name and rewrote the extracted retry bzero call; actual
retry model now passes locally. Exact CI46843109056 SUCCESS; kernel/profile/ARMv8 checks passed. Download
pending exact artifact/source verification before BOOT-only flash.
User entered Download, visible04e8:685d bus1/address46. No protocol handshake
or flash yet. Verify artifacts after this run completes and flash BOOT
directly; no prior PIT session. New retry model rejects0260 and passes0261.

Latest recovery observation: user replugged0260, but host still sees no XNU
or Download identity. Retained log unavailable. Await exact last display
line; do not flash/reboot before inspecting it. Possible regression:0260
holds UTMI sleep/suspend through core reset and failure paths can leave it
asserted. This is source review, not measured failure evidence. No new flash.

Latest0260: exact CI46832769020 SUCCESS, artifact verification PASS13 sources,
11 symbols and140 diagnostics. Original-stock-header candidate
shim/out/dreamlte-xnu-0260.img (18466832 bytes), SHA256
09988560bcdf29e203ed345f21434502973be1d0c8a3f88a53ccd73b1eff2ad1,
was flashed BOOT-only successfully100% and rebooted. 0260 is installed;
protected partitions were not written. One untouched-cable USB poll started
07:50:27 UTC (session49879); log research/dreamlte/0260/untouched-usb-poll.log.
Observation completed125seconds without either XNU or Download identity;
0260 failed automatic enumeration. Await one physical replug, then capture
retained0260 console to inspect session-off/restored readbacks. Do not flash
again before retrieving it. See top DREAMLTE_PROGRESS.md.
Older pending/installed0259 statuses below are historical.

Prepared0260 to test the missing session-invalid transition from Samsung
CAL disable(): clear LINK forced-valid bits8:7 and UTMI VBUS override bits10:9
for500ms before the existing retry reset. Off-state readbacks are checked;
readback failure rolls back the session registers. Session-off/restored
snapshots added. Seven local USB/MUIC models pass; new executable helper
fault/preservation test is wired into CI. Exact CI46832769020 is in progress at bcb425074f468180883b503c1fd3e4b283693ec7
on build/dreamlte-bringup; poll this run, do not dispatch another. Artifact
verification and BOOT-only trial pending. Charging/data-mode source tracing
is recorded in docs/dreamlte-usb.md: gadget unbind/rebind and external MUIC
routing are distinct paths. GPIO-I2C read-only probing is a possible next
measurement: a private draft and passing wire-protocol/fault model now live
under research/dreamlte/muic-gpio-probe/. They are not staged in0260 or tested
on hardware. Test0260 first, then consider this read-only diagnostic.

0259 is installed after a successful BOOT-only flash; exact CI46676628349
passed (source ac3880fcff94d5806590ee0cd0470e143e99edd5). It still required a
physical USB replug. Current host check PASS: XNU1209:0001, bus1/address44,
USB control transfers working. Captured682557 bytes to ignored local
`research/dreamlte/2026-12-02-0259-post-replug-console.log`.

The retry completed PHY TEST power cycling, STARTCFG/resources and controller
restart, then returned through U0/RX_DET/U3 without enumeration. Only the
physical replug produced high-speed reset/connect and EP0 requests. Transient
UTMI force-suspend bits have no diagnostic readback; do not equate successful
register programming with a proven electrical disconnect. Goal remains
unresolved. Next review complete Samsung disconnect/session handling and the
retry's EP0/event-buffer/failure cleanup before another overlay. No further
flash was made for this capture. Preserve all partitions other than authorized
BOOT. See the top DREAMLTE_PROGRESS.md entry; older pending/unflashed statuses
below are historical and superseded.

0257 completed the PHY power cycle and full rearm but still needed replug.
Found that retry `dreamlte_usb_vbus()` reasserted DP before endpoint setup;
0258 clears DP again while retaining session-valid until final reconnect. All
six local USB models pass; CI and BOOT-only trial are pending.
Exact CI46676628349 and artifact verification pass for0259; candidate shim/out/dreamlte-xnu-0259.img is packaged and unflashed.
Exact CI46667742523 and artifact verification pass for0258; candidate shim/out/dreamlte-xnu-0258.img is packaged and unflashed.

0256 fully rearmed DWC3 and EP0 but still needed a host reset after replug.
Prepared0257 to cycle the Samsung USB PHY power bits around the internal core
reset, using the existing verified power-up helper. All six local USB models
pass; CI and BOOT-only trial are pending.
Exact CI46661295224 and artifact verification pass for0257; candidate shim/out/dreamlte-xnu-0257.img is packaged and unflashed.

0255 still ended at DSTS=00020001 after RX_DETECT. Prepared0256 for a full
phone-side DWC3 CSFTRST and gadget rearm: PHY wake/timing, event ring,
resources, EP0 setup, Run/Stop and DP pull-up. All six local USB models pass;
CI and BOOT-only trial are pending.
Corrected exact CI46647465506 and artifact verification pass for0256; candidate shim/out/dreamlte-xnu-0256.img is packaged and unflashed.

0254 adds a500ms
0255 adds DWC3 TRGTULST_RX_DET during the detached retry, based on0253 ending at DSTS=00020001 without host reset. All six local USB models pass; CI pending.
Exact CI46634918075 and artifact verification pass for0255; candidate shim/out/dreamlte-xnu-0255.img is packaged and unflashed.
 DP pull-up-off dwell before Run/Stop so the host hub can sample the disconnect. Local USB models pass; CI pending.
Exact CI46626987820 and artifact verification pass for0254; candidate shim/out/dreamlte-xnu-0254.img is packaged and unflashed.

Exact CI46621082747 and artifact verification pass for0253. Kernel SHA256 is cba55db86383f532dac9c932e857a00e02e7c947c23e4808febde89552d16d58; candidate shim/out/dreamlte-xnu-0253.img is packaged and unflashed.
0253 BOOT-only upload then succeeded, but no USB identity appeared for125seconds with the cable untouched. Physical replug and retained-console evidence are pending.
The replug recovered1209:0001 and USB control transfers passed. Console `research/dreamlte/2026-12-01-0253-post-replug-console.log` shows0253 continued after `DSTS=00120001` and restarted at `DSTS=00020001`; host enumeration still required the replug.


0252 reached the new DP pull-up sequence but logged `cold retry halt timeout DSTS=00120001`; its old branch returned before the explicit pull-up-on step. Prepared0253 to continue through the bounded delay and balanced restart when DEVCTRLHLT is not reported. Local USB models pass; exact CI and BOOT-only trial are pending.

0251 executed its delayed retry but left the DP pull-up asserted, and the host
still needed the user's physical replug. Overlay0252 clears the DP pull-up
before the DWC3 Run/Stop pulse and restores it afterward. Exact CI46611495158
and artifact verification pass; kernel SHA256 is
565405224951590d3a8474bd8c64ce6e130207da3a4cb2d5f5da8019e84ad811. Candidate
shim/out/dreamlte-xnu-0252.img is packaged and unflashed (SHA256
5dc1745c57d250786f8c161846482b4d5f14756a6bd0e653acc6428d70128d1b). Next
BOOT-only trial with no cable movement.

0252 was flashed BOOT-only after the XNU reboot endpoint entered Download;
Heimdall reported PIT and BOOT upload success. After reboot, no1209:0001 or
04e8:685d appeared for over100seconds with the cable untouched. Automatic USB
enumeration remains unresolved; physical replug is required to recover logs.
The replug recovered1209:0001 and USB control transfers passed. Retained console shows0252 toggled DP pull-up, then `cold retry halt timeout DSTS=00120001`; it did not reach the halted state.

0250 post-replug console is decisive: startup received a full-speed reset and
connect, then stayed unconfigured in U3; the five-second retry skipped because
`reset=1 configured=0`. Prepared0251 removes the reset requirement and retries
when `ud.configured` is false. Local incremental patch and USB source checks
pass; profile stages172 patches. The user replugged and XNU1209:0001 is live
again on0250. Next exact CI, BOOT-only flash, and no-replug verification.
CI46600076397 passed0251 build/profile/LSE checks and exact artifact verification
(13 source files,11 symbols,128 diagnostics). Kernel SHA256
2fc4b0ebefaa77e9b4b8f246927feb6c3a4bc463b980f930610aa1c9f45c8f1b.
Prepared candidate shim/out/dreamlte-xnu-0251.img SHA256
67a3722f7331508c372bd746035cca7561492a326ffc185bcb441985cc62e632; not
flashed. Next BOOT-only trial and no-replug verification.

0250 BOOT-only flash completed on2026-12-01: Heimdall PIT read and BOOT upload
reached100%, then rebooted. User saw `DREAMLTE USB: cold retry skipped reset=1
configured=0`. Host observed Download disconnect, then no1209:0001 or04e8:685d
identity for several minutes with the cable untouched. 0250 is installed, but
USB success is unverified and the phone may have stopped before gadget
enumeration. Recover display/Download state and retrieve retained console.

Latest: fresh Download address21 responded to PIT read. Agent then omitted
--resume after print-pit --no-reboot, disrupting the session; subsequent
resume timed out before upload. No BOOT bytes written. Await another fresh
Download restart, then directly flash verified0250b with --BOOT, without
starting a separate PIT session first. See DREAMLTE_PROGRESS.md.

See the latest DREAMLTE_PROGRESS.md entry. 0249's VBUS-valid preassertion did
not fix cold attach and conflicts with the pinned Samsung pull-up sequence.
Current retained logs show initial U0/RX_DET/U3 without reset/EP0, then normal
high-speed enumeration after a host port reset. Prepared0250 restores the
Samsung pre-RUN_STOP sequence and, only if no reset/configuration has arrived
after five seconds, pulses DWC3 Run/Stop once (100ms off) to present a fresh
attach. Local patch application and USB host/DP/MUIC preflight checks pass;
profile stages171 patches. Current phone is still running0249 after its prior
replug;0250 is not flashed. CI46441108865 compiled the kernel but profile
verification failed because the reboot-test C model omitted the new reset
flag. Fixed the model; CI46444911105 passed build/profile/LSE checks and the
exact artifact verifier passes13 source files,11 symbols and128 diagnostics.
Prepared original-header candidate shim/out/dreamlte-xnu-0250b.img, size
18466832, SHA256 3660f9c44208f12ceafe2ea7729695ca8417d47a131e11c5f55bab13af964304.
The XNU reboot endpoint entered Download mode and host saw04e8:685d without
cable movement, but Heimdall's initial bulk handshake times out before PIT or
any partition write. A second attempt and host USB reset had the same result;
BOOT remains0249. The handset reports Samsung "Gadget Serial" Download mode.
Next user power-cycle to Download mode, then flash BOOT only and verify cold
attach without cable movement. Commits5dd9275 and3cc1593 remain pushed to
build/dreamlte-bringup. No protected partition was touched.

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
At that observation, the user had not yet replugged since the restart.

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
patch application equals compiled0239 input. The BOOT trial passed the
buttonless Download Mode check; it did not restore normal USB after reboot.
The first-boot page-array stall remains unexplained.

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



0230 local ARM64/model/patch-equality checks PASS. Adds pre-timeout-log
first/last/exit CLK,n,wake summary; retains0229 one-shot wake policy.
Model tests console-time bit31 change preserving captured clear samples.
11sources/6symbols/46strings; full CI next.0229 installed. No new flash.



LATEST0229 full fault unchanged: cmd2 active402/PAR0=1, CLK801b0048,
TEST0/PHYPIPE10, other core/session as0228. Wake lines not included;
do not infer absent. Verified exact CI source/profile again PASS; no gadget.
Failure CLK read follows many console prints, so cannot locate bit31 within
poll loop. Next0230 diagnostic captures first/last/exit CLK and wake count
before timeout prints, summarizes after dump; no new register policy.
0229 installed; no new flash yet. Avoid requesting the same full dump.



LATEST0229 partial physical: post-reset CLK001b0048->001b0048/PIPE10;
resource-entry CLK001b0048 immediately before parameter/CMDACT writes.
Reaches first resource command after successful STARTCFG; no poll/wake/
timeout/completion supplied yet. Do not infer absent lines or a hang.
Host no1209:0001 or Download Mode. Asked whether resource-entry stays final
or copy following result.0229 remains installed; preserve current boot.



0229 verified and BOOT flashed; active-command wake trace pending — 2026-11-19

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



0229 full CI44483460784 dispatched at168c141d7c3170de929f5f0242f2e79c7bea5d5c.
Preparation96832/script research/dreamlte/prepare-0229.py waits exact
run/head, downloads, verifies11sources/6symbols/45strings and packages;
never flashes. Log research/dreamlte/prepare-0229.log. Fresh Download Mode
request pending;0228 installed. Physical0229 effect untested.

User confirms fresh Download Mode ready. Host sees04e8:685d at device060.
0229 exact CI44483460784/head168c141 still building; preparation96832
continues waiting exact run. No protocol handshake or flash yet. Preserve
fresh mode for verified BOOT-only upload when build/image checks finish.




0229 local validation complete: ARM64 object and wrapper/EP/resource/CSR/
new resource-wake models PASS; overlay equality PASS. One guarded bit31
wake maximum during same active first EP0 resource command, no reissue.
11sources/6symbols/45strings. Fresh Download Mode requested; full CI next.
0228 remains installed; causal experiment only, no USB success claim.



LATEST0228 full fault: first resource cmd2 active402/PAR0=1, TEST0/PIPE10,
CLK801b0048 at failure vs001b0048 endpoint entry. Other measured core/
session values unchanged; EVT82ca6000/8/80001000/0. Bit31 returns after
endpoint-entry; timing/writer/causality unknown.0228 reset-only clear failed.
Prepare0229 bounded one-time guarded wake during same active EP0 resource
command, with entry/poll snapshots and no command reissue/reset loop.
0228 installed; no working USB. Preserve non-BOOT partitions.



LATEST0228 command result: user reports STRATCFG completed reg00000009
(compiled STARTCFG marker), then ep0cmd2 timeout. First transfer-resource
command still stalls despite CLK31 clear at endpoint entry/PIPE10/TEST0.
Failure-time PHY/PAR/core snapshot pending; no resources or USB success.
Review pinned Samsung command/core setup; keep0228 installed and visible.



LATEST0228 physical: pre-reset CLK001b0048/PIPE10/TEST0;
post-reset wake001b0048->001b0048/PIPE10; endpoint-entry same CLK/PIPE/TEST.
CLK31 clear at all three checkpoints; post-reset helper made no CLK write.
This locates progress before STARTCFG, not command completion. No later
0228 command result yet; requested same-boot STARTCFG/resources/running
or timeout/FAIL/PHY lines. Host still no1209:0001 gadget or Download Mode.
Keep installed0228 visible; no new flash or candidate until result arrives.



0228 verified and BOOT flashed — 2026-11-19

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

Earlier milestone states below are historical.



0228 CI44477847371 atb7c84d8 dispatched. Preparation76070/script
research/dreamlte/prepare-0228.py waits exact run then verifies/packages;
never flashes. Download Mode059 fresh/untouched. Installed0227.

0228 ready for full CI: post-DCTL-reset clear only CLK31,500us/exact
readback; pre-reset/endpoint CLK/PIPE/TEST snapshots. ARM64 plus modeled
bit-preservation/persistent-bit/reset/mux/free-clock refusal and all USB
suites PASS; patch equality PASS. Manifest11sources/6symbols/42strings.
Fresh Download Mode059 confirmed/untouched.0227 installed; no new flash.

LATEST0227 physical: cmd2 still402/PAR0=1 despite TEST0/PHYPIPE10.
CLK801b0048 has EN_UTMISUSPEND bit31 set again after helper required clear;
restoration point unknown. Session bits retained, event ring CSR verified,
no working USB. Next pre/post-reset clock snapshots and narrowly scoped
post-reset bit31 reassertion; no new reset/PLL/mux writes.0227 installed;
no live CI/prep or Download Mode/gadget at inspection.


0225 CI44316294206 at6943dd9 dispatched. Preparation14190/script
research/dreamlte/prepare-0225.py waits exact run, verifies11sources/
6symbols/36strings, packages; never flashes. Physical Download Mode asked.

User confirms Download Mode ready; host sees fresh056/04e8:685d. No
handshake or flash before0225 verification. CI44316294206 still running.

0226 CI44324136923 at42d14a1 dispatched. Preparation44451/script
research/dreamlte/prepare-0226.py waits exact run; verifies11sources/
6symbols/38strings and packages; never flashes. Physical mode request pending.

CURRENT0227 installed. Exact CI44331761587 SUCCESS at
b11e4f62e81cfb01eeef11d27c1fce7244c473b9;11 sources/6symbols/38strings/
profile PASS. Kernel SHA256d0b770e5d09c70d287a7bd7c3d0a0ce101a3a940490e1e2bbd096430936a5ca0.
BOOT18,448,400B SHA25608c9565fdac4d803fdef4434e720d51c0ffe15f84479024d3d69f3ce00ff8dbb.
Fresh Download Mode058 accepted100%, exit0/reboot; only BOOT written.
Exact artifacts/source manifest/flash log research/dreamlte/ci-44331761587.
Requested full clock/power/resource/failure trace. No USB success; no live
CI/prep. Next act on physical output only.

0227 CI44331761587 atb11e4f6 dispatched. Preparation15325 waits exact
run/head and verifies/packages, never flashes; private script/log
research/dreamlte/prepare-0227.py/.log. Fresh Download Mode request pending.

0226 physical: only PHY clock CLK=801b0049->001b0048
PIPE=0->10, then silence. Source guard rejects expected bit4 RETENABLEN
readback, so it returns before PHY power-up and EP0; no cmd2 result from0226.
0227 tolerates only bit4 mismatch while retaining reset/ref/common/PIPE
checks and the bit4 write. ARM64 object/model verifies ignored-bit4
continuation plus refusal paths; EP/resource/CSR tests and patch equality
PASS. Manifest11sources/6symbols/38strings. Current0226 remains installed;
request Download Mode then full CI. No new flash or USB success claim.

CURRENT0226 INSTALLED. Exact CI44324136923 SUCCESS at42d14a1dc97111ef63ee395158ff48e9e3ab60b7;11sources/6symbols/38strings/profile PASS.
Preparation44451 complete; no live CI/prep. Kernel SHA256b20ffad5cdf626b3166e24b46fa8214dab0b7e5539b696972f835eb3a1bbda5f.
BOOT18,448,400B SHA256a66f43216e55fbe89766809bcb1810cc065ee8d5c8d89e2417894274c93c2142.
Fresh Download Mode057 BOOT100%,exit0/reboot; only BOOT written. Private
artifacts/manifest/flash log research/dreamlte/ci-44324136923. Requested
clock/power/resource/FAIL readbacks; actual values pending. No USB success.

LATEST0225 full fault confirms resource cmd2 still402/PAR0=1 despite
TEST0. CLK801b0049/PHYPIPE0; other core/session readbacks unchanged.
0226 candidate follows Samsung8895 common block awake/free UTMI clock
under PORTRESET: CLK clear31/0,set4/19; PHYPIPE set4;10us reset hold,
500us settle, exact readback; strict primary/CLKCORE guard. Retains all
reference/PLL/SSC tuning, no secondary/PMU/CMU/mux changes. Hypothesis only.
ARM64/USB wrapper+EP+resource+CSR tests/patch equality PASS. Current
manifest11sources/6symbols/38strings; full CI next. Asked Download Mode;
0225 remains installed; no new flash. Next verify build then BOOT trial.

LATEST0225 physical: PHY power TEST=c->0 SEL0; later power snapshot
TEST0/PIPE0, then endpoint0 setup failed. Power-bit release confirmed,
endpoint functionality not established. Current failed command/PAR/core
trace requested; do not assume0224 cmd2 still identifies0225 failure.
Host no gadget/Download Mode; no live CI/prep/flash.0225 remains installed.
Next exact same-boot command trace, then select source-supported change.

CURRENT0225 INSTALLED: exact CI44316294206 SUCCESS at
6943dd9061b0993cdcbd5917e9260547303e43b3.11sources/6symbols/36strings/
profile PASS. Preparation14190 completed; no live CI/prep.
BOOT18,448,400B,SHA2565e947432783858d583842bd83025cea68d7f3cebf30565bedddf72115aaebf79.
Kernel SHA256a97dc9b6b188ee9467c831f53c624f8934dfbbfb07c0c2133d08ab0c376e492b.
Original BOOT components/header, fit/independent hash PASS. Fresh Download
Mode056 BOOT100%, Heimdall exit0/reboot. Only BOOT written. Private artifacts/
own manifest/flash log research/dreamlte/ci-44316294206. Requested PHY
power TEST before/after, resources/running or failure; physical effect pending.
Next depends on screen/host results. USB goal incomplete; never Android.

LATEST0224 missing readbacks received: DCFG80800/HW1=0160c93b;
EVT82cad000/8/80001000/0; PHY TEST=c PIPE=0. Header identifies TEST bits2/3
as HSP/SSP power-down, both asserted.0225 clears only those bits on strict
primary mux SEL lower6bits0; settle/readback and post-reset power guard.
No reference/PLL/CMU/PMU/mux/secondary-bank change. Not a proven sole cause.
ARM64 actual object, wrapper/EP/resource/CSR suites, patch equality PASS.
Current manifest11sources/6symbols/36strings. Full CI next;0224 installed,
phone not in Download Mode yet; physical mode request sent. No flash yet.

LATEST0224 physical: event CSR verified DMA82cad000/00000008,size80001000;
STARTCFG completed reg9. First resource cmd2 still active402, PAR0=1,
PAR1/2=0; session bits remain LINK08000180/UTMI660. No successful DMA,
enumeration or data inferred from register readback. Submitted trace omits
USB CSR and USB POWER lines; requested exact lines or explicit absence.
Next depends on these missing readbacks; no new build/flash yet. Host no
1209:0001 or Download Mode. Current installed0224, no live CI/preparation.

Reverification0224 exact artifact PASS11sources/6symbols/33strings/profile.
Both missing CSR/POWER lines exist in linked binary and failure helper;
omission in report does not prove display absence. Samsung command params
and resource-before-config order match current source. Await readbacks
before selecting any power/reset change; no additional flash performed.

CURRENT INSTALLED0224; exact CI44308837527 SUCCESS at
2c39e75540432a9fd362c9f605543a2224c96deb.11sources/6symbols/33strings/
profile PASS. Preparation87930 completed; no live CI/prep.
BOOT18,448,400B,SHA256973887c7ac074f6789f75bca5849865372ac3ab1400b617e00e98adbedad8c58.
Kernel SHA256d3d0cce0dfd55ed54e5ff75b09840ee1d9a499dc4e65ba380a90984f829d019e.
Original BOOT components/header, fit and independent hash PASS. Fresh
Download Mode055 BOOT100%, exit0/reboot. Only BOOT written. Exact private
artifacts/own manifest/flash log research/dreamlte/ci-44308837527.
Requested event CSR verified/mismatch, STARTCFG completed, USB CSR and
USB POWER lines or last3 lines. Physical0224 outcome pending; no USB pass.
Next depends on these readbacks; no blind PHY/clock programming. No Android
restoration or USERDATA/protected-partition writes.

LATEST PHYSICAL0223 reaches USB; phase5 stop did not recur. Session-valid
now confirmed at failure: LINK08000180 UTMI00000660, Q7e00 CLK801b0049.
USB2=40102400/GCTL80e92004; STARTCFG returns but first EP0 resource cmd2
stays402, PAR0=1/PAR1=0/PAR2=0. GSTS3e800000,DCTL0,DSTS00520000,EN0;
PIPE010c0002,HW3=10420085,BUS22220001/300. Soft reset1ms,DCFG00080804.
No working USB. Investigate remaining Samsung core prerequisites; no new
flash yet.0222 persistent phase5 report remains separate historical evidence.

0224 prepared: verify event address/size CSR before endpoints; failure-only
DCFG/HW1/event and PHYTEST/PIPE reads, STARTCFG completion. No new reset/
clock/power writes. ARM64 plus wrapper/EP/resource/CSR modeled tests and
plain patch equality PASS. Current manifest11 sources/33 diagnostics.
Next full CI;0223 remains installed, fresh Download Mode055 untouched.

0224 CI44308837527 at2c39e75 dispatched. Preparation87930/script
research/dreamlte/prepare-0224.py waits exact run then verifies/packages;
never flashes. Per-artifact terminal-error retries preserve partial files
in private directories. Current installed0223; Download Mode055 untouched.

CURRENT:0223 installed, exact CI44298522029 SUCCESS at
 d5f6472b35b456acbaa95c0716be23533066a2ea.11 sources/6 symbols/28 strings/
profile PASS. Kernel SHA25632291c02b546143bfc39bb61c09170afb2fbe9c94a44f14ab014282de659550f.
BOOT18,448,400B,SHA256dd65dd0a0fa476de64c12ff15245383c6d7073fee94b73ecc2f8912c772e35ce.
Original BOOT components/header, fit and independent hash PASS. Fresh
Download Mode054 BOOT100%, Heimdall exit0/reboot. Only BOOT written.
Private artifacts/own manifest/flash log research/dreamlte/ci-44298522029.
Preparation25298 completed after narrowing retry to missing buildtree;
no live CI/prep. Requested last3 visible lines, especially DREAMLTE VM.
Physical VM result pending; USB goal incomplete.0222 persistent phase5/no
later text means PMAP_STEAL completion before USB, not a USB failure trace.
0223 only adds bounded VM checkpoints; no allocator/startup bypass changes.
Next depends on physical trace. Never restore Android or blindly retry root.


0223 CI44298522029 at d5f6472 dispatched. Preparation26124 waits exact
run, verifies11 sources/6 symbols/28 strings and packages; never flashes.
Private script/log research/dreamlte/prepare-0223.py and .log.


0222 CI44285281557 at b4062f27e271a9b60f6c3d317868f27c51ef4012 dispatched.
Preparation24221/script research/dreamlte/prepare-0222.py waits exact run,
retries transient API polling, verifies9 sources/6 symbols/16 strings and
packages; never flashes. Log alongside. Installed0221, Download Mode053.

Latest0221 physical: USB2 remains40102400/Q7e00 but first resource cmd2
still402; soft reset done1ms GCTL30c12004/DCFG4. LINK08000000/UTMI60
lack session-valid; existing helper was after failed endpoint setup.
0222 promoted: existing VBUS override before DCTL reset and reassert/readback
before endpoints, matching Samsung CAL ordering. Actual ARM64/three suites/
plain patch PASS. Current source manifest0222/16 strings;0221 own archived.
Installed0221, fresh Download Mode053, no new flash; full CI next. Earlier
pending0221 screen statuses below are superseded by physical trace above.

CURRENT INSTALLED:0221 BOOT; fresh Download Mode052 accepted100%, Heimdall
exit0/reboot. Only BOOT/sda7 written. Immediate host no1209:0001 gadget.
Physical0221 result requested: post-reset USB2CFG, resources-assigned then
FAIL/CORE/PHY or running/events. No enumeration/control/data success yet.

Exact0221 CI44276126788 SUCCESS at3e18153bae65d8386c824e42cbb66a32b8968084.
Nine source hashes/six symbols/fifteen strings/profile PASS. Kernel SHA256
1135da14873d81cba5a9e4dd573a9db9e04e022a41b979400b60b6a3ddf7afbf.
BOOT shim/out/dreamlte-xnu-0221.img,18,448,400B,SHA256
69d063af00bee0e864b94f9557f4559a991a6b91b8488b3f89864b4f31a193a3.
Original BOOT components/header retained; fit/independent hash PASS.
Original preparation55332/PID58444 terminal poll-network error; retry53993
with same-run poll retries completed download/verification/packaging.
No live CI/prep remains. Private artifacts/manifests/flash log:
research/dreamlte/ci-44276126788. Current source manifest0221;0220 own
expected manifest archived in its exact CI directory.

0221 reapplies USB2 ENBLSLPM/SUSPHY bits8/6 clear immediately after link
reset and again after DCTL reset before endpoint commands. Source mask is
Samsung dwc3_phy_setup. Other board fields retained. Actual ARM64 compile,
modeled reset-default/all32-bit preservation and other USB suites PASS.
0220 physically confirmed Q7e00/LINK08000000/SEL0, but resource cmd2 still
active402 and USB2 reverted40102540 (previous0219 was40102400). PHY
version00010000 CLK801b0049 UTMI60. Thus QACT alone did not solve commands;
0221 tests reset-order regression.0219 first resource cmd2 reg402;
GCTL80e92004 GSTS3e800000 DCTL0 DSTS00520000 EN0; PIPE010c0002 HW3=10420085
BUS22220001/300.0219/0220 diagnostics retained. No physical0221 proof yet.

0218 tests Samsung STARTCFG then resources for every implemented physical
endpoint before SETEPCONFIG; removes repeated data STARTCFG on DREAMLTE.
Actual ARM64 compile and wrapper/command/resource tests PASS, not physical
proof. No cold PMU/CMU/PHY sequence added. Source map docs/dreamlte-usb.md.

0217 physical report: ep0 cmd1 reg00000401; PAR0=00000200,PAR1=00000500,
PAR2=0; GCTL80e92004,GSTS3e800000,USB2=40102400; DCTL0,DSTS00520000,EN0.
CMDACT remains set: first EP0 configuration timed out after STARTCFG
completed. Packet64/device-mode/USB2 awake fields match intent; halted
state is before RUN. Physical clock/electrical dependencies still unproven.
Earlier apparent version/PE_lockdown_iokit stops were superseded by reaching
USB initialization then Apple_HFS root matching. NVRAM error is secondary
missing-media fallback. Do not diagnose an established IOKit stall.

Target Galaxy S8 SM-G950F/Exynos8895, branch dreamlte-bringup. Read
DREAMLTE_PROGRESS.md and docs/dreamlte-bringup.md. Never restore Android.
BOOT/sda7 trials and converted IPSW root on existing USERDATA/sda24 authorized.
Preserve GPT, RECOVERY, bootloaders, EFS/CPEFS and all other partitions.
Donor history below is not S8 runtime evidence. Commit completed milestones.

Framebuffer0214 physically verified:0xcc000000,1440x2960,stride5760;
DECON0x12860000 request+0x60bit31,trigger+0x70bits12/0,clear4/8. Seven of
eight bootstrap pages. USB DWC3=0x10c00000,PHY=0x10e00000/0x10e10000,IRQ369.
Firmware5533280a, prior Android GHWPARAMS3=10420085 (16 IN/16 OUT).
0215 USB2 SUSPHY/ENBLSLPM clear and66MHz GCTL timing observed on screen.
Actual enumeration/control/data success still absent. Checker:
python3 tools/dreamlte-usb-check.py; ECM host192.168.7.1/24,phone192.168.7.2.

Converted20H392 root: research/dreamlte/root/ios-16.7.16-20H392-hfsx.img,
32GiB,SHA25635427cc9d9f40b6383afabf1b0f5370ebc4f85a42d3f079708b6548121dca3e7.
Full fsck/content/cache checks PASS. Sparse15,409,217,756B expands identically.
Raw and fresh sparse USERDATA uploads failed first sequence0%; resume failed.
USERDATA may be partial, deployment NOT successful. User saw no error text.
Latest log root/heimdall-userdata-sparse-fresh-20261118.log under research/dreamlte.
Avoid blind retries. S8 UFS runtime provider unfinished; root mount unproven.

Origin wardevsa/ios-a5xelte read-only; writable build remote
stonedDiscord/ios-a5xelte. Keep Apple binaries/device dumps/backups ignored.
Next: physical0221 result, then diagnose exact failing command and PHY
state; if enumeration appears, verify real descriptors/configuration and
bidirectional network traffic. Do not claim success from CI/model tests.
Existing goal remains active. No new USERDATA or protected writes.

## a5xelte fork handoff (2026-10-20)

The Samsung SM-A510F branch has a separate dated record in `A5XELTE_PROGRESS.md` and a donor replacement map in `docs/a5xelte-migration-map.md`. Its 4 KiB XNU boots four Exynos7580 cores with SGI1 verified, mounts an iOS 16 HFSX root from USERDATA, and executes launchd, SpringBoard and backboardd. A graphical SpringBoard frame remains unverified. The latest recovered log confirms backboardd has its stock system-container XML entitlement, yet it crashes after receiving a missing container path; `lsd` also aborts in system-group container URL initialization. The HFS `RENAME_SWAP` fallback was SWEET-only despite A5XELTE usermanagerd reporting ENOTSUP for atomic keybag writes. Patch `0117` enables the existing fallback for A5XELTE, and its four-core BOOT image was written to p10; the runtime log is pending. Recovery and EFS remain untouched. The SWEET notes below are donor history, not Samsung device results.

## Agent handoff / active work (2026-10-15, latest)

### >>> UPDATE 2026-10-18 (read first, then the 10-17 handoff below) <<<

**STATE at end of 2026-10-18 (evening):**
- On the phone: userdata = **image v15** (`/run/media/dipa/android/ios-sweet-ipsw/ios16-root-20H392-v15.img/.simg`; = v14 + `/private/var/preferences/SystemConfiguration/preferences.plist` with one network service "USB Ethernet": Interface DeviceName ue0 Type Ethernet, IPv4 Manual 192.168.7.2/24 router 192.168.7.1, DNS 1.1.1.1 8.8.8.8, set "Automatic" as CurrentSet). Fallback image v14 (v12/v13 deleted).
- Kernels: **0078** = all 8 cores (`cpus=8`, cpu6/7 = A76, homogeneous SMP; mkadt now emits 8 CPU nodes; ADT `shim/out/sweet-0078hi.adt`); **0079** = display off/on via IOMFB selector 12 kern_RequestPowerChange(state) (fade over 6 vsyncs, then black; verified: power button gives "SWEET FB: display off/on"); **0080** = `SWEET NET: <proc> route add/delete/change ...` and `... add/delete address ...` trace (built, `shim/out/shim-boot-0080s.img`, NOT booted yet).
- **Internet over USB: not working yet.** Host side is ready (temporary iptables: FORWARD accept for 192.168.7.0/24 + MASQUERADE, comment "ios-sweet"; lost on host reboot). With v15 the phone sent no DNS and no outbound traffic (only mDNS/ARP) -> configd probably did not apply the service (or did, without default route/DNS). Next: boot 0080s on v15, watch `SWEET NET` lines (does configd add 192.168.7.2 / default route on ue0?). If configd ignores ue0 (not an IOKit IONetworkInterface; configd 1241.140.6 source in `research/configd-1241`, SCNetworkInterface createInterface needs IONetworkInterface -> controller (IOMACAddress, SelfNamed) -> bus), add IOKit stand-ins and/or rename the ifnet to en*.
- Live log listener (`nc -ukl 5140`) may still be running, writing `logs/live-0078s.txt`.

**LIVE LOG over USB (0077, boot 0077s): no more recovery round-trips.** Boot an image with `sweetusb=2`, run `tools/sweet-usbnet.sh logs/live-NAME.txt` on the PC: it waits for the phone's CDC-ECM interface, sets 192.168.7.1/24 (sudo) and prints/saves the kernel console the phone streams every 100 ms as UDP to 192.168.7.1:5140 (starts with the last 64 KiB). `ping 192.168.7.2` checks the link. Current image: `shim/out/shim-boot-0077s.img` (kernel 0077, ADT sweet-0069hi, cpus=6, sweetfb_noconsole=1, sweetfb_hz=30, sweetusb=2). The recovery pull (`tools/sweet-log-pull.sh`) is still the way after a panic/hang before USB comes up.

**🎉 USB networking works (boot 0076s, 18:24 local): `ping 192.168.7.2` from the PC answers in ~1 ms, 0 % loss (200-packet burst, 1500-byte frames, 512/1024-byte frames).** 0075: CDC-ECM function (bulk 0x81/0x01, interrupt 0x82 NETWORK_CONNECTION; host MAC 02:00:5e:77:ee:01) + kernel ethernet ifnet `ue0` (legacy output, header strip like if_fake) with 192.168.7.2/24 set from the kernel (proto_plumb + SIOCAIFADDR on an in-kernel socket). 0076: received frames into one cluster mbuf (mbuf_allocpacket gave a first mbuf of length 0 -> panic "Failed mbuf validity check: len -14"). Host side (Linux cdc_ether, interface `enp0s20f0u3u1`): `nmcli dev set IF managed no; sudo ip addr add 192.168.7.1/24 dev IF; sudo ip link set IF up`. Boot image `shim/out/shim-boot-0076s.img` (`sweetusb=2`). iOS itself does not see ue0 yet (configd needs an IONetworkInterface in IOKit).

**USB device mode works (boot 0074s, 17:45 local): the host enumerates the phone at high speed as `1209:0001 ios-sweet "Sweet iOS (USB bring-up)"`.** 0072 read-only probe: ABL leaves the USB30_PRIM GDSC and all 7 USB clocks on, DWC3 v3.20a (GSNPSID 0x5533320a) in device mode (GCTL 0x00112000), halted (DCTL RUN_STOP 0, DSTS 0x00d3de04), event buffer still at ABL's 0xfdfc8000, QUSB2 PHY alive. 0073 (`sweetusb=2`): DCTL soft reset, own event buffer (polled, interrupt masked), ep0 DEPSTARTCFG/SETEPCONFIG/SETTRANSFRESOURCE, setup TRB, RUN_STOP; control-transfer state machine as Linux ep0.c; descriptors: vendor class, no data endpoints. It ran but no event came: **0074** forces the VBUS session in the Qualcomm wrapper (QSCRATCH 0xa6f8800: HS_PHY_CTRL |= UTMI_OTG_VBUS_VALID(20)|SW_SESSVLD_SEL(28), SS_PHY_CTRL |= LANE0_PWR_PRESENT(24), as Linux dwc3_qcom_vbus_override_enable) -> connect + enumeration. Image `shim/out/shim-boot-0074s.img`. Black Phone app: main thread waits in -[VMVoicemailManager fetchAccounts] (sync XPC; voicemail needs the modem).

**Navigation works (boot 0071s on v14, log `logs/boot-0071s.txt`):** swipe up from the bottom edge returns to the home screen; app switcher works. Two fixes: **0070** pid_hibernate (syscall 435 was nosys on the macOS config -> SIGSYS killed SpringBoard in -[SBToAppsWorkspaceTransaction _didComplete] when an app left the foreground; the only CONFIG_EMBEDDED-only entry in syscalls.master); **0071** touches starting within 48 px of an edge carry kIOHIDDigitizerEventFromEdgeTip (UIKit `_UIEventHIDTouchEdgeTypeForHIDEvent` reads the digitizer EventMask 0xb0007 bits 0x800/0x1000/0x2000/0x40000). Diagnosed, not fixed: Settings (Preferences) SIGTRAP in PodcastsUI func_1cdc47c58: force-unwrap of `URL.volumeTotalCapacity` (nil on our HFS+ root). Phone/Photos/Messages show black (MobilePhone launches, no crash) - next: stack samples via boot-arg `sweetsample=MobilePhone,MobileSlideShow,MobileSMS,SpringBoard` (image `shim/out/shim-boot-0071s.img`).

**🎉🎉 MILESTONE 2026-10-18 ~15:30 local: iOS 16.7 SPRINGBOARD HOME SCREEN ON THE PHONE** (boot `shim/out/shim-boot-0069s.img` = kernel 0069 + ADT `shim/out/sweet-0069hi.adt`, image **v14**; log `logs/boot-0069s-v14-HOMESCREEN.txt`). Home screen with a few apps, Settings opens, Control Center / lock screen / notification center work, touch + buttons work, 6 A55 cores (`cpus=6`), `sweetfb_noconsole=1 sweetfb_hz=30`. Known issue: cannot leave Settings (home gesture / AssistiveTouch home do nothing) - to investigate.
What it took today (in order): 0058 HID services (Apple IOHIDFamily-1915 user client), 0059 iPhone X identity (hw.product etc.), 0060 SPMI keys + GENI touch, 0061 1125x2436 presented display, 0062 RPMh L11C touch power + IOPMPowerSource battery, 0063 GENI FIFO packing (Goodix GT9896), 0064 PRIV_WORK_INTERVAL grant (SpringBoard "Failed to create work interval"), 0065 SMP via PSCI (6 A55), 0066 crash map regions, 0067 console mute without cons_ops write, 0068 IOSurface lookup of an already-mapped surface returns base -1 (backboardd snapshot crash), 0069 UFS log flush 10 s. Image v13: CommCenter removed from launchd.plist, BKNoWatchdogs. **Image v14** = v13 + Setup skipped (`/var/mobile/Library/Preferences/com.apple.purplebuddy.plist` SetupDone/SetupFinishedAllSteps true, SetupVersion 11, daemonizeNeedsToRun false; purplebuddy.notbackedup mini-buddy flags false; managedconfiguration.notbackedup LockdownActivationIndicatesCloudConfigurationAvailable false; springboard MCForceShowCloudConfigurationUI false) + mobileactivationd data ark seeded (`/private/var/containers/Data/System/D90C94C4-F94E-4FCF-8A28-A93BE3846D8E/Library/internal/data_ark.plist`, -ActivationState Activated etc.) + MediaToolbox D22/D221/Default SubServerConfiguration StartRecorderServer=false (mediaserverd crash loop: portrait-filter prewarm called NULL GL). **Activation:** ADT /chosen certificate-production-status 0, effective-production-status-ap 0, certificate-security-mode 1, effective-security-mode-sep 1 -> mobileactivationd's native Hactivation branch (Codex `codex/activation/report.md`; alternative 4-byte daemon patch documented there). Fallback image v13; v12 deleted.

**🎉 TOUCH WORKS (boot 0063u on image v13, 2026-10-18 ~13:15 local):** tapping (i) on Setup's Hello opens the device-info sheet; swipe-up is recognised (spinner, then back to Hello - under investigation). Chain: RPMh L11C vote (0062, `bsd/dev/sweet_rpmh.c`) -> GT9896 @0x5d on GENI SE7 (0063 fixed FIFO packing: register address went out byte-swapped) -> sweet_hid_touch -> SweetHIDTouch -> backboardd. Battery icon OK (0062 SweetBattery IOPMPowerSource, static 100 %). **Image v13** (= v12 + CommCenter jobs removed from launchd.plist + `BKNoWatchdogs`=true and `FBLaunchWatchdogExceptions{com.apple.purplebuddy:100}` in /var/mobile/Library/Preferences/com.apple.springboard.plist): Setup no longer killed by the scene-create watchdog (it blocked in CoreTelephony getSubscriptionInfo -> CommCenter, Codex `codex/setup/report.md`; that report also lists how to skip Setup: SetupDone/SetupFinishedAllSteps/SetupVersion=11 in com.apple.purplebuddy.plist + activation check). v9 deleted, fallback = v12. Input latency ~1 min with 1 CPU -> Codex task 11 = SMP via PSCI (`codex/smp/`).

**INPUT WORKS (boot 0060u on a freshly flashed v12, log `logs/boot-0060u.txt`):** power, volume up, volume down reach iOS (PMIC -> sweet_keys.c -> SweetHIDButtons -> backboardd). Power locks/unlocks (screen "off" shows the kernel console because the panel never really turns off). **Device identity fixed: iPhone X** (home indicator, Face-ID-style Setup). Earlier test (0059u, `sweethidtest=15` fake Home presses) advanced Setup from Hello to the language list.
- **0058** HID: `iokit/Kernel/arm/hid/`: IOHIDEventServiceUserClient + IOHIDEventServiceQueue + IOHIDEvent compiled UNCHANGED from Apple IOHIDFamily-1915.140.3 (= exact version of the iOS 16.7 IOHIDLib, clone in `research/iohid-1915`) over our minimal IOHIDEventService (SweetHID.cpp: SweetHIDButtons consumer page 0x0C power 0x30 / vol 0xE9/0xEA / menu 0x40; SweetHIDTouch digitizer collections). C hooks `sweet_hid_key(key, down)` (0 power, 1 vol+, 2 vol-, 3 home) and `sweet_hid_touch(finger, down, x, y)`. HID logs go to IOLog. Boot-arg `sweethidtest=N` = fake Home press every N s.
- **0059** identity: hw.machine/hw.model/hw.target/hw.product from the ADT (macOS-config kernel used to answer "iPad8,6"/"Redmi Note 10 Pro"). mkadt: root compatible `D22AP|iPhone10,3|xiaomi,sweet|...`, model iPhone10,3, target-type D22, `/product` copied from the real D22AP device tree (`research/ipsw-x/d22ap.adt`, extracted from the IPSW, NOT in git), `/buttons home-button-type 2`. Codex report `codex/mg/report.md`: MG ProductType = sysctl **hw.product** (unrecognized -> iPod), HWModelStr = hw.target, HomeButtonType = `/buttons/home-button-type`; disk cache `/private/var/containers/Shared/SystemGroup/systemgroup.com.apple.mobilegestaltcache/Library/Caches/com.apple.MobileGestalt.plist` (keyed by build + UUID only -> stale iPod answers survived; reflashed clean v12 to clear it).
- **0060** drivers by Codex (`codex/input/hw-report.md`): `bsd/dev/sweet_keys.c` (SPMI arbiter v5 observer reads, PON 0x810 bits KPDPWR/RESIN SID0, PM6150L GPIO2 SID4 0xc110; works), `bsd/dev/sweet_touch.c` (GENI SE7 I2C @0xa84000, starts 45 s after boot). Touch result: SE7 fw ok (proto 3) but **0x5d and 0x38 both time out -> touch IC unpowered** (L11C LDO needs an RPMh vote). Codex task 8 = RPMh client (`codex/rpmh/`), task 7 = battery (`codex/battery/`).
- **0061** (CI 39117078444): red status bar "rdar:45025538" = UIKit "No status bar visual provider for screen" (360x800 pt is no real iPhone). AppleCLCD now presents **1125x2436** (iPhone X) and shows the centered 1080x2400; touch mapped the same; ADT canvas 1125x2436. `sweetfb_native=1` reverts.
- Images: `shim/out/shim-boot-0060b.img` (0060 + /buttons ADT `sweet-0060hi.adt`). Next: 0061 image with ADT from current mkadt.

### >>> HANDOFF 2026-10-17 late (read this first) <<<

**STATE: iOS 16.7 Setup.app "Hello" screen is ON THE PHONE** (boot `shim/out/shim-boot-0057u.img` on image v12). Photo `/run/media/dipa/android/ios-sweet-work/MILESTONE-setup-hello-2026-10-17.jpg`. SpringBoard + backboardd + Setup run; nothing crashes in the GUI path. Remaining crash/relaunch loops: installcoordinationd (should be fixed by 0057, unverified), mediaserverd (VirtualAudio removed in v12, unverified), mobileactivationd (~100/boot, not analysed), bluetoothd + fairplayd.H2 relaunch constantly (no hardware).

**What is on the phone now:** userdata = image **v12** (`/run/media/dipa/android/ios-sweet-ipsw/ios16-root-20H392-v12.img` + `.simg` + `.sha256`; v9 kept as fallback, v8/v10/v11 deleted or superseded). Kernel **0057** (`xnu/out-0057`, CI `39067532732`). ADT **`shim/out/sweet-0057hi.adt`** (QEMU twin `research/q0057-hi.adt`). Boot image **`shim/out/shim-boot-0057u.img`**. Boot args: `debug=0xc serial=3 cpus=1 keepsyms=1 -enable_kprintf_spam -noprogress rd=ufsroot0 unentitled_ios_sim_launch=1 ignition_level=1 wdt_test=no_user_checkin ufsrw=1 rootrw=1 launchd_unsecure_cache=1 wdt=-1`.

**Build a phone image** (kernel K, ADT A): `python3 tools/mkpayload.py $K $A shim/out/payload-X.bin --cmdline "$B" && (cd shim && ./build.sh ../shim/out/payload-X.bin && cp out/shim-boot.img out/shim-boot-X.img)` then check `python3 tools/unpack_bootv2.py shim/out/shim-boot-X.img shim/out/check-X && cmp shim/out/check-X/ramdisk shim/out/payload-X.bin`. QEMU smoke test: `python3 tools/mkpayload.py $K research/q0057-hi.adt $S/csq/payloadX.bin --ramdisk $S/csq/root-fork.img --cmdline "debug=0xc serial=3 cpus=1 keepsyms=1 -enable_kprintf_spam -noprogress rd=md0"` + `PATH=~/swift/usr/bin:$PATH python3 tools/qemu-sweet.py ... --secs 40 --kernel $K --fail-on-panic` (S = scratchpad; root-fork.img lives in the session scratchpad csq/ dir and may be gone in a new session).

**Kernel workflow:** edit `research/bt28/xnu/...` (keep the pre-edit copy in `research/preNNNN/`), syntax check `python3 tools/xnu-cc.py research/run28.log research/bt28 <file>`, make `xnu/patches/NNNN-*.patch` with `diff -u pre bt28 | sed` path rewrite, add new/changed files to `research/check-patch-order.py` list, run it (must say applied + MATCH), commit + push -> GitHub Actions `xnu` builds (~8 min) -> `gh run download <id> -R dipa-studio/ios-sweet -n xnu-kernel -D xnu/out-NNNN`. **Repo is PUBLIC since 2026-10-17** (private macOS runner minutes ran out: "recent account payments have failed"); public = free runners. Commit trailer: only `Co-Authored-By: dipa-studio <183933817+dipa-studio@users.noreply.github.com>`.

**Phone workflow (user does buttons, Claude runs commands):**
- Boot test kernel: phone in fastboot -> `fastboot boot shim/out/shim-boot-X.img`. NEVER `fastboot getvar`.
- **Read logs WITHOUT filming:** after a test the user holds Power+VolDown -> fastboot -> `fastboot boot recovery/recovery.img` (OrangeFox, temp) -> wait for `adb shell true` -> `tools/sweet-log-pull.sh /run/media/dipa/android/ios-sweet-work/logs/<name>.txt` (reads the 4 MiB console ring the kernel keeps in the last 1025 blocks of userdata; patch 0047). Then `adb reboot bootloader` brings the phone back to fastboot without the user.
- **Flash a root image:** `fastboot flash -S 512M userdata <img>.simg` (7 min, 25 chunks). After a big flash the Xiaomi ABL fastboot hangs: next `fastboot boot` stalls at "Sending" -> the USER must re-enter fastboot by hand (Power+VolDown). Do not retry commands against the hung ABL. A flash right after `adb reboot bootloader` once failed on chunk 1 (USB protocol error): just retry. User must NOT unplug during flash (once interrupted at 25/25 -> reflash).
- **Edit the phone root without reflashing (same-length only):** find the file's raw offset in the local image (it is one extent; search the image for its first 4 KiB), compare with `adb exec-out dd if=/dev/block/sda34 ...`, then `adb push` changed 4 KiB blocks and `dd of=/dev/block/sda34 seek=... conv=notrunc,fsync`, read back. Recovery kernel has no hfsplus.
- **Pull the whole phone root** (12 min): `adb exec-out "dd if=/dev/block/sda34 bs=1048576 count=16384" > img`; mount ro with udisksctl or `sudo mount -t hfsplus -o loop,ro`. To write into a pulled image: `sudo fsck.hfsplus -fy` first (volume is never cleanly unmounted -> Linux mounts ro even with -o force), then `sudo mount -t hfsplus -o loop,force`.
- Making images: copy latest img with `cp --sparse=always`, mount rw with force, change, `sync; umount`, `sha256sum`, `img2simg`. Keep only the latest image + one fallback on the SSD (/home is ~98% full; big work files live in `/run/media/dipa/android/ios-sweet-work/`, old kernels/images archived in `.../ios-sweet-work/archive/`).

**Diagnostics built into the kernel (all SWEET-only):** persistent console log (0047, boot-arg sweetlog=0 off; flush every ~1 s); `|name| text` copies of /dev/null writes for processes in `sweetnull` (default backboardd,SpringBoard; 0048); `IOK name:` IOKit lookup/open trace for `sweetiolog` (default backboardd,SpringBoard; 0049/0054, 400 lines max); `SWEET Sandbox: proc op N` (0050); `STR ...` heap text dump on SIGABRT/SIGTRAP for `sweetscan` (default backboardd,SpringBoard; 0051/0053) - this is how NSException/BSAssert reasons were found; `SMP name tN pc .. bt ..` user stack sampler for `sweetsample` (default SpringBoard,backboardd; first at 90 s then every 120 s, 40 samples, 16 frames; 0054/0055); `SWEET FB: N swaps` every 1000 swaps; `CRASH name ...` crash reports (0043/0044). Symbolicate cache addresses with `ipsw dyld a2s research/dsc/dyld_shared_cache_arm64 <addr - slide>`; main-binary addresses: addr - mh + 0x100000000.

**Patches added today (0046-0057, all CI-built):** 0046 IOSurface (IOCoreSurfaceRoot) + IOMobileFramebuffer (AppleCLCD on /arm-io/disp0) + arm-io nubs; 0047 persistent log; 0048 /dev/null tee; 0049 IOKit trace; 0050 permissive "Sandbox" MAC policy; 0051/0053 heap text on crash; 0052 RENAME_SWAP via exchangedata on HFS; 0054/0055 sampler, swap counter, AKS selectors 35 (extended device state = 17) and 101; 0056 panel copy from the vsync timer at 10 Hz (sweetfb_hz) instead of every swap; 0057 no config_ext_resolver (ACL group entries resolve without memberd). ADT (tools/mkadt.py): /arm-io/disp0, /chosen/display-scale 3, /chosen/unique-chip-id (synthetic 0x5357454554000001) + chip-id 0x8015 -> IOPlatformUUID A9683613-3704-53F2-95D0-98A8FB574E78. Image v9-v12: /private/var/containers/{Bundle,Data/System,Shared/SystemGroup,Temp}; launchd.plist StandardOut/ErrorPath renamed to ...PatX (pointing jobs at /dev/console stops them launching: EACCES); v12: LastSystemVersion=20H392 in plain /var/mobile/Library/Preferences/com.apple.migration.plist (stops the 1-hour data migration that ran every boot), VirtualAudio.plugin moved to /Library/Audio/Plug-Ins/HAL.disabled/.

**Codex helper** (`codex exec --skip-git-repo-check -m gpt-6.1-sol -c model_reasoning_effort=high -s workspace-write -C /run/media/dipa/android/ios-sweet-work/codex -o OUT "$(cat task.md)" < /dev/null`, run detached with setsid nohup; config already defaults to gpt-6.1-sol high). Reports in `/run/media/dipa/android/ios-sweet-work/codex/`: mediaserverd-report.md, installcoordinationd-report.md (-> 0057), ufs-performance.md (ranked UFS speed plan), **ufs/0058-sweet-ufs-faster.patch** (READY, not yet applied: ufslogsecs default 10 s log flush batching, optional ufscache=1 directional cache ops, optional ufswait=1 spin-then-sleep; syntax-checked, host-stub verified; see ufs/README.md). Apply it as patch 0058 after review.

**Claude safety-classifier note:** several messages about QuartzCore renderer selection / writing an HFS reader tool were cut off by an automatic classifier (false positives, user agrees). Keep those topics short or let them be; they are not blockers now (rendering already works).

**NEXT STEPS (in order):**
1. **Input** (Setup stuck on Hello): touch + power + volume as IOHIDEventService/IOHIDDevice services backboardd matches (log shows backboardd matching IOHIDDevice with DeviceUsagePairs and IOService with HIDServiceSupport=true). Phone hardware: Goodix/Focaltech touch over I2C/SPI (check live DT `dtb/`), buttons via PMIC (pon) and GPIO keys. Start with a fake HID service (e.g. power button via a timer or boot-arg) to learn the ABI, then real drivers.
2. **Device identity**: MobileGestalt reports iPod + Home button. Add /product node / product-type (iPhone10,3, D22AP), device class iPhone, home-button-less (Face ID) properties in mkadt; find exact MG keys (MGIOMFBSupport.c, `IODeviceTree:/product` lookups seen in backboardd trace).
3. **Battery**: AppleSmartBattery/IOPMPowerSource style service (status bar shows empty red battery).
4. Apply Codex 0058 (UFS speed), consider cpus>1, check whether installcoordinationd/mediaserverd loops are gone, analyse mobileactivationd.
5. Hide kernel console over the GUI when not debugging: boot-arg sweetfb_noconsole=1 (but then panics are not on screen).

- **🎉 MILESTONE: iOS GUI ON THE PHONE - Setup.app "Hello" screen (2026-10-17 ~21:30 UTC, boot 0057u on image v12).** Photo: `/run/media/dipa/android/ios-sweet-work/MILESTONE-setup-hello-2026-10-17.jpg` (animated "dobar d(an)" hello lettering, status bar "iPod" + battery icon, bottom "Pritisnite Home za otvaranje" = "Press Home to open" (locale hr), (i) button). Rendered by iOS 16.7 SpringBoard/Setup through CoreAnimation -> backboardd -> kernel IOSurface (IOCoreSurfaceRoot) -> kernel AppleCLCD swaps -> ABL panel memory. What made it: data migration finally skipped (v12: `LastSystemVersion` 20H392 in the plain `/var/mobile/Library/Preferences/com.apple.migration.plist`; ADT `/chosen/unique-chip-id` + `chip-id` for IOPlatformUUID), 0057 (no ext resolver -> ACL containers work), plus everything before (0046 display/IOSurface, 0050 Sandbox policy, display-scale 3, containers dirs, RENAME_SWAP, AKS 35/101, 10 Hz present).
  **Missing (next work, in rough order):**
  - **Input: no touch, no power button, no volume buttons** (no HID drivers; backboardd looks for IOHIDDevice / HIDServiceSupport services). Setup is stuck on "Hello".
  - **Device identity: it thinks it is an iPod with a Home button** (status bar "iPod", "Press Home to open"): MobileGestalt has no product/model identity (no /product node, product-type, etc.) - give it iPhone10,3 / home-button-less (Face ID class) identity.
  - **No battery detection** (no battery/charger/PMIC service; status bar battery shows empty/red).
  - Locale came up Croatian (hr) - harmless.
  - Performance: cpus=1, polled UFS (Codex UFS patch in progress: `codex/ufs/`), backboardd presents at 60 Hz.
- **README refreshed (2026-10-17):** read the full notes and updated the public overview through patch 0045, v7 hardware observations and prepared v8 diagnostics. Documents real Apple userspace, the missing display/IOSurface GUI work, limited security services, highmem, persistent userdata root, current tooling and build examples. Documentation only; no kernel build, tests, flashing or phone boot performed.

- **v11 still migrated (boot 0056u, 20:32 UTC, `logs/boot-0056u-v11.txt`).** On iOS kCFPreferencesCurrentHost lands in the plain plist: all DMEnvironment setters (setLastBuildVersionPref, setUserDataDispositionPref, ...) use CurrentHost and the phone's `/var/mobile/Library/Preferences/com.apple.migration.plist` holds DMUserDataDisposition; datamigrator's XPC service runs with `_RoleAccount: mobile`. **Image v12** = v11 + `LastSystemVersion` = 20H392 added to that plain `com.apple.migration.plist` (keeps DMUserDataDisposition, 501:501 0600) + `/Library/Audio/Plug-Ins/HAL/VirtualAudio.plugin` moved to `/Library/Audio/Plug-Ins/HAL.disabled/` (Codex: stops the mediaserverd SIGSEGV loop; untested). **installcoordinationd loop explained (Codex `codex/installcoordinationd-report.md`):** os_crash "Failed to create data directory" EACCES for `/private/var/containers/Shared/SystemGroup/systemgroup.com.apple.installcoordinationd/Library/InstallCoordination`: `Library`/`Library/Caches` in the container are ACL-only (uid/gid 0xfffffffe, mode 0000, ACE for group GUID ...012B = gid 299 systemusers); with `config_ext_resolver` the kernel asks an identity resolver (memberd/opendirectoryd) that iOS does not run -> EWOULDBLOCK -> ACE skipped -> EACCES. **Patch 0057**: drop config_ext_resolver from FILESYS_BASE (compatibility UID/GID<->GUID mapping is used instead), likely fixes other ACL-protected containers too. Codex task 3: UFS driver performance design (`codex/ufs-performance.md`).
- **mediaserverd SIGSEGV loop explained (Codex report `/run/media/dipa/android/ios-sweet-work/codex/mediaserverd-report.md`):** the fault (FAR 0x390) is in the HAL plug-in `/Library/Audio/Plug-Ins/HAL/VirtualAudio.plugin/VirtualAudio` (ApplyBeamFormerPreference <- VirtualAudio_PlugIn::SetPropertyData <- HALS_AHPPlugIn::ObjectSetPropertyData <- AudioObjectSetPropertyData <- MediaExperience vaemVADSerializationListener): the default virtual audio device ('vdef', VirtualAudioDevice_Default) does not exist (no audio hardware/driver, no /product/audio). Proposed workaround for GUI bring-up: move VirtualAudio.plugin out of /Library/Audio/Plug-Ins/HAL/ in the next root image (untested). v11 reflashed OK after an interrupted flash (USB unplugged at chunk 25/25). Codex task 2: installcoordinationd crash loop.
- **ROOT CAUSE of the endless migration: no IOPlatformUUID (2026-10-17).** datamigrator's `-[DMMigrator isMigrationNeededWithBuildVersion:lastBuildVersion:clientPID:]` gets lastBuildVersion from `-[DMEnvironment lastBuildVersionPref]` = `CFPreferencesCopyValue("LastSystemVersion", "com.apple.migration", kCFPreferencesCurrentUser, kCFPreferencesCurrentHost)` -> a ByHost file. The phone had `/var/mobile/Library/Preferences/com.apple.migration.plist` (only DMUserDataDisposition) and NO `Preferences/ByHost` directory at all. On arm XNU publishes IOPlatformUUID (gethostuuid) only from `/chosen/unique-chip-id` (8 bytes) + `/chosen/chip-id` (4 bytes) (IOPlatformExpertDevice::generatePlatformUUID, called from IOPlatformExpert::start); the SWEET ADT had neither, so every CurrentHost preference write failed. Fix: mkadt adds `unique-chip-id` = 0x5357454554000001 (synthetic) and `chip-id` = 0x8015 -> UUID `A9683613-3704-53F2-95D0-98A8FB574E78` (same SHA1 namespace computation as the kernel). ADT `shim/out/sweet-0057hi.adt`, boot image `shim/out/shim-boot-0056u.img` (0056 kernel + 0057hi ADT, QEMU OK). **Image v11** = v10 + `Preferences/ByHost/com.apple.migration.<UUID upper and lower>.plist` {LastSystemVersion: 20H392} (501:501, dir 0755 files 0600). Flashing v11 2026-10-17 ~20:10 UTC. Codex (gpt-6.1-sol high) analysing the mediaserverd SIGSEGV loop in `/run/media/dipa/android/ios-sweet-work/codex/` (report `mediaserverd-report.md`).
- **v10 did NOT stop the migration (boot 0056n on v10, 19:18 UTC, `logs/boot-0056n-v10.txt`):** datamigrator + migrationpluginwrapper ran again, backboardd drew the progress UI (13000+ swaps in ~5 min). So `com.apple.DataMigration.plist`/LastSystemVersion is not the deciding input. What is known about the decision (datamigrator XPC service `DataMigration.framework/XPCServices/com.apple.datamigrator.xpc/com.apple.datamigrator`, strings): `Migration sentinel present. Migration necessary.` (sentinel `/private/var/datamigrator/migrate`, created and removed by datamigrator itself; absent in v10), `System build version changed from %@ to %@. Migration necessary.` / `...unchanged... not necessary`, `Disposition dictionary with build version %@ is out of date relative to current build version %@`, `SyntheticDidUpgrade`, DMUserDataDispositionManager; previous build source not found yet (not in the binary's plain strings; likely in DataMigration.framework's DMUserDataDispositionManager / preferences domain `com.apple.migration`). backboardd calls `DMPerformMigrationIfNeeded` and holds SpringBoard in `checkInAndWaitForDataMigration` until it returns. NEXT: find where the previous build version / disposition dictionary is stored (disassemble DataMigration.framework DMUserDataDispositionManager + datamigrator's isMigrationNeeded path), write it into the image; or get datamigrator's os_log out (OS_ACTIVITY_DT_MODE needs a launchd env change).
- **Data migration never records completion -> skip it (image v10, 2026-10-17).** Boot 0056n (18:16 UTC, `logs/boot-0056n.txt`, 30 min): 10 Hz panel copies, backboardd still presents at ~60 Hz (107k swaps), SpringBoard still in `BKSSystemShellService _checkIn` at sample 14. Every migration run takes 1+ hour on cpus=1 and repeats each boot. DataMigration decides from `/var/mobile/Library/Preferences/com.apple.DataMigration.plist` key `LastSystemVersion` (vs ProductBuildVersion 20H392); the pulled phone root (21:01 local) had NO such file. **v10** = that pulled phone state + fsck.hfsplus -fy (volume was marked not cleanly unmounted -> Linux mounts it read-only even with -o force; fsck found only hard-link counts + minor volume header, repaired) + `com.apple.DataMigration.plist` {LastSystemVersion: 20H392} (501:501 0600). `/run/media/dipa/android/ios-sweet-ipsw/ios16-root-20H392-v10.img` (+ .sha256, .simg); v8 files deleted, v9 kept as fallback.
- **Repo made PUBLIC (2026-10-17, user request) so GitHub-hosted macOS runners are free:** the 0056 CI run was refused ("recent account payments have failed or your spending limit needs to be increased"). Checked before: no device dumps, serials, IMEI or Apple binaries in the history (.gitignore keeps backup/, dtb/, recovery/, research/ out); commit author emails are public now. 0056 rerun `39056660104` passed -> `xnu/out-0056`, QEMU OK, image `shim/out/shim-boot-0056n.img` booted 18:16 UTC.
- **Boot 0055n (17:16 UTC, ~65 min, `logs/boot-0055n.txt`): migration bar reached 99% in ~30 min (was ~60), then crawled.** Root cause of the slowness: backboardd presents the progress UI at ~58 Hz (**167,000 swaps in ~48 min**) and AppleCLCD copied the full 10 MB frame into the panel on every swap -> ~600 MB/s memcpy on the single CPU (cpus=1), starving everything (polled UFS I/O too). Sampler (16 frames): **SpringBoard waits in `-[BKSSystemShellService _checkIn]`** (synchronous BSXPC call to backboardd, from FBSystemShellInitialize <- SBSystemAppMain) - backboardd holds the system shell check-in until the data migration ends, so the migration is the gate to SpringBoard UI. **Patch 0056**: swap only records the latest swap record; the vsync timer copies it to the panel every 60/sweetfb_hz ticks (default 10 Hz); `SWEET FB: N swaps` every 1000.
- **Boot 0054n (16:53 UTC, ~12 min, `logs/boot-0054n.txt`, patch 0054 sampler):** the data migration runs AGAIN on every boot (it completed once in the 0053s run) - completion is not being recorded. backboardd keeps swapping the progress UI (3700+ swaps in ~10 min, `SWEET FB: N swaps`). Sample during migration: SpringBoard main thread blocked in a synchronous XPC call (`mach_msg2_trap <- dispatch_mach_send_and_wait_for_reply <- xpc_connection_send_message_with_reply_sync <- -[BSXPCServiceConnectionMessage _sendSynchronously:] <- BSXPCServiceConnectionProxy ...`). Unsupported AKS selectors seen: 101 `aks_assert_consume`, 93 `aks_get_internal_info`, 34 `_aks_stash_load` (datamigrator), **35 `aks_get_extended_device_state`** (SpringBoard, chronod, remindd, searchd, symptomsd...). **Patch 0055**: AKS 35 answered like 17 (same DER device state), 101 succeeds; sampler backtraces 16 frames, 40 samples (~80 min).
- **MILESTONE: FIRST iOS PIXELS ON THE PANEL (boot 0053s long run, 15:33 UTC, ~60 min; photos IMG_20261017_183029/183222/183419; log `/run/media/dipa/android/ios-sweet-work/logs/boot-0053s-long.txt`, 407 KB, 1428 flushes).** The iOS data-migration boot screen (Apple logo + progress bar) was shown and the bar advanced to full in ~60 minutes. It is drawn by **backboardd through our kernel display path**: `SWEET SURF: backboardd create id 2/3 1080x2400 fmt 0x42475241 (BGRA) bpe 4 bpr 4352 size 10452992 keys 11`, IOSurface sels 9, 27, 5, 34 and traps 2/3 (lock/unlock), IOMFB SwapBegin (4) / SwapEnd (5, 1132-byte struct) / GetLayerDefaultSurface (3) / 68 / 55, then `SWEET FB: swap N layer 0 surface 2|3 1080x2400 ... a 0,0 1080x2400 b 0,0 1080x2400` alternating (double buffering; only the first 16 swaps are logged). Triggered by `com.apple.datamigrator` (AKS sels 101/93/34 return unsupported) and `com.apple.migrationpluginwrapper`. Probably ProgressUI-style CoreGraphics drawing into IOSurfaces (no GPU used). After the migration: SpringBoard and backboardd stay up (exec once each, no crash), nothing new drawn; crash loops only for mediaserverd, installcoordinationd, mobileactivationd (~108 each in the hour); bluetoothd and fairplayd.H2 relaunch constantly (no hardware). Kernel console text overlays the image (sweetfb_noconsole=1 would hide it).
- **MILESTONE: SpringBoard and backboardd both stay up (boot 0053s on v9, 15:29 UTC, `logs/boot-0053s.txt`).** With /chosen/display-scale = 3: `exec SpringBoard` once, `exec backboardd` once, no CRASH for either; MobileGestaltHelper reads IOMFB size/dot pitch; backboardd opens AppleCLCD (sels 57,15,22,29,33,79,74 as before). No IOSurface creates and no swaps: backboardd keeps polling `IOProviderClass IOAcceleratorES` (-> 0 found) and AGXAccelerator/IOAcceleratorESLegacy - no GPU, so no CoreAnimation renderer yet. Log goes quiet after ~47 s (only 47 flushes): the system idles. NEXT WALL: CoreAnimation rendering without a GPU (CPU path) so the window server produces frames.
- **SpringBoard's invalid mode = scale 0 (boot 0053n, 15:19 UTC, `logs/boot-0053n.txt`, heap scan):** `FBSDisplayMode cannot be configured as requested : <FBSDisplayMode: ...; infxinf@0x (1080x2400/0) 60Hz sRGB SDR>` - pixel size and 60 Hz are fine, scale is 0. libMobileGestalt (MGIOMFBSupport.c, sub_19c560a54) reads `display-scale` (u32, default 0) and `display-rotation` from **IODeviceTree:/chosen**, pixel size via IOMobileFramebufferGetDisplaySize (MobileGestaltHelper sel 8/28 in the log). mkadt now adds `/chosen/display-scale` = 3 (1080x2400 @3x = 360x800 pt). ADT `shim/out/sweet-0054hi.adt` (QEMU `research/q0054-hi.adt`), image `shim/out/shim-boot-0053s.img` = 0053 kernel + 0054hi ADT. Possible catch: MobileGestalt may have cached scale 0 in `/private/var/containers/Shared/SystemGroup/systemgroup.com.apple.mobilegestaltcache/...`.
- **MILESTONE: backboardd survives and opens the display (boot 0052n on v9, 15:07 UTC, `logs/boot-0052n.txt`).** No `CRASH backboardd`. It walks `IODeviceTree:/arm-io` children, matches IOMobileFramebuffer, `open AppleCLCD type 0 -> 0x0`, calls IOMFB selectors 57, 15, 22, 29, 33, 79 (GetBlock, out 1580/40), 74 (SupportedFrameInfo), 12, 6, 27, 17, 84, 50; opens IOCoreSurfaceRoot (sel 13); looks for AGXAccelerator / IOAcceleratorES / IOAcceleratorESLegacy (none, repeatedly), `IODeviceTree:/product` (none, repeatedly), `/buttons`, aop-smart-cover, IOPMrootDomain. No swaps yet. **SpringBoard now gets past display discovery** and dies (sig 5) in `-[FBSDisplayMode _initWithWidth:height:preferredScale:scaleOverride:refreshRate:gamut:hdr:rotation:virtual:validityCheck:]+580` <- `_initWithCADisplayMode:scale:rotation:` <- `FBSDisplayConfiguration _initWithImmutableDisplay:` <- `FBSDisplaySource initWithDisplay:` <- `FBSDisplayMonitor` (slide 0x14504000): "FBSDisplayMode cannot be configured as requested". Checks: width/height >= 2, preferredScale > 0, scaleOverride >= 0, refreshRate non-zero, valid gamut/HDR/rotation. Suspects: refresh rate 0 (IOMFB timing blocks answered with zeros) and/or scale 0 (MobileGestalt main-screen-scale; no /product node in the ADT). **Patch 0053**: heap text scan also on SIGTRAP and for SpringBoard (default sweetscan list backboardd,SpringBoard) to read the exact mode description.
- **Image v9 (2026-10-17) = v8 + `/private/var/containers/{Bundle,Data/System,Shared/SystemGroup,Temp}` (root:wheel 0755; on iOS these live on the data volume, absent from the rootfs) + launchd.plist with StandardOutPath/StandardErrorPath renamed to ...PatX (the in-place phone fix; daemons' stdout reaches the log via the 0048 /dev/null tee).** `/run/media/dipa/android/ios-sweet-ipsw/ios16-root-20H392-v9.img` SHA256 aa9f9139...6e67, `.simg` 12,145,303,864 bytes; written through `sudo mount -t hfsplus -o loop,force`. **Patch 0052** (`xnu/patches/0052-sweet-hfs-rename-swap.patch`, CI `39042761826` -> `xnu/out-0052`, QEMU OK, image `shim/out/shim-boot-0052n.img`): vn_rename falls back to VNOP_EXCHANGE when VNOP_RENAMEX(RENAME_SWAP) returns ENOTSUP for two regular files on one volume (HFS exchange swaps data and cnode descriptors = swap semantics). Flashing v9 started 2026-10-17 ~15:00 UTC.
- **backboardd EXCEPTION FOUND (boot 0051n, 14:41 UTC, `logs/boot-0051n.txt`, patch 0051 heap scan):** `*** Terminating app due to uncaught exception 'NSInvalidArgumentException', reason: '*** -[NSURL initFileURLWithPath:]: nil string parameter'`. First-throw stack (slide 0x337f0000): `+[NSURL fileURLWithPath:]` <- `-[BSSystemContainerForCurrentProcessPathProvider libraryPath]` <- `cachesPath` <- backboardd main+0x1d858 (StartWindowServer, shader cache path). BaseBoard: libraryPath = `BSSystemSharedResourcesDirectoryForIdentifier` = `BSSystemSharedDirectoryForIdentifier(id)` + "/Library"; that calls `container_system_path_for_identifier` (libsystem_containermanager -> `_container_legacy_lookup` -> containermanagerd XPC), which returned NULL (BaseBoard logs "Error getting shared system container ..."). With 0050 the sandbox denials are gone. containermanagerd.log.0 in the pulled (pre-0050) image: "Did not receive any persona attributes", "Expected to find at least one persona", notify_register_dispatch failed 9; `/private/var/containers` does NOT exist in the root image (on iOS it lives on the data volume). usermanagerd does create kernel personas 99/199/1000, but fails to save `/private/var/keybags/usersession.kb` and `persona.kb`: "Failed to atomically swap writing file: Operation not supported (45)" (HFS has no RENAME_SWAP). NEXT: create `/private/var/containers` (and check what containermanagerd needs for system group containers), fix or emulate RENAME_SWAP on HFS, then re-check backboardd.
- **Disk housekeeping (2026-10-17):** /home was at 4 GiB free. Moved (not deleted) `xnu/out-0010..0044` and old `shim/out/*.img`/`payload-*.bin` (everything before 0046) to `/run/media/dipa/android/ios-sweet-work/archive/{xnu,shim-out}` (6.3 GiB); /home now 8.7 GiB free. Large work files (phone-root.img 16 GiB, logs, tracev3 dumps) live in `/run/media/dipa/android/ios-sweet-work/`. **Patch 0051** (`xnu/patches/0051-sweet-crash-heap-strings.patch`, CI `39041440935`): on SIGABRT of a process in boot-arg `sweetscan` (default backboardd) the crash log prints heap text runs as `STR ...` (to find the NSException reason). Boot 0051n 14:41 UTC.
- **Boot 0049n (14:11 UTC, `logs/boot-0049n.txt`, patch 0049 trace): backboardd's IOKit lookups before it dies** (each run): `IODeviceTree:/arm-io/pearl-sep` -> none, matching ApplePearlSEPDriver -> none, `IOService:/IOResources/AppleKeyStore` open OK, matching IOHIDDevice (DeviceUsagePairs) / `HIDServiceSupport` notifications, `usb-drd,t8027` notification; **never any IOMobileFramebuffer / display lookup** - the exception happens before display detection. launchd (tracev3) shows backboardd's mach lookups denied with `error = 159: Sandbox restriction`: com.apple.mobilegestalt.xpc, com.apple.iohideventsystem, com.apple.system.notification_center, com.apple.logd, containermanagerd, ACCHWComponentAuthService, oscard. libsystem_sandbox uses `__mac_syscall("Sandbox", op, arg)` (ops: 1 init, 2 check, 3 note, 4 container path, 5/6/7/8 extensions, 0x15 check_bulk, ...); with no policy named "Sandbox" every call gets ENOPOLICY. **Patch 0050** (`xnu/patches/0050-sweet-sandbox-policy.patch`): built-in permissive MAC policy "Sandbox" in sweet_amfi.c (mpo_policy_syscall returns 0, container/extension ops ENOENT; logs first use of each op as `SWEET Sandbox: proc op N`).
- **Phone root pulled (16 GiB, 12 min, `adb exec-out dd if=/dev/block/sda34`) to `/run/media/dipa/android/ios-sweet-work/phone-root.img` (loop-mounted ro at /run/media/dipa/iOSRoot).** No .ips crash reports. logd tracev3 (Persist, LZ4 `bv41` blocks, decompressed strings in `ios-sweet-work/tracev3/all.txt`): /private/var/db/uuidtext is EMPTY so only launchd's own messages are readable. Findings: v8 launch failure = `Service could not initialize: posix_spawn(/usr/libexec/backboardd), error 0xd - Permission denied` (xpcproxy exit 78) - /dev/console not openable for the mobile user; backboardd[98] spawned `com.apple.MTLCompilerService` before SIGABRT; **launchd denies many mach lookups with `error = 159: Sandbox restriction`** (mediaserverd -> com.apple.backboard.display.services, remoted, mobiletimerd -> sleepd, identityservicesd -> apsd) and **tccd exits OS_REASON_SANDBOX "profile not found"** - no Sandbox kext/profiles on SWEET; likely cause of many daemon crash loops (next wall after the display). CF's uncaught-exception text never reaches stderr for daemons (no CF handler; libc++abi prints only the type). **Patch 0049** (`xnu/patches/0049-sweet-iokit-trace.patch`): `IOK name: ...` console lines for registry path lookups, child iterators, matching (with result count/class), matching notifications and IOServiceOpen of the processes in boot-arg `sweetiolog` (default backboardd), max 400 lines.
- **CONFIRMED: launchd StandardOut/ErrorPath=/dev/console stops backboardd from launching.** After the in-place rename (boot 0047n-b, log `logs/boot-0047n-b.txt`) backboardd launches again and dies as on v7: sig 6, `___pthread_kill <- abort <- demangling_terminate_handler <- _objc_terminate <- std::terminate <- _dispatch_client_callout <- _dispatch_once_callout <- main+0x9334` (window-server dispatch_once). It never opened AppleCLCD or IOCoreSurfaceRoot (no `SWEET FB/SURF: backboardd` lines) -> throws before/at display detection. **Patch 0048** (`xnu/patches/0048-sweet-devnull-tee.patch`, CI `39037749668` -> `xnu/out-0048`, image `shim/out/shim-boot-0048n.img`): writes to /dev/null by processes named in boot-arg `sweetnull` (default `backboardd,SpringBoard`) are printed as `|name| text`. Boot 0048n (13:48 UTC, log `logs/boot-0048n.txt`): only `|backboardd| libc++abi: terminating due to uncaught exception of type NSException` (CF's reason line goes to os_log, not stderr, despite CFLOG_FORCE_STDERR/OS_ACTIVITY_DT_MODE). Next: pull the whole 16 GiB root from recovery (`adb exec-out dd if=/dev/block/sda34`) to `/run/media/dipa/android/ios-sweet-work/phone-root.img` and read ReportCrash .ips files / logd tracev3 for the exception reason.
- **Persistent log WORKS (boot 0047n on v8, 13:31 UTC; pulled from OrangeFox: 70 KB, 111 flushes, `/run/media/dipa/android/ios-sweet-work/logs/boot-0047n.txt`).** In 3 min **backboardd was never exec'd** (v7 ran it), ~70 bare `exec xpcproxy`, SpringBoard loops on FBSDisplayMonitor (no display), mediaserverd sig 11 loop, locationd, lockdownd sig 5. Suspect the v8 plist (StandardOut/ErrorPath=/dev/console on backboardd). **In-place plist edit from recovery (no reflash):** launchd.plist is one extent at image/partition byte offset 0x1e025f000 (195 blocks; verified bytes identical on phone vs local v8 mount); renamed StandardOutPath->StandardOutPatX and StandardErrorPath->StandardErrorPatX (same length, both jobs) in blocks 68 and 105 via `adb push` + `dd of=/dev/block/sda34 seek=... conv=notrunc,fsync`, read back VERIFIED. Phone now differs from local v8 image in those 2 blocks (files in `/run/media/dipa/android/ios-sweet-work/`). Test boot 0047n 13:38:42 UTC. Recovery kernel has no hfsplus (raw block edits only).
- **Patch 0047: persistent console log (CI `39036478663` -> `xnu/out-0047`, QEMU no panic; phone image `shim/out/shim-boot-0047n.img` = 0047 + sweet-0046hi.adt + 0045n cmdline).** `_cnputs` (all console output: kernel printf + daemons' /dev/console) also appends to a 4 MiB ring in sweet_ufs.c; after the UFS partition is ready and writable (ufsrw=1) a thread writes new ring blocks + header to the LAST 1025 blocks (4 KiB) of userdata every ~1 s and SYNCHRONIZE CACHE (prints `SWEET LOG: console log to the last 4100 KiB ...`). Read: phone to fastboot -> `fastboot boot recovery/recovery.img` (OrangeFox) -> `tools/sweet-log-pull.sh OUT.txt` (adb dd of that area + `tools/sweet-log.py`). Not yet verified on the phone. Panics after the last flush are not in it (screen still shows them). 2x font attempt reverted: XNU's v_scale only scales the progress icon.
- **Boot 0046n on v8 (13:05 UTC, VID_20261017_150522_HSR_120):** phone prints `SWEET SURF: IOCoreSurfaceRoot registered` and `SWEET FB: AppleCLCD 1080x2400 stride 4320 at 0x9c000000, default surface 1` (nubs + match work on hardware). Visible userspace: early boot tasks, launchd_cache_loader, `exec SpringBoard`; no `exec backboardd` / `SWEET FB: backboardd` line seen in the readable frames (video blurry). Frame 00:47: lower half of the screen shows OLDER console text (16:01:12) below newer lines -> unconfirmed hint that a swap copied an old snapshot of the panel (CA reads the default/displayed surface = panel memory). SpringBoard still dies in `-[FBSDisplayMonitor _initWithBookendObserver:transformer:]+1160` (sig 5, slide 0x30960000). **Shim: 2x console font** (`shim/loader.c` Video.v_depth scale field = 1) so phone videos are readable; image `shim/out/shim-boot-0046b.img` = 0046n + 2x font.
- **Patch 0046: built-in IOSurface + IOMobileFramebuffer (2026-10-17, offline, NOT phone-tested).** `xnu/patches/0046-sweet-iosurface-iomfb.patch`: new `iokit/Kernel/arm/SweetSurface.{h,cpp}` (IOCoreSurfaceRoot + IOSurfaceRootUserClient: sel 13/0/4/34/35, traps 0-5, wired buffers mapped into the caller, per-client refs) and `SweetFramebuffer.cpp` (AppleCLCD : IOMobileFramebuffer on /arm-io/disp0: sizes, swap = CPU copy of enabled layers into the ABL panel memory, 60 Hz vsync via sendAsyncResult64WithOptions(CanDrop), panel memory published as the default IOSurface, kernel text console paused on the first swap only with `sweetfb_noconsole=1` (default keeps the console: pausing switches it to serial and would hide panics)); SweetPlatformExpert creates nubs for /arm-io children (not gic) attached to the platform expert (IOPlatformDevice::compareName casts its provider to IOPlatformExpert, so nubs under the arm-io nub never matched - first CI build showed that in QEMU). mkadt: /arm-io/disp0 {device_type display-subsystem, compatible sweet,display, canvas-width 1080, canvas-height 2400}. CI `39021572169` -> `xnu/out-0046`. **QEMU** (`research/q0046-hi.adt`, RAM disk init, msgbuf): `SWEET SURF: IOCoreSurfaceRoot registered`, `SWEET FB: AppleCLCD 1080x2400 stride 4320 at 0x9c000000, default surface 1`, init alive, no panic. Phone image **`shim/out/shim-boot-0046n.img`** (SHA256 9c4d2fe9..., CI `39024108588` with the review fixes: swap bounds check, zeroed 64-bit async ref, port release, 1.5 GiB wired budget, ref leak/race fixes; QEMU re-checked) = 0046 kernel + `shim/out/sweet-0046hi.adt` + the 0045n cmdline; boot it on image v8 (backboardd/SpringBoard log to console) and film. Expected new console lines: `SWEET SURF: <proc> create id ...`, `SWEET FB: backboardd sel N ...`, `SWEET FB: swap ...`. Open question for the next wall: QuartzCore's IOMFB server builds its renderer from Metal first (`CAMetalContextCreate`), GLES only when enabled; how the CPU renderer gets selected on a device without a GPU is not yet established.
- **IOSurface values ABI (offline RE, `/run/media/dipa/android/ios-sweet-work/iosurface-values.md`) - TODO in SweetSurface (0046 only accepts and drops values, so IOSurfaceCopyValue always returns NULL):** sel 9 SetValue in = {u32 id, u32 pad, IOCFSerialize([value, key]) or ([dict] = merge)}, sel 0xb RemoveValue in = {u32 id, u32 pad, key\0} (empty key = remove all); both out 4 bytes = new generation, client accepts only (gen+2)|1. Kernel after each change: gen = (gen+2)|1 (odd, never 0) -> state+0x20, serialized size (>=1) -> state+0x28. sel 0xa in {u32 id, u32 0, u8 0}, out {u32 ?, u32 gen, serialized non-bulk dict}; too small -> 0xe00002db + needed size (client retries x16). sel 0x1b in 0x88: bulk struct 0x70 @0, u64 valid size @0x70, u64 changed mask @0x78, u32 id @0x80 -> copy masked fields into state+0x30 (bit0 32B @0, bit1 16B @0x20, bit2 8B @0x30, bits3-10 1B @0x38..0x3f, bits11-14 24B @0x40/4B @0x58/8B @0x5c/1B @0x64).
- **IOMFB display matching confirmed (offline RE, `/run/media/dipa/android/ios-sweet-work/iomfb-match.md`):** the framework never matches on "AppleCLCD"; any registered IOMobileFramebuffer subclass works. `iomfb_match_callback` reads only `dfr`/`AppleTV`/`external` (CFBoolean, service itself, no parents); internal main display = all absent/false (type 0, name "primary"). Display count = /arm-io children whose device_type starts with "display-subsystem" (count 0 -> CreateDisplayList returns NULL; more nodes than services -> 30 s wait). IOMobileFramebufferOpen fails only on IOServiceOpen failure; canvas-width/height read as 4-byte CFData from the IOService-plane parent (optional). CopyProperty = IORegistryEntrySearchCFProperty on the service only. Patch 0046 (disp0 node, `external`=false, AppleCLCD : IOMobileFramebuffer) fits all of this.
- **IOMobileFramebuffer swap + notification ABI (2026-10-17, offline).** Swap record = fb+0x18, **0x46c bytes**, zeroed by SwapBegin and sent whole by `kern_SwapEnd` = IOConnectCallStructMethod(sel 5, rec, 0x46c, no output). **SwapBegin** = sel 4, no input, 1 scalar out = swap id (stored at rec+0x50). `kern_SwapSetLayer(fb, layer<4, IOSurfaceRef, CGRect a, CGRect b, flags)`: rec+0x54+4*layer = **IOSurface id**; rec+0x104 bit layer = layer enabled (rec+0x108 bit cleared); rect a (int x,y,w,h, scaled) at rec+0x64+16*layer, rect b at rec+0xc4+16*layer; rec+0x114+4*layer = transform from flags&0xf; flag bits 5/31/6/7/8/9 set bytes rec+0x2ca/0x2cc/0x2e3/0x2e5/0x2e6/0x467+layer. A NULL surface only sets the enable bit with zero id. SwapWait = sel 6 scalars [swap id, timeout, 0].
  - **Notifications**: `IOMobileFramebufferScheduleWithDispatchQueue`/`GetRunLoopSource` create an IONotificationPort and `IOConnectSetNotificationPort(conn, type, port, 0)` (kernel `registerNotificationPort`). `kern_EnableNotifications(fb, type, cb, ctx)` = **sel 72 scalars [NotifyCallbackFuncs[type], fb, type, 0]** -> the kernel keeps an async reference {port, func, refcon=fb} per type and fires it with `sendAsyncResult64`. Types: 0 HotPlug, 1 Power, 3 FrameInfo (args[0] = mask of 31-bit keys, args[1] u32, then values), 4 CRC, **5 Vsync**: 6 args, each a 32-bit half in a u64 slot: (ts lo, ts hi), (t2 lo, hi) passed through the time-ingest helper, (t3 lo, hi); the framework then calls the client's vsync callback(fb, ts, t2', t3, ctx). Vsync callbacks are dropped while the notification port has queued messages.

- **IOSurface.framework user-client ABI reversed (2026-10-17, offline, step 2 of the GUI plan).** `ipsw dyld disass research/dsc/dyld_shared_cache_arm64 --image IOSurface` (selector scan script: scratchpad `selscan.py`).
  - Connect (`_iosConnectInitalize`, pthread_once): `IOServiceGetMatchingService(IOServiceNameMatching("IOCoreSurfaceRoot"))`, retried with sleep(1) up to 241 times (a missing service stalls every client ~4 min, no crash); `IOServiceOpen(type 0)`; then **sel 13** (no inputs, struct out 0x18 bytes = `_ioSurfaceLimits`) and requires u16 at out+0x16 == 1 (ABI version); out+0 = offset/plane-base alignment mask, out+4 = bytes-per-row alignment mask (used as (x+m)&~m), +0..+0x14 also copied into IOSurface remote-method init, otherwise logs and closes the connection.
  - **Create = sel 0**: scalar in [parent id or 0], struct in = `IOCFSerialize(props, kIOCFSerializeToBinary)` (OSUnserializeBinary format; keys IOSurfaceWidth/Height/BytesPerRow/BytesPerElement/PixelFormat/AllocSize/PlaneInfo/CacheMode/IsGlobal/...), struct out **0xa68 bytes** ("lock result"). **Lookup = sel 4**: scalar in [id], same struct out. LookupFromMachPort = sel 0x22 (scalar in [port name]); CreateMachPort = sel 0x23 (scalar in [id, options], scalar out [port name]).
  - Lock result (copied to client+0x68, size 0x68 + planes*0x80, min 0xe8): 0x00 u64 base address **mapped in the caller's task**; 0x08 u64 task VA of a per-surface shared state page (+0 u64 registry id, +8/+0xa u16 bound accel ids, +0xc u32 seed, +0x14 u8 tiled, +0x20 u32 value generation, +0x24 YCbCr matrix, +0x28 u32 non-bulk values size, +0x2d u8 displayable, +0x2e u8 sysmem-only, +0x30 0x70 bytes bulk attachments); 0x10 u64 task VA of timestamp page (4 u64 indexed timestamps, +0x20 detach code); 0x18 u32 surface id; 0x1c u32 alloc size; 0x20 width; 0x24 height; 0x28 bytes per row; 0x2c buffer offset; 0x30 pixel format; 0x34 u32 (dcache flush length); 0x38 plane count; 0x40 u16 bytes/element; 0x42 u8 element width; 0x43 u8 element height; 0x44 cache mode; 0x4c u8 subsampling; 0x4d u8 prohibit-use count; 0x50 parent id; 0x54 slice count; 0x58 u64 trace id; 0x60 u64 protection options; planes[n] at 0x68+n*0x80 (+0 width, +4 height, +8 bytes/row, +0xc offset, +0x14 size, +0x18 u16 bpe, +0x1a/+0x1b u8 element w/h, +0x1c u8 component count, +0x1d address format, +0x54 u8 compression type (non-zero -> no CPU base address)).
  - **Traps** (IOConnectTrapN -> `IOUserClient::getTargetAndTrapForIndex`): 0 IncrementUseCount(id, category), 1 DecrementUseCount(id, category), 2 **Lock**(id, options, &seed_out), 3 **Unlock**(id, options, &seed_out), 4 Release(id), 5 Release after a failed create/lookup setup (id).
  - Other selectors: 5 SetYCbCrMatrix, 6 WrapClientImage, 7 WrapClientMemory, 9 SetValue (serialized), 0xa UpdateNonBulkValueCache (struct in 9), 0xb RemoveValue, 0xc BindAccel, 0x11 SetSurfaceNotify (async), 0x12 RemoveSurfaceNotify, 0x13 Log, 0x14 SetPurgeable, 0x15 SetOwnership, 0x16 SetTiled, 0x18 SetTimestamp, 0x19 GetTileFormat, 0x1a CopyDataValueBytes, 0x1b SetBulkAttachments (struct 0x88), 0x1e/0x2e-0x31 (via outlined helpers), 0x1f SetCompressedTileDataRegionMemoryUsed, 0x20 GetGraphicsCommPageAddress, 0x21 SetIndexedTimestamp, 0x24-0x26/0x2d IOSurfaceAccelerator, 0x27-0x29 shared events, 0x2a SignalEvent, 0x2b Set/InitDetachModeCode, 0x2c SetOwnershipIdentity, 0x32-0x34 data properties.
  - => SWEET kernel service: class/name **IOCoreSurfaceRoot** + IOSurfaceRootUserClient; minimum = sel 13, 0, 4, 9/0xa/0xb (values), traps 0-5, 0x22/0x23 later for cross-process surfaces (CA sends surfaces to backboardd by mach port). Memory: IOBufferMemoryDescriptor per surface, mapped into each task with createMappingInTask; ids from a global table.

- **Image v8: daemon logs on the console.** `tools/patch-launchd-plist.py IN OUT LABEL...` rewrites launchd.plist (binary, plistlib): renames every `_PanicOnCrash` to `_PanicOnCrasX` and gives the listed jobs `StandardOutPath`/`StandardErrorPath` `/dev/console` (devfs console is 0622, writable by mobile) plus `OS_ACTIVITY_DT_MODE=YES` (os_log mirrored to stderr) and `CFLOG_FORCE_STDERR=1`. v8 = v7 + that plist for com.apple.backboardd and com.apple.SpringBoard, written through the mount (796310 bytes, root:80 0644), SHA256 in `ios16-root-20H392-v8.img.sha256`, `.simg` ready; boot with `shim/out/shim-boot-0045n.img`. Goal: see backboardd's uncaught exception text and the window server's display probing. ODDITY (unresolved): the v5 raw-image rename at offset 0x1e025f000 is present in the v5-v7 image bytes, but the plist read through a Linux mount of v7 still had the original `_PanicOnCrash` keys; filefrag shows the file as one extent. Never patch file contents through raw offsets again; write through the mount.
- **IOMobileFramebuffer.framework reversed (step 1 of the GUI plan).** `ipsw dyld disass research/dsc/dyld_shared_cache_arm64 --image IOMobileFramebuffer`.
  - Display discovery (`IOMobileFramebufferCreateDisplayList` -> `getDisplayListNumber`): iterates children of `IODeviceTree:/arm-io`, counts nodes whose `device_type` is "display-subsystem" or "ext-display-subsystem" (or `compatible` "paravirtualizedgraphics,gpu"); then `iomfb_populate_display_infos` adds an IOServiceAddMatchingNotification(IOServiceFirstMatch, **IOServiceMatching("IOMobileFramebuffer")**) and runs the run loop up to 30 s until that many services matched. `iomfb_match_callback` reads service properties `dfr`, `AppleTV`, `external` (CFBoolean) and names displays (external ones "%s-%d").
  - `IOMobileFramebufferOpen(service, task, type, &fb)`: `__ioMobileFramebufferAlloc` (CFPreferences com.apple.iokit.IOMobileGraphicsFamily: canvas_width/height, override_display_width/height, override_panel_width/height, benchmark, enable_ktrace), `IOServiceOpen(service, task, type)` (GetMainDisplay passes type 0), `getEDTProperty` reads `canvas-width`/`canvas-height` from the service's IODeviceTree parent, then fills a table of `kern_*` function pointers.
  - User client selectors (`kern_*` -> IOConnectCall*): 3 _kern_GetLayerDefaultSurface[ScalarMethod_stub]; 4 _kern_SwapBegin[ScalarMethod_stub]; 5 _kern_SwapEnd[StructMethod_stub]; 6 _kern_SwapWaitWithTimeout[ScalarMethod_stub] _kern_SwapWait[ScalarMethod_stub]; 7 _kern_GetID[ScalarMethod_stub]; 8 _kern_GetDisplaySize[ScalarMethod_stub]; 10 _kern_SetTVOutMode[ScalarMethod_stub]; 11 _kern_SetWSSInfo[ScalarMethod_stub]; 12 _kern_RequestPowerChange[ScalarMethod_stub]; 13 _kern_EnableStatistics[ScalarMethod_stub]; 14 _kern_SetFlags[ScalarMethod_stub]; 15 _kern_SetDebugFlags[ScalarMethod_stub]; 16 _kern_SetTVOutSignalType[ScalarMethod_stub]; 17 _kern_SetGammaTable[StructMethod_stub]; 18 _IOMobileFramebufferIsMainDisplay[ScalarMethod_stub]; 19 _kern_SetWhiteOnBlackMode[ScalarMethod_stub]; 20 _kern_SwapSignal[ScalarMethod_stub]; 22 _kern_SetDisplayDevice[ScalarMethod_stub]; 23 _kern_SetDigitalOutMode[ScalarMethod_stub]; 24 _kern_GetHDCPDownstreamState[StructMethod_stub]; 25 _kern_GetDigitalOutState[ScalarMethod_stub]; 26 _kern_printDisplayRegs[ScalarMethod_stub]; 27 _kern_GetGammaTable[StructMethod_stub]; 28 _kern_GetDotPitch[ScalarMethod_stub]; 29 _kern_GetDisplayArea[StructMethod_stub]; 30 _kern_EnableDisableDithering[ScalarMethod_stub]; 31 _kern_SetUnderrunColor[ScalarMethod_stub]; 33 _kern_EnableDisableVideoPowerSavings[ScalarMethod_stub]; 34 _kern_SetVideoDACGain[ScalarMethod_stub]; 35 _kern_SetLine21Data[ScalarMethod_stub]; 41 _IOMobileFramebufferEnableMirroring[ScalarMethod_stub]; 42 _IOMobileFrameBufferGetMirroringCapability[StructMethod_stub]; 43 _IOMobileFramebufferSetRenderingAngle[StructMethod_stub]; 44 _IOMobileFramebufferSetMirrorContentRegion[StructMethod_stub]; 47 _kern_HDCPSendRequest[ScalarMethod_stub]; 48 _kern_HDCPGetReply[ScalarMethod_stub]; 49 _kern_SurfaceIsReplaceable[ScalarMethod_stub]; 50 _kern_SetBrightnessCorrection[ScalarMethod_stub]; 51 _kern_SetColorRemapMode[ScalarMethod_stub]; 52 _kern_SwapCancel[ScalarMethod_stub]; 53 _IOMobileFramebufferSetCanvasSize[ScalarMethod_stub]; 54 _IOMobileFramebufferGetMatrix[Method_stub]; 55 _IOMobileFramebufferSetMatrix[Method_stub]; 56 _IOMobileFramebufferKernelTests[StructMethod_stub]; 57 _kern_GetColorRemapMode[ScalarMethod_stub]; 66 _kern_SPLCSetBrightness[ScalarMethod_stub]; 67 _kern_SPLCGetBrightness[ScalarMethod_stub]; 68 _kern_SetParameter[Method_stub]; 69 _kern_SwapSetColorMatrix[StructMethod_stub]; 72 _kern_DisableNotifications[ScalarMethod_stub] _kern_EnableNotifications[ScalarMethod_stub]; 73 _kern_ChangeFrameInfo[ScalarMethod_stub]; 74 _kern_SupportedFrameInfo[Method_stub]; 75 _kern_FactoryPortal[StructMethod_stub]; 77 _kern_GetCurrentAbsoluteTime[ScalarMethod_stub]; 78 _kern_SetBlock[Method_stub]; 79 _kern_GetBlock[Method_stub]; 80 _kern_GetLinkQuality[ScalarMethod_stub]; 81 _kern_SwapCancelAll[ScalarMethod_stub]; 82 _kern_GetProtectionOptions[ScalarMethod_stub]; 83 _kern_CopyLayerDisplayedSurface[ScalarMethod_stub]; 84 _kern_SetContrast[StructMethod_stub]; 85 _kern_GetBufBlock[Method_stub]; 86 _IOMFBGainEncoderFinishEncoding[Method_stub]; UNKNOWN {}
  - => Kernel needs: an `/arm-io` child node with device_type "display-subsystem" (+ canvas-width/height) and an IOService of class **IOMobileFramebuffer** (subclass name match) attached under it, opened with type 0, implementing at least GetDisplaySize(8), IsMainDisplay(18), GetID(7), GetLayerDefaultSurface(3), SwapBegin(4)/SwapEnd(5 struct)/SwapWait(6), Enable/DisableNotifications(72), frame info(73/74), CopyLayerDisplayedSurface(83), plus IOSurface for the swapped buffers. NEXT: CoreAnimation's AppleDisplay/IOMFBDisplay usage of these (constructor, first swap, vsync), then IOSurface.framework's IOSurfaceRoot selectors.
- **GUI PLAN (decided 2026-10-16): CPU rendering + kernel IOMobileFramebuffer.** User: CPU rendering is fine for now (goal = prove the GUI runs), may later research an Apple-style GPU driver for the Adreno 618 -> keep display output and renderer separable. QuartzCore findings (symbols from the cache's .symbols subcache: `ipsw dyld symaddr research/dsc/dyld_shared_cache_arm64 --image QuartzCore`; strings: `ipsw dyld macho ... QuartzCore --strings`):
  - Renderers: `sw_new_context` (CA::OGL::SWContext, full CPU renderer incl. blur, images, IOSurface-backed surfaces, make_buffer_current(WindowServer::Surface)), `gles_new_context`, `metal_new_context`, `new_null_context`. Env knobs include CA_ENABLE_OGL, CA_DISPLAY_TYPE, CA_FORCE_LOCAL_SERVER, CA_FORCE_TIMER, CA_CANVAS_WIDTH/HEIGHT, CA_MAIN_DISPLAY_SCALE/ORIENTATION, CA_DISABLE_RENDER, CA_ALWAYS_RENDER (selection logic not traced yet).
  - `-[CAWindowServer _detectDisplays]` (0x1884e3150) iterates static tables `open_funcs`/`count_funcs` = AppleCLCDDisplay, AppleRGBOutDisplay, AppleWirelessDisplay only; each `count()` = `display_count_of_type(IOMFBDisplayType)` over **`IOMobileFramebufferCreateDisplayList()`**, `open(i)` = `create_display_of_type` -> `CA::WindowServer::AppleDisplay(CFString name, ..., IOMFBDisplayType)` (an IOMFBDisplay driven by IOMFBServer: vsync_callback, frame_info_callback, swaps). `CA::WindowServer::VirtualDisplay` exists but is never auto-detected (explicit API only). => the main display MUST come from an IOMobileFramebuffer kernel service.
  - NEXT: reverse IOMobileFramebuffer.framework: IOMobileFramebufferCreateDisplayList / IOMobileFramebufferOpen (service matching, display type property), the user-client selectors used by IOMFBServer (display size/modes, swap begin/set-layer/end with IOSurface ids, vsync notifications), then the IOSurface kernel side (IOSurfaceRoot user client: create/lookup/lock, memory mapping) that both IOMFB swaps and CA surfaces need. Kernel: SWEET IOMobileFramebuffer service that copies the swapped IOSurface to the 1080x2400 framebuffer at 0x9c000000.
- **logd fixed; backboardd = DISPLAY WALL (boot 0045n on v7, 21:08:57 UTC, frames VID_20261016_230850 00:55-01:28, slide 0x4c3ec000, `research/crash-0045n-v7.txt`).** No `CRASH logd` any more; new daemons run (runningboardd, WirelessRadioManagerd, networkserviceproxy, dasd, cloudpaird, magicswitchd, atc, askpermissiond, ManagedSettingsAgent, containermanagerd uses AKS 0/17). New: locationd sig 11 at CFRunLoopAddSource+132 (NULL source) from its main+0x2af138 in a dispatch_once. **backboardd** sig 6: abort <- std::terminate <- _objc_terminate <- dispatch_once <- main+0x9334 = the "start %{public}@..." wrapper (0x100009264) for **"window server"** (block 0x10000a770 -> dispatch_once body 0x10001d7f0 = StartWindowServer): MTLSetShaderCachePath, `[CAWindowServer serverWithOptions:@{kCAWindowServerDisableUpdatesOnMainDisplay: @YES}]`, `setRendererFlags:`, **`mainDisplay`** -> `displayId` -> `[CADisplay displayWithDisplayId:]`, setWindowServerDisplay:, bounds, pointScale, currentMode, preferredScale, nativeOrientation, touchScales... With no display, mainDisplay is nil and it throws. (HID system and GS start fine before it.) SpringBoard dies on the same missing display (FBSDisplayMonitor). QuartzCore display backends (from the cache's .symbols subcache, `ipsw dyld str`): `CA::WindowServer::AppleCLCDDisplay` (IOMobileFramebuffer hardware) and **`CA::WindowServer::VirtualDisplay`** (open(), new_server, clone_update). `CA_DISPLAY_TYPE` and `CA_FORCE_LOCAL_SERVER` strings exist in QuartzCore but have no direct xref (likely read via a table of CA_* env names). NEXT: find how CA::WindowServer::Server enumerates displays (IOMobileFramebuffer services vs VirtualDisplay / CA_DISPLAY_TYPE) and choose: (a) kernel IOMobileFramebuffer service + IOSurface, or (b) a VirtualDisplay rendered by CA's CPU path (CA::OGL::SW) and copied to the framebuffer.
- **watchdogd + CommCenter + identityservicesd fixed (boot 0045n on v6, 20:41:30 UTC, frames VID_20261016_224133 00:39-01:13, slide 0x20fec000).** `SWEET WDT: watchdogd sel 0 in 0/0 out 1/0 -> ok`, no watchdogd/CommCenter/identityservicesd crashes (CommCenter/identityservicesd now call AKS 0/17/7). usermanagerd boot task runs (UMD_INIT creates primary session uid 501 "mobile", personas 99 System and 199 Default registered with the kernel); `Failed to atomically swap writing file /private/var//keybags/usersession.kb: Operation not supported (45)` (HFS lacks the atomic swap rename; non-fatal so far). Remaining: SpringBoard (FBSDisplayMonitor, no display), backboardd (uncaught exception), mediaserverd, lockdownd (crash inside obfuscated code, main+0x4c1b4?), logd. **logd**: main+0x18160 = `BUG IN LIBTRACE: Failed to migrate directory` from 0x10001801c(dir 0): 0x100016538 requires the dir to exist with uid/gid/mode from the table at 0x10002df14 (0: /private/var/db/diagnostics 272:272 0751, 1: /private/var/db/uuidtext 272:272 0755, 2: /private/var/db/diagnostics/timesync 272:272 0755) plus a `.migrated` file, else XPC "operation 6" to a helper and crash. **Image v7** = v6 + those dirs/markers (also in mkiosroot.sh), SHA256 in `ios16-root-20H392-v7.img.sha256`, `.simg` ready. Boot with `shim/out/shim-boot-0045n.img`.
- **Exit-reason text works (boot 0044n, frames VID_20261016_221726 00:32-00:53, slide 0x22d5c000).** CommCenter/identityservicesd: `couldn't dlopen libobjc-trampolines.dylib: dlopen(/usr/lib/libobjc-trampolines.dylib, 0x0106): tried: '/usr/lib/libobjc-trampolines.dylib' (no such file, not in dyld cache)`: the file only exists in the OS cryptex and dyld does not search cryptexes at ignition_level=1. 19 cryptex files have no root counterpart (OS: DriverKit dyld cache + .symbols, VisualTestKit, libffi-trampolines, libobjc-trampolines, libstdc++ 6.0.9 + 2 symlinks; App: SafariSupport.bundle, AuthenticationServicesAgent, com.apple.Safari.History, passwordbreachd, safarifetcherd, webbookmarksd, webinspectord, webpushd) -> hard-linked (symlinks copied: Linux hfsplus cannot hard-link symlinks); `tools/mkiosroot.sh` does it generically. watchdogd still crashed: the `-wdt_no_pmu` / `/arm-io/wdt no-pmu` check (0x10000a01c) only runs when os_variant_has_internal_diagnostics; otherwise 0x100009b18 looks up IOServiceMatching("IOService") + IOPropertyMatch {IOPMUPrimary: 1} (NSConstantDictionary) and crashes if absent, then IORegistryEntrySetCFProperty(boot stage 0xff) (failure only logged). Patch **0045**: IOWatchdog sets IOPMUPrimary = 1 and accepts setProperties; CI `38961814194` -> `xnu/out-0045`. **Image v6** = v5 + the 19 cryptex links, SHA256 7c610c6a...297a, `ios16-root-20H392-v6.simg` (full flash needed). Boot image `shim/out/shim-boot-0045n.img` (0045 + sweet-0044hi.adt). Still open: SpringBoard (no display), backboardd (uncaught exception, reason none), mediaserverd (Fig NULL dict), logd (main+0x18160), lockdownd (main+0x4c1b4).
- **System survives daemon crashes (boot 0043p, video frames VID_20261016_215006 00:25/00:42/00:54).** With the v5 plist patch no panic: launchd keeps launching (runningboardd, powerd, tccd, healthd, peopled, cryptexd, routined, aksd, mediaremoted, familynotificationd, nanoprefsyncd, navd, cloudpaird, passd, amsaccountsd, accessoryupdaterd, wcd ...). Shared cache slide that boot 0x406b4000 (`research/crash-0043p.txt`). watchdogd still crashed at main+0xb82c from the PMU step: `-wdt_no_pmu` is only honored when os_variant_has_internal_diagnostics; customer builds read `no-pmu` from IODeviceTree:/arm-io/wdt (IORegistryEntrySearchCFProperty) -> mkadt adds /arm-io/wdt {no-pmu}. **cryptexd** sig 6: abort_with_payload <- os_crash_fmt <- `__darwin_arm_secure_boot_chip.cold.7` ("panic: failed to get crypto algorithm") <- `_img4_chip_select_personalized_ap`: reads /chosen use-ddi-secure-boot, allow-ecid-mismatch, crypto-hash-method ("sha1" | "sha2-384"), /chosen/asmb lp-smb0/1 -> mkadt adds crypto-hash-method "sha2-384". **identityservicesd** sig 6 = same `_objc_fatal` in imp_implementationWithBlock as CommCenter (block trampolines; message needed). lockdownd sig 5 at main+0x4c1b4. Patch **0044**: crash report adds `CRASH name reason ns N code X: text` (exit reason description = abort_with_payload text). CI `38959096811` -> `xnu/out-0044`, QEMU OK. Image `shim/out/shim-boot-0044n.img` = 0044 + `shim/out/sweet-0044hi.adt` (wdt no-pmu, crypto-hash-method) + cmdline (wdt=-1, no -wdt_no_pmu).
- **First symbolicated daemon crashes (boot 0043u on journaled v4, 19:38:53 UTC; video frame chat image 36; transcribed in `research/crash-0043u.txt`; shared cache slide 0x40d60000 for every process).** (Gemini's video transcription invented values, use frames only.) `tools/sweet-crash.py research/dsc/dyld_shared_cache_arm64 x research/crash-0043u.txt`:
  - **watchdogd** pc main+0xb82c (`_os_crash` trap helper) from 0x100009bb0 = set PMU boot stage via IORegistry (no PMU) -> fix: boot-args `wdt=-1 -wdt_no_pmu` (Apple's own test mode writes "%s wdt=-1 -wdt_no_pmu"; watchdogd logs "skipping setting PMU boot stage because -wdt_no_pmu found in boot-args or no-pmu found in EDT"). Kernel effect of wdt=-1: sched hygiene debug off, zone_exhausted_timeout -1 (harmless).
  - **SpringBoard** sig 5 in `-[FBSDisplayMonitor _initWithBookendObserver:transformer:]+1160` <- `+[FBDisplayManager sharedInstance]` <- `FBSystemShellInitialize` <- `SBSystemAppMain`: no main display. GUI WALL: display service (IOMobileFramebuffer / CoreAnimation display).
  - **backboardd** sig 6: abort <- std::terminate <- _objc_terminate (uncaught exception; message not shown).
  - **CommCenter** sig 6: `_objc_fatal` in `imp_implementationWithBlock` (from `+[_PFRoutines initialize]`, CoreData): objc block trampolines cannot be allocated -> likely kernel gap (trampoline page remap); will hit many processes.
  - **mediaserverd** sig 11: CFDictionaryGetValue(NULL) in FigNotificationListenerStartNotifications (routing session manager).
  - **logd** sig 5 at its main+0x18160 (bt main+0x9dfc); lockdownd sig 5 (not yet symbolicated).
  - Image v5 = v4 + launchd.plist (`/System/Library/xpc/launchd.plist`, contiguous at image offset 0x1e025f000, 1456980 bytes) with the 7 `_PanicOnCrash` keys renamed `_PanicOnCrasX` in place (raw image patch, no metadata change) -> `diff-v4-v5.simg` = 7 blocks; v5 SHA256 78f96974...185a. Boot image `shim/out/shim-boot-0043p.img` = 0043 + `wdt=-1 -wdt_no_pmu`.
- **0043 console crash reports (QEMU verified); image `shim/out/shim-boot-0043u.img`; NEXT: flash v4 + boot 0043u.** Boot 0042u (video photo IMG_20261016_211646): short exec lines work; watchdogd crashes with NO `SWEET WDT:` line (fails before its first IOWatchdog call: lookup or IOServiceOpen, or elsewhere); lockdownd, SpringBoard, mediaserverd, CommCenter, identityservicesd, backboardd, watchdogd all crash repeatedly ("Too many corpses being created" = corpse limit, no crash reports). AKS callers: lockdownd (0, 7), imagent/sleepd (0, 17, 7), backboardd (0, 17), UserEventAgent (0, 7, 102, 103 -> unsupported). Patch **0043**: `sweet_crash_log` (osfmk/kern/exception.c, called from proc_prepareexit for crash exits on the current proc) prints `CRASH name[pid] sig S code (exc<<32|code) sub X slide SR mh MH`, `CRASH name pc lr sp fp far`, `CRASH name bt` (10 fp frames); AKS sel 103 notify_state_is_set -> 0. CI `38954520419` -> `xnu/out-0043`. QEMU test: init forks, child `brk #1`: `CRASH launchd[2] sig 5 code 0x600000001 sub 0x1000004f0 slide 0x0`, pc correct, parent keeps running (pid 1 crashes panic before proc_prepareexit, so test with a child). `tools/sweet-crash.py CACHE ROOT [report]` symbolicates typed-in CRASH lines (`ipsw dyld a2s` with addr - slide; main binary offsets = addr - mh + 0x100000000).
- **v3 reflashed 18:50-18:55 UTC (`research/flash-userdata-v3b.log`, 24/24 OKAY); 0042u booted 19:01:17 UTC on the clean disk (`research/boot0042u-2.log`), SLOW MO VID pending (watchdogd failure reason).** ABL hangs on the first `fastboot boot` after every big flash; user re-enters fastboot. User gave standing approval to reflash/boot without asking (memory standing-flash-approval). Commits now end with `Co-Authored-By: dipa-studio <183933817+dipa-studio@users.noreply.github.com>` (user request; never a Claude trailer).
  - watchdogd flow: connect_to_kext (0x100005408): IOServiceGetMatchingService("IOWatchdog") fails -> "failed to discover" + _os_crash; IOServiceOpen(type 1) fails -> "IOServiceOpen failed with error : 0x%x" + _os_crash. Then sel 0 (out 1 scalar): 0 -> "userspace monitoring disabled", 0x100009bb0, sleep 2, exit(0); nonzero -> "userspace monitoring enabled", normal operation.
  - **Image v4 (JOURNALED):** `tools/mkiosroot.sh` now does `mkfs.hfsplus -J`, mounts with `-o loop,force`, adds the /System/Library/Caches/com.apple.dyld hard links (44) and /private/var/keybags/systembag.kb (0700/0600 root). Built from the IPSW dmgs (OS 087-86698-044, SystemOS 087-86593-047, AppOS 087-86715-047) -> `/run/media/dipa/android/ios-sweet-ipsw/ios16-root-20H392-v4.img` SHA256 fba4aeae...ec0f9 + `.simg`. Header: attr 0x80002100 (unmounted, journaled), journal info block 129, journal 8 MiB at 532480 flagged need-init. Linux `fsck.hfsplus -n` reports "Volume header needs minor repair" on any fresh journaled volume even after -y (quirk). QEMU: 64 MB journaled test root (`rd=md0 rootrw=1`, 0042 kernel): `hfs: Initializing the journal (joffset 0x3000 sz 0x80000)` -> mounted -> init runs, no panic. NEXT: flash v4 (full), boot 0042u.
- **SPRINGBOARD STARTS (boot 0041u 18:39:53 UTC, photo IMG_20261016_204142).** backboardd, bluetoothd, fairplayd.H2, SpringBoard (pid 111, crashed: "Too many corpses"), xpcproxy run; `SWEET AKS: backboardd sel 0 -> 0`, `sel 17 in 1/0 out 0/4096 -> 0`. Panic: watchdogd[113] exited, namespace 2 subcode 5 (SIGTRAP = its _os_crash): watchdogd crashes on purpose when IOServiceGetMatchingService("IOWatchdog") fails ("connect_to_kext() unexpectedly failed") or IOServiceOpen(type 1) fails ("IOServiceOpen failed with error"); IOWatchdog DOES register (QEMU msgbuf: `SWEET WDT: IOWatchdog registered`), cause not on screen yet -> need video. Note `wdt_test=no_user_checkin` makes watchdogd log "detected testing boot-args to not run, exiting" (path not reached here?). **HFS CORRUPTION:** `hfs_swap_BTNode: offset #0 invalid (0xBC1D) (blockSize 0x2000 numRecords 81)`, `node=19677 fileID=4` (catalog), `hfs_mark_inconsistent` repeated. Likely cause: non-journaled HFS + unclean panics while writing (0038e wrote a 2.7 GB core then panicked; every boot since ends in panic). Plan: reflash v3 (clean), longer term HFS journaling. Patch **0042**: one short `exec NAME` console line instead of the 3-line "Allowing spawn of iOS binary" notice; CI `38949451276` -> `xnu/out-0042`; image `shim/out/shim-boot-0042u.img` (same cmdline as 0041u).
- **LAUNCHD DAEMONS RUN (boot 0039u, 18:29:13 UTC, photo IMG_20261016_203052).** With `launchd_unsecure_cache=1` all boot tasks pass and launchd starts LaunchDaemons (pids > 100: identityservicesd 114 and lockdownd 106 crash, "Too many corpses being created"). Fatal: `watchdogd: ERROR: failed to discover watchdog KEXT service` -> exit (namespace 2 = signal, subcode 5) -> `_PanicOnCrash` panic. watchdogd: IOServiceMatching("IOWatchdog"), IOServiceOpen type 1, IOConnectCallScalarMethod sel 0/1 (check in)/3/4 (disable/enable userspace monitoring)/5, IOConnectCallStructMethod sel 2 (1 KiB in) and 9 (small out); VM path ("detected virtual machine environment and no watchdog KEXT found, exiting...") only when it detects a VM. Console also flooded with `hfs: set hardlink bit on vol=iOSRoot cnid=321318` (Linux-made hard links lack kHFSHasLinkChainBit; repaired only in memory on each lookup). Patches **0040** (`iokit/Kernel/arm/SweetWatchdog.cpp`: IOWatchdog + IOWatchdogUserClient, all selectors succeed with zeroed outputs, each logged once as `SWEET WDT: ...`) and **0041** (sweet_hfs hfs_catalog.c: the three link-repair printfs limited to 8 per boot); CI `38948245372` PASSED -> `xnu/out-0041` (QEMU regression OK). Image `shim/out/shim-boot-0041u.img` (0041 + sweet-0038hi.adt + ufsrw rootrw + launchd_unsecure_cache=1) booted 18:39:53 UTC (`research/boot0041u.log`), photo pending.
- **v3 FLASHED + keybag passes; next wall AMFI (launchd_cache_loader).** User said "flash, nothing to lose": `fastboot -S 512M flash userdata ios16-root-20H392-v3.simg` 17:51:52-17:57:01 UTC, 24/24 chunks OKAY (`research/flash-userdata-v3.log`). userdata = v3 (SHA256 fa84274c...22df) until the next rw boot. ABL fastboot then hung ("Sending" forever, `reboot bootloader` timed out) until the user re-entered fastboot by hand (common Xiaomi ABL crash). Boot 0038e 18:06:15 UTC (`research/boot0038e-3.log`), photos IMG_20261016_200812/200838: keybag OK, then boot tasks tzinit (`Bad zoneinfo link`, resets to system partition, OK), finish-restore, finish-demo-restore, sysstatuscheck, prng_seedctl (`failed to load kernel prng seed`, `failed to load virtual random (-147)`, AllowCrash), auearlyboot, then **launchd_cache_loader: `abort: Unable to find AMFI`** -> 2.7 GB core written to /cores in 91 s -> launchd panic `launchd_cache_loader[22] exited -- exit reason namespace 7 subcode 0x1`. launchd_cache_loader: SecStaticCodeCheckValidity of /System/Library/xpc/launchd.plist with detached .sig, then IOServiceMatching("AppleMobileFileIntegrity") + IOServiceOpen type 0 + IOConnectCallMethod sel 6 (1 scalar = 1, struct in = cdhash) = trust the cdhash, then sends the cache to launchd. Boot-arg `launchd_unsecure_cache=1` skips signature + AMFI ("Using unsecure cache"); the value is parsed with strtoul base 10 (helper 0x100002da8), so a path = 0 = off: boot 0039w (18:17:13 UTC, `=/System/Library/xpc/launchd.plist`, photo IMG_20261016_202008) still aborted `Unable to find AMFI` (core dump now skipped: `Failed to generate core file ... error 14`, so 0039 works). Image `shim/out/shim-boot-0039u.img` uses `launchd_unsecure_cache=1`. Patch **0039**: do_coredump = 0 on SWEET (kern.coredump sysctl still works); CI `38945267341` -> `xnu/out-0039` (_do_coredump now in __common). Image `shim/out/shim-boot-0039w.img` = 0039 + sweet-0038hi.adt + ufsrw rootrw + `launchd_unsecure_cache=/System/Library/xpc/launchd.plist`. TODO later: real AppleMobileFileIntegrity IOService (sel 6 trust cdhash etc.).
- **Image v3 ready, awaiting user "flash".** Boot 0038w 17:38:10 UTC, photo (chat image 30): `SWEET AKS: keybagd sel 0 -> 0x0`, `sel 14 out 1/0 -> 0x0` (x2), `MKB_INIT: mount is with NO CPROTECT ... does not support Data Protection`, `System Keybag loaded`; then keybagd still opens /private/var/keybags/systembag.kb (0x100012d3c, for BackupKeyBagKeys) -> ENOENT, `no-effaceable-storage` not set -> `Can't load the keybag. tears in rain... Time to die` -> `FATAL KEYBAG ERROR: kb_load` -> reboot -> Halt/Restart Timed Out panic. Fix: ADT `/defaults/no-effaceable-storage` (mkadt.py; `shim/out/sweet-0038hi.adt`, `research/q0038-hi.adt`, QEMU OK) + file `/private/var/keybags/systembag.kb` (0600 root, dir 0700; XML plist {KeyBagKeys: data}). **v3 image** `/run/media/dipa/android/ios-sweet-ipsw/ios16-root-20H392-v3.img` = v2 + that file, fsck OK, SHA256 fa84274c...22df; `ios16-root-20H392-v3.simg` (img2simg: zero blocks become FILL chunks, so a full flash overwrites every block the rw boots changed). Flash: `fastboot -S 512M flash userdata ios16-root-20H392-v3.simg`, then boot `shim/out/shim-boot-0038e.img` (0038 + sweet-0038hi.adt + ufsrw=1 rootrw=1).
- **0038 AppleKeyStore (CI 38938744130 PASSED -> `xnu/out-0038`; QEMU msgbuf: `SWEET AKS: AppleKeyStore registered (no passcode, unlocked)`; phone image `shim/out/shim-boot-0038w.img` booted 17:38:10 UTC, `research/boot0038w.log`, photo pending).** QEMU full kernel log trick (fb.txt is only the last screen): `llvm-nm KERNEL | grep _msgbufp` -> `--hmp "x /1gx ADDR"` gives struct msgbuf address (static, 0xfffffe0007b56678 on 0038) -> `--hmp "x /3gx STRUCT"` gives bufc (3rd quad) -> `--hmp "memsave BUFC 0x20000 \"FILE\""` (quote the file name), `tr -d "\0" < FILE`. Same inputs give the same addresses. Boot 0037w 17:08:35 UTC, photo IMG_20261016_191052: bindfs fixed mount; mount-phase-1/2 pass; `cc_fips_test` boot task: all corecrypto FIPS POST tests PASSED in userspace; then keybag boot task `keybagd --init`: `MKB_INIT: FATAL KEYBAG ERROR: failed to load system bag`, `Could not get options entry from the device tree` (x2, IODeviceTree:/options = NVRAM, non-fatal), `REBOOTING INTO RECOVERY MODE` -> reboot -> panic `Halt/Restart Timed Out @IOPlatformExpert.cpp:884` (no restart path on SWEET).
  - keybagd (static libaks): load_devicebag (0x100012c30) calls aks_get_system (sel 14, 0-1 scalar in, 1 out) and loads /private/var/keybags/systembag.kb only if the result is 0xe00002f0 (NotFound); any other error -> fatal; SUCCESS -> skip the file (userspace-reboot path). systembag.kb is a plist {KeyBagKeys}; decrypted with effaceable storage unless IODeviceTree:/defaults has `no-effaceable-storage`. Image has no /private/var/keybags. has_data_protection: statfs of /private/var; no cprotect on our HFS -> device-bag volume mapping skipped.
  - libaks connection: IORegistryEntryFromPath / IOServiceMatching("AppleKeyStore"), IOServiceOpen type 0, then selector 0 (no args) must succeed.
  - **AppleKeyStore selector map (iOS 16.7 AppleKeyStore.framework, via `ipsw dyld disass`):** 0 open, 2 create_bag, 3 save_bag, 4 unload_bag, 5 set_system_with_passcode, 6 load_bag, 7 get_lock_state (1 in, 1 out; bit 2 = unlocked since boot), 9 unlock_device, 10 wrap_key, 11 unwrap_key, 12 unlock_bag/test_stashed_kek, 13 lock_bag, 14 get_system, 15 change_secret_se, 16 internal_state, 17 get_device_state (1 in, struct out <=4K: DER SET of SEQUENCE{UTF8 key, INTEGER}: ss state, sls lock_state (MKBGetDeviceLockState returns it), sb backoff, sbo, sfa failed attempts, sfao, sgs generation, sas assertions, sgpe grace, srcd countdown, sr reserved), 18 recover_with_escrow_bag, 19 obliterate_class_d, 20 drain_backup_keys, 21/22 set/clear_backup_bag, 23 get_bag_uuid, 24 rewrap_key_for_backup, 26/27 assert_hold/drop, 30/31 set/get_configuration, 33-37 stash, 38 auth_token_create, 40 generation, 41 fdr_hmac_data, 42 verify_password, 43 _aks_operation, 44 remote_session, 49/50 signing keys, 51/53/54 stash enable/persist/escrow, 55 unload_session_bags, 57/58 remote peer, 59-62 smartcard, 63 migrate_s_key, 65 set_keybag_for_volume_with_cookie_persona, 66/67 sync bags, 68 copy_volume_cookie_persona, 69-73 se_*, 74-79/84/85/99 fv_* (FileVault/VEK), 80/81 absinthe, 82 make_public_backup_bag, 83 drop_auxiliary_auth, 86 kext get/set options, 87 invalidate_bag, 88-91/94/95/106/107 se_*, 92 lower_iteration_count, 93 get_internal_info, 96-98/117 keybag_persona create/list/delete, 100/101 assert promote/consume, 102/103 notify_state set/is_set, 104 fairplay, 105 change_secret_epilogue, 108 delete_xart_leak, 110-113 backup volume, 114 sealed_hashes_set, 115 prewarm_sps, 118-128 AKSIdentity*/AKSGetLastUser.
  - Patch **0038**: `iokit/Kernel/arm/SweetKeyStore.cpp` (class AppleKeyStore on IOResources, IOUserClientClass AppleKeyStoreUserClient; personality in KernelConfigTables.cpp): 0/4/5/9/12/13/26/27/55/102 success, 14 -> handle 0, 7 -> 0x4, 17 -> DER state (ss 4, sls 0), others kIOReturnUnsupported; logs `SWEET AKS: <proc> sel N arg0 in a/b out c/d -> ret` for every call.
  - Tools: shared cache copied to `research/dsc/` (git-ignored; ipsw needs a writable dir for its .a2s symbol cache); `ipsw dyld disass research/dsc/dyld_shared_cache_arm64 --image AppleKeyStore|MobileKeyBag`; scratchpad `annot2.py BIN DIS FIXUPS` annotates llvm-objdump output with strings and import names (`ipsw macho info --fixups`).
- **0037 bindfs (phone boot 0037w pending photo).** Boot 0036mw 16:57:47 UTC, photo IMG_20261016_190102: WRITABLE ROOT WORKS: `/dev/ufsroot0 on / (hfs, local, noatime)` after mount_hfs update (GetMasterBlock EBUSY harmless), coredump of mount written to /cores (rw). Then `mount: failed to mount /private/preboot/5CBE3601.../usr/standalone/firmware -> ...: Operation not supported by device (19)` -> exit 74 -> launchd panic `mount[2] exited`. Cause: the macOS-derived config had nullfs but no bindfs (ENODEV = unknown fs type). Caller passes env 0 -> bind not required, ENOENT (missing source dir) tolerated. Patch **0037** adds `bindfs` to FILESYS_BASE in MASTER.arm64.sweet; CI `38936550483` -> `xnu/out-0037` (bindfs_vfsops present; QEMU probe regression OK). Image `shim/out/shim-boot-0037w.img` (0037 + sweet-0036hi.adt + ufsrw=1 rootrw=1) booted 17:08:35 UTC (`research/boot0037w.log`). NOTE: userdata has now been modified by rw boots; it no longer equals the v2 image, so sparsediff with v2 as OLD is not safe any more (full reflash or a new baseline needed).
- **0036 phone: launchd boot tasks run; mount -P 1 needs /chosen/boot-manifest-hash.** Boot 0036hr 16:15:32 UTC, photo IMG_20261016_185236: platform check passes; fsck boot task runs (`fsck: not booting main or diagnostic OS. Skipping fsck on OS container`); mount-phase-1: `failed to get filesystem info` x2 (no IODeviceTree:/filesystems/fstab, non-fatal), `mount: data volume missing, but not required in env: 0`, mount_hfs update of /: `GetMasterBlock: Error 16 opening /dev/ufsroot0` (EBUSY, mounted block dev, non-fatal) then mount() EROFS (read-only boot) -> `mount: / failed with 1`; then `failed to get boot-manifest-hash` -> errx exit 66 -> launchd panic `mount[3] exited`. /sbin/mount: fn 0x100005f90 reads IODeviceTree:/chosen boot-manifest-hash (hex), bindfs-mounts /private/preboot/<HEX>/usr/standalone/firmware (ENOENT tolerated unless required). `tools/mkadt.py` now adds `boot-manifest-hash` = SHA-384("sweet boot manifest") (5CBE3601...5205). ADTs `shim/out/sweet-0036hi.adt`, `research/q0036-hi.adt` (QEMU probe OK, csops 0x26000001). Image `shim/out/shim-boot-0036mw.img` (0036 + new ADT + ufsrw=1 rootrw=1), booted 16:57:47 UTC (`research/boot0036mw.log`): FIRST WRITABLE BOOT of userdata (restore source: v2 image on SSD).
- **0036 CS_SIGNED (phone boot 0036hr pending photo).** Phone boot 0035hr 2026-10-16 15:57:02 UTC (`research/boot0035hr.log`, photo IMG_20261016_180249): highmem works on hardware; shared cache maps (trust-cache warnings only), Apple launchd runs (`Darwin Bootstrapper Version 7.0.0`, `entering ondemand mode`), starts boot task fsck, then userspace panic `boot task is not a platform binary (fsck, /sbin/fsck)`. launchd+0x3fea0: `csops(pid, CS_OPS_STATUS)` must have bit 0x04000000. Cause: nothing set CS_SIGNED (AMFI does it in vnode_check_signature), so csproc_get_blob() returns NULL for every process and csops never reports CS_PLATFORM_BINARY (also breaks per-process cdhash/entitlement queries). QEMU probe init (`csops` status printer, scratchpad csq/) on 0035: `0x02000001`; patch **0036** (`*cs_flags |= CS_SIGNED` in the SWEET AMFI hook), CI `38929635791` -> `xnu/out-0036`: `0x26000001`. Images `shim/out/shim-boot-0036hr.img` / `-0036hw.img` (same cmdlines as 0035). 0036hr booted 16:15:32 UTC (`research/boot0036hr.log`). Next launchd boot tasks (embedded __config plist): fsck -qL and mount -P 1/2 (RequireSuccess); no /etc/fstab on the image.
- **0035 ENTITLEMENTS + PLATFORM BINARIES (QEMU verified).** `xnu/patches/0035-sweet-amfi-entitlements-platform-binaries.patch`: new `iokit/Kernel/arm/SweetEntitlements.cpp` (OSObject subclass: OSDictionary from OSUnserializeXML of the signature's XML entitlements + original XML for CS_OPS_ENTITLEMENTS_BLOB); `bsd/kern/sweet_amfi.c` answers queryEntitlementBoolean/String(+WithProc, string also matches array members), copyEntitlementAsOSObject(+WithProc, retained), asdict (retained), get_xml (kalloc_data copy); built-in MAC policy "SWEET AMFI" (registered from bsd_init before vfs/exec) with mpo_vnode_check_signature: every signed binary on the MNT_ROOTFS mount gets CS_PLATFORM_BINARY (stand-in for AMFI's static trust cache: iOS system binaries are ad-hoc, cd_flags 0x2, platform byte 0), and attaches entitlements ONLY for the writable copy (cs_blob != csb_ro_addr; revalidation passes the RO blob). LESSON: first version attached in adjustContextWithoutMonitor -> QEMU `unable to adjust OSEntitlements context without monitor: 53` because ubc_cs_convert_to_multilevel_hash (4K-page signatures on 16K kernel) sets csb_entitlements_blob = NULL; ALL iOS 16 binaries (launchd, backboardd, SpringBoard) use 4K code pages, so this would have broken launchd on the phone. Boot-arg `sweet_amfi_debug=1` logs `SWEET AMFI: <ident>: N entitlements (test: ...)`. `tools/mkinit.py OBJ OUT [ENTS.plist]` adds an XML entitlements blob (special slot -5; default output byte-identical). QEMU `research/q0035-ent` (RAM disk `research/root-hfs-ent.img`, init with 3 test entitlements, highmem): `org.sweet.init: 3 entitlements (test: bool 1 string 1 array 1)` then init PID 1. MAC policies loaded: 0034 = 1, 0035 = 2 (QMP `mac_policy_list`). CI `38909807230` -> `xnu/out-0035`. Phone images: `shim/out/shim-boot-0035hr.img` (highmem, ro), `-0035hw.img` (highmem, +ufsrw=1 rootrw=1), `-0035r.img` (low mem fallback).
- **PHONE TEST ORDER (updated):** 0035hr -> if instant reset, 0035r -> then 0035hw.

- **HIGHMEM: XNU in the upper DDR bank, ~3.95 GiB (was 1.2 GiB).** Live FDT memory = <0x80000000 2G> + <0x1_00000000 0xfcc00000>; all fixed reserved-memory carve-outs are in the low bank (highest: ramdump_fb 0xaf000000, rmtfs ~0xfde01000), dynamic pools have alloc-ranges <= 0xffffffff, UFS node has no `iommus` (Linux DMAs anywhere). `tools/mkadt.py --highmem` sets /chosen dram-base 0x100000000 dram-size 0xfcc00000; `tools/mkpayload.py` now takes phys_base/mem_size from the ADT (default payloads byte-identical, verified); `tools/qemu-sweet.py` sizes -m from the payload (8G for highmem). Patch **0034** (`0034-sweet-ufs-dma-above-4g.patch`): UFS refuses DMA memory above 4G without UFSHCI CAP.64AS (bit 24), logs `DMA at 0x...`. CI `38905889883` success -> `xnu/out-0034`. **QEMU verified** (`research/q0034-hi`, ADT `research/q0034-hi.adt` --qemu --highmem, HFS RAM disk): phys_base 0x100000000, init PID 1 heartbeat, no panic; `max_mem` = `mem_size` = 0xfcc00000 read via QMP (`research/q0034-hi-mem`). Phone images: `shim/out/shim-boot-0034hr.img` (read-only) / `-0034hw.img` (+ufsrw=1 rootrw=1), ADT `shim/out/sweet-0034hi.adt` (asmb SIP + sweet-ufs + highmem). PHONE RISK: unknown runtime TZ/XPU protection in the upper bank would show as an instant reset; fall back to 0033r/w. Watchdog ruled out for the overnight reset: msm-watchdog bark is 20 s (qcom,bark-time 0x4e20) yet panic screens stay up for many minutes.

- **Offline research 2026-10-16 (user away, phone unavailable). Images rebuilt** `shim/out/shim-boot-0033r.img` / `-0033w.img` now also carry `wdt_test=no_user_checkin`. NEXT ON PHONE: boot 0033r (expect past in6_nigroup), then 0033w (first writes: rw root fixes HFS link-chain bits itself and gives /var for launchd sockets /var/run/syslog, /var/run/lockdown.sock).
- **launchd.plist** (`/System/Library/xpc/launchd.plist`, compiled; 532 daemons, 66 RunAtLoad/KeepAlive, list in scratchpad `early-daemons.txt`). `_PanicOnCrash` daemons: containermanagerd/usermanagerd (InternalOnly), lockdownd/remoted/trustd/remotepairingdeviced (AutomationOnly), **watchdogd unconditional** (KeepAlive SuccessfulExit=false). watchdogd needs IOKit `IOWatchdog` kext service; if absent it exits only when `kern.hv_vmm_present` (ADT `/defaults/vmm-present`, hvg_sysctl.c) or with boot-arg `wdt_test=no_user_checkin` ("detected testing boot-args to not run, exiting"; reads kern.bootargs). Using the boot-arg (vmm-present would change many daemons; keep as an option).
- **GUI path research (QuartzCore in the shared cache, `ipsw dyld str CACHE STR`, ~10 s/search):** CA::WindowServer has IOMFBServer/IOMFBDisplay (Apple DCP/IOMobileFramebuffer), AppleCLCDDisplay, AppleRGBOutDisplay, **VirtualServer/VirtualDisplay** and **MemorySurface**, EAGLServer. Renderers: CA::OGL::MetalContext, GLContext and a **CPU software rasterizer CA::OGL::SW** (samplers/blend modes; "image is too large for software renderer"). Env knobs: `CA_ENABLE_OGL`, `CA_DISPLAY_TYPE`, `CA_FORCE_LOCAL_SERVER` (249 CA_* vars). Hypothesis (unverified): backboardd's render server could run a VirtualServer/MemorySurface with the SW renderer and we copy the surface to the ABL framebuffer -> needs disassembly of CA::WindowServer server creation. Expected other GUI walls: IOSurface (closed-source kext; needs a reimplementation), IOMobileFramebuffer user client, IOHID touch events, AppleKeyStore/keybag (SEP) for lock state, MobileGestalt answers (AppleCLCD etc.).

- **0032r RESULT (boot 05:07:50 UTC, `research/boot0032r.log`, photo IMG_20261016_071200): SHARED CACHE MAPPED, LAUNCHD RUNS.** With SIP relaxed (ADT asmb) the `not in trust cache` lines are only warnings for every subcache (.31 ... .42.dyldlinkedit); no SIP rejection; libSystem loads; launchd configures networking (`skip attaching fsw to lo0 using legacy TX model`) -> kernel data abort far 0x28 in `SHA1Init` (symbolized as sha1_init) from `in6_nigroup` (IPv6 on lo0): g_crypto_funcs NULL. Kernel addresses are unslid: `~/swift/usr/bin/llvm-symbolizer --obj=KERNEL ADDR` works directly.
- **0032** BearSSL SHA-1 (`0032-sweet-bearssl-sha1.patch`), **0033** BearSSL SHA-384/512 (`0033-sweet-bearssl-sha384-sha512.patch`, BearSSL ctx stored in SHA512_CTX, static-asserted to fit; ubc_subr.c uses SHA-384 for code directories). `0020-stage-bearssl.sh` now also stages hash/sha1.c, hash/sha2big.c, codec/{dec,enc}{32,64}be.c. CI `38854909053` success (0032-only run `38854802073` superseded). Kernel `xnu/out-0033` (SHA1Init -> _br_sha1_init verified by disassembly; nm symbols have a leading underscore). Images (ADT sweet-0032): `shim/out/shim-boot-0033r.img` (read-only), `shim-boot-0033w.img` (+ufsrw=1 rootrw=1). Still NULL g_crypto_funcs users: des, chacha20poly1305, rsa, aesxts, rand, flow_divert.
- `research/check-patch-order.py` now skips patches touching CI-staged sweet_hfs sources (0031) instead of stopping.

- **0031r RESULT (boot 05:03:52 UTC 2026-10-16, `research/boot0031r.log`, photo IMG_20261016_070508): SHARED CACHE FOUND.** dyld now opens `dyld_shared_cache_arm64` (v2 image hard links), kernel refuses to map it: `shared_region: ... map(...'dyld_shared_cache_arm64'): not in trust cache` -> `vnode is not SIP-protected` (vm_unix.c: macOS arm64 path needs trust cache, else root-owned + SF_RESTRICTED unless CSR_ALLOW_UNRESTRICTED_FS) -> `dyld cache '(null)' not loaded: syscall to map cache into shared region failed` -> libSystem not loaded -> coredump to /cores fails error 30 (EROFS) -> panic initproc failed -> "MACH Reboot" (spins; screen kept). Lots of `hfs: set hardlink bit on vol=iOSRoot cnid=... linkid=...` spam (Linux-made hard links lack the link-chain bit; read-only mount cannot persist the fix). FIX: ADT `/chosen/asmb` with `lp-sip0`=0x6f (u64; incl. CSR_ALLOW_UNRESTRICTED_FS) and `lp-sip1`=1 (unauthenticated root), `tools/mkadt.py` -> `shim/out/sweet-0032.adt`. Images with kernel 0031: `shim/out/shim-boot-0032r.img` (read-only) and `shim-boot-0032w.img` (+ufsrw=1 rootrw=1).

- **2026-10-16 morning:** userdata now = **v2** image (`diff-v1-v2.simg` flashed 21:06:50 UTC 2026-10-15, OKAY, `research/flash-userdata-diff-v2.log`); future diffs use `ios16-root-20H392-v2.img` as OLD. Booted `shim-boot-0029k.img` (ignition_level=1) right after (`research/boot0029k-v2.log`); **no photo** (user asleep). Next morning the phone was in PixelOS recovery = some hardware reset (ABL then booted Android, which cannot use userdata). OBSERVATION: our kernel cannot reset the SoC itself (`PE_halt_restart` is never set; reboot/halt print "MACH Reboot"/"CPU halted" and spin), so the reset came from outside XNU: Qualcomm watchdog or a TZ/XPU violation. Unknown which; re-boot 0029k and watch/video until the reset. Do NOT tap factory reset/format data in recovery (would wipe the iOS image).
- **0030** (`xnu/patches/0030-sweet-ufs-writes.patch`, CI `38852655542`): UFS WRITE(10) + read-modify-write for partial 4 KiB blocks + SYNCHRONIZE CACHE (DKIOCSYNCHRONIZE), only with boot-arg `ufsrw=1`; `ufs_write_blocks` re-checks partition bounds before every write (only place data goes out).
- **0031** (`xnu/patches/0031-sweet-read-write-root.patch`, CI `38852837176`): boot-arg `rootrw=1` clears MNT_RDONLY before the root mount (no data volume on sweet: /private/var is on the root; image has no /etc/fstab); Apple HFS accepts a dirty non-journaled ROOT read-write on SWEET (logs "mounting dirty non-journaled root read-write"). Later: journaled HFS for crash safety. Kernel `xnu/out-0031` (CI `38852837176` success, 5m31s; 0030 run cancelled by the newer push). Boot images (phone ADT `sweet-0028.adt`, ramdisk byte-matched): `shim/out/shim-boot-0031r.img` = 0029k args (read-only, ignition_level=1) and `shim/out/shim-boot-0031w.img` = same + `ufsrw=1 rootrw=1`. PLAN: boot 0031r first and film until the reset (diagnose overnight reset), then 0031w (first ever writes to userdata; v2 image on the SSD is the restore source). `research/check-patch-order.py` cannot check 0031 (staged sweet_hfs files are not in its index); CI stage scripts run first, so CI is the check.

- **ignition_level=1 result** (boot 21:01:39 UTC, `research/boot0029k.log`, photo IMG_20261015_230308): preboot/cryptex stages skipped (need >= 2/3), `dylib_cache: finding shared cache on system volume: ignition level = 1, search root fd = 4, subpath = System/Library/Caches/com.apple.dyld/` -> not found -> `ignition boot failed: 19` -> no shared cache -> libSystem not loaded. FIX IN PROGRESS: image v2 = copy of the flashed image + `/System/Library/Caches/com.apple.dyld/` with HARD LINKS to the 44 cryptex cache files (no extra space; avoids symlink-following doubts), then `tools/sparsediff.py ios16-root-20H392.img ios16-root-20H392-v2.img diff.simg` and flash only the diff. Boot with `ignition_level=1` (shim-boot-0029k.img).
- **ignition_level=0 result** (boot 20:58:07 UTC, `research/boot0029j.log`, photo IMG_20261015_230037): all stages skipped as "ignition level insufficient" (hello/preboot/cryptex1 sniff >= 2, select os cryptex path/graft >= 3, **dyld_cache >= 1**), `ignition boot failed: 89`, "ignition partially disabled", then same `Library not loaded: /usr/lib/libSystem.B.dylib (no such file, no dyld cache)`. => dyld gets the shared cache directory from ignition's dyld_cache stage. Next: `ignition_level=1` (`shim/out/shim-boot-0029k.img`) to skip preboot/cryptex stages but run dyld_cache; its log "finding shared cache on %s ... subpath = %s" will show where it searches. If it searches rootfs /System/Library/Caches/com.apple.dyld, add a symlink there (image rebuild; consider a diff-only sparse flash tool to avoid rewriting 12 GB).
- **APPLE dyld/launchd RUNNING (libignition) with `unentitled_ios_sim_launch=1`** (boot 20:53:24 UTC, `research/boot0029i.log`, photo IMG_20261015_225617): kernel prints "Allowing spawn of iOS binary ... boot-arg set to true"; `shared_region: ... check_np ... vm_shared_region_start_address() failed` (no region yet, normal); dyld's built-in **libignition** (Darwin Ignition Sequence 1.0.0, libignition-51~1974; prints rd=ufsroot0, hardware target sweet, ignition level 0x5, platform 0x2, boot spec local, 7 stages): `hello from launchd.1` -> `preboot: mounting preboot` -> `failed to lookup preboot: 25` (ENOTTY: looks for a separate Preboot volume by role) -> ignition fails -> dyld `Library not loaded: /usr/lib/libSystem.B.dylib ... (no such file, no dyld cache)` -> launchd exit -> panic initproc failed. dyld boot-args found via strings: `ignition_level`, `ignition_force_dylib_root` (forced rootfs/livefs/cryptex fallback), `ignition_halt_after`, `ignition_live_app_graft`; dyld cache search paths include /System/Cryptexes/OS, /System/Volumes/Preboot/Cryptexes/OS/, /private/preboot/Cryptexes/OS/ (present in our image). Next try `ignition_level=0` (`shim/out/shim-boot-0029j.img`).
- **APPLE launchd EXECUTED FROM UFS (2026-10-15).** Flashed iOS image: `img2simg` -> `ios16-root-20H392.simg` (12.1 GB) then `fastboot -S 512M flash userdata ...simg` (24 chunks, 307 s, `research/flash-userdata-ios16.log`; a raw-image flash was killed by earlyoom at 2.6 GB RSS - always flash the sparse image). ABL fastboot hung on getvar after the flash; power+vol-down fixed it. Boot 0029u 20:49:04 UTC (`research/boot0029u-ios16.log`), photo IMG_20261015_225134: `hfs: mounted iOSRoot` -> load_init_program /sbin/launchd -> panic `unexpected SIGKILL of launchd (CS_KILLED) with reason -- namespace 9 code 0xe` = OS_REASON_EXEC / EXEC_EXIT_REASON_WRONG_PLATFORM: our kernel is XNU_TARGET_OS_OSX, iOS-platform binaries are "alien" and refused unless spawn attr platform set or DEVELOPMENT TUNABLE `unentitled_ios_sim_launch`. Next try: same kernel, cmdline + `unentitled_ios_sim_launch=1` (`shim/out/shim-boot-0029i.img`). LONGER TERM: macOS-config kernel marks iOS maps alien (vm_map_mark_alien) and differs from iOS in many policies; an iPhoneOS-config kernel build may eventually be needed.
- **iOS 16 ROOT IMAGE BUILT:** `/run/media/dipa/android/ios-sweet-ipsw/ios16-root-20H392.img` (16 GiB case-sensitive HFS+, label iOSRoot, 12 GB used, fsck OK after `fsck.hfsplus -y` rewrote 32 non-ASCII localized WorkflowKit Shortcut names Linux decomposes differently). Built by `tools/mkiosroot.sh OS.dmg SYSTEMOS.dmg APPOS.dmg OUT.img [SIZE]` (needs sudo; apfs-fuse as root; OS dmg is UDIF -> link must end .dmg). Contents: iPhone X 20H392 OS root + SystemOS cryptex at /private/preboot/Cryptexes/OS (so /System/Cryptexes/OS -> cache, 44 files, dyld_v1 arm64) + AppOS at .../App. /sbin/launchd and /usr/lib/dyld root:wheel 0755. NEXT: (confirm) `fastboot flash userdata ios16-root-20H392.img` (auto-sparse), boot 0029u (rd=ufsroot0) -> Apple launchd attempt.
- **MILESTONE ON HARDWARE: BOOT FROM INTERNAL FLASH.** 0029 CI `38797924912` PASSED, `xnu/out-0029` SHA256 `a68bc847...2a37`. Image `shim/out/shim-boot-0029u.img` (payload-0029u = 0029 kernel + `shim/out/sweet-0028.adt` + `rd=ufsroot0`, NO RAM disk). Boots 20:01:34 and 20:12:37 UTC (`research/boot0029u*.log`), photo IMG_20261015_221403: `SWEET UFS: "userdata" on LUN 0: first block 0x2b8c00, 109643 MiB, read-only` -> `BSD root: ufsroot0, major 1, minor 0` -> `hfs: mounted SweetRoot on device b(1, 0)` -> `SWEET: root volume is not authenticated (error 25); continuing unsealed` -> `load_init_program ... /sbin/launchd` -> `*** SWEET userspace: init running as PID 1 ***` -> heartbeat (ran for minutes unattended). userdata currently holds the 8 MB `research/root-hfs.img`. NEXT: build a multi-GB HFS+ image with the iOS 16 (iPhone X 20H392) userland (OS rootfs + SystemOS cryptex contents incl. dyld shared cache at /System/Library/Caches/com.apple.dyld; preserve modes/owners/symlinks; decompress LZBITMAP via apfs-fuse), flash it to userdata (sparse, needs user OK), then try Apple's dyld/launchd. Driver is read-only (root mounts RDONLY), fine for first launchd attempts.
- **userdata FLASHED with the 8 MB HFS test volume** (user said "flash it", 2026-10-15 19:53:17 UTC, `research/flash-userdata-hfs-test.log`: `fastboot flash userdata research/root-hfs.img` OKAY; pre-checks: one sweet device, partition-size:userdata 0x1AC4BFB000, partition-type f2fs, image fsck OK, SHA256 3626ea69...). Android userdata is now destroyed (expected/approved). Boot 0028u at 19:53:20 (`research/boot0028u-hfs.log`), photo IMG_20261015_215541: `BSD root: ufsroot0` -> **`hfs: mounted SweetRoot on device b(1, 0)` from internal UFS** -> panic `rootvp not authenticated after mounting @bsd_init.c:931` (arm64 macOS-config requires FSIOC_KERNEL_ROOTAUTH sealed root for non-ramdisk roots). Patch **0029** (`dd1c284`): SWEET logs `SWEET: root volume is not authenticated (error N); continuing unsealed` instead of panicking (Apple configs keep the panic; pivot_root still requires auth). CI **`38797924912`** running. Next: download out-0029, phone image with sweet-0028.adt + rd=ufsroot0 (no RAM disk), boot -> expect init from UFS.
- **UFS ROOT DRIVER VERIFIED ON HARDWARE (read-only).** 0028 CI `38796139570` PASSED, `xnu/out-0028` SHA256 `8b981640...9da6`; QEMU HFS RAM-disk regression `research/q0028-hfs` still runs init. Phone boot 2026-10-15 19:50:24 UTC (`research/boot0028u.log`, image `shim/out/shim-boot-0028u.img`, phone ADT `shim/out/sweet-0028.adt` with /sweet-ufs, NO RAM disk, `rd=ufsroot0`), photos IMG_20261015_215151/215220: `SWEET UFS: "userdata" on LUN 0: first block 0x2b8c00, 109643 MiB, read-only` -> `BSD root: ufsroot0, major 1, minor 0` -> `hfs_ValidateHFSPlusVolumeHeader: unknown Volume Signature : f188` (Android-encrypted data, as expected) -> `cannot mount root, errno = 19`, kernel retries mountroot (no panic). Nothing written to flash. NEXT (destructive, needs user confirmation right before): `fastboot flash userdata research/root-hfs.img` (8 MB HFS with test init) then boot rd=ufsroot0 -> expect init from internal flash.
- **PATCH 0028 (`33aceac`): XNU read-only UFS root device**, CI **`38796139570`** running (next artifacts xnu/out-0028, research/bt29, run29.log). `bsd/dev/sweet_ufs.c`: reuses ABL's UFSHCI state (like the shim probe), takes over UTRL at a kmem_alloc_contig region (DMA layout: UTRL 0x0, UCD 0x1000, 1 MiB bounce 0x4000), verifies UTRLBA readback before any doorbell, IE=0 polled, one SCSI cmd at a time on LUN0 (TUR x3, READ(10) via bounce, PRDT 256 KiB chunks), flush_dcache64 by PA around each command (host not dma-coherent per DT), finds GPT partition by name (`ufsroot=` boot-arg, default `userdata`), exposes `/dev/ufsroot0`/`rufsroot0` (512-byte logical sectors, physical 4 KiB, DKIOC* ioctls), refuses writes (EROFS). IOKitBSDInit: `rd=ufsroot0` -> sweet_ufs_rootdev() (lazy init) else panic. ADT: `tools/mkadt.py` adds `/sweet-ufs` reg <0x1d84000 0x3000> for the PHONE only (not --qemu). Local compile OK, imports resolve. Sandbox research/bt28 (pre0028 originals). FIRST PHONE TEST PLAN (non-destructive): boot 0028 with phone ADT + `rd=ufsroot0` and NO RAM disk: expect `SWEET UFS: "userdata" on LUN 0: first block 0x2b8c00, 109643 MiB` + `BSD root: ufsroot0`, then root mount failure (userdata is still Android-encrypted) -> panic. That validates the driver before flashing an HFS image into userdata (needs explicit user confirmation at that time).
- **SUPERSEDES the 64 GiB iosroot GPT plan: user said "u can delete android" (2026-10-15).** Use the existing `userdata` partition (LUN0 sda34, 4K LBA 0x2B8C00, 0x1AC4B MiB ~107 GiB) directly as the iOS root: NO GPT changes. Keep bootloaders, recovery (OrangeFox), modem/persist/fsg/modemst untouched. Write the HFS image later with `fastboot flash userdata` (sparse, auto-split under the 768 MiB limit). Android will no longer boot normally (expected; reinstallable). Order: XNU UFS driver first, read-only against the current GPT; flash only once it can locate userdata. Nothing erased yet.
- **DECIDED (user, 2026-10-15): 64 GiB `iosroot` on LUN0 (sda), taken from userdata (wipes Android user data; Android/super kept).** Planned GPT (4K LBAs): userdata 0x2B8C00..0xD7D6FF (~43 GiB, keep type/unique GUIDs and attributes); iosroot 0xD7D700..0x1D7D6FF (0x1000000 blocks = 64 GiB, 1 MiB aligned); backup GPT area unchanged. Procedure: user backs up phone data -> boot OrangeFox recovery (adb) -> back up GPT (sgdisk --backup + raw dd of LBA 0-5 and last 6 blocks) to research/ -> sgdisk edit -> Format Data -> verify Android boots to setup. NOT EXECUTED YET.
- **INTERNAL UFS WORKS FROM THE SHIM (read-only), user authorized internal-UFS approach incl. flashing (2026-10-15, "i allow everything").** Shim probe `shim/ufs.c` (commit `12ed3ed` + filter): ufshc@1d84000 is UFSHCI 2.1 (ver 0x210, cap 0x1587031F, 32 slots), ABL leaves HCE=1, HCS=0x10F (device present, lists ready, UIC ready); probe takes over UTRL at its own buffer (verifies UTRLBA readback before any doorbell), TEST UNIT READY/READ CAPACITY/READ(10) all succeed. LUN0 = 0x1D7D800 x 4 KiB (~126.6 GB), valid GPT (64 entries at LBA 2). Photos IMG_20261015_212916/213325/213429. Big LUN0 partitions (start in 4K LBAs / MiB): super 0xCA00/0x2200 (8.5 GiB), logdump 0x22CA00/64, minidump 0x230A00/128, rawdump 0x238A00/128, recovery 0x240C00/128, cache 0x248C00/384 ext4, exaid 0x260C00/384, cust 0x278C00/1024 ext4, **userdata 0x2B8C00/0x1AC4B MiB (~107 GiB), fs unreadable = encrypted (metadata encryption)**. cache..cust contiguous = only 1.75 GiB (too small for iOS ~10+ GiB). Plan needing user consent: shrink userdata in GPT (wipes Android data) and add an `iosroot` partition at the end of LUN0. LUNs 1-5 not listed yet (sdb..sdf backed up in backup/lun).
- **fastboot limit measured (2026-10-15, read-only getvar):** `max-download-size: 805306368` (768 MiB); `max-fetch-size` unsupported; `is-userspace: no` (ABL fastboot). A `fastboot boot` image (shim+kernel+RAM disk) must be < 768 MiB, so the 2.5 GiB iOS shared cache cannot ride in the boot RAM disk even if XNU gets all RAM. Real userland needs storage access (UFS driver, or USB host) or a much smaller cache. Unlocking full RAM is still needed later (GUI).
- **iOS 16 USERLAND SOURCE (Claude, 2026-10-15).** Chose **iPhone X (iPhone10,3/10,6, D22/D221AP)** iOS **16.7.16 (20H392)** over iPhone 8: same A11 (no PAC -> plain arm64, runs on Kryo 470/ARMv8.2), last iOS for A11; X userland is home-button-less and tall-screen (1125x2436 vs sweet 1080x2400), better fit for later GUI. Note the X has its OWN SystemOS cryptex (different digest from iPhone 8's). IPSW URL in `research/ipsw-x/URL.txt` (+ BuildManifest). Images on the user's external SSD (NOT in git, do not format that disk: it holds the user's photos): `/run/media/dipa/android/ios-sweet-ipsw/iPhone10,3_16.7.16_20H392/` — `087-86593-047.dmg` = Cryptex1,SystemOS (2,743,074,816 B), `087-86698-044.dmg` = OS rootfs (4,730,814,044 B), both zip CRC-32 verified, plus Firmware/*.root_hash/.trustcache/.mtree. AppOS cryptex is 087-86715-047.dmg (10 MB, same as iPhone 8).
  - Images are raw APFS; files use LZBITMAP (decmpfs type 14). 7z cannot decode. Tools: `ipsw` 3.1.738 (AUR ipsw-bin, user-approved) needs apfs-fuse on Linux; **apfs-fuse** built in user space (system cmake broken: cmake 4.4.4 wants libjsoncpp.so.27, jsoncpp 1.9.6 installed = partial upgrade, NOT fixed) with pip cmake + `-DCMAKE_POLICY_VERSION_MINIMUM=3.5 -DCMAKE_CXX_FLAGS="-include cstdint"`, installed to `~/.local/bin/apfs-fuse` (+apfs-dump-quick). Mount via a comma-free symlink (apfs-fuse splits options on ',' in `iPhone10,3`; exFAT has no symlinks -> put link elsewhere): `apfs-fuse LINK/087-86698-044.dmg MNT` -> `MNT/root/...`; unmount `fusermount3 -u MNT`.
  - Verified from headers: `dyld_shared_cache_arm64` magic `dyld_v1   arm64`; `/sbin/launchd`, `/usr/lib/dyld` = cputype 0x100000c subtype 0 (plain arm64). libSystem exists only inside the cache.
  - **BLOCKER for real userland via RAM disk:** shared cache = 3.10 GiB in 44 files (~2.5 GiB without the 592 MB `.symbols`), but the kernel manages only 1.20 GiB (0xb0000000..0xfd000000). Options: (A) give XNU the phone's full ~6 GB (banks 0x80000000+2G and 0x100000000+0xfcc00000, carve-out holes need pmap support) AND check fastboot max-download-size for a multi-GB boot image; (B) storage driver (Qualcomm UFS) to read a root from flash (no flashing allowed: would need a file/partition strategy); (C) run against individual dylibs extracted from the cache (uncertain).
- **MILESTONE ON HARDWARE: HFS+ ROOT FILESYSTEM -> PID 1.** Boot 2026-10-15 18:22:12 UTC (`research/boot0027b.log`, image `shim/out/shim-boot-0027b.img`), photo `IMG_20261015_202334.jpg`: `BSD root: md0` -> `hfs: mounted SweetRoot on device b(1, 0)` -> `load_init_program: attempting to load /sbin/launchd` -> `*** SWEET userspace: init running as PID 1 ***` -> repeated `SWEET init: still alive`, no panic. Kernel 0027 (built-in Apple OSS HFS + BearSSL MD5), init with SP alignment fix. NEXT: real iOS 16 userland on the HFS image (dyld, libSystem/dyld shared cache, launchd). Known gaps: entitlements (none granted), SHA-1/SHA-384/512 providers, no storage driver (RAM disk only), root mounted read-only.
- **PHONE HFS ROOT (0027) + SIGBUS ROOT-CAUSED.** Phone boot 2026-10-15 17:49:06 UTC (`research/boot0027.log`, photo `IMG_20261015_200031.jpg`): `hfs: mounted SweetRoot on device b(1, 0)` (HFS works on hardware), init printed its first line, then `pid 1 exited -- exit reason namespace 2 subcode 0xa` = SIGNAL/SIGBUS -> `initproc failed to start` panic. Diagnostic boot 18:08:13 UTC (`research/boot0027d.log`, image `shim/out/shim-boot-0027d.img`, diag init `research/diag-init` from scratch diag-init.S with [a][b][c] markers, `cs_debug=1`; photo `IMG_20261015_201547.jpg`): output `PID [a][b]` then SIGBUS -> fault at first `strb w21,[sp]`; no code-signing messages. Cause: kernel enters a static binary with sp at argc, not necessarily 16-aligned (depends on arg/apple string lengths, differs mockfs vs HFS); EL0 SP alignment check -> EXC_ARM_SP_ALIGN -> SIGBUS (sleh handle_sp_align). QEMU does not enforce SP alignment. NOT a kernel bug: real binaries start in dyld which aligns. Fix `1a8fc15`: sweet-init aligns sp at entry. Rebuilt `research/root-hfs.img`, QEMU `research/q0027-hfs2` OK. Phone image `shim/out/shim-boot-0027b.img` SHA256 `098ba46c...c5c` (payload-0027b, ramdisk match check-0027b) ready, awaiting FASTBOOT. Lesson: Assembly `;` is a comment in Apple arm64 asm (use .macro, not ;-joined #define).
- **HFS ROOT WORKS (QEMU).** 0027 CI `38779441895` PASSED, `xnu/out-0027` SHA256 `a8643886...5f6a`. QEMU `research/q0027-hfs` (RAM disk = `research/root-hfs.img`, rd=md0): `BSD root: md0` -> `hfs: mounted SweetRoot on device b(1, 0)` -> `load_init_program: attempting to load /sbin/launchd` -> `*** SWEET userspace: init running as PID 1 ***` + heartbeat, no panic. Phone image `shim/out/shim-boot-0027.img` (payload-0027 = 0027 kernel + sweet-0021.adt + root-hfs.img + rd=md0, ramdisk byte-match check-0027) ready; awaiting FASTBOOT for phone test.
- **HFS ROOT WORK (Claude), patches 0026-0027.**
  - 0026 (`f0e990c` + link fix `64c96f4`): Apple OSS **hfs-627.100.6** (commit `31d5ec238dfab485e78a9a30b8b92d13e8914f03`, paired with xnu-8796.141.3 in macos-135 release.json) staged by `xnu/patches/0026-stage-hfs.sh` into `bsd/sweet_hfs` (core + hfs_encodings; AppleKeyStore include/key prototypes guarded by CONFIG_PROTECT; SDK TargetConditionals copied). New config option `sweet_hfs` (MASTER + MASTER.arm64.sweet); 40 `optional sweet_hfs` files; Makefile.template foreach adds `_CFLAGS_ADD = -include sweet_hfs_compat.h -I...` (MUST come after kernel -D flags; compat undefs BSD/XNU_KERNEL_PRIVATE and the CONFIG_* HFS tests so kext-config.h decides: macOS profile, no content protection). `sweet_hfs_iokit.c` replaces hfs_iokit.cpp/hfs_encodings_kext.cpp: `sweet_hfs_register()` called in bsd_init after vfsinit (encodings init, vfs_fsadd VFS_TBLCANMOUNTROOT, zones, sysctls); is_ejectable 0, iterate_media none, serial KERN_NOT_SUPPORTED, OSKextGetCurrentLoadTag -> kOSKextInvalidLoadTag (renamed via compat macro). hfs_encodings' own `hfs_allocated` renamed per object (separate kexts on Apple; first CI `38777325964` failed on that duplicate at link). mockfs now validates Mach-O magic (its TODO) so non-Mach-O roots fall through to HFS (new fs entries come AFTER mockfs in vfsconf). CI `38778133720` PASSED, `xnu/out-0026` SHA256 `0b49170c...701a`, prints `SWEET HFS: hfs-627.100.6 registered`.
  - HFS+ image: `research/root-hfs.img` (8 MB, mkfs.hfsplus from AUR hfsprogs installed with user approval; loop-mounted with sudo; /sbin/launchd = research/sweet-init, /dev; fsck.hfsplus OK). QEMU `research/q0026-hfs`: `BSD root: md0` then data abort in MD5Init from hfs_getvoluuid (mount computes volume UUID).
  - 0027 (`14bf2b7`): 0020 stager also copies BearSSL hash/md5.c + codec/dec32le.c/enc32le.c; `corecrypto_md5.c` SWEET branch converts MD5_CTX <-> br_md5_context around br_md5_* calls; wrappers sweet_md5.c/sweet_dec32le.c/sweet_enc32le.c. Host test 40/40 match md5sum. CI **`38779441895`** running.
  - Local tooling: `tools/xnu-cc.py` has `XNU_CC_POST` (flags after logged ones). Sandbox `research/bt28/xnu` = 0025 CI tree + 0026/0027 edits; originals `research/pre0026`, `research/pre0027`. HFS local objects `research/hfs-objs`. Checker entries updated to bt28.
  - SHA-1 / SHA-384/512 still have no provider.
- **MILESTONE ON HARDWARE: USERSPACE PID 1 RUNS ON THE PHONE.** Boot 2026-10-15 17:16:00 UTC (`research/boot0025.log`: send OKAY0.410s, boot OKAY0.135s), image `shim/out/shim-boot-0025.img` SHA256 `9dbfa0b1...89db0`. Photo `IMG_20261015_191733.jpg`: `BSD root: md0` -> `load_init_program: attempting to load /sbin/launchd` -> `*** SWEET userspace: init running as PID 1 ***` -> repeated `SWEET init: still alive` (5 s heartbeat), no panic. Kernel 0025 + mockfs RAM disk + built-in no-entitlements AMFI. No flashing performed.
- **NEXT (toward real iOS userland):** real root filesystem with real binaries. Options: (a) build Apple OSS `hfs` (macOS 13.5 tag `hfs-627.100.6`) into SWEET like libpthread, then an HFS RAM disk image; (b) iOS 16 dyld + libSystem/dyld shared cache from the IPSW (needs APFS or repacking onto HFS). Expected hurdles: entitlements (sweet_amfi grants none), SHA-1/MD5/SHA-384/512 providers (BearSSL), missing kexts/daemons. Current init is a static test program, not launchd.
- **MILESTONE: USERSPACE RUNS (QEMU).** 0025 CI `38774788048` PASSED, `xnu/out-0025` SHA256 `5496069b...4877`. QEMU `research/q0025-rd` (150 s, no panic): `BSD root: md0` -> `load_init_program: attempting to load /sbin/launchd` -> `*** SWEET userspace: init running as PID 1 ***` -> `SWEET init: still alive` every 5 s. Exec, ad-hoc SHA-256 code signature, syscalls, devfs /dev/console, select timeouts all work. Phone image prepared: `shim/out/shim-boot-0025.img` 16,515,072 bytes SHA256 `9dbfa0b15140c0bd733a16c4f727f6a7df44a8741f98d8e266d5f2fa4f689db0` (payload-0025 = 0025 kernel + sweet-0021.adt + research/sweet-init + rd=md0; ramdisk byte-match check-0025). Waiting for user to put phone in FASTBOOT.
- **0024 CI `38773277811` PASSED**, `xnu/out-0024` SHA256 `a0ba964b...4348`. QEMU `research/q0024-rd` and **PHONE (boot 2026-10-15 17:05:55 UTC, `research/boot0024.log`, image `shim/out/shim-boot-0024.img` SHA256 `cf3dac86...6964`, 16,510,976 bytes, payload `shim/out/payload-0024.bin` = 0024 kernel + `shim/out/sweet-0021.adt` + RAM disk `research/sweet-init` + rd=md0; ramdisk byte-match `check-0024`)** agree: `Added memory device md0`, `BSD root: md0`, `load_init_program: attempting to load /sbin/launchd`, then data abort in accelerate_entitlement_queries (PC 0x...77d2458, FAR 0x1a0) = NULL AMFI interface. Photo `IMG_20261015_190715.jpg`. RAM disk root is physically verified.
- **0025 (`2518c79`)**: new `bsd/kern/sweet_amfi.c` registers a built-in AMFI interface at EARLY_BOOT/MIDDLE: no entitlements (adjustContextWithoutMonitor succeeds without creating a context, queries KERN_DENIED, copies NULL/KERN_NOT_FOUND, get_xml/transmuted false); WithMonitor KERN_NOT_SUPPORTED; OSEntitlements_query and query_context_to_object panic explicitly (CoreEntitlements closed; no kernel caller); TrustCache version 0 (0015 keys on trust_cache_rt==NULL, img4 absent -> still unavailable); CoreEntitlements table zero (PMAP_CS only). Compiles locally; checker updated (bt27 entries). CI **`38774788048`** running. Next artifacts `xnu/out-0025`, `research/bt29`, `research/run29.log`. Real iOS binaries will need real entitlements later (no OSS CoreEntitlements exists).
- **0021-0024 RAM-disk-root iteration (Claude), QEMU only so far, no new phone boot since 0020.** Each kernel tested with `tools/mkpayload.py KERNEL research/q0021.adt OUT --ramdisk research/sweet-init --cmdline "debug=0xc serial=3 cpus=1 keepsyms=1 -enable_kprintf_spam -noprogress rd=md0"` then `tools/qemu-sweet.py OUT DIR --secs 150 --kernel KERNEL --fail-on-panic` (PATH needs ~/swift/usr/bin for llvm-nm). Fresh ADTs: `research/q0021.adt` (QEMU), `shim/out/sweet-0021.adt` (phone).
  - 0021 CI `38769532000` PASSED, `xnu/out-0021` SHA256 `2b7500a1...962e`, `research/bt25`/`run25.log`. QEMU `research/q0021-rd`: md0 root, then assert `iomediaClass` in IOService::publishHiddenMedia.
  - 0022 (`20ece9c`, publishHiddenMedia without IOMedia class) CI `38770666158` PASSED, `xnu/out-0022` SHA256 `a4d0e787...30c5`, `research/bt26`/`run26.log`. QEMU `research/q0022-rd`: data abort in SHA256_Init (NULL g_crypto_funcs) from vm_kernel_addrhash_internal.
  - 0023 (`c8089d1`, libkern SHA256_Init/Update/Final use built-in ccsha256_ltc_di + ccdigest_init/update on SWEET; also serves code-signing SHA-256; SHA-1/MD5/SHA-384/512 still have NO provider - BearSSL from 0020 could supply them later) CI `38771876423` PASSED, `xnu/out-0023` SHA256 `d763fed7...1003`, `research/bt27`/`run27.log`. QEMU `research/q0023-rd`: **mockfs mounted md0, `load_init_program: attempting to load /sbin/launchd`**, then panic `mockfs_fsnode_vnode failed to create fictitious pages ... rvalue = 5` (mockfs.c:351).
  - 0024 (`3293c80`): mockfs used memdev mi_base (4K page number of a VIRTUAL kernel address for IOKit RAMDisk, truncated to 32 bits) << PAGE_SHIFT as a physical address. Now zero-copy pager mapping only when mi_phys (with 4K units); virtual md uses pagein/blockmap/strategy -> memdev bcopy. memdev's own mdPhys path assumes 4K ppnums (unsafe on 16K arm64), so do NOT switch the RAMDisk to physical. CI **`38773277811`** running. Next artifacts `xnu/out-0024`, `research/bt28`, `research/run28.log`.
  - Sandboxes: bt25/bt26/bt27 contain the next patch's edited files; pristine copies in `research/pre0022`..`pre0024`.
- **PATCH 0021 (Claude): RAM disk root via mockfs -> first userspace program.** Commits `9c37771` (initial; CI `38768500280` FAILED: mockfs_fsnode.c kfree_type(mockfs_fsnode_t) typed-alloc static assert; local xnu-cc stubs `__builtin_xnu_types_compatible` so it can't catch this) and `193772f` (fix), CI **`38769532000`** running: https://github.com/dipa-studio/ios-sweet/actions/runs/38769532000. Next artifacts: `xnu/out-0021`, `research/bt25`, `research/run25.log`.
  - Kernel: `config/MASTER.arm64.sweet` FILESYS_BASE += `mockfs` (XNU's built-in FS: root device is itself a Mach-O, served as /sbin/launchd, plus /dev for devfs). Upstream mockfs bit-rot fixed: kalloc_type/kfree_type used the POINTER typedef mockfs_fsnode_t (nodes were 8 bytes) -> `struct mockfs_fsnode`. `IOService::setRootMedia` asserted IOBlockStorageDriver class exists (IOStorageFamily absent): SWEET-only, a missing class means root=NULL (same as IOSetImageBoot); Apple path keeps assert. All 21 patches apply (`research/check-patch-order.py`); 5 TUs compile locally with -DMOCKFS (`research/mockfs-objs`), imports resolve vs 0020 kernel. Sandbox `research/bt24/xnu` now holds 0021 versions of those 3 files; pristine 0020 copies in `research/pre0021`.
  - Tools: `tools/mkpayload.py --ramdisk IMAGE` appends IMAGE as an extra payload segment right after the kernel, moves kernel_end past it (shim unchanged: ADT+boot_args follow it, image stays below topOfKernelData), and adds ADT `/chosen/memory-map` `RAMDisk`=<phys,size>. Boot with `rd=md0`. Without --ramdisk output is byte-identical to existing 0020 QEMU and phone payloads (verified). `tools/sweet-init.S` + `tools/mkinit.py`: PIC static init (open /dev/console, print PID, heartbeat every 5 s via select, never exits) wrapped into a static arm64 Mach-O (__PAGEZERO, __TEXT@0x100000000, LC_UNIXTHREAD, ad-hoc SHA-256 CodeDirectory v0x20400, 4K pages). Build: `~/swift/usr/bin/clang -target arm64-apple-ios16.0 -c tools/sweet-init.S -o X.o && tools/mkinit.py X.o research/sweet-init` (ld64.lld cannot link static iOS). Signature not verified by a real codesign; the kernel will tell.
  - QEMU with 0020 kernel + RAM disk (`research/q0020-rd.bin`, rd=md0, 150 s `research/q0020-rd150`): `Added memory device md0`, **`BSD root: md0, major 1, minor 0`** (plumbing works), then the setRootMedia assert (now fixed in 0021). NOTE: QEMU needs >60 s to reach IOFindBSDRoot (60 s run showed nothing after stf0; likely RTC/inittodr wait), so use --secs 150.
  - NEXT: download 0021, QEMU 150 s with ramdisk; expect mockfs mount then init exec -> `*** SWEET userspace: init running as PID 1 ***`. Then phone boot with same payload (phone ADT shim/out/sweet-0020.adt pattern + --ramdisk + rd=md0).
- **0020 PHONE RESULT (user transcription of screen, 2026-10-15): KERNEL INIT COMPLETE, WAITING FOR ROOT.** After Skywalk self-tests PASSED, kminit, ifnet_attach lo0/gif0/stf0, screen prints `BSD`, then `Waiting on <dict><key>IOProviderClass</key><string>IOMedia</string><key>Content</key><string>Apple_HFS</string></dict>` and `Failed to write boot-picker-bringup-reason to NVRAM.` No panic. This is IOFindBSDRoot waiting for a root device (none exists); NVRAM warning is expected (no NVRAM driver). QEMU `cpu_idle` snapshot is presumably the same wait (not GDB-confirmed; milestone GDB run was cancelled by user since phone answered it). Draft `research/check-milestones20.gdb` (hbreaks inittodr/vfs_mountroot/IOFindBSDRoot/bsd_utaskbootstrap) left uncommitted/ignored.
- **NEXT MILESTONE: root filesystem -> launchd.** Plan: (1) RAM disk: shim places an image in RAM, ADT /chosen/memory-map `RAMDisk` entry, boot-arg `rd=md0` (XNU md driver). (2) HFS is a separate kext on Apple; build Apple OSS `hfs` (tag paired with macOS 13.5 in distribution-macOS macos-135 release.json) into SWEET like libpthread 0019. APFS is closed. (3) Minimal HFS image with iOS 16 launchd (later: dyld/shared cache; AMFI/code-signing absent will be a later hurdle). User's end goal is full iOS GUI.
- **0020 (AES) VERIFIED + PHONE BOOTED (Claude took over after Codex usage limit).** Actions `38765422261` (`ab9e23f`) PASSED; kernel `xnu/out-0020/kernel.development.sweet` checksum OK; buildtree `research/bt24`, log `research/run24.log`. Actual-kernel AES checks PASS (`research/check-aes20.gdb` / `.log`, 12 extra CBC cases match OpenSSL). 45s QEMU `research/q0020`: no panic, zero unknown glyphs, past old TCP/AES panic -> Skywalk self-tests PASSED -> bsd_autoconf kminit -> ifnet_attach lo0/gif0/stf0; final snapshot PC in `cpu_idle` (idle or waiting; NOT yet diagnosed, could be root-device wait). Image `shim/out/shim-boot-0020.img` 16,461,824 bytes SHA256 `775200cb02d95fc750981516b79d91dcdc96184bbe67a38f9d57c59b4a391828`, ramdisk byte-matches `payload-0020.bin` (`check-0020`). **Phone temporarily booted 2026-10-15 16:10:00 UTC**: one FASTBOOT product sweet, send OKAY0.407s, boot OKAY0.134s, total0.549s, exit0 (`research/boot0020.log`). Awaiting user photo; do not reboot the phone before it. NEXT: read photo; diagnose what QEMU waits on after stf0 (GDB backtrace of threads / longer run). Codex's STOP request below is complete.
- User requests STOP after completing the current0020 AES iteration (Actions/QEMU/phone), then leave a precise committed handoff for another AI. User says FASTBOOT ready again after0019 photo. Do not start a new blocker fix after this iteration.
- Goal: iOS16-generation XNU on Redmi Note10Pro sweet/SM7150. Always commit, use gh/Actions for kernel builds, keep this handoff current. Temporary fastboot boot only; preserve Android/backups. No userland/root filesystem boot yet.
- **Patch0020 update:** initial `e71098d` / Actions `38765012466` superseded by scalar-only compile flags. Added -mgeneral-regs-only to all six provider/BearSSL TUs and corecrypto_aes.c; object disassembly now confirms no SIMD. Updated implementation `ab9e23f`, Actions `38765422261` queued/running: https://github.com/dipa-studio/ios-sweet/actions/runs/38765422261. Do not launch another run. portable BearSSL AES CBC and legacy one-block ECB wired directly into SWEET corecrypto_aes.c. Genuine bitslice implementation, no CPU AES/SIMD requirement, heap or fake global crypto table. Source fetched by `0020-stage-bearssl.sh` from official BearSSL git at immutable `7bea48e5e850ab4cafbe68d3765cdaba13a86d6f`; MIT license retained, downloaded source stays out of git. Kernel limits include adapter only. All128/192/256-bit keys, CBC encrypt/decrypt, copied contexts, in-place/out-of-place; zero block count and size overflow handled, invalid keys clear context. Seven TUs compile to arm64 objects (`research/aes-objs`), imports resolve, all20 patches apply and sources match (`research/patch0020-check.log`). Sandbox `research/bt23/xnu`, originals `research/pre0020`. NEXT: Actions then actual-kernel NIST/random CBC/ECB checks and >=45s QEMU before another phone boot. Next artifacts out-0020 / bt24 / run24.log. 0020 updated CI pending. Local sources/checks match the scalar-only patch.
- **Latest built kernel0019**, implementation `256d3f0`, patches0001-0019. Actions `38763072907` PASSED (4m5s): https://github.com/dipa-studio/ios-sweet/actions/runs/38763072907. Kernel `xnu/out-0019/kernel.development.sweet`, SHA256 `a27df7568f03fb541cf0e8024c0a594fa178a85054fcf9eba29158cbd4c5ecc0`; checksum verified. Log/source `research/run23.log` / `research/bt23` (no nested .git). Seven pthread source/build/header files and staged adaptations byte-match local compile inputs.
- **0019 hardware photo received** `IMG_20261015_175306.jpg`: pthread registration visible, passes mbinit and DLIL checksum/scheduling, same AES fault as QEMU: PC`0xfffffe00079174e0` (`aes_encrypt_key128`), LR`0xfffffe000767c3a4` (`tcp_init`), FAR0x78, x8=0. Disassembly proves NULL g_crypto_funcs->ccaes_cbc_encrypt. Photo processed; no more0019 observation pending. General crypto table remains absent, other hash/mode operations may still fault after0020. DO NOT bypass TCP or install fake crypto. XNU already contains SHA256/HMAC implementations; AES source there is a dispatch wrapper. Full future provider interface libkern/libkern/crypto/register_crypto.h. Apple/corecrypto default README describes evaluation-only licensing, so no external corecrypto was fetched or staged; BearSSL selected for this portable AES integration.
- **0019 pthread FIXED in QEMU and observed beyond its init on phone**: 45s QEMU `research/q0019`, zero unknown glyphs, then AES panic. Actual-kernel API checks PASS `research/check-pthread19.gdb` / `.log`, guest `research/q0019-api`: function/callback table identity, actual provider pthread_init returns, locks/global hash/threadcall/typed zones initialized, thread_selfid via syscall shim + buffer bounds, process hash init/delete via shims restores NULL. Monitor quit prints expected remote-disconnect after PASS. All fixture guests stopped.
- **0019 provider**: genuine Apple libpthread-514.100.2 commit `a6c70ca0e544347a0377babf748f831577ec24f9`, exact paired release with xnu8796.141.3 in distribution-macOS/macos-135/release.json (`research/macos-135-release.json`). 0019 shell stage runs before patches (workflow copies *.sh); three SWEET wrapper TUs use kext BSD header view, vm_fault_external, renamed provider-side pthread_kern/current_uthread; register real function table at EARLY_BOOT SECOND, real pthread_init later. Stager applies bounded address casts, zero user addresses, proper panic format. SWEET opaque ksyn storage enlarged48->56 for trailing kwe_uth, checked with provider static assertion. Local pre-CI TargetConditionals fixture was syntax-only; artifact bt23 carries actual SDK header and CI is authoritative.
- **Phone0019 temporarily booted** 2026-10-15 15:51:36 UTC: exactly one FASTBOOT/product sweet verified; send OKAY0.406s, boot OKAY0.134s, total0.546s, exit0 (`research/boot0019.log`). Image `shim/out/shim-boot-0019.img`, 16,457,728 bytes, SHA256 `19429a57e486b856880df9e27327ed488e0139345311fdb0350974e72103a9a1`. Phone ADT/payload `shim/out/sweet-0019.adt` / `payload-0019.bin` timer19, unpacked ramdisk byte-match (`check-0019`). EntryPA0xb146b488, kernelendPA0xb2000000, boot_argsPA0xb2004000/top0xb2008000. Last user FASTBOOT+USB reply preceded this boot; do not assume phone is still in FASTBOOT.
- **CPU0018 physically verified** by `IMG_20261015_173951 (2).jpg`: boot CPU0 registered, real SGI1 verified, initialization complete -> BSD/MAC/mbinit -> old pthread-table panic. SweetCPU uses legacy IOCPU, ml_processor_register/processor_start/initCPU, real SGI1 clears SIGPdisabled before max CPUs completion; no forced flags/skipped waits. CPU APIs and two-CPU rejection passed (`research/check-cpu18.gdb`, `q0018-api`, `q0018-smp`). Single core; SMP/suspend unsupported. CURRENT SWEET has NO USE_APPLEARMSMP.
- QEMU next run: generate fresh `tools/mkadt.py research/q0020.adt --qemu` (timer27), mkpayload with `debug=0xc serial=3 cpus=1 keepsyms=1 -enable_kprintf_spam -noprogress`, then `tools/qemu-sweet.py PAYLOAD OUT --secs 45 --kernel KERNEL --fail-on-panic`. 12s can miss later panics because IORTC waits30s. Runner snapshot only: panic exit2, blank/incomplete exit3; absence of panic does not mean complete boot. Qualcomm XPU/ABL/panel and phone SMC PSCI require hardware checks.
- Local checker `tools/xnu-cc.py research/run23.log research/bt23 FILTER --per-file`, XNU_CC_OBJDIR for objects. For new BearSSL TUs add XNU_CC_EXTRA with -I bt23/xnu/libkern/crypto/sweet_bearssl/{inc,src}. Patch checker `research/check-patch-order.py` uses temporary upstream index; source fixtures/artifacts ignored under research. GDB mask registers to unsigned64, use function-entry manual-call return traps, discard manipulated guests. No QEMU guest intentionally left running.

## Session log and earlier handoffs (superseded by the active summary above)

### Prior 0019 transition notes (superseded)

- Goal: iOS 16 generation XNU on sweet. Always commit completed work, use gh/Actions for kernel builds, keep this handoff current. Temporary fastboot boot only; preserve Android/backups.
- **0019 build PASSED** Actions `38763072907` (4m5s), implementation `256d3f0`. Kernel `xnu/out-0019/kernel.development.sweet`, SHA256 `a27df7568f03fb541cf0e8024c0a594fa178a85054fcf9eba29158cbd4c5ecc0`; checksum verified. Log/source `research/run23.log` / `research/bt23`; all seven patched files and staged provider adaptations match local compile inputs. Prefer bt23 as the next baseline.
- **0019 pthread FIXED in QEMU**: 45s run `research/q0019` registers provider, passes mbinit, DLIL SUM16 checks and DLIL thread scheduling. Actual-kernel GDB checks `research/check-pthread19.gdb` / `.log` PASS: function/callback table identity, real _pthread_init returns, locks/global hash/cleanup threadcall/typed zones non-NULL, thread_selfid via actual syscall shim with output bounds, process hash init/delete through actual shims restores NULL. Guest stopped after tests; no fixture left running. GDB monitor quit prints expected remote disconnect after PASS.
- **Current next blocker:** QEMU0019 panic data abort FAR0x78 at `aes_encrypt_key128` PC`0xfffffe00079174e0`, called by `tcp_init` LR`0xfffffe000767c3a4`. Disassembly confirms `g_crypto_funcs == NULL`, loading ccaes_cbc_encrypt at+0x78. General crypto registration is still absent; DO NOT bypass TCP or supply fake crypto. Next integrate a genuine compatible crypto implementation/provider (AES first needed here, other digest/mode APIs also used). XNU contains SHA256/HMAC but no AES implementation; its corecrypto_aes.c is a dispatch wrapper. Full crypto table is in libkern/libkern/crypto/register_crypto.h.
- **0019 phone image prepared and verified**, user reports FASTBOOT+USB again; exactly one device/product sweet verified. `shim/out/shim-boot-0019.img`, 16,457,728 bytes, SHA256 `19429a57e486b856880df9e27327ed488e0139345311fdb0350974e72103a9a1`; unpacked ramdisk matches phone payload (`shim/out/check-0019`, `payload-0019.bin`, `sweet-0019.adt`, timer19). EntryPA0xb146b488; kernelendPA0xb2000000; boot_argsPA0xb2004000/top0xb2008000. Usual debug cmdline cpus=1/-noprogress. **Temporarily booted 2026-10-15 15:51:36 UTC**: send OKAY0.406s, boot OKAY0.134s, total0.546s, exit0 (`research/boot0019.log`). User asked for photo after45s. Await the photo; DO NOT reboot again before observation. Bootloader acceptance only; no0019 physical progress observed yet.
- **Hardware photo confirms 0018 progress** (`IMG_20261015_173951 (2).jpg`): real phone prints `SWEET CPU: boot CPU 0 registered, SGI1 verified, initialization complete`, enters BSD/MAC, reaches `mbinit: done`, then the same missing-pthread-function-table panic as QEMU at pthread_shims.c:318. CPU completion/interrupt delivery is now physically observed. The photo was received; no further phone boot performed yet.
- **Patch0019 committed/pushed `256d3f0`; Actions `38763072907` queued/running:** https://github.com/dipa-studio/ios-sweet/actions/runs/38763072907. Do not launch a duplicate. genuine Apple OSS libpthread-514.100.2 provider (immutable commit `a6c70ca0e544347a0377babf748f831577ec24f9`), paired with xnu-8796.141.3 by Apple's `distribution-macOS/macos-135/release.json` (`research/macos-135-release.json`). `0019-stage-libpthread.sh` fetches/stages it before patches; workflow now copies shell scripts too. SWEET-only wrappers compile all three real kernel sources, rename provider-side symbols, use kext header view and vm_fault_external, register the real function table at EARLY_BOOT SECOND. Existing pthread_init then runs the actual provider initialization. No pthread wait/syscall is bypassed. Source staging includes bounded explicit address casts/zero user addresses and panic-format fixes. SWEET kernel opaque ksyn storage enlarged from48 to56 bytes to contain this provider's trailing kwe_uth, with a provider size assertion. Local compile of three provider TUs plus pthread_shims/kern_fork passed; imports resolve and provider exports do not collide with existing kernel symbols. All19 patches apply and changed sources match (`research/patch0019-check.log`). Source sandbox `research/bt22/xnu`, originals `research/pre0019`, objects `research/pthread-objs`. Local TargetConditionals fixture only has target macros for syntax; CI stages the real macOS SDK header and is authoritative. Next Actions artifacts: out-0019 / bt23 / run23.log; run QEMU >=45 seconds. 0019 CI is pending; no 0019 QEMU run yet.
- **Latest kernel implementation `e7d9550`, patches0001-0018; CI `38760004398` PASSED (3m56s)**: https://github.com/dipa-studio/ios-sweet/actions/runs/38760004398. No build is pending. Kernel `xnu/out-0018/kernel.development.sweet`, SHA256 `b3c8d59acc88f93a2c836eb2527a05ed4fbaac7c580a2ea8c3b795137f4aadf1`; checksum verified. Source/log `research/bt22` / `research/run22.log` (baseline for patch0019; no nested .git). New driver/config sources match CI exactly.
- **CPU wait FIXED in QEMU**: SweetCPU uses legacy IOCPU, validates single boot CPU, ml_processor_register -> processor_start -> initCPU real SGI1 -> scheduler/IOKit completion -> ml_set_max_cpus. It does NOT force a flag or skip a wait. CPU APIs passed: Running CPU0, processor_array[0] association, SGI signalling enabled, name, unsupported secondary-start error (`research/check-cpu18.gdb` / `.log`, `research/q0018-api`). Single-core only; SMP and suspend unsupported. Two-CPU topology fails explicitly (`research/q0018-smp`).
- **Next blocker reproduced in 45s QEMU** (`research/q0018-long`, zero unknown glyphs): BSD initialization reaches MAC framework, network mcache and `mbinit: done`, then **`pthread kernel extension not loaded (function table is NULL). @pthread_shims.c:318`**. Do not bypass pthread_init: find/integrate the matching open-source libpthread kernel implementation and register its real function table. A 12s run `research/q0018` looked panic-free before the 30s IORTC wait elapsed; use >=45s or GDB checkpoints for the next iteration. No userland/root filesystem boot yet.
- **Phone 0018 TEMPORARILY BOOTED** 2026-10-15 **15:31:15 UTC**: exactly one FASTBOOT device verified product sweet; send OKAY0.400s, boot OKAY0.134s, total0.539s, exit0. Local log `research/boot0018.log`. This confirms bootloader acceptance only. User was asked for a photo; await it, DO NOT reboot the phone again before their observation. No flashing performed.
- Current hardware image `shim/out/shim-boot-0018.img`, **16,437,248 bytes**, SHA256 **`b7a23595d143a76c72c9fe2cfcc5d77a8f16987b5af1a2703bbffdfa6922908c`**. Phone ADT/payload `shim/out/sweet-0018.adt` / `shim/out/payload-0018.bin` (timer19), unpacked ramdisk exactly matches payload (`shim/out/check-0018`). EntryPA0xb146b488; kernelendPA0xb1ffc000; boot_argsPA0xb2000000/top0xb2004000. Command line `debug=0xc serial=3 cpus=1 keepsyms=1 -enable_kprintf_spam -noprogress`.
- QEMU payload/ADT `research/q0018.bin` / `research/q0018.adt` (timer27). Run `python3 tools/qemu-sweet.py research/q0018.bin research/NEW-OUT --secs 45 --kernel xnu/out-0018/kernel.development.sweet --fail-on-panic`; fresh ADT seed for a new payload. Output fb.png/fb.txt/regs.txt/qemu.log/result.json. Visible panic exit2; blank/incomplete decode exit3; no_panic_observed is snapshot-only, not successful boot. -noprogress prevents the graphical indicator corrupting console text. Qualcomm XPU/bootloader/panel and SMC PSCI still need physical validation.
- Patches0014-0017 fixed PRNG registration/direct SHA256, explicit unavailable trust-cache service with rejected loads/no matches, built-in SweetPlatformExpert, and timer PPI from ADT (phone19/default19, QEMU27). All their checks/artifacts are preserved in the history below. CURRENT SWEET has NO USE_APPLEARMSMP; do not assume gCPUIC/gAIC/gPMGR AppleARMSMP globals exist.
- Local single-file checker: tools/xnu-cc.py research/run22.log research/bt22 FILTER --per-file, output via XNU_CC_OBJDIR. Patch checker `research/check-patch-order.py` applies all18 via temporary index, matches sandbox sources. Sandbox for0018 `research/bt21/xnu`, originals `research/pre0018`, objects `research/cpu-objs`. First compiler issues were missing machine/atomic.h and nonexistent getNameSymbol; fixed and both TUs compiled successfully before CI. Fixtures/artifacts under research are local-only/ignored.
- GDB: mask int(register)&((1<<64)-1) for unsigned kernel pointers; use function-entry manual-call return traps, discard manipulated guests. No QEMU fixture is intentionally left running.

### Earlier active handoff snapshot (superseded)


- **0018 milestone:** Actions `38760004398` PASSED (3m56s), checksums passed, new CPU/build files byte-match CI tree. Kernel `xnu/out-0018/kernel.development.sweet`, SHA256 `b3c8d59acc88f93a2c836eb2527a05ed4fbaac7c580a2ea8c3b795137f4aadf1`; log/tree `research/run22.log` / `research/bt22`. QEMU `research/q0018` 12s: boot CPU registered, SGI1 verified, CPU initialization complete, **BSD initialization entered** (copyright, MAC framework, buffer headers), no panic/zero unknown glyphs. Direct CPU API checks PASS (`research/check-cpu18.gdb`, `.log`, `research/q0018-api`): CPU0 Running, processor matches processor_array[0], real SGI enabled, CPU name correct, secondary-start returns KERN_NOT_SUPPORTED. Two-CPU ADT correctly panics before registration (`research/q0018-smp`). Longer 45s run `research/q0018-long` still running; next BSD wait/fault not yet identified.
- **Prepared 0018 phone image:** `shim/out/shim-boot-0018.img`, 16,437,248 bytes, SHA256 `b7a23595d143a76c72c9fe2cfcc5d77a8f16987b5af1a2703bbffdfa6922908c`. Phone ADT/payload `shim/out/sweet-0018.adt` / `shim/out/payload-0018.bin`, usual debug args with cpus=1 and -noprogress. Unpacked ramdisk byte-compared (`shim/out/check-0018`). Entry PA remains 0xb146b488; kernel end PA 0xb1ffc000, boot_args 0xb2000000/top0xb2004000. User reports FASTBOOT+USB ready; read-only check found exactly one product sweet. NEXT: temporary fastboot boot of this verified image, record send/boot results, then await hardware photo without rebooting again.
- Patch 0018 committed/pushed **`e7d9550`**; Actions **`38760004398`** queued/running: https://github.com/dipa-studio/ios-sweet/actions/runs/38760004398. Do not launch a duplicate run.
- Active continuation: patch **0018** implemented in `iokit/Kernel/arm/SweetCPU.cpp` + arm64 source list + exact qcom,kryo470 personality. Keeps legacy IOCPU, accepts ONLY the single boot CPU, fills ml_processor_info from parsed topology with CPU object as cpu_id, calls ml_processor_register and processor_start. initCPU sends SGI1 via ICC_SGI1R_EL1 and waits (1-second deadline) for real cpu_signal_handler to clear SIGPdisabled. Only after successful startup calls ml_cpu_init_completed/cpusRunning and publishes completion/max CPUs. Secondary startup/suspend are explicitly unsupported. Local C++ compile passed for both TUs (`research/cpu-objs`), all imports resolve, object contains dsb ishst / ICC_SGI1R / isb; all18 patches apply in order and match sources. Sandbox `research/bt21/xnu`, originals `research/pre0018`; next CI artifacts should use `xnu/out-0018`, `research/bt22`, `research/run22.log`. User has the phone available; first run QEMU, then prepare/temporarily boot useful hardware progress.
- Goal: iOS 16 generation XNU on Redmi Note 10 Pro / sweet. User wants persistent progress, commits, kernel builds via `gh` Actions, and this handoff kept current across agent switches. Temporary `fastboot boot` only; preserve Android and backups.
- Latest kernel implementation: **`aa3f991`**, patches **0001-0017**. All four new Actions builds PASSED: 0014 `38748543058` (4m0s), 0015 `38749549779` (4m3s), 0016 `38750733996` (4m3s), 0017 **`38751507437` (4m7s)**. Latest: https://github.com/dipa-studio/ios-sweet/actions/runs/38751507437. No build is pending.
- **Current blocker: CPU initialization has no SWEET CPU driver.** QEMU registers SweetPlatformExpert, then kernel_bootstrap_thread waits in **kperf_init_early -> ml_wait_max_cpus**. Confirmed via actual-kernel GDB call stack (`research/locate-cpu-wait2.log` / `.symbols`) and normal-run `max_cpus_initialized == 2` (MAX_CPUS_WAIT). Do not force the flag or remove the wait. Next implement real CPU registration and completion using XNU's CPU/processor interfaces. CURRENT SWEET uses legacy IOCPU (`USE_APPLEARMSMP` is absent); enabling AppleARMSMP is a separate architectural change requiring GIC/PMGR services. No userland/root filesystem boot yet.
- Fixed this session: PC=0 unregistered PRNG callback (0014, built-in HMAC-SHA256 provider + direct entropy/write_random hashing); absent Image4/AMFI trust-cache service (0015, unavailable runtime, loads rejected and queries no-match); missing platform driver (0016, SweetPlatformExpert exact personality); incorrect QEMU timer IRQ (0017, validated ADT PPI property, phone default19/QEMU27).
- **Latest kernel** `xnu/out-0017/kernel.development.sweet`, SHA256 `055a80190ab998b4df9203f1102072dcc78faad1779a537a514e522b682b582f`. Buildtree/log **`research/bt21` / `research/run21.log`**; all nine changed C/C++/header/config files byte-match local checked sources. Checksums passed. Entry PA `0xb146b488`, kernel end PA `0xb1ff4000`. Preferred baseline for patch 0018: `research/bt21/xnu` (no nested .git).
- **QEMU verified**: `research/q0017-noprogress` ran **30 seconds**, no visible panic, **zero unknown glyphs**, IRQ exceptions returned normally (4 IRQs, tickless idle). It still waits for CPU completion, so this is NOT a completed boot. Earlier 15s run `research/q0017` captured 122 IRQs, timer value27, GICR_ISENABLER0 `0x08000002`, and CPU WAIT; graphical progress overlay corrupted 13 glyphs. Add **`-noprogress`** to keep the console readable. New runner classifies incomplete/blank decoding explicitly (exit3 with --fail-on-panic), visible panic exits2. Snapshot-only; use regs/GDB to diagnose stalls.
- Current QEMU payload/ADT: **`research/q0017-noprogress.bin` / `research/q0017.adt`**. Run: `python3 tools/qemu-sweet.py research/q0017-noprogress.bin research/NEW-OUT --secs 30 --kernel xnu/out-0017/kernel.development.sweet --fail-on-panic`. Generate fresh seed with mkadt for a new payload. QEMU virt models generic ARM execution, not Qualcomm XPU/bootloader/panel or the phone's SMC PSCI conduit.
- **Prepared phone image**: **`shim/out/shim-boot-0017.img`**, 16,416,768 bytes, SHA256 `51ff7fe30b4a6668c3452ffe1da922c5ac30cb8de60625c2a652587ecbd0ec92`. Phone ADT/payload `shim/out/sweet-0017.adt` / `shim/out/payload-0017.bin` (timer19). Unpacked ramdisk exactly matches payload (`shim/out/check-0017`). Command line **`debug=0xc serial=3 cpus=1 keepsyms=1 -enable_kprintf_spam -noprogress`**. NOT sent to phone this session: known CPU-driver wait should be addressed in QEMU first. Last actual phone boot remains 0013; user's latest photo `IMG_20261015_160033.jpg` confirmed the old PRNG PC=0 panic.
- Direct QEMU/GDB API checks: PRNG 600-byte chunking, buffer bounds, changing output, zero-length reads/writes, user reseed, contended refresh, generator1 init/output PASS again on latest0017 (`research/check-prng17.gdb` / `.log`, guest `research/q0017-api`). Trust-cache unavailable-service/argument/output cases PASS on0015 (`research/check-trustcache.gdb` / `.log`). Platform registration + target/product normal/truncated/zero/null/bounds PASS on0016 (`research/check-platform.gdb`, `research/check-platform3.log`). Different platform ID correctly retains IOPanicPlatform fallback (`research/q0016-negative`). Timer PPI32 and size2 correctly panic (`research/q0017-badppi`, `research/q0017-badsize`); omitted property selects19 (`research/q0017-default`). These are API/bring-up checks, not crypto certification or SMP scheduling validation.
- Local checker **`research/check-patch-order.py`** verifies all17 patches and changed source equality using a temporary upstream git index. Fixtures/logs/artifacts under research are local-only and ignored. For GDB unsigned kernel pointers, mask `int(register_value) & ((1<<64)-1)`; x30/x29 may be rendered signed. Stop at a function entry for manual-call return traps, and discard each manipulated guest after API tests. All fixture QEMU guests have been stopped.


- User wants persistent progress toward iOS 16, commits for completed changes, builds through `gh` / GitHub Actions.
- Keep this file current at every milestone so another agent can resume immediately, including when usage limits interrupt a session.
- Patch 0017 committed/pushed `aa3f991`, Actions `38751507437` running: https://github.com/dipa-studio/ios-sweet/actions/runs/38751507437. Next artifacts: xnu/out-0017, research/bt21, research/run21.log. Do not duplicate.
- Patch 0016 kernel downloaded/checksum verified: SHA256 `d06336c54baa06e0df6561a8bd7df98a9b9f7502c9381c62d1a44c045cd1ce46`, `xnu/out-0016/kernel.development.sweet`; buildtree/log `research/bt20` / `research/run20.log`. QEMU `research/q0016` (10s) prints platform expert registered, zero unknown glyphs, no panic observed BUT stalls (timer mapping still wrong until 0017). Direct actual-kernel GDB tests passed for registered instance and target/product names, including maxLength=1/0 and NULL, sentinels intact (`research/check-platform.gdb`, `research/check-platform3.log`, `research/q0016-api3`). First two fixture attempts used premature/wrong return breakpoints; discarded, corrected fixture uses start-return observation then a function-entry return trap. No phone boot yet.
- Patch 0016 CI `38750733996` PASSED (4m3s); artifacts not yet downloaded/booted. Patch 0017 prepared to fix QEMU timer fidelity BEFORE interpreting future no-panic/stall runs: actual `qemu-system-aarch64 -M virt,gic-version=3,dumpdtb=research/qemu-virt.dtb ...` timer property has virtual PPI 11 => INTID 27, while phone uses INTID 19. Kernel formerly hardcoded 19. New optional /arm-io/gic virtual-timer-intid property selects the PPI (validate exact u32 and 16..31); missing property retains phone default 19. One RO-late global drives GIC enable and sleh_irq dispatch. tools/mkadt.py emits phone19/QEMU27. Both C TUs compile (`research/timer-objs`), ADT serialize/parse checks confirm values/addresses, all 17 patches apply and match. Sandbox `research/bt19/xnu`, originals `research/pre0017`; initial local sleh compile failed due read-only exported header not updated, fixed export and BOTH recompiled successfully. CI exports normally.
- Architecture correction for next agent: CURRENT SWEET board_config does NOT define USE_APPLEARMSMP; it compiles the legacy IOCPU path, not cpu_boot_thread/IOPMGR AppleARMSMP. Existing roadmap mentions AppleARMSMP as a future approach. Do not look for gCPUIC/gAIC/gPMGR globals in the current kernel: they are absent. Determine the actual CPU-init wait after platform registration before choosing the next driver architecture.
- Patch 0016 committed/pushed as `0dcdf5c`; Actions `38750733996` running: https://github.com/dipa-studio/ios-sweet/actions/runs/38750733996. Next artifacts: `xnu/out-0016`, `research/bt20`, `research/run20.log`.
- Patch 0016 implemented: new `iokit/Kernel/arm/SweetPlatformExpert.cpp`, arm64 source list, built-in personality in KernelConfigTables.cpp guarded by ARM64_BOARD_CONFIG_SWEET. Matches only xiaomi,sweet at score 10000, keeps IOPanicPlatform fallback for other hardware. Uses IODTPlatformExpert base initialization/power domain and createNubs CPU logical-ID annotation; overrides top-level publishing because base requires nonexistent Apple NVRAM /options. Publishes real CPU/top-level nodes, provides bounded target/product names, and registers the platform service. GIC/PMGR and arm-io child-bus drivers remain separate work. Both C++ TUs compile (`research/platform-objs`), all imports resolve against 0015/own objects, all 16 patches apply and sources match. Sandbox `research/bt19/xnu`; originals `research/pre0016`. NEXT: full Actions/QEMU; inspect CPU boot waits after the platform registers, do not equate absence of panic with successful boot.
- Patch 0015 CI `38749549779` PASSED (4m3s), checksum verified. Kernel `xnu/out-0015/kernel.development.sweet`, SHA256 `ca1b424a596c7058550ad1659080a333e7643270f019656401d80bf2b876645f`; buildtree/log `research/bt19` / `research/run19.log`. QEMU `research/q0015` (10s, zero unknown glyphs) passes trust-cache handling and machine lockdown, then panics `Unable to find driver for this platform: "xiaomi,sweet" @IOPlatformExpert.cpp:2319` (IOPanicPlatform fallback). Next concrete work: add a built-in SWEET IODTPlatformExpert personality/class; keep the fallback for mismatched platforms. No phone boot yet.
- Direct trust-cache API checks PASSED in the actual 0015 kernel under QEMU/GDB (`research/check-trustcache.gdb`, `research/check-trustcache.log`, `research/q0015-api`): runtime pointers NULL, hash/UUID queries return NOT_FOUND, typed/untyped/legacy loads return NOT_SUPPORTED, capabilities outputs zero and bounds preserved, invalid-argument cases still reject. Second PRNG check also verifies contended refresh returns immediately (`research/check-prng2.log`, `research/q0014-api2`).
- Patch 0015 committed/pushed `8f851d4`, Actions run `38749549779` running: https://github.com/dipa-studio/ios-sweet/actions/runs/38749549779. Do not duplicate.
- Direct PRNG API checks passed in the REAL 0014 kernel under QEMU/GDB, stopped before trust-cache init (`research/check-prng.gdb`, log `research/check-prng.log`, guest `research/q0014-api`). Invoked read_random for 600 bytes (chunking and buffer sentinel intact), repeated output differed, zero-length read/write succeeded, write_random(64-byte input) succeeded, secondary generator 1 initialized and generated distinct output. QEMU log has no exceptions during these checks; guest was discarded after the tests. This tests API behavior, not a cryptographic certification or SMP scheduling.
- Patch 0015 implemented in `bsd/kern/kern_trustcache.c`: SWEET with missing Image4/AMFI marks both runtime pointers NULL and logs service unavailability. Existing static loader handles NULL. Public load APIs return KERN_NOT_SUPPORTED; hash/UUID queries return KERN_NOT_FOUND; capabilities outputs are zero with KERN_NOT_SUPPORTED. Invalid-input checks remain, and Apple paths/available-provider initialization retain existing behavior. No trust is granted. Local arm64 compile passed (`research/trustcache-objs`), all 15 patches apply and sources match. Sandbox `research/bt18/xnu`, baseline `research/pre0015`. Next: Actions/QEMU and direct unavailable-service API checks using GDB.
- Patch 0014 CI `38748543058` PASSED (4m0s), artifact checksum passed. Kernel `xnu/out-0014/kernel.development.sweet`, SHA256 `741de20c851755d333759d7e668346f3edb4f325efac4cc7c142d80d1f5ff75c`; buildtree/log `research/bt18` / `research/run18.log`. QEMU run `research/q0014` (10s, zero unknown glyphs) prints `SWEET PRNG: HMAC-SHA256 registered`, passes commpage initialization, loads vnguard policy, THEN panics `image4 interface not available @kern_trustcache.c:253`. PC=0 fault FIXED IN QEMU. No new phone boot performed.
- Next work: SWEET currently has neither AppleImage4 nor AMFI. `trust_cache_runtime_init` unconditionally requires both; unlike BCM2837, SWEET enters this startup path. Investigate an explicitly unavailable trust-cache runtime with rejected loads/no query matches while providers are absent; preserve all Apple-platform checks. Merely skipping the startup call would leave later AMFI/IMG4 dereferences unsafe. Existing load_static_trust_cache already handles trust_cache_rt == NULL.
- QEMU runner now supports `--kernel MATCHING_KERNEL --fail-on-panic`: runtime font extraction from the payload produces exact `fb.txt`, plus `result.json`; a visible panic returns 2. Baseline 0013 re-run `research/q0013-text` detects the same NULL callback panic with zero unknown glyphs. Synthetic glyph roundtrip (including literal `?`) and invalid-VA rejection passed. Screen rows remain circular, not a full log; `no_panic_observed` does not prove successful boot. README has the invocation.
- Patch 0014 committed/pushed as `be61f99`; Actions run `38748543058` is running: https://github.com/dipa-studio/ios-sweet/actions/runs/38748543058. Do not start a duplicate build.
- 2026-10-15 active: hardware photo `IMG_20261015_160033.jpg` confirms the same PC=0 instruction-fetch abort as QEMU (LR `0xfffffe0007443fe4` = read_random). Independently reproduced with kernel 0013 in `research/q0013` (8-second run); prior allocator fix works. Latest tooling commit reviewed: `8d66d2d`.
- Patch 0014 implemented: registers a built-in HMAC-SHA256 DRBG provider at EARLY_BOOT/FIRST, before commpage creation. A shared mutex serializes output/reseed across CPUs (correctness first; no per-CPU scaling yet), initgen validates CPU identities, refresh uses try-lock and the existing entropy filter/health tests. SWEET entropy accumulation and write_random now use the built-in SHA256 directly; no incomplete g_crypto_funcs table is registered. The existing bootloader-seed requirement remains enforced.
- Local validation: both PRNG translation units compile to arm64 objects in `research/prng-objs`; no SHA256 wrapper imports remain. All 14 patches apply in CI order and resulting PRNG sources match local inputs. Sandbox `research/bt17/xnu`, originals `research/pre0014`, checker `research/check-patch-order.py`. NEXT: Actions kernel build, download to `xnu/out-0014`, run the QEMU payload before requesting another phone boot. Baseline QEMU ADT/payload are `research/q0013.adt` / `research/q0013.bin`.
- 2026-10-15 08:15 QEMU EMULATION WORKS (`tools/qemu-sweet.py`, see "QEMU emulation" below). Patch 0013 VERIFIED in QEMU: boot passes kmem_crypto_init and ulock_initialize. NEXT BLOCKER (reproduced in QEMU, expected on hardware too): `pmap_create_commpages -> random() -> RandomULong -> read_random -> prng_funcs.refresh == NULL` (instruction fetch abort at pc 0, lr read_random+0x34). Nobody calls `register_and_init_prng` (closed corecrypto kext does it on Apple). Fix = patch 0014: SWEET-registered cckprng_funcs provider (osfmk/prng/prng_random.c); note random_cpu_init also panics while !prng_ready. The 07:26 hardware boot of 0013 will most likely show this same panic.
- Previous hardware boot: patch 0013 (`a3a46e2`) CI `38686345689` PASSED (3m44s), image `shim/out/shim-boot-0013.img` was temporarily booted on 2026-10-15 at 05:26 UTC: send OKAY (0.407s), boot OKAY (0.134s), total 0.546s. Superseded by the hardware/QEMU PC=0 observation and patch 0014 work above.
- Latest kernel implementation commit: `8f851d4`. Latest successful kernel CI: `38749549779` (patch 0015), https://github.com/dipa-studio/ios-sweet/actions/runs/38749549779.
- CURRENT image: `shim/out/shim-boot-0013.img`, 16,412,672 bytes, SHA256 `110d1c46aee4b60253db24b6535e9781c4cf0fd25ca2a70e9016cf81378cea25`. Kernel `xnu/out-0013/kernel.development.sweet`, SHA256 `f0b1d375995316c550ce7014ff234d8271e9b9ac2857795ceff41b76ba2cd740`, plain arm64. CI log confirms 0013 applied; checksums passed. Entry PA `0xb146b488`, kernel end PA `0xb1ff4000`.
- Current log/buildtree: `research/run17.log`, `research/bt17` (extracted, no nested .git; preferred baseline for patch 0014). Payload/ADT: `shim/out/payload-0013.bin`, `shim/out/sweet-0013.adt` (includes /defaults). Unpacked ramdisk byte-compared with payload in `shim/out/check-0013`.
- Patch-0012 original image: `shim/out/shim-boot-0012.img`, 16,412,672 bytes, SHA256 `cf4b8ec4a65a51888d71c17d09cd0831d6b761b90e2531fdb8e575c32f4fd24a`. Kernel `xnu/out-0012/kernel.development.sweet`, SHA256 `69b78f49f6459cc63a0af44e7cf73c1779ef72130ef72b12ae86c88183ffc742`; checksums passed and sweet_early_relocate symbol present. Entry PA remains `0xb146b488`, kernel end PA `0xb1ff4000`.
- Patch-0012 log/tree: `research/run16.log`, `research/bt16` (extracted, no nested .git; preferred baseline for next patch). CI log confirms 0012 applied. Payload `shim/out/payload-0012.bin`, ADT `shim/out/sweet-0012.adt`; packed ramdisk byte-compared with payload in `shim/out/check-0012`.
- Active payload command line: `debug=0xc serial=3 cpus=1 keepsyms=1 -enable_kprintf_spam`.
- Latest observed photo: `/home/dipa/Downloads/IMG_20261015_071346.jpg` (local only). Stages 9 (kernel framebuffer VA), 10 (TTBR0 off/TLB flush), 11 (physmap table pointers) and 12 (calling pmap_bootstrap) all visible. Persistent diagnostics are VERIFIED ON HARDWARE.
- pmap.c:1987 is the assert after SecureDTLookupEntry(NULL, "/defaults", &entry). The pmap-max-asids property itself is optional; an empty /defaults uses XNU's MAX_ASIDS. Do not bypass the assertion or guess an ASID limit.
- Previous payload-only fix image: `shim/out/shim-boot-0012-defaults.img`, SHA256 `3ff61a268853c6ea7cbf284833f1346a1d791980ca366b6e1a215a86e040512b` (16,412,672 bytes). Same kernel/CI as 0012; ADT 2516 bytes (`shim/out/sweet-0012-defaults.adt`), root /defaults present with no ASID override. Payload `shim/out/payload-0012-defaults.bin`; unpacked ramdisk exactly matches payload (`shim/out/check-0012-defaults`). This boot reached the allocator crypto NULL-pointer fault below.
- Latest hardware photo: `/home/dipa/Downloads/IMG_20261015_071608.jpg` (local only). Normal serial framebuffer console works. VM bootstrap/zone initialization, logging, scheduler, IPC, KDP and ulock_initialize print before the kmem_crypto_init data abort. gPanicBase warnings are expected because PLATFORM_PANIC_LOG_DISABLED is configured, and are not the faulting call.
- Faulting instruction: `ldr x0, [x8, #0x150]` in crypto_random_kmem_ctx_size; x8 = NULL g_crypto_funcs. Source: libkern/crypto/corecrypto_rand.c and osfmk/vm/vm_kern.c:2448. rand.h explicitly permits NON-cryptographic kmem RNGs, but requires no locking in generation and context size <=256. Do not substitute read_random here: the global PRNG provider is also unregistered and kmem generation must remain lock-free. early_random may seed contexts during single-CPU bootstrap; it uses the built-in HMAC-SHA256 DRBG with the host-generated ADT seed.
- Patch 0013 keeps the replacement entirely private to vm_kern.c: SplitMix64 state is 8 bytes per CPU/sizeclass, initialized using early_random. Uniform selection uses rejection sampling to avoid modulo bias. Other platforms retain the original corecrypto calls; SWEET's generic crypto APIs/registration remain untouched. Reference: https://prng.di.unimi.it/splitmix64.c (Sebastiano Vigna, public domain).
- Validation: vm_kern.c compiles to arm64 (`research/kmem-rng-objs`, using `research/run16.log` + `research/bt16`). Undefined symbols include early_random and NO crypto_random_* references. All 13 patches apply in CI order and match the checked source. Original saved as `research/vm_kern.pre0013.c`.
- RNG host checks: extracted actual new helper in `research/kmem-rng-check.c`; 16,384 outputs match the author's downloaded reference (`research/splitmix64-reference.c`), 147,456 bounded outputs satisfy their limits (including 1 and UINT64_MAX), and a forced rejection advances correctly. Full kernel crypto services and the registered kernel PRNG provider remain future work; this patch only supplies the allocator RNG contract.
- Patch-0011 artifacts: kernel `xnu/out-0011/kernel.development.sweet`, log `research/run15.log`, extracted buildtree `research/bt15` (no nested .git). CI log confirms patch 0011 applied; artifact checksums passed. Kernel is plain arm64, entry VA `0xfffffe000746b488` -> PA `0xb146b488`, kernel end PA still `0xb1ff4000`.
- Patch-0011 image: 16,412,672 bytes, SHA256 `29ad5cbfc752473de4af2c471a24a8b34f92da4bff5afec65c614b90cd3ad53a`. Kernel SHA256 `8ac3a956894b09f7bd0d890de8c5de38c65513287feb1e1bcd12db8ca772ee5c`. Payload/ADT in `shim/out/payload-0011.bin`, `shim/out/sweet-0011.adt`. Header unpacked/checked in `shim/out/check-0011`.
- First patch-0011 attempt timed out waiting for FASTBOOT; superseded by the successful send/boot recorded above. Do not repeat the boot before the user reports the current screen.
- Patch-0011 photo: `/home/dipa/Downloads/IMG_20261015_070218.jpg` (local only). Visible stages 1-8 and old red shim text; entry PA B146B488, boot args PA B1FF8000 / top B1FFC000. No evidence yet locating execution after stage 8.
- Patch-0012 sandbox: `research/bt15/xnu` (NO nested .git). Proposed permanent debug VA: VM_MIN_KERNEL_ADDRESS + ARM_TT_L2_SIZE, in the reserved gap below gVirtBase and above low globals; map the same PA framebuffer as Normal-NC in the final TTBR1 before arm_vm_physmap_init changes phystokv(). Keep the early panic sink until normal kprintf startup.
- Patch 0012 validation: all 4 changed C translation units compiled to arm64 objects in `research/post-ttbr0-objs`; internal header export added to osfmk/arm64/Makefile and recreated locally in EXPORT_HDRS for pe_serial.c. All 12 patches apply in CI order and match all 6 edited files. Baselines are saved under `research/pre0012/`.
- Actual mapping-helper host model (`research/early-map-check.c`, barrier stubbed only for host compilation) confirms: VA `0xfffffe0002000000`, L1 index 2016, L2 index 1; descriptor `0x006000009c000605` = framebuffer PA, Normal-NC, outer-shareable, EL1 RW, PXN+UXN. All other L2 entries preserved. The gap is excluded by ARM_LARGE_MEMORY's pmap_virtual_region(0).
- Next boot command line MUST add `-enable_kprintf_spam`: DEVELOPMENT disables kprintf_output by default even when DB_KPRT is set (`pexpert/arm/pe_kprintf.c`). Planned command line: `debug=0xc serial=3 cpus=1 keepsyms=1 -enable_kprintf_spam`.

### Patch 0012 screen legend (after original stages 1-8)
- 9: kernel framebuffer VA live; 10: TTBR0 off / TLB flushed; 11: physmap pointers rebound.
- 12: calling pmap_bootstrap; 13: pmap_bootstrap returned; 14: early I/O page tables ready; 15: arm_vm_init returned.
- 16: calling serial_init; 17: fbcon config read / mapping; 18: fbcon mapping returned; 19: serial_init returned; 20: kprintf startup complete.
- Normal serial initialization clears the screen, so earlier stages may disappear before 19. If serial exists, early console disables after 20; otherwise early panic output stays enabled.
- Local source sandbox: `research/bt13/xnu` (git baseline `623b060`, patches 0001-0008 already in baseline; uncommitted export edits correspond to patch 0009). Preserve those edits when producing patch 0010.
- Previous compile log/tree: `research/run13.log`, `research/bt13`; previous kernel: `xnu/out/kernel.development.sweet`. New successful log/tree: `research/run14.log`, `research/bt14`; new kernel: `xnu/out-0010/kernel.development.sweet`.
- Current device access: patch-0012 image was temporarily started from FASTBOOT; no adb connection is expected. Never flash partitions for bring-up; use `fastboot boot` with the shim image.
- Patch `0010` lives in `xnu/patches/0010-sweet-early-framebuffer-debug.patch`. Its exact compiled sources are under `research/bt13/xnu`; generated objects are in `research/early-objs`.
- Local checks passed: all 5 changed/new translation units compiled to arm64 Mach-O objects; new console only imports `_doprnt` and `iso_font` (both exist in the previous kernel). All 10 patches applied to a temporary upstream git index in CI order, and all 7 resulting changed source files matched the local compile inputs.
- Reproduce changed-file compilation: `XNU_CC_OBJDIR="$PWD/research/early-objs" python3 tools/xnu-cc.py research/run13.log research/bt13 arm_init.c arm_vm_init.c kern/debug.c arm64/start.s osfmk/arm64/sweet_early.c --per-file` (create the output directory first). The helper now accepts explicit new source paths absent from the old artifact's Makefiles and rejects empty selections.
- Device command result: `adb reboot bootloader`, then `timeout 30s fastboot boot shim/out/shim-boot-0010.img`: send OKAY (16028 KB), boot OKAY, total 0.541s. This confirms bootloader acceptance only, not XNU progress.
- The successful boot above was on 2026-10-14. On 2026-10-15, `timeout 45s fastboot boot ...` timed out waiting for a device; no image was sent. Boot image SHA256 rechecked and unchanged. No new build is needed to repeat the trial.
- Earlier retry: `timeout 90s fastboot boot shim/out/shim-boot-0010.img` timed out (exit 124). This is superseded by the successful 2026-10-15 repeat boot recorded above; do not repeat it until the user reports the screen.
- User observation confirms MMU-on C entry, platform expert, CPU topology/bootstrap, startup bootstrap and cpu_init all complete. Failure is within arm_vm_physmap_init (non-XNU_MONITOR branch), before stage 8 / TTBR0 teardown. Old red shim text remains behind the early console; this is expected because only written rows are cleared.
- New edit/compile sandbox is `research/bt14/xnu` (extracted artifact, NO nested .git; `git diff` there would act on the parent project). Use a saved baseline file / generated unified diff, or explicitly initialize a local baseline before editing. `research/bt13/xnu` does have its own baseline git repo.
- Exact user-reported panic: `arm_vm_init.c:1606 Assertion failed: (temp_ptov_table[ptov_index - 1].va + temp_ptov_table[ptov_index - 1].len) <= physmap_end`.
- Root cause: MacOSX build sets `ARM_LARGE_MEMORY=1`; `XNU_MONITOR` is off. Block alignment in arm_vm_physmap_slide can add gaps, but the non-PPL large-memory physmap_end omitted the padding already present in the small-memory branch. Patch 0011 reserves PTOV_TABLE_SIZE*ARM_TT_TWIG_SIZE (8*32MB) in both the aperture bound and its L1 allocation; monitor/PPL builds retain zero padding. The assertion is preserved.
- Validation: `arm_vm_init.c` compiled to an arm64 object using `research/run14.log` + `research/bt14` (object in `research/physmap-objs`). All 11 patches apply in CI order and produce exactly that source. Host harness `research/physmap-check.c` extracts the real XNU slide function with page-table-write stubs: all 65,536 page-aligned slides within 1GB checked against the current kernel memory layout; old bound fails 65,504 cases, padded bound fails zero; worst overrun 0x1ffc000 bytes. Baseline source saved as `research/arm_vm_init.pre0011.c`.
- CI: https://github.com/dipa-studio/ios-sweet/actions/runs/38638702083 (success; artifacts and full log downloaded).
- New image: `shim/out/shim-boot-0010.img` (16,412,672 bytes, SHA256 `ed2c270e0081bad5ff517be415f9bfe8805463aea7866732203fa97ac737e64e`). Previous image preserved as `shim/out/shim-boot-pre0010.img`.
- New kernel SHA256: `3ee05270cc291c49589a101678f904b1b69cb2f2575e05398bce8a4e052f409a`. Artifact checksums passed; arm64 (not arm64e), early-console symbols present. Payload entry VA `0xfffffe000746a488` -> PA `0xb146a488`; kernel end PA `0xb1ff4000`. Command line remains `debug=0xc serial=3 cpus=1 keepsyms=1`.

### Patch 0010 screen legend
- Bottom-left white 64x32 tile: assembly entered `start_first_cpu`, before page tables/MMU.
- Text `SWEET EARLY 1`: entered `arm_init` with MMU on; 2: platform expert done; 3: CPU topology done; 4: CPU bootstrap done; 5: startup bootstrap done; 6: CPU init done; 7: entering `arm_vm_init`; 8: leaving bootstrap TTBR0.
- `SWEET EARLY PANIC:` prints a copy of panic arguments before normal panic handling needs per-CPU/thread state.
- In patches 0010/0011 the console disabled before TTBR0 invalidation; patch 0012 replaces that with a persistent kernel VA alias and diagnostics through normal serial/kprintf startup (see its legend above).
- Screen contents require a physical observation from the user: adb cannot capture a framebuffer after Android has been replaced by a bare-metal kernel.

## QEMU emulation (2026-10-15)
- `tools/mkadt.py OUT.adt --qemu` = same ADT with QEMU virt GICD 0x08000000 / GICR 0x080a0000 / CNTFRQ 62.5 MHz.
- `tools/qemu-sweet.py PAYLOAD OUTDIR [--secs N] [--hmp "x /8gx ADDR"] [--gdb]`: host-side copy of shim/loader.c
  (segments + ADT + boot_args at their PAs, 6-instruction stub sets x0 and jumps), `-M virt,gic-version=3 -cpu cortex-a76`
  (same ID_AA64MMFR0 as Kryo 470), 4G RAM so 0x9c000000 fb and 0xb0000000 kernel are plain RAM.
  Outputs `fb.png` (the screen), `regs.txt`, `qemu.log` (exceptions with ESR/FAR/ELR). `--gdb` halts with a stub on :1234
  (system `gdb` + `set architecture aarch64`, `hbreak *VA` works with the MMU on).
- Not emulated: Qualcomm XPUs, ABL, real panel, PSCI conduit (QEMU virt uses hvc). Hardware still decides those.
- Example: `python3 tools/mkadt.py /tmp/q.adt --qemu && python3 tools/mkpayload.py xnu/out-0013/kernel.development.sweet /tmp/q.adt /tmp/pq.bin --cmdline 'debug=0xc serial=3 cpus=1 keepsyms=1 -enable_kprintf_spam' && python3 tools/qemu-sweet.py /tmp/pq.bin /tmp/q`

## Layout
- `backup/`  partition dumps + full sdb..sdf LUNs, `SHA256SUMS` (all verified on-device == local)
- `dtb/`     live FDT (from OrangeFox), PixelOS boot.img dtb, dtbo, dts versions
- `shim/`    bare-metal boot shim (`./build.sh` -> `out/shim-boot.img`)
- `research/` mainline sm7150 dts, XNU pe_fiq.c etc, PocketDarwin patches
- `tools/unpack_bootv2.py`

## Device access
- No root in PixelOS 17 (user build, adb root disabled). Root = `fastboot boot recovery/recovery.img` (OrangeFox R12.0_2, temp boot, not flashed).
- `fastboot boot` works for stock boot.img, OrangeFox, and our shim.
- Shim resets itself via PSCI SYSTEM_RESET; IMEM restart_reason 0x77665500 is seen
  (bootreason=bootloader) but ABL still boots Android, so it does not stop in fastboot.

## Hardware facts (live DT + shim measurements)
- Framebuffer (ABL cont splash): 0x9c000000, 1080x2400, stride 4320, a8r8g8b8, panel is DSC *video* mode (no kick needed).
- RAM: 0x80000000+2G, 0x100000000+0xfcc00000. Live reserved-memory = PixelOS base dtb + sweet dtbo fixups.
- GICv3: GICD 0x17a00000, GICR 0x17a60000 (stride 0x20000, 8 PEs). GICD_TYPER 0x007B041D: SecurityExtn=1 (DS=0).
  ABL leaves GICD_CTLR = 0x10 (ARE_NS on, groups off). Writing 0x13 reads back 0x12: EnableGrp1A (bit1) is the one that matters.
- GIC Group 1 VERIFIED (shim 2c): vtimer INTID 19 = 30 IRQs/300ms, ptimer INTID 18 = 30, SGI 1 to self = 10/10.
  ICC_SRE=1 already, ICC_CTLR 0x8440, priority/enable writes stick. GICR_IGROUPR0 and GICD_IGROUPRn read 0 from NS
  even though Group 1 delivery works (RAZ in NS view) - do not use them as a health check.
  INTID 28 shows pending constantly (unknown PPI 12).
- Timer 19.2 MHz. Qualcomm PPI numbering: secure-phys/phys/virt/hyp = PPI 1/2/3/0 -> vtimer INTID 19, ptimer 18 (NOT 27/30).
- PSCI 1.1 via SMC, SMCCC 1.1. CPU_ON ok; SYSTEM_SUSPEND and SYSTEM_RESET2 unsupported.
- SMP: CPU_ON works for all 7 secondaries (MPIDR 0x81000n00).
- Entry EL1, MMU off, x0 = DTB (magic ok). ID_AA64MMFR0 = ...101122: 16K granule YES, 4K YES.
- No serial console: debug UART SE is in SPI mode on sweet. Screen is the only debug channel.

## XNU implications
- XNU GICv3 path (pexpert/arm/pe_fiq.c, VMAPPLE) puts the timer (PPI 27) in Group 0 = FIQ. With SecurityExtn=1,
  Group 0 is secure -> impossible from NS EL1. Need: Group 1 IRQ, ICC_IGRPEN1, INTID 19, and the timer handled in the IRQ path.
- XNU VMAPPLE PSCI uses `hvc`; sweet needs `smc`.
- PocketDarwin NonAppleGenericCpu.patch only swaps -mcpu=apple-h7 for -march=armv8-a.

## Milestone 3 (2026-10-14): 16K MMU verified
- ABL loads the Image at 0x80080000 (base 0x80000000 + 0x80000) regardless of text_offset=0.
- 16K granule, T0SZ=28 (L2 start, 32MB blocks), MAIR 0x44ff00, TCR 0x1409CB51C, PARange=2 (40-bit PA).
- Only own image pages WB (Qualcomm XPUs: never map carve-outs cacheable); fb Normal-NC; rest Device.
- AT S1E1R checks all as expected; unmapped -> translation fault L2.
- Fill fb: 110 ms (MMU off) -> 3.5 ms (NC). Memory loop 70 ms -> 0.7 ms. vtimer + SGI IRQs still fine with MMU on.

## XNU loader design notes (xnu-8796)
- Entry: `_start` -> `start_first_cpu`, x0 = boot_args (PA), MMU off, EL1. boot_args: Revision/Version 2,
  virtBase/physBase/memSize/topOfKernelData, Boot_Video (fb 0x9c000000, rowBytes 4320, 1080x2400, depth 32),
  deviceTreeP/Length (ADT), CommandLine[608], bootFlags, memSizeActual.
- start.s maps [kernel mach header .. physBase+memSize) with cacheable BLOCKS. On Qualcomm every XPU carve-out
  must therefore lie below the kernel: use physBase = 0xb0000000 (above ramdump_fb 0xaf000000+16M,
  cdsp_sec, qseecom), end before rmtfs 0xfde01000 -> memSize ~0x4d000000 for bring-up.
- Base ADT: iPhone 8 d20ap DeviceTree from iOS 16.7.16 IPSW (tools/remotezip.py + tools/adt.py; LZFSE payload).
  Template values are empty: the loader must fill chosen/*, memory-map, cpu*/reg etc. like iBoot.
- XNU build: GitHub Actions (dipa-studio/ios-sweet, xnu.yml) via blacktop/darwin-xnu-build, MACOS_VERSION=13.5.
  New-clang fixes in xnu/patches; Xcode 16 iig is incompatible (IORPC.kernelContent) -> macos-14 runner, oldest Xcode.

## Kernel architecture plan (SWEET machine config)
- First stock build (VMAPPLE) is arm64e (PAC). Kryo 470 = ARMv8.2, no PAC -> SWEET must build plain arm64
  (HAS_APPLE_PAC is only defined for __arm64e__, so arm64 drops PAC automatically).
- Template: VMAPPLE (16K pages, GICv3 code in pe_fiq.c) minus APPLEVIRTUALPLATFORM hypercalls/paravirt PAC,
  plus BCM2837 (generic ARM: no APPLE_ARM64_ARCH_FAMILY Apple sysregs). Do not link the KDK lib<cfg>.os.*.a.
- Timer: XNU expects it on FIQ (sleh_fiq -> rtclock_intr). SWEET: GIC Group 1, so sleh_irq must ack ICC_IAR1,
  route INTID 19 to the same timer path, SGIs to cpu_signal_handler, EOI via ICC_EOIR1.
- SMP/interrupts: open-source AppleARMSMP (USE_APPLEARMSMP) needs an IOInterruptController (AIC role) and an
  IOPMGR (CPU power -> PSCI CPU_ON via SMC). Plan: built-in IOKit classes (SweetGIC, SweetPMGR, platform
  expert) compiled into the kernel and matched via iokit/KernelConfigTables.cpp -> no closed kexts needed.
- Debug: xnu patch 0003 sweet-fbcon = kprintf drawn on the framebuffer (ADT node "sweet-fbcon").
- ADT /arm-io ranges must not map to parent 0 (pe_arm_get_soc_base_phys()==0 disables serial): use parent 0x1000000.

## Status 2026-10-14 late: first XNU boot attempt
- SWEET kernel builds (CI run 38635343732, patches 0001-0009). Verified offline: arm64, no PAC, no >v8.2 code,
  70300 classic relocs all in range (slide 0 = no loader work), entry = __start.
- Boot: shim loader worked (initrd 0x846F0000-0x855FE3E0, BOOTARG 0xB1FF8000, JUMP 0xB146A488) but screen stayed
  red -> xnu died/hung before serial_init (fbcon). kprintf is a no-op before STARTUP_SUB_KPRINTF.
- Historical next-step plan (patch 0010, now implemented and built; see active handoff above): early fb debug channel
  1. start.s start_first_cpu (after mov x20,x0 / mov x21,#0): PA marker band (MMU off, direct store to 0x9c000000).
  2. start.s after both create_bootstrap_mapping calls: add ONE block entry to the existing V=P L2 table
     (x25 + 2*PGBYTES; do NOT call create_bootstrap_mapping again: fb and RAM share L1 entry 0, it would replace
     the L2 table). Entry = TYPE_BLOCK|VALID|SH(OUTER)|ATTRINDX(CACHE_ATTRINDX_WRITECOMB=1)|AF|PNX|NX|0x9c000000,
     index = (va & ARM_TT_L2_INDEX_MASK) >> ARM_TT_L2_SHIFT.
  3. new osfmk/arm64/sweet_early.c (+files.arm64 entry): sweet_early_mark(n) colored bands at screen bottom and
     sweet_early_putc using iso_font via VA=PA while the bootstrap TTBR0 is live; disable before
     arm_vm_init's set_mmu_ttb(invalid_ttep) (arm_vm_init.c:2148).
  4. markers in arm_init after PE_init_platform, ml_parse_cpu_topology, cpu_bootstrap, kernel_startup_bootstrap,
     cpu_init, before arm_vm_init.
  5. panic hook at top of panic_trap_to_debugger: va_copy + _doprnt(fmt, &copy, sweet_early_putc, 16).
  Verify with tools/xnu-cc.py (compile+symbols) and patch-order simulation before the single CI run.

0255 replug recovered1209:0001 and USB control transfers passed. The retained console shows RX_DETECT still ending at DSTS=00020001; host enumeration required physical replug.
