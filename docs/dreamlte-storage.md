# S8 storage and HFSX root

The connected phone is dreamlte/SM-G950F. USERDATA is `/dev/block/sda24`,
aliased by `/dev/block/platform/11120000.ufs/by-name/USERDATA`.
The user explicitly renewed authorization to replace its contents with the
converted iOS filesystem on 2026-12-02. Preserve GPT, BOOT, RECOVERY,
bootloaders, EFS/CPEFS and other partitions during root deployment.

Existing TWRP 3.7.0_9-0 provides the deployment transport. It reports
58,556,678,144 bytes of USERDATA, start 10,550,272 and length 114,368,512
in sysfs 512-byte sectors. UFS logical blocks are 4096 bytes: USERDATA
starts at LBA 1,318,784 and spans 14,296,064 blocks on LUN 0.

`tools/dreamlte-flash-root.py` verifies the complete raw HFSX source hash,
device identity, exact USERDATA alias/capacity and unmounted state. With
`--write`, it uploads compressed chunks to recovery RAM, verifies their
decompressed size/hash, writes only sda24 and reads each chunk back. It
also verifies the full on-device image hash, all named partitions except
USERDATA and TWRP's mounted CACHE, and primary/backup GPT. Receipts remain
private. `--diff` reads before writing, allowing a new verified attempt to
skip matching chunks; it does not trust old receipt offsets.

```sh
python3 tools/dreamlte-flash-root.py PRIVATE_ROOT.img \
  --sha256 VALIDATED_SHA256 --receipt PRIVATE_NEW_RECEIPT.json --write
python3 tools/dreamlte-hfs-read.py stat /sbin/launchd
python3 tools/dreamlte-hfs-read.py ls /System/Library
```

TWRP has no HFS kernel driver; the read-only reader parses HFS over ADB.
Image conversion limitations remain in dreamlte-root-conversion.md.

Overlay 0264 introduces a separate S8 read-only UFS root driver. It is
derived from the S7 polled driver, with the following S8 requirements:

* Pinned Samsung exynos8895.dtsi: standard HCI `0x11120000`, vendor bank
  `0x11121100`; S7's adjacent vendor-bank offsets cannot be used.
* Samsung ufs-exynos.c: byte-based UTRD fields, 4 KiB PRDT chunks, broken
  request-list-clear semantics, per-slot SCSI nexus and a 32-bit DMA mask.
* XNU manages upper-bank RAM above 32 GiB. The initial driver uses a dedicated
  uncached normal-memory DMA mapping at `0x94000000`, size `0x104000`.
  Current live TWRP DT has first-bank RAM `0x80000000..0xbc800000`, no
  reserved-memory intersection, and loader/log/display buffers elsewhere.
  This range is valid only for the current upper-bank XNU profile; do not
  combine it with a low-bank kernel allocation.
* The driver reuses firmware host/link state, requires idle/ready hardware
  and inherited PRDT size 12, then verifies its own transfer-list base.
  It does not initialize PHY, reset UFS, program clocks or write protector
  registers. Unexpected firmware state returns an error for diagnosis.
* Only TEST UNIT READY and READ(10) commands can reach the controller.
  Writes return EROFS regardless of `ufsrw`. A timeout permanently blocks
  further commands in this boot, preventing reuse of possibly active DMA.
* GPT selection exposes only USERDATA with the independently measured S8
  start/length. The root hook is selected with `rd=ufsroot0`.

Generate the optional ADT with `tools/mkadt_dreamlte.py OUTPUT --ufs`.
For a first diagnostic BOOT use the established USB arguments plus
`ufsprobe=1`; it reports inherited host state and the USERDATA volume header.
For a read-only root trial add `rd=ufsroot0 -s -v`; this is not a writable
iOS runtime. Keep the exact verified 0263 BOOT as the fallback.

The executable host model checks actual transport/PRDT construction,
read-only command rejection, completion/tag errors, timeout lockout,
host preflight failures and GPT bounds. ARM64 object compilation and full
CI are separate checks. Successful image deployment, UFS reads, root mount,
launchd execution and a graphical iOS session are separate milestones.

