# Release signing (Android)

Status: **blocked on owner credentials** — the shipped APK is a debug
build (`apk-latest`); no release keystore exists in any repo and none
must ever be committed.

When the owner provides/creates release credentials:
1. Generate the upload keystore offline; store it + passwords in the
   owner's password manager / CI secrets only (never chat, never git).
2. Configure the Android release build to sign with it via CI secret
   injection; keep `versionCode` bumping by workflow run number and the
   Settings build stamp so builds stay distinguishable.
3. Verify: signed APK installs over the previous release, signature
   fingerprint recorded here (public fingerprint only), rollback =
   previous signed build.
4. Play/App Links (assetlinks) need the signing-certificate SHA-256
   fingerprint + own domain — both owner decisions.

Package signing (Ed25519, `PACKAGE_SIGNING.md`) is separate from APK
release signing; both are required for a commercial release.
