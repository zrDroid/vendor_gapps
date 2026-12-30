# zrDroid minimal GApps for crDroid 17.0

This is an **inline ROM profile**, based directly on vendor_gapps 17.0
(`68db0aa20f6f5304f1c0689f447a9f76842f9f5d`). It expects the original
crDroid 17.0 manifest, vendor/addons, native LineageSetupWizard and the
existing zrDroid buildbot. This repository supports **inline ROM integration only**.
Standalone flashable GApps ZIPs, recovery installation scripts and their build/CI tooling are not provided.

## Package selection (ARM and ARM64; intelligence modules ARM64 only)

| Module | Package | Version |
| --- | --- | --- |
| PrebuiltGmsCoreVic (inside com.google.android.gmssystem.prodvic APEX) | com.google.android.gms | 26.11.36 (ARM 260300; ARM64 260400) |
| Phonesky | com.android.vending | 51.8.09-29 |
| GoogleServicesFramework | com.google.android.gsf | 17-15555506 |
| GooglePartnerSetup | com.google.android.partnersetup | 100.874117303 |
| FamilyLinkParentalControls | com.google.android.gms.supervision | 1.0.881395152.phone |
| Wellbeing | com.google.android.apps.wellbeing | 1.43.912539612 |
| AndroidAutoStub | com.google.android.projection.gearhead | 1.2.566220-stub |
| FDroid | org.fdroid.fdroid | 2.0.3 (2000053) |
| DeviceIntelligenceNetworkPrebuiltAstrea (ARM64 only) | com.google.android.as.oss | 1.0.release.926574288 (137423) |
| DevicePersonalizationAiAiPrebuiltPixel2026 (ARM64 only, test pending) | com.google.android.as | C.4.playstore.pixel11.940155965 (16911941) |

All previously selected Google binaries and their split parts are unchanged from the
17.0 base. Private Compute Services is an additional ARM64 system APK from
the crDroid Official NikGapps Android 17 release. ASI is restored for a controlled
owner-approved test with the same original APK. The Android Auto stub is not the full Android Auto application;
its normal Play Store update path remains available. Google Calendar and
Contacts Sync Adapters, Speech Services, TalkBack, Google Restore,
Google SetupWizard, Velvet/VelvetTitan, Feedback and Exchange are excluded.
The native ROM keyboard, Dialer, Contacts, EmergencyInfo and setup wizard
are not replaced.

## ROM integration

The crDroid manifest's `vendor/lineage/config/partner_gms.mk` uses
`WITH_GMS=true` to inherit `vendor/partner_gms/products/gms.mk`. The
existing zrDroid buildbot generates that adapter for the ARM64 makefile.
ARM remains available through `vendor/gapps/arm/arm-vendor.mk` and ARM64
through `vendor/gapps/arm64/arm64-vendor.mk`. Neither the builder nor the
device trees need changes. Do not separately inherit GApps in device trees.
Generate the three sets of BP and Makefiles with `python3 setup-makefiles.py`
after editing proprietary-file lists.

## Google APK update sources