0264 hardware diagnostic (2026-12-02): HCI registers are readable,
CAP=1303ff0f/VER=210/HCS=f, but HCE=0. The strict inherited-state probe
returned ENXIO before any SCSI command. This does not test disk reads.
0265 adds explicit `dreamlteufs=2` controller enable with bounded polling,
using Samsung's HCE=1 sequence. It requires idle transfer/task lists and
exact observed version/readiness first. After enable it rechecks PRDT
geometry and device presence, issuing bounded DME_LINKSTARTUP only if
initialization cleared presence and UIC is ready. No device reset, PHY,
clock or protector programming is added.

0265 hardware trial enabled HCE successfully (`HCE=1`, `HCS=f`), but its
first TEST UNIT READY timed out. No disk read or root mount was established;
the permanent timeout lockout prevented descriptor reuse. USB control and
console retrieval worked without replug. The next trial uses0266's corrected
SCSI command type (`UTP_CMD_TYPE_SCSI=0` in UTRD bits31:28, from Samsung's
ufshci.h/ufshcd.c) and expanded timeout register/descriptor diagnostics.
Combined0267 CI46912242763 includes this fix and both logging changes; its
hardware result is pending. Do not infer successful transport from the
controller-enable result.

Routine SWEET USB diagnostics are suppressed on the S8 from0265. Overlay0267
also suppresses routine DREAMLTE USB, MUIC, CMU and prerequisite diagnostics;
explicit USB failures and UFS diagnostics remain enabled.

Samsung's transfer path confirms byte-based response/PRDT fields and the
per-slot SCSI nexus bit. The S7 donor additionally needed START STOP UNIT
(ACTIVE) on device W-LUN0xD0 after receiving NOT READY responses. That is
historical donor evidence, not an observed S8 response or an implemented S8
wake sequence. First establish a completed S8 command before attributing
its failure to device power state.

0267 hardware trial preserved working USB and suppressed routine DREAMLTE USB
logging, but TUR still timed out with IS=4 (UIC_ERROR), OCS=f and no response
UPIU. The descriptor correction alone did not fix transport. Overlay0268
adds layer/clock/UniPro diagnostics and an explicit `dreamlteufs=3` bounded
Hibern8 exit trial before any storage command. Samsung hw-rev4 reads command
and power results directly from UniPro; require command and asynchronous
completion plus direct CNF=0/IND=1. This is a hypothesis test, not evidence
that the S8 link was in Hibern8. Failure aborts without resets or new DMA;
media commands remain TUR/READ10 only. `dreamlteufs=2` keeps the baseline.

After the read probe succeeds, the first root smoke trial should retain
`dreamlteusb=2 ufsprobe=1 dreamlteufs=3` and add:

```
rd=ufsroot0 -s -v cs_enforcement_disable=1 unentitled_ios_sim_launch=1 ignition_level=1 launchd_unsecure_cache=1 wdt=-1 -wdt_no_pmu wdt_test=no_user_checkin
```

These are the donor's iOS execution/cache/watchdog arguments, with single-user
mode for the initial read-only trial. The original minimal root package lacks
these userspace arguments. A private0268 root-smoke packager is prepared in
`research/dreamlte/fs0264-build/prepare-root0268.py`; it re-verifies the exact
CI artifact and final BOOT package, and never flashes. This prepares a test;
it does not establish S8 reads, root mounting or launchd execution. The S8
driver still rejects all media writes. A usable iOS runtime will need writable
storage after transport and root mounting have been verified.

0268 hardware: inherited UIC PHY-adapter error80000010, UniPro FSM1717;
Hibern8 exit returned direct CNF1/IND0 with only UIC command completion
(IS400), then FSM0808. Probe aborted before DMA, correctly ignoring the
standard ARG2=0. The link wake did not succeed. Overlay0269 introduces
explicit `dreamlteufs=4`: one bounded DME_LINKSTARTUP even when HCS.DP is
set, matching Samsung's post-enable startup sequencing. Direct CNF7854,
command completion and device presence are required. No reset or media
writes. Use this mode for the next probe; the root recipe above must use
whichever mode actually establishes successful reads. No root trial yet.

0269 hardware: explicit LINKSTARTUP completed after14 polls with direct
CNF0/HCSf, but TUR still timed out. Timeout transport error80000000 and
UniPro error90000, no response.0270 matches UPIU task tag to hardware slot0
(Samsung queuecommand uses lrbp->task_tag=tag) and reads ten local transport/
power attributes via bounded DME_GET before DMA. No DME_SET or peer queries;
no root mount yet. Physical reads remain the gate for the root smoke trial.

0270 hardware: all local DME reads complete; local device ID0/valid0,
CPort IDLE0, peer ID0/CPort0, flags6/TC0, PA power55, two connected lanes.
Tag0 alone did not fix TUR; transport timeout persists.0271 introduces
`dreamlteufs=5` guarded local connection setup using Samsung's fixed values,
with exact measured-idle preflight and complete target readback. Samsung
skips manual connection setup on normal hw-rev4 initialization; this trial
responds to the actual idle firmware handoff. No peer or PHY configuration,
resets or media writes. No disk reads or root mount established yet.

0271 hardware: local connection readback passed; TUR returned a real
CHECK CONDITION response (OCS7/UPIU21/response1/status2), first UNIT ATTENTION
06/29/00 then NOT READY02/04/02. No timeout.0272 adds `dreamlteufs=6`:
startup/connection, then device W-LUN0xd0 TUR and exact START STOP UNIT ACTIVE
(no data). This matches Samsung device-power handling and the donor's
initialization-required case. Media writes remain prohibited. No disk reads
or root mount have been established; probe those after power activation.

0272 hardware: device W-LUN0xd0 rejects TUR and ACTIVE with sense05/25/00
(logical unit not supported). Transport remains responsive and USB works,
but no disk reads or root mount passed.0273 introduces `dreamlteufs=7`:
startup/local connection followed by Samsung's management NOP and
fDeviceInit SET_FLAG/READ_FLAG handshake before LU0 SCSI. Management uses
UTRD type2, nexus clear, LUN0/tag0 and only flag IDN1. Polling is bounded;
command timeout forbids further DMA. Media writes remain disabled.
The prepared `prepare-root0273.py` requires probe success, the exact measured
USERDATA bounds and HFSX header before packaging a read-only root trial.
Do not reuse the older mode3 recipe unless its reads have separately passed.

0273 hardware passed management initialization, GPT/USERDATA bounds and HFSX
header reads. Its read-only root smoke mounted iOSRoot and executed launchd,
which completed ignition and began fsck. USB then stopped answering; no
early-boot completion or GUI is established. Prepared same-kernel retry adds
`ufswait=1` to test sleepable UFS waits. Follow the console immediately using
`tools/dreamlte-usb-console.py PRIVATE_LOG --follow-seconds 300` to preserve
last received bytes if USB fails again. This is still read-only; usable
writable runtime and display remain subsequent milestones.

0273 continuous retry captured the concrete mount blocker: fsck completed
its skip path, then mount-phase-1 ran mount_hfs, which failed with
Read-only file system and mount / failed with1. User saw mount[3] exited.
0274 adds guarded opt-in `ufsrw=1` after mode7/HFSX/USERDATA verification,
WRITE10 FUA limited to exact measured USERDATA bounds at both helper and
transport boundaries, and exact no-data SYNCHRONIZE CACHE10. Default remains
read-only. Proposed runtime arguments add `rootrw=1 ufsrw=1 ufswait=1`;
verify the0274 read-only probe before packaging the root-rw trial. This
change is not hardware-verified yet.

0274 hardware verification passed: default read-only probe still reads GPT
and HFSX. Writable root trial enabled guarded USERDATA writes and passed both
mount phases. launchd completed all early boot tasks, loaded its cache and
logged Early boot complete, then executed SpringBoard. USERDATA is now live
and mutable; original deployment SHA is historical. Visible display and
sustained userspace operation remain unverified; current ADT has no disp0.
