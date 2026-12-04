# Trusted Image Build and Signature Validation

## 1. Purpose

This stage establishes a reference container image for
the subsequent experimental evaluation of container
supply chain verification policies.

The objective is to validate image construction,
registry availability, runtime functionality, digital
signature verification, and signer identity verification
before Kubernetes admission experiments.

These activities are preparatory controls, not attack
scenario results.

## 2. Experimental Configuration

| Parameter | Value |
|---|---|
| Repository | yusufcan65/container-trust-verification-lab |
| Registry | GitHub Container Registry |
| Repository visibility | Public |
| Package visibility | Public |
| Application version | 1.0.0 |
| Python version | 3.14.5 |
| Target platform | linux/amd64 |
| Build workflow | build-trusted.yml |
| Signing workflow | sign-trusted.yml |
| Branch | main |
| Cosign version | v3.1.6 |
| OIDC issuer | https://token.actions.githubusercontent.com |
| Source commit | 4c5f8d1a244f66e2ef4f7efe2d6c2d80cf38c6bb |

## 3. Reference Image Construction

The reference image was constructed using GitHub Actions
and published to GHCR.

Build run ID: 47380701904

Build job ID: 145207752029

Build run attempt: 1

Image tag: trusted-47380701904-1

Image digest:

    sha256:f18772fb06d303545fc6d981353fff7c32dba4c5364039eea4ea9699b3268d87

The build workflow completed successfully.

GitHub Artifact Attestations generated signed SLSA v1
provenance during the build workflow.

Provenance artifact digest:

    sha256:e7af13339c89dda1d284b1916fe54ed8e0a6f7ad91777995bb1ca9b05e8f9f63

Provenance generation and registry discovery were
observed. Independent cryptographic provenance
verification remains a separate subsequent stage.

## 4. Registry and Image Integrity

The image manifest was retrieved using both the image
tag and the immutable digest reference.

The following properties were confirmed:

- Tag and digest references resolved to the same image.
- Manifest content matched.
- Configuration digest matched.
- Target platform matched.
- The OCI image manifest contained six layers.
- The original manifest contained 1430 bytes.
- The calculated SHA256 matched the expected image digest.

The image was successfully pulled using a temporary
Docker configuration with an empty auths object.

A separate direct registry request using an anonymously
issued pull token confirmed public manifest access.

This direct request did not independently download
and validate every image layer.

Post-signing package metadata contained five version
records, including the expected image, provenance
artifact, and signature artifact.

All 11 package metadata checks and all nine anonymous
manifest access checks passed.

## 5. Runtime Functional Validation

The reference image was executed locally.

The container used UID and GID 10001 and Python 3.14.5.

| Endpoint | Expected HTTP status | Observed | Result |
|---|---:|---:|---|
| / | 200 | 200 | PASS |
| /health | 200 | 200 | PASS |
| /version | 200 | 200 | PASS |
| /invalid-endpoint | 404 | 404 | PASS |

All response content and JSON validation checks passed.

All 14 image configuration checks passed.

The container was stopped after functional testing.
Docker stop returned exit code 0.

The final container exit code was 137, with OOMKilled
reported as false. The exact termination cause was
not independently established.

## 6. Pre-Signing Negative Control

Before independent image signing, the registry
contained the SLSA provenance artifact.

No independent Cosign sign/v1 artifact was discovered.

Cosign signature verification was performed using:

- Certificate identity regular expression: .+
- GitHub Actions OIDC issuer
- The immutable reference image digest

The verification returned exit code 1 with the message
"no matching signatures exist".

This control established that the presence of the
provenance artifact alone did not satisfy the tested
Cosign image signature verification operation.

## 7. Independent Image Signing

The reference image was signed by a separate GitHub
Actions workflow using Cosign keyless signing.

Signing run ID: 47383806542

Signing job ID: 145218671726

Signing run attempt: 1

Authorized signer identity:

    https://github.com/yusufcan65/container-trust-verification-lab/.github/workflows/sign-trusted.yml@refs/heads/main

