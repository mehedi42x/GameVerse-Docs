# Package signing

Authenticity model (detail: `PACKAGE_SIGNATURE_ENFORCEMENT.md`, extracted
from the platform repo): **Ed25519 over the lowercase hex SHA-256 content
hash** of the published package. `.gvpkg` hashes prove integrity only;
the signed manifest hash proves who published it. Legacy HMAC is
server-side metadata — clients never pretend to verify it. Signature
section type 5 in `.gvpkg` v2 stays reserved/unused.

- Backend emits `signatureEd25519` + `signaturePublicKeyHex` only when
  `PACKAGE_ED25519_PRIVATE_KEY_PKCS8_B64` /
  `PACKAGE_ED25519_PUBLIC_KEY_HEX` are provisioned (Worker secrets/config).
- Native host: `SignaturePolicy::Required` by default, pinned public
  keys only; unsigned/malformed/unpinned/tampered manifests fail before
  download/install. Kotlin host mirrors this and fails closed while the
  pinned-key list is empty.
- No production key exists in any repo and none is invented here.
  Until the owner provisions keys and pins the public key in the app,
  do **not** claim live signature enforcement.
- Rollout: generate keypair offline → set backend secrets → pin public
  key in app/native trust → publish signed manifests → verify
  tamper/unsigned refusal on device. See `KEY_MANAGEMENT.md`.
