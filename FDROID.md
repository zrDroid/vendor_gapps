# F-Droid integration

The official full F-Droid client (org.fdroid.fdroid) is a normal presigned product app, not a privileged app. No Privileged Extension or custom grants are included. The APK is committed to Git; Android builds do not download it. The update workflow runs weekly and on demand, selects the official recommended release, refuses downgrades, verifies the APK's official signing certificate, package and version code, and records the SHA-256 in cicd/fdroid-release.json. Future updates are proposed on separate branches as PRs. Repository Actions settings must permit PR creation for this to work. Review update PRs before merging. Do not combine this module with another FDroid module from vendor/partner_gms.

Signing key source: https://f-droid.org/docs/Release_Channels_and_Signing_Keys/