Signature artifact digest:

    sha256:d6c7555575503dae9979724341b2a3447bce79de593e0495ef6ac522a40e3194

The image digest remained unchanged.

The original provenance artifact remained discoverable
after signing.

The signing workflow completed successfully, and all
nine signing run validation checks passed.

## 8. Independent Signature Verification Controls

Independent verification was performed using the
digest-pinned Cosign v3.1.6 container image:

    ghcr.io/sigstore/cosign/cosign@sha256:513fd126c4287646111bd8e40c52ec2f49d81e7a1021ee09cef3e456c359812e

| Control | Expected | Observed | Exit code |
|---|---|---|---:|
| CTRL-PRE-SIGNING-01 | REJECT | REJECT | 1 |
| CTRL-SIGNATURE-01 | ACCEPT | ACCEPT | 0 |
| CTRL-IDENTITY-01 | ACCEPT | ACCEPT | 0 |
| CTRL-IDENTITY-02 | REJECT | REJECT | 1 |

The positive signature control used a broad certificate
identity regular expression with the GitHub Actions
OIDC issuer.

The positive identity control required the exact
authorized signing workflow identity.

The negative identity control required the alternative
signing workflow identity while verifying the same
reference image.

All four controls produced the expected decisions.

All 16 consolidated verification checks passed.

The negative identity control is not the unauthorized
signer attack scenario. No alternative signer was used
to sign the reference image in this stage.

## 9. Evidence Management

Original evidence inventory:

| Directory | Files | Bytes |
|---|---:|---:|
| trusted-build-47380701904 | 12 | 136283 |
| pre-signing-47380701904 | 3 | 3246 |
| trusted-signing-47383806542 | 5 | 55384 |
| signature-verification-47383806542 | 4 | 9769 |
| ghcr-package-validation | 5 | 7369 |
| Total | 29 | 212051 |

All original evidence files were subjected to SHA256
integrity checks.

Git text conversion was disabled for the five original
evidence directories using targeted .gitattributes rules.

The global Git configuration was not modified.

An automated sensitive information scan covered all
29 original evidence files using ten pattern categories.

No configured sensitive information patterns matched.

AI-assisted content review covered both original
workflow logs and the exported contents of the
remaining 27 evidence files.

No exposed credentials were identified within the
scope of the review.

The publication review was recorded separately in:

    evidence/controls/evidence-publication-review.json

Git index and blob integrity verification remain
subject to the subsequent staging review.

## 10. Methodological Limitations

- These controls validate Cosign CLI behavior, not
  Kubernetes admission decisions.
- Independent cryptographic provenance verification
  has not yet been completed.
- None of the four attack scenarios has been executed.
- The application version marker is not a trusted
  security assertion or freshness mechanism.
- OCI labels are not substitutes for verified provenance.
- Artifact discovery is not cryptographic verification.
- GitHub Actions logs were collected through the CLI
  and are not original downloadable log archives.
- PowerShell character encoding and stderr representation
  artifacts were preserved in the evidence.
- The BuildKit image was not digest-pinned in the workflow.
- Enabled BuildKit entitlements do not demonstrate
  that those entitlements were used during the build.
- The observed main branch protection status was false.
- The laboratory configuration is not a production
  security configuration.
- Sensitive information scanning and content review
  cannot guarantee the absence of every possible secret.
- Public manifest access does not independently establish
  anonymous retrieval of every image layer.

## 11. Stage Outcome

Reference image construction: PASS

Image integrity validation: PASS

Runtime functional validation: PASS

Independent image signing: PASS

Independent signature verification: PASS

Signer identity verification controls: PASS

Evidence security review: PASS

Independent provenance verification: PENDING

Kubernetes admission verification: NOT TESTED

Attack scenario execution: NOT STARTED

The reference image is prepared for subsequent
provenance verification and admission policy evaluation.

This document records observed preparatory results
and does not establish attack prevention effectiveness.