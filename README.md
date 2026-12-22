# vendor_gapps

**Minimal GApps for inline Android ROM builds (ARM and ARM64).**

This fork does not build standalone recovery-flashable GApps ZIPs.

Build inline with Android
-------------------
1. Sync this repo to `vendor/gapps` in the Android source tree.
2. Inherit `vendor/gapps/$ARCH/$ARCH-vendor.mk` from the product makefile, where `$ARCH` is `arm` or `arm64`.

Maintenance
-----------
After editing the proprietary file lists, run `python3 setup-makefiles.py` from the repository root and commit the regenerated Android.bp and vendor makefiles. Keep `split.sh` for large prebuilts: the generator reconstructs split APK/APEX blobs during inline builds. CI checks generated files and privileged permission coverage; full ROM builds are tested separately.

Minimal package profile
-----------------------
This fork retains Google Play Services, Play Store, Services Framework, Partner Setup, SetupWizard, Family Link and Digital Wellbeing (subject to existing low-resource device rules). It omits Google Search/Assistant, Feedback, Exchange, Speech Services, TalkBack, Google Restore, Google calendar/contact sync, the Google Dialer support library and Android Auto stub. Google account sign-in is retained; built-in contact/calendar sync, migration, voice search and the removed accessibility service are not provided. Google Dialer Play Store eligibility may be affected. AOSP alternatives or user-installed applications may provide some of these functions.

Explanation of pinned blobs
-------------------
NOTE: All arch specific blobs not specifically explained here are pinned for the sake of being able to extract independently of the architecture of the source device.

AndroidMigratePrebuilt.apk
- This is from a marlin factory image to avoid crashes with the one found in the walleye factory images.

PrebuiltGmsCore.apk
- This is a nodpi apk so that it works properly on all devices and updates to the appropriate one. This is generally from APKMirror and is not usually updated between major version updates.

SetupWizard.apk
- This is a non-pixel SetupWizard for better UX and less pixel-specific references. Google SetupWizard is the common default for our ARM64 devices using this GApps package. It overrides both AOSP Provision and LineageSetupWizard (including on crDroid), so only the Google setup flow is installed. The ARM configuration remains unchanged.

default-permissions.xml and privapp-permissions-google.xml
- These do not always contain all the necessary permissions for apks which are not from the corresponding factory image, so they must be modified to avoid permission related crashes.

libjni_latinimegoogle.so
- This lib is no longer included in Google system images and is required for swype typing with AOSP LatinIME.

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
