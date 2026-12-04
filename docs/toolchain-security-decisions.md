# Toolchain Security and Version Decisions

## Selected toolchain

| Component | Selected version |
|---|---|
| Docker Engine | 29.9.2 |
| Docker Buildx | 0.38.1 |
| Kind | 0.33.0 |
| Kubernetes | v1.37.0 |
| kubectl | v1.36.1 |
| Helm | 4.3.2 |
| Kyverno | v1.20.0 |
| Kyverno Helm chart | 3.10.0 |
| Cosign | v3.1.6 |

## GitHub Actions

External GitHub Actions are pinned to full commit SHAs.
The selected versions and commit identifiers are recorded
in evidence/environment/github-action-pins.json.

## Cosign version selection

Cosign v3.1.6 was selected because it addresses four
security advisories identified during toolchain preparation.

The existing Windows installation of Cosign v3.1.4
was preserved.

The downloaded Windows v3.1.6 executable passed SHA256,
keyless signature, and KMS signature verification.

Windows Application Control prevented its execution.
Windows security policies were not modified.

## Local Cosign runtime

Local verification uses the official Cosign v3.1.6
Linux/amd64 container image pinned to the following digest:

sha256:513fd126c4287646111bd8e40c52ec2f49d81e7a1021ee09cef3e456c359812e

Source commit:
252f10a80ba871152a12e5ee324ad1e02c85d079

The container image passed preliminary KMS and keyless
signature verification using the existing Cosign v3.1.4.

The initial verifier version is a bootstrap trust limitation.

Cosign v3.1.6 subsequently passed a positive keyless
verification control and rejected an incorrect signer identity.

Positive control exit code: 0
Negative control exit code: 1

These are tool preparation controls, not attack experiment results.

## Kyverno security assessment

Kyverno v1.20.0 falls outside the affected version ranges
of the seven selected Kyverno security advisories.

Its source go.mod declares Cosign v3.1.3 and
sigstore-go v1.3.0 as dependencies.

The declared Cosign dependency falls within the affected
version ranges of the reviewed Cosign security advisories.

The applicability of these vulnerabilities to Kyverno's
actual verification paths has not been established.

Updating the standalone Cosign CLI does not update
Kyverno's internal verification libraries.

Kyverno v1.20.0 is retained as the selected stable release.
The dependency-related uncertainty is an experimental limitation.

## Pending operational validation

Registry signature format compatibility, GitHub artifact
attestation verification, and Kyverno admission behavior
will be evaluated during the pilot experiment.

No attack scenario results have been collected at this stage.
