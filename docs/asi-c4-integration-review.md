# ASI C.4 controlled follow-up: Spacewar first (2026-12-30)

The owner authorized one further test following the full-package comparison.
The fatal ASI exception in #13/#14 is still unknown. PCS-only #15/#16 is the
accepted working base. This is not a claimed bootloop fix.

## Reference and scope

Official crDroid 17 NikGapps 20261126 ZIP SHA-256
`51e0bc594f8c1b59ca6f721fb92471d7726d9eda33e60e5e501eb17558c90b67`.
[Exact registry ASI package](https://gitlab.com/api/v4/projects/85036487/packages/generic/nikgapps-device_personalization_services/16911941-arm64-v8a-873ca8dcef18/device_personalization_services.zip)
SHA-256 `671d50b418c3ce6bd84e133539f8ae359f116cc7b392e36bf7390aff69efd199`.
The original APK C.4.playstore.pixel11.940155965 (16911941), concatenated
from the unchanged #14 Git blobs, matches the reference APK SHA-256
`aa9354ca309761167c977a34f18389079d159ff1ca8b6d7cc6e4cf79d7ba42e3`.
Original signature and APK bytes retained. The source overlay APK was
decoded, SHA-256 `7457f04ee50df378c3a3ee7b9f18a8612f4e3f430d6e26d01d2055ad3ca65ebb`.
No APK modification, recovery scripts or new downloaded dependencies.

## Four effective overlay resources only

All four exist in current Android 17 [framework-res](https://github.com/zrDroid/android_frameworks_base/blob/8b99309c935f53c86d6f22e2455a8869e73055b7/core/res/res/values/config.xml).
The new source RRO is installed with ASI in ARM64 only, targeting Android,
static priority 99 as in the NikGapps binary. The existing crDroid
[SystemIntelligenceConfigOverlay](https://github.com/crdroidandroid/android_vendor_addons/tree/66876255a06dfc66c8f210f1e869514c6c9056b1/rro_overlays/SystemIntelligenceConfigOverlay)
(priority 9) retains its service mappings and six roles.

| Resource | Effective purpose and decision |
| --- | --- |
| config_defaultAssistantAccessComponent | NotificationManagerService.NotificationAssistants loads the configured ASI notification assistant only if its registered service is found. Original C.4 service declares BIND_NOTIFICATION_ASSISTANT_SERVICE and its action. |
| config_defaultListenerAccessPackages | NotificationManagerService.NotificationListeners queries each colon-separated package for the permission-protected service. C.4 declares AiAiNotificationListenerService. Keep co.aospa.glyph from Spacewar and add com.google.android.as. Do not silently grant unrelated launcher/Android Auto/restore/SetupWizard packages from the NikGapps list. Absent Glyph on other devices does not match a service. |
| config_adaptive_sleep_available | Settings display Utils.isAdaptiveSleepSupported checks this flag and resolves the system AttentionService. C.4 declares AiAiAttentionService with BIND_ATTENTION_SERVICE; existing camera permission and availability checks remain. |
| config_systemCaptionsServiceCallsEnabled | CaptioningManager.isCallCaptioningEnabled reads this flag. Existing ASI captions-manager mapping and actual C.4 service retained; normal user settings and hardware limitations remain. |

Sources: [NotificationManagerService](https://github.com/zrDroid/android_frameworks_base/blob/8b99309c935f53c86d6f22e2455a8869e73055b7/services/core/java/com/android/server/notification/NotificationManagerService.java),
[Settings display Utils](https://github.com/crdroidandroid/android_packages_apps_Settings/blob/8b39cde346e17185142000ad162e61dd08146088/src/com/android/settings/display/Utils.kt),
[CaptioningManager](https://github.com/zrDroid/android_frameworks_base/blob/8b99309c935f53c86d6f22e2455a8869e73055b7/core/java/android/view/accessibility/CaptioningManager.java).

No overlap for these four keys with the crDroid ASI RRO or existing GmsOverlay
(1337). Checked active common device framework overlay sources for Land
`d0f408a`, Sweet `28475b0`, Spacewar `cc1be23` and vendor/addons `6687625`;
only Spacewar declares the default listener list (Glyph). Android's
[OverlayConfig](https://github.com/zrDroid/android_frameworks_base/blob/8b99309c935f53c86d6f22e2455a8869e73055b7/core/java/com/android/internal/content/om/OverlayConfig.java)
uses ordered partitions and, in absence of partition config.xml, manifest
priority for static overlays. Product precedes vendor in priority (product
wins); auto-generated device/vendor RRO priority 0 and product priority 1
([generator](https://github.com/crdroidandroid/android_build/blob/7e64a10addedeafe99bb2d7563fdcd042c485243/core/generate_enforce_rro.mk)).
No conflicting config.xml/partition_order.xml found in relevant checked
device/vendor source trees. Expected winning values are the four above.
Actual idmap creation and effective priority in the generated image remain
device acceptance, not inferred from source alone.

## DeviceConfig and support resources

Current shared vendor `3658841` contains 222 ASI and 2 notification_assistant
entries in `global_device_configs_override`. Native
[DeviceConfigUtils](https://github.com/zrDroid/android_frameworks_base/blob/8b99309c935f53c86d6f22e2455a8869e73055b7/core/java/com/android/internal/util/crdroid/DeviceConfigUtils.java)
and CustomDeviceConfigService apply them before consumers and at boot
completion. The native ASI/notification namespace has 133 of NikGapps'
266 flags (106 identical, 27 differing, 91 additional native flags).
Existing native differences include newer Now Playing manifests; no
C.4 startup incompatibility is established by these value differences.
SimpleDeviceConfig's own configs_base contains no ASI-specific entries;
its keep_screen_on_enabled=false is consumed by ScreenUndimDetector for
manual undim wake locks, not AttentionManagerService's service_enabled.
Keep both current configuration paths and the existing device configurator.
NikGapps' android-target configs_base, config_globallyDisabledComponents
and config_defaultSystemCaptionsService are not declared in this framework
and are not imported, nor are their values transplanted to a different
target. No global flag, permission, GMS, spoof or privacy changes.

Keep native addon sysconfig associations and install-in-user-type rules.
The 33 ASI requested Framework Privapp grants are restored exactly as #14;
PCS's five grants and all its package settings remain identical.
No extra privileges from NikGapps GMS config. Product ASI APK and XML use
same partition so normal enforced privapp grant resolution remains intact.
The native four textclassifier models are already in vendor
[common_mobile.mk](https://github.com/zrDroid/android_vendor_crdroid/blob/3658841cb0366cb885bdcbfa8cca6dd66137e61c/config/common_mobile.mk)
and AOSP android-17.0.0_r1 libtextclassifier native prebuilt_etc modules.
Two match NikGapps byte-for-byte, and native en/universal annotators are
version 804 vs 803. Keep native models, avoid duplicate installed paths.

## Expected native target-file locations

| Module / artifact | Expected installed path |
| --- | --- |
| DevicePersonalizationAiAiPrebuiltPixel2026 | PRODUCT/priv-app/DevicePersonalizationAiAiPrebuiltPixel2026/DevicePersonalizationAiAiPrebuiltPixel2026.apk |
| DeviceIntelligenceNetworkPrebuiltAstrea | PRODUCT/priv-app/DeviceIntelligenceNetworkPrebuiltAstrea/DeviceIntelligenceNetworkPrebuiltAstrea.apk |
| privapp-permissions-google-intelligence.xml | PRODUCT/etc/permissions/privapp-permissions-google-intelligence.xml |
| AsiConfigOverlay | PRODUCT/overlay/AsiConfigOverlay.apk |
| Existing SystemIntelligenceConfigOverlay | PRODUCT/overlay/SystemIntelligenceConfigOverlay.apk |
| GMS APEX | PRODUCT/apex/com.google.android.gmssystem.prodvic.apex |
| Four native model prebuilts | SYSTEM/etc/textclassifier/{actions_suggestions.universal.model,lang_id.model,textclassifier.en.model,textclassifier.universal.model} |

Generator re-run only; two exact original ASI storage chunks concatenate
in order. Native product-specific privileged preprocessed/presigned APK
import and product prebuilt_etc definitions map to the paths above. The
new RRO is in the existing arm64 Soong namespace and explicitly selected
by the generated ARM64 product makefile. Other ABI/shared generated
outputs unchanged. WITH_GMS/partner_gms, existing overlays and model
selection untouched.

After the owner builds, inspect target-files ZIP at these paths; APK SHA
and permissions should match the recorded originals, and model paths
must occur once. On booted test device use rootless commands:
`adb shell pm path com.google.android.as`, `adb shell pm path com.google.android.as.oss`,
`adb shell cmd overlay list --user 0`, and
`adb shell cmd overlay lookup --verbose android android:string/config_defaultListenerAccessPackages`
(and equivalent lookups for the other three keys, using string or bool);
verify Glyph is retained, ASI assistant and listener are authorized via
the native defaults, and PCS/GMS/SELinux/privapp enforcement unchanged.
Old existing user notification grants are managed natively, not forcibly
reset. Test boot, actual assistant/attention/captions availability and
capture fatal log if the loop recurs. No ROM build, flash or runtime
verification performed in preparing the draft.
