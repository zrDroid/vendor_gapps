# Android System Intelligence and Private Compute Services (ARM64)

One shared ARM64 integration for Land, Sweet and Spacewar. The existing
`WITH_GMS` adapter, F-Droid, IzzyOnDroid, core Google packages and native
LineageSetupWizard are unchanged. No pure ARMv7 package is added.

## Exact inputs

The user supplied the following unmodified Google-signed files; neither
the outer APKM container nor its mirror signature is used as an Android
application.

| Package | Version | Minimum/target API | Input SHA-256 |
| --- | --- | --- | --- |
| com.google.android.as | C.10.playstore.oemfull.1033435992 (17013080) | 37 / 37 | 62e81b258f3c073ec9668afaa6a851160e31417f63ad265c3089c4f153896ab9 |
| com.google.android.as.oss | 1.0.release.1007995782 (152997) | 36 / 36 | 7fe17c4aa47d4283fad7600eacf2d7e100332e4439928d8a63bc0d3fc785ce91 (complete APKM) |

Source metadata: [ASI OEM ARM64](https://www.apkmirror.com/apk/google-inc/device-personalization-services/android-system-intelligence-c-10-playstore-oemfull-1033435992-release/),
[PCS ARM64](https://www.apkmirror.com/apk/google-inc/private-compute-services/private-compute-services-1-0-release-1007995782-release/).
The Android APK signatures were verified with apksigner at API 37. ASI
Google signer SHA-256: `3af39ab967aaa5d279e49b5f769cb66e40799838bc8799343ee57ae435d2455b`.
All 30 PCS APKs match Google signer
`071f09456bf1a8e8ad2e808ffe6a0ebc13582a7e6f9aba13e47280ad9a85d833`.
PCS explicitly allows the actual ASI signer in its manifest. These
checks establish artifact identity/integrity, not a new redistribution license.

## Packaging and dependencies

- ASI is a standalone original APK; all embedded native libraries are
  AArch64. PCS requires both the ABI and density split types. Its base APK
  and all 29 original signed configuration splits (ARM64, three density
  and 25 language splits) are retained; all have the same package name
  and version code. The ARM64 split carries its six native libraries.
  ELF DT_NEEDED entries are standard Android libraries; no hardware-
  specific vendor library is added. Both apps declare only optional
  androidx.window.extensions and androidx.window.sidecar shared libraries.
- PCS is packaged as a native Soong `android_app_set`: the original
  individually signed APKs are stored byte-for-byte in an APK set with
  a newly generated `toc.pb`, using the actual
  [Soong bundle proto schema](https://github.com/crdroidandroid/android_build_soong/tree/17.0/cmd/extract_apks/bundle_proto).
  One install-time base module is targeted to ARM64 and SDK >= 36.
  Base is named `splits/base-master.apk`, remaining entries
  `splits/base-<config-name>.apk`; their real manifest split IDs are
  recorded. This fixed complete ARM64 set includes all supplied density
  and language configurations so Soong does not discard required
  density or language splits. No APK merging, modification or re-signing. The original crDroid 17 Soong
  `extract_apks` utility was exercised locally with API 37 and ARM64/ARMv7:
  the base and all 29 additional APKs were byte-identical to their
  inputs, and all 30 certificate entries were marked PRESIGNED/product.
  The containing APKS SHA-256 is
  `cb8273642b6074582caae75b15a84e96f17fe1b9c88ff27118c9cfe6eabd9020`.
- PCS references some optional Google integrations (including AICore and
  Pixel Relationships) but does not declare them required shared
  libraries. AVF capability is device-dependent; no new AVF service is
  enabled. No Google Search, AICore, Google TTS, Assistant or other
  proprietary packages are added. Google describes PCS as the
  [Private Compute Core network bridge](https://support.google.com/pixelphone/answer/12112173).
- Native crDroid SystemIntelligenceConfigOverlay, PermissionController
  roles and addons sysconfig allow-associations are reused. The existing
  product privapp XML adds only 20 ASI and 5 PCS permissions declared in
  the APK and marked privileged in the current framework manifest.
  ASI's new ACCESS_TEXT_CLASSIFIER_BY_TYPE is requested and privileged
  in Android 17; 10 historical ASI grants it does not request are not
  restored. No additional runtime default grants or global policy changes.

## Effective ASI overlay

The exact OEM APK declares these 7 of the 15 component references from
crDroid's [native overlay](https://github.com/crdroidandroid/android_vendor_addons/blob/17.0/rro_overlays/SystemIntelligenceConfigOverlay/res/values/config.xml):
App Prediction, Attention, Augmented Autofill, Content Capture, Content
Suggestions, On-device Speech Recognition and System Captions Manager.
A real text classifier and PCC service are also declared. Actual
availability depends on runtime conditions and models.

The OEM APK does not declare the configured Ambient Context consent and
detection classes, Field Classification, Rotation Resolver, Search UI,
Smartspace, Translation or Wallpaper Effects generation services. The
existing product GmsOverlay (priority 1337; native addon priority 9)
restores only these eight resources to their empty upstream defaults.
No fake components or additional overlays. The separate pre-existing
Google Search music-recognition reference is not an ASI dependency and
is outside this change. Neither a Pixel APK nor a device spoof is used.

## Remaining acceptance

Static signature, ABI, manifest, config and generator verification only.
No ROM build, installation, or device acceptance was performed. Confirm
AIDL/framework service binding, automatic permission enforcement,
native system features, PCS model access and existing GApps in the normal
device acceptance. No claim is made that every Pixel-only feature is
supported.

## Original PCS APK SHA-256 values

```text
acf81c43a7f5163ea0382f3e98035dc7f810c1c3bf5d1ea097943b7ba1a89586  base.apk
8ce7e8fb31dc9180e62bbdc329d3e7fb4143283cabf3ce73e7955ffca84285a0  split_config.ar.apk
1860d10abfc45dc72d53aca0f84bdef59030adb0c3561878b9149127d844d1e0  split_config.arm64_v8a.apk
1222d2dc658c508a448cae10ecd46a76c850e0fc28bfd18017ff0c662571855a  split_config.de.apk
5f57201af949c38bb65d94c08d3e8858e080f61bd83edb0a8d4959072f0b0575  split_config.en.apk
eefafec29a3f36ba6b2a6c1293f10d45a3e84f2bdbb5a031f2518dd1ca802fc0  split_config.es.apk
7b15643ffd69f2370b88e896a7de6445978d3f8250f6440e27e3a581535113a4  split_config.et.apk
4bb9f8370cf31154703af3b62f005738c3683555aacda439a41573b751933de0  split_config.fi.apk
2677c2dac0c3963021eabee610c0e4fde31b1e4092b6820da733b59182b3e16d  split_config.fr.apk
2ac013afbeab2c4a09ffe3296a89ddee8e874aca621644e8df8656849caa4d7b  split_config.hi.apk
9616795322d04f1e4030d47e4b0a3661f48a2f3f733c352d0c9a23b69041207c  split_config.hu.apk
6782c0a99f76907d63966762f831cddf5b6d9f2b7a1810b55444f9387b66b391  split_config.in.apk
20b62c9a62401862a8d16bfc138d704385e1d946f65281b3e4ad0a48790208ad  split_config.it.apk
f17e532a3dfd01255ad72fc34ad1e7831b7a4eedfacdf9d374ccb3872b945d65  split_config.iw.apk
fd44070c597ef3cf4f3ec758e8220a0416c06efe56de8ba2c1f3bb3f68457b2b  split_config.ja.apk
8c8116d379de7739d64b18496361779e8bcf22c3f8bd93a721493e598d4455aa  split_config.ko.apk
8f3e695b7e5f312741655102b7c81074692da75f4cd34d80876bdf02b236ec2c  split_config.mdpi.apk
3de833471c6b8d73a631034582cfb178bbba29deae5a4aa4b543ce4c67fd59d4  split_config.ms.apk
296695a48f0a84824083d634204312b503c587d0f0a3854c5851f0455826f6bf  split_config.nl.apk
900d468d0e53f1415f72ff7306d757e1376c8952a7c7246a4165e996494279cd  split_config.pl.apk
603efa32bbe0c8db055e57689c989afff23b8388132dbab07e33ea926d3e40e2  split_config.pt.apk
8c39c09903c1bc6fcb7415189cf943635efd997f337853a436da998543d92e74  split_config.ru.apk
ad97ed085fc3a6dcc22fce36cacc28decd22977896064ad0870ac8d18deffc3f  split_config.sv.apk
e5e3ed94f593e74e24621e636e417fdfc0b838ae6dd08f903b4bad06ed626fcb  split_config.th.apk
d0f3a1cbf548772779bab724c798a774483a48711b2b6975fad67bec1bb23979  split_config.tr.apk
6dba445ac1db78662121d4d07b74cff42f28e61336881b1c6c8e11a12c24c7c0  split_config.uk.apk
1c7a242c3e2ec5ad1f376b9df4ea2e0195bd84e6ad3f7e7560d4f37f7c6c672f  split_config.vi.apk
f63c5a3dc63fda8551e44c5648b36be1fd3b3987e770696db7f2283d1f033f36  split_config.xhdpi.apk
ea22aba0cf4316f39d81b74fec6f60ce65ffd4f893eb6b4127d2feb69a35e67c  split_config.xxhdpi.apk
01ecdd28de3dbb553a9112704cc64ea359abf3822c2e6c58dc38cca5208d3c66  split_config.zh.apk
```