Prefer the public [NikGapps package registry](https://gitlab.com/nikgapps/nikgapps-package-catalog/-/raw/main/catalog.json)
and its [release index](https://gitlab.com/nikgapps/nikgapps-package-catalog/-/raw/main/releases/index.json)
for eligible future Google APK updates. Resolve stable Android 17 / ARM64
release entries and use the exact catalog artifact URL and SHA-256; verify
each APK's file hash, Google signing identity, ABI, platform compatibility,
version, permissions and dependencies against the current ROM before updating.
Do not install registry package ZIPs or import recovery scripts, broad
permission lists or older model files. Port only verified effective overlay
resources using native source modules. Continue using the existing native
generator and presigned APK imports. This is a source-selection policy,
not automatic updates. Keep existing sources for GMS APEX, Family Link and
ARM-only variants not supplied by the registry; never downgrade solely for
uniform sourcing. Keep F-Droid and IzzyOnDroid independently maintained.

### Private Compute Services (ARM64)

Source: [crDroid Official NikGapps Android 17, 2026-11-26](https://sourceforge.net/projects/crdroid/files/gapps/NikGapps-crdroid-official-arm64-17-20261126.zip/download),
SHA-256 `51e0bc594f8c1b59ca6f721fb92471d7726d9eda33e60e5e501eb17558c90b67`.
The corresponding registry release is `20261119T183345015544Z-cf43ebdf`.
[Exact PCS registry artifact](https://gitlab.com/api/v4/projects/85036487/packages/generic/nikgapps-private_compute_services/137423-arm64-v8a-e8b96982c98e/private_compute_services.zip),
SHA-256 `8ad094f3db25cdc4cfea251a0fec7e331570044c0cb1d9bf36546d81011376bf`.
The original APK SHA-256 is `c565cb4abed37f1f5d9af52aec79634c052238c600f39fd4d0e6efebab7e54e2`;
Google signer SHA-256 `071f09456bf1a8e8ad2e808ffe6a0ebc13582a7e6f9aba13e47280ad9a85d833`.
APK signature v3 verifies on API 37. The single APK contains ARM64 libraries
and requires API 36 or newer. No mandatory external Pixel/Tensor native
library or Android APK split is required. Install as a product privileged,
presigned and preprocessed APK; grant only the five requested framework
permissions requiring a privileged allowlist, in an ARM64-specific XML.
Native crDroid addon associations, preinstalled-package rules and roles remain
unchanged. No additional AICore, Google Search or other app is included.
The upstream archive is a provenance reference, not a redistribution license
for proprietary Google binaries.

**Spacewar acceptance (2026-12-30):** The owner confirmed successful boot
with PCS only after reverting ASI ([#15](https://github.com/zrDroid/vendor_gapps/pull/15)).
PCS starts normally and remains installed. The captured logs show regular boot
completion, the product permission XML being read, and no observed PCS crash
or ANR. Complete PCS feature coverage and Land/Sweet device acceptance remain
open. Keep PCS and the working Spacewar configuration unchanged.

### Known unresolved issue: Android System Intelligence (ASI)

Both ASI integration attempts resulted in a Spacewar bootloop:
[#13](https://github.com/zrDroid/vendor_gapps/pull/13) (OEMFull ASI C.10 with PCS)
and [#14](https://github.com/zrDroid/vendor_gapps/pull/14)
(NikGapps Pixel ASI C.4 with PCS). The latter ASI commit was reverted by
[#15](https://github.com/zrDroid/vendor_gapps/pull/15), retaining PCS unchanged;
working reference `60672ac82fdb045f30aa639749aaaddf11cd1dc7`.

ASI presence is isolated as the trigger, not a proven internal root cause.
The 33 requested framework privileged permissions and all 15 native crDroid
ASI service references matched the C.4 manifest; no missing grant or mandatory
external native library was established. The exact fatal exception has not
been captured: the supplied live log shows a successful PCS-only reboot and
the system-server crash/watchdog and system-app crash DropBox queries are empty.
Rootless USB ADB log capture has been demonstrated on the working build, not
yet on a failing ASI image.

**Controlled follow-up (2026-12-30):** The owner approved another test based
on the complete crDroid Official NikGapps reference. Restore the exact C.4 APK
from #14 and its original 33-entry ASI allowlist, without changing the PCS
entry or package. Add only the four effective missing NikGapps resources
through the ARM64-specific native `AsiConfigOverlay`. Keep the native
crDroid service overlay, DeviceConfig, GMS APEX and textclassifier models
unchanged. See [ASI integration review](docs/asi-c4-integration-review.md).
The working PCS-only base is `6edf0389ff9d00dc1eb150ab88c6e41ecd715bdd`;
revert this test commit if needed. No confirmed bootloop fix, new APK
variant, FRP/privapp enforcement bypass, or permanent ADB-root workaround.
No ROM build, flash or runtime acceptance has been performed.

## F-Droid

The [official recommended release](https://f-droid.org/packages/org.fdroid.fdroid/)
was 2.0.3 on 2026-12-29 (2.1.0-alpha1 is not the recommended release).
The previously reviewed, unchanged, signed APK is included as a regular
product app; both armeabi-v7a and arm64-v8a are present. No privileged
extension, modified APK, special grants or downloads during ROM builds.
APK distribution and provenance: official F-Droid client under GPL-3.0-or-later,
[source](https://gitlab.com/fdroid/fdroidclient) available upstream.
APK SHA-256 and signer are recorded in `cicd/fdroid-release.json`;
verified with apksigner and aapt2. APK source is the official repository.

IzzyOnDroid is enabled via the native F-Droid 2.x
`product/etc/org.fdroid.fdroid/additional_repos.json` entry; the official
F-Droid repository stays enabled. The included DER certificate SHA-256 is
`3bf0d6abfeae2f401707b6d966be743bf0eee49c2561b9ba39073711f628937a`
([repository information](https://apt.izzysoft.de/fdroid/index/info)).
No extra package is necessary. Existing installations may retain their
own repository preferences. A user can disable IzzyOnDroid in F-Droid.

## crDroid compatibility

See [component audit](docs/crdroid-17.0-component-audit.md) for the actual
manifest sources, retained/removed configurations, permission evidence
and remaining device acceptance of the minimal GApps profile. No ROM build or runtime acceptance was
performed during that review. Native Google sign-in, Family Link supervision,
Wellbeing, Android Auto, passkeys, Fast Pair and first-run F-Droid
configuration require device testing before release.

Thanks and Credits
-------------------

Historical standalone tooling and verification credits are retained below.
The removed permission-check script was copyright (C) 2021 Paul Keith
(javelinanddart), GPL-2.0-only; its original source and notices remain in Git history.

aleasto
- Install scripts for 11 with dedicated partitions support

cdesai
- Reminding me that /proc/meminfo is a thing

ciwrl
- Catching a few spelling errors in this file

gmrt
- Initial list for gapps

flex1911, raymanfx, deadman96385, jrior001, haggertk, arco
- Thorough testing

harryyoud
- Thorough testing and Jenkins setup

haggertk
- Suggesting CI integration of privapp-permissions

jrizzoli
- Initial build scripts and build system

luca020400
- Fixing my makefiles

LuK1337
- Setting up custom Docker image for CI, improving scripts, thorough testing

mikeioannina
- The name for MindTheGapps

aleasto, razorloves, raymanfx
- Helping maintain this repo

syphyr
- Showing me how to repack libs in PrebuiltGmsCore
