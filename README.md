# zrDroid minimal GApps for crDroid 17.0

This is an **inline ROM profile**, based directly on vendor_gapps 17.0
(`68db0aa20f6f5304f1c0689f447a9f76842f9f5d`). It expects the original
crDroid 17.0 manifest, vendor/addons, native LineageSetupWizard and the
existing zrDroid buildbot. This repository supports **inline ROM integration only**.
Standalone flashable GApps ZIPs, recovery installation scripts and their build/CI tooling are not provided.

## Package selection (ARM and ARM64)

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

### ARM64-only system intelligence

Land, Sweet and Spacewar use ARM64 ROM builds. The ARM64 product also
includes Android System Intelligence (`com.google.android.as`) and Private
Compute Services (`com.google.android.as.oss`). The 32-bit ARM package
list is unchanged. See [component and signature audit](docs/asi-pcs.md).


All selected Google binaries and their split parts are unchanged from the
17.0 base. The Android Auto stub is not the full Android Auto application;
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
