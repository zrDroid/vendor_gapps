# vendor_gapps

**Minimal GApps for inline Android ROM builds (ARM and ARM64).**

This fork does not build standalone recovery-flashable GApps ZIPs.

Build inline with Android
-------------------
1. Sync this repo to `vendor/gapps` in the Android source tree.
2. Select the matching `vendor/gapps/$ARCH/$ARCH-vendor.mk` (`arm` or `arm64`) through the ROM’s existing conditional GApps adapter. zrDroid’s crDroid buildbot generates `vendor/partner_gms/products/gms.mk` only when `WITH_GMS=true` (currently it selects the ARM64 definition); do not add a direct device-tree inherit. The ARM definition is retained and independently generated.

crDroid integration
-------------------
Use the unmodified crDroid 17.0 `vendor/addons` branch; checked at commit
`66876255a06dfc66c8f210f1e869514c6c9056b1` or later with the same
Google sysconfig and certificate ownership. It installs
`product/etc/sysconfig/google-addons.xml` and
`product/etc/security/fsverity/gms_fsverity_cert.der`.
This GApps fork provides only its additional Google sysconfig rules in
`google.xml`; the shared font fs-verity certificate is supplied by the ROM.
Do not use the older zrDroid addons fork with its WITH_GMS guards, which
would omit both shared files. Other ROMs must provide equivalent files.

Maintenance
-----------
After editing the proprietary file lists, run `python3 setup-makefiles.py` from the repository root and commit the regenerated Android.bp and vendor makefiles. Keep `split.sh` for large prebuilts: the generator reconstructs split APK/APEX blobs during inline builds. CI checks generated files and privileged permission coverage; full ROM builds are tested separately.

Minimal package profile
-----------------------
This fork retains Google Play Services (APEX), Play Store, Services Framework, Partner Setup, Family Link and the official F-Droid client with the enabled, certificate-pinned IzzyOnDroid repository. Both architecture variants select the same functional package set. Digital Wellbeing is a separate optional app and is omitted in this tighter profile; Family Link and the existing GMS supervision component/role settings remain unchanged. The actual parental-control setup and UI remain subject to device testing. It omits Digital Wellbeing, Google SetupWizard, Google Search/Assistant, Feedback, Exchange, Speech Services, TalkBack, Google Restore, Google calendar/contact sync, the Google Dialer support library and Android Auto stub. Google account sign-in is retained; built-in contact/calendar sync, migration, voice search and the removed accessibility service are not provided. Google Dialer Play Store eligibility may be affected. AOSP alternatives or user-installed applications may provide some of these functions.

Explanation of pinned blobs
-------------------
NOTE: All arch specific blobs not specifically explained here are pinned for the sake of being able to extract independently of the architecture of the source device.

PrebuiltGmsCore.apk
- This is a nodpi apk so that it works properly on all devices and updates to the appropriate one. This is generally from APKMirror and is not usually updated between major version updates.

Setup flow
- Google SetupWizard is not shipped for ARM or ARM64. The ROM supplies its own setup wizard (LineageSetupWizard on crDroid and LineageOS).

default-permissions.xml and privapp-permissions-google.xml
- These do not always contain all the necessary permissions for apks which are not from the corresponding factory image, so they must be modified to avoid permission related crashes.

Thanks and Credits
-------------------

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
