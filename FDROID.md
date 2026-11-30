# F-Droid integration

The official full F-Droid client (org.fdroid.fdroid) is a normal presigned product app, not a privileged app. No Privileged Extension or custom grants are included. The APK is committed to Git; Android builds do not download it. The update workflow runs weekly and on demand, selects the official recommended release, refuses downgrades, verifies the APK's official signing certificate, package and version code, and records the SHA-256 in cicd/fdroid-release.json. Future updates are proposed on separate branches as PRs. Repository Actions settings must permit PR creation for this to work. Review update PRs before merging. Do not combine this module with another FDroid module from vendor/partner_gms.

CI runs `python3 cicd/update-fdroid.py --check` on pushes and pull requests. This offline check verifies the bundled APK signature and package identity, compares its actual version code, version name, SHA-256, signer and expected source URL against `cicd/fdroid-release.json`, and fails on missing or stale metadata. The updater runs the same check before looking for a new release, even if the current version is already recommended (or newer). It deliberately fails rather than silently rewriting inconsistent metadata; investigate any mismatch before correcting it. The update workflow also verifies the final bundle before proposing an update PR.

Signing key source: https://f-droid.org/docs/Release_Channels_and_Signing_Keys/

## Additional repository

IzzyOnDroid is preconfigured and enabled for the official F-Droid client using `/product/etc/org.fdroid.fdroid/additional_repos.json` (F-Droid 2.x). The official F-Droid repository remains available. The certificate is pinned to the SHA-256 fingerprint published at https://apt.izzysoft.de/fdroid/index/info: `3BF0D6ABFEAE2F401707B6D966BE743BF0EEE49C2561B9BA39073711F628937A`. The full DER certificate was obtained from the upstream repository index and verified against this fingerprint before inclusion. No APK modifications, permissions or build-time downloads are needed. Users can disable the additional repository in F-Droid settings. Existing installations may retain their repository preferences.
