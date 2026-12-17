# Key management

- Private keys (Ed25519 package key, Android keystore, auditor/backend
  secrets) live only in provider secret stores / owner password manager.
  Never in git, chat, docs, or client code. Public keys/fingerprints may
  be pinned in clients and recorded here.
- Generate offline, provision via the provider's secret flow, rotate by:
  publish new public key alongside old → sign with new → pin new in app
  release → retire old after old app versions age out.
- Compromise: revoke by removing the pinned key in an app update +
  rotating the backend secret; unsigned/tampered packages already fail
  closed under `SignaturePolicy::Required`.
- Auditor secrets (`AUDITOR_CALLBACK_SECRET`, scoped
  `GITHUB_AUDITOR_TOKEN`) follow the same rule; values are never
  documented, only names and scopes.
