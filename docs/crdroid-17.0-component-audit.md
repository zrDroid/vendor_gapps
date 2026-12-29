# Minimal GApps: crDroid 17.0 integration review (2026-12-29)

## Scope and evidence

The base is the clean `zrDroid/vendor_gapps:17.0` at `68db0aa`, not
the previous zrDroid PR tree. Selected original binary files are unchanged.
Only the official F-Droid APK and its previously validated repository metadata
are reused from existing Git blobs. No history rewrite or foreign commit reconstruction.

The effective upstream manifest was resolved by reading
[default.xml](https://github.com/crdroidandroid/android/blob/ab72818a7c912dd20451d3331070999014eec691/default.xml),
[snippets/crdroid.xml](https://github.com/crdroidandroid/android/blob/ab72818a7c912dd20451d3331070999014eec691/snippets/crdroid.xml)
and [snippets/lineage.xml](https://github.com/crdroidandroid/android/blob/ab72818a7c912dd20451d3331070999014eec691/snippets/lineage.xml).
These name 1,253 distinct active project paths (comments excluded), with
LineageOS 24.0 as the default, crDroid forks at 17.0, and AOSP
android-17.0.0_r1 where specified. The relevant actual repositories and
build paths, not just vendor/addons and vendor/lineage, were checked:

| Manifest path | Relevant source |
| --- | --- |
| vendor/lineage | [common.mk](https://github.com/crdroidandroid/android_vendor_crdroid/blob/0e8f5c74b6a1b3f3943cdee0f170669e29626134/config/common.mk), [partner_gms.mk](https://github.com/crdroidandroid/android_vendor_crdroid/blob/0e8f5c74b6a1b3f3943cdee0f170669e29626134/config/partner_gms.mk), crdroid.mk and actual common/no-rro overlays |
| vendor/addons | [config.mk](https://github.com/crdroidandroid/android_vendor_addons/blob/66876255a06dfc66c8f210f1e869514c6c9056b1/config.mk), product sysconfig and fsverity certificate |
| build/make; build/soong | [android_build 7e64a10](https://github.com/crdroidandroid/android_build/tree/7e64a10addedeafe99bb2d7563fdcd042c485243), native product modules and partition selection; Soong cf0680a and local generated definitions |
| frameworks/base | [5072ce2](https://github.com/crdroidandroid/android_frameworks_base/tree/5072ce2eb0050af55ffa05da7264912e596cbd1b), core/res config and manifest, SystemConfig, AppIdPermissionPolicy, native settings provider and EmergencyInfo allowlist |
| packages/modules/Permission | [6a48230](https://github.com/crdroidandroid/android_packages_modules_Permission/blob/6a48230452a7f839ee222ce4ee185046c7dd10b2/PermissionController/res/xml/roles.xml) (roles; see exact branch revision 6a48230452a7f839ee222ce4ee185046c7dd10b2) |
| packages/apps/Settings | [8b39cde](https://github.com/crdroidandroid/android_packages_apps_Settings/tree/8b39cde346e17185142000ad162e61dd08146088), Bluetooth BlockingPrefWithSliceController, Settings resources |
| packages/apps/SetupWizard | [8bd2107](https://github.com/crdroidandroid/android_packages_apps_SetupWizard/tree/8bd21075646d5938518864be43b48b87302ef2be), app/Android.bp, manifest, config_partner.xml, PartnerReceiver, plus LineageOS external/setupcompat partner config |
| packages/inputmethods/LatinIME | [b634ded](https://github.com/crdroidandroid/android_packages_inputmethods_LatinIME/blob/b634ded907f54f12475ac350b381bfd144cea519/java/Android.bp) |
| packages/apps/Dialer | [eb0cc15](https://github.com/crdroidandroid/android_packages_apps_Dialer/tree/eb0cc15c1b35149b4fad4a6344114796315ab1ae), native Dialer (no Google Dialer shared-library dependency) |
| Contacts / ContactsProvider | LineageOS lineage-24.0 DefaultAccountManager, framework default-account permission and known signer configuration |
| packages/apps/EmergencyInfo | [LineageOS lineage-24.0 Android.bp](https://github.com/LineageOS/android_packages_apps_EmergencyInfo/blob/lineage-24.0/Android.bp), required native system_ext permission module |

This is a source/artefact review of relevant integration paths, not a claim
that every one of the 1,253 platform projects was compiled or exhaustively audited.
The buildbot's current `src/build.sh` uses the WITH_GMS adapter for the
ARM64 vendor makefile; no buildbot or device changes.

## Decisions for all auxiliary components

| Component (original vendor_gapps unless stated) | Decision and reason |
| --- | --- |
| libjni_latinimegoogle.so (ARM and ARM64) | Remove. Native crDroid LatinIME's java/Android.bp defines the same JNI module with both embedded ABI files and includes it in LatinIME. No competing preferred library. |
| com.google.android.dialer.support.jar and XML | Remove. The 946-byte JAR contains only a tiny legacy GoogleDialerSupport dex class; the XML documents the pre-O Play Store update compatibility shim. Native crDroid Dialer does not use it, and addon dialer_experience.xml already provides com.google.android.apps.dialer.SUPPORTED if Google Phone is later installed. |
| gms_fsverity_cert.der | Remove. Addons config.mk installs the identical blob (Git SHA 4f37e1ad9b623d7af15b765e3e0d627b989fd7df) into the same product fsverity path. |
| google-hiddenapi-package-allowlist.xml | Remove. Every original package entry occurs in the native addons google-hiddenapi-package-whitelist.xml; no unique entry remains. |
| google.xml | Remove. Comparing canonical element trees against addons google.xml (installed as google-addons.xml) leaves only ambient-streaming power exception and verifier install-in-user-type, both for separate, nonincluded packages. GMS and Play Store power/data/location, backup whitelist, installer ownership, rollback and broadcast rules stay native. |
| allowed_apex_com.google.android.gmssystem.xml | Keep both vendor-APEX update and staged-installer rules; required to update the selected GMS APEX via Play Store, not provided by the checked native sources. |
| d2d_cable_migration_feature.xml | Remove. GoogleRestore and Google SetupWizard are excluded; do not advertise the Google cable migration UI. The real GMS D2dTransportService and BackupTransportService remain in the APEX; native addon transport allowlist remains. |
| sysconfig-mtg.xml | Reduce to android.software.game_service and com.google.android.feature.GMS_GAME_SERVICE. Actual GMS APK declares GameService and GameSessionService bound with BIND_GAME_SERVICE. Contextual Search comes from native contextual_search.xml; Google Build, Google Experience and Exchange feature come from native google_build.xml. Do not alter native features. |
| wellbeing.xml | Keep. Selected Wellbeing's feature flag is needed and not supplied by the reviewed native product configuration. Both ABIs include Wellbeing. |
| gapps.rc | Reduce. Preserve original GMS version property; crDroid config/crdroid.mk already supplies ro.opa.eligible_device=true. |
| default-permissions-google.xml | Remove. All exceptions concern non-selected packages (Restore, Assistant, ActionsService, TalkBack, Google DeskClock, Meet/Tachyon, Photos, print recommendation, standalone verifier). No default permission change to the selected apps. |
| default-permissions-mtg.xml | Keep existing certificate-bound Android Auto/Gearhead runtime defaults. Original digest FD:B0:0C:43:…:EE:DF matches the first signer in the actual AndroidAutoStub APK signing lineage; no broader grant or signature bypass. |
| privapp-permissions-mtg.xml | Remove. Only the excluded Google Search/Velvet package is named. |
| privapp-permissions-google-product.xml | Reduce to the five actual product APKs: Play Store, Family Link, Wellbeing, Android Auto, Partner Setup. The original GMS product grant/deny block is redundant: both extracted native APEX files contain every one of its 122 entries, with matching grant versus deny, in etc/permissions/privapp_allowlist_com.google.android.gmssystem.xml (136 entries each). Framework SystemConfig and AppIdPermissionPolicy load APEX-specific allowlists. No removed GMS privilege. Preserve each retained package's original complete grant block, including its upgrade allowances. |
| privapp-permissions-google-system_ext.xml | Reduce to GSF. Feedback and Google SetupWizard are not shipped; native EmergencyInfo is platform-signed and requires privapp_whitelist_com.android.emergency, whose framework XML covers all five original duplicate grants. |
| GmsSettingsProviderOverlay | Remove. Exact def_backup_transport value comes from crDroid vendor/lineage overlay/common/frameworks/base/packages/SettingsProvider/res/values/defaults.xml. |
| GmsSetupWizardOverlay | Remove. It targets org.lineageos.setupwizard, not Google SetupWizard. Native crDroid SetupWizard app/src/main/res/values/config_partner.xml already declares both dynamic-color booleans. The other three names have no native SUW resource declarations or corresponding references in its current source; no matching strings in the inspected GMS dex. Keep native partner customisation and LineageSetupWizard, not an additional overlay. |
| GmsSettingsOverlay | Keep all four BT slice action/extra strings. Native Settings config has empty values, and BlockingPrefWithSliceController reads these and rejects empty actions/extras. Actual GMS APK includes both corresponding action strings and the FastPairSliceProvider authority. Removing would regress Fast Pair integration. |
| GmsOverlay | Reduce to selected-app integration (below). |
| F-Droid and additional_repos.json | Keep official presigned non-privileged 2.0.3 APK; IzzyOnDroid enabled and certificate-pinned. No separate privileged extension or grants. No new updater/workflow added. |

### GmsOverlay resource-level decisions

- Retain the package-query list including native Settings and SettingsProvider
  plus Play Store/GMS; shared-account list adds Play Store to native Settings.
- Retain the Automotive Projection, Wellbeing and Game Service roles; native
  PermissionController role definitions use these framework config hooks.
  `config_defaultWellbeingPackage` is now redundant because the native framework
  references `@string/config_systemWellbeing`.
- Retain original GMS persistent-data package (no FRP weakening), credential manager
  hybrid, enabled and primary password/passkey services (verified exact component
  names in the original GMS manifest), Family Link default profile-owner receiver
  and system supervision package (verified original GMS receiver and actual
  FamilyLink APK package). Keep Wellbeing exemption from suspension and GMS/
  Wellbeing DND access, additionally preserving native com.android.camera2 DND
  default rather than overwriting it.
- Retain Google-account eligibility and known signer for setting the default
  contacts account: native ContactsProvider DefaultAccountManager consumes the
  list; actual GMS APK requests SET_DEFAULT_ACCOUNT_FOR_CONTACTS and its signing
  lineage includes the configured F0FD6C5B… certificate. No sync adapter is added,
  so this does not assert Google Contacts sync is available.
- Remove default Assistant, default Speech Recognizer, Google TalkBack service
  and CloudDPC-specific device-policy holder/updater overrides: their target apps
  are not included. Native default roles remain unchanged. The separate Family
  Link supervision role is retained.
- Remove priority-only DND dialer overlay, which only added excluded Google
  Dialer to the native exemptions. Keep the native exemption list.
- Remove all four Contextual Search resources: crDroid overlay/no-rro declares
  the same values; native feature and optional user-installed app are unaffected.
- Remove stale saved-device component pointing at
  com.google.android.gms.nearby.discovery.devices.SavedDevicesSettingsActivity:
  that activity is absent from both current GMS manifests. GMS declares
  DevicesListActivity with SAVED_DEVICES_SETTING; Settings native Fast Pair
  slice and the four GmsSettingsOverlay actions/extras stay available.
  No speculative replacement or new Java/ROM change.

## Static verification and limits

- Inspected both original split GMS APEX ZIPs, extracted their EROFS payloads,
  read the internal allowlists and actual APK manifest/permissions for each ABI;
  checked selected original common apps, FamilyLink and split Play Store with
  aapt2. Compared requested signature|privileged permissions to the actual
  crDroid frameworks/base manifest and the retained external/native APEX grants.
  The selected packages have no missing requested framework privileged grants
  in this comparison. All existing retained package grants remain unchanged;
  this is not a device boot/permission-enforcement claim.
- Native LatinIME both ABI prebuilt declarations, EmergencyInfo required module,
  native role and overlay resource declarations, relevant source and install
  paths checked. XML, package lists and generated outputs checked; no
  build, merge or binary changes to retained Google artifacts.
- F-Droid signer and SHA-256 verified from original APK; package/version/ABI
  inspected with aapt2; Izzy certificate fingerprint matches configured DER.
- Future native device acceptance: clean boot and GMS APEX update, Play login,
  Family Link, Digital Wellbeing, Android Auto update/connection, passkeys,
  Fast Pair, native SetupWizard and first-run F-Droid repo list on ARM/ARM64.
  Existing native device and vendor settings remain unchanged.
