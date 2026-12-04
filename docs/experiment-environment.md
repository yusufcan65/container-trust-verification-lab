# Experimental Environment

## Research Repository

- Repository: yusufcan65/container-trust-verification-lab
- Initial branch: main
- Environment inventory date: 2026-12-04

## Host Hardware

| Component | Specification |
|---|---|
| CPU | Intel Core i5-10300H @ 2.50 GHz |
| Physical cores | 4 |
| Logical processors | 8 |
| Available physical memory capacity | 15.87 GiB |
| Free disk space at initial inspection | 316.95 GiB |
| Hypervisor | Active |

## Host Software

| Component | Version |
|---|---|
| Operating system | Windows 11 Pro |
| Windows build | 26200 |
| PowerShell | 5.1 |
| WSL | 3.0.5.0 |
| WSL mode | WSL 2 |
| Git | 2.56.0.windows.2 |
| Docker Desktop | 4.98.0 |
| Docker Engine | 29.9.2 |
| Docker Buildx | 0.38.1 |
| Python | 3.14.5 |
| Kind | 0.33.0 |
| kubectl | 1.36.1 |
| Helm | 4.3.2 |
| Cosign | 3.1.4 |
| GitHub CLI | 2.106.0 |

## Docker Resources

- Operating system: Linux
- Architecture: x86_64
- Logical CPUs: 8
- Memory: 8258224128 bytes

## Selected Experimental Stack

| Component | Selected version or method |
|---|---|
| Kubernetes | v1.37.0 |
| Kyverno | v1.20.0 |
| Kyverno Helm chart | 3.10.0 |
| Container registry | GitHub Container Registry |
| CI platform | GitHub Actions |
| Image signing | Cosign keyless signing |
| Signing identity | GitHub Actions OIDC |
| Provenance generation | GitHub Artifact Attestations |
| Provenance format | SLSA Provenance v1 |
| Policy type | NamespacedImageValidatingPolicy |
| Policy language | CEL |

## Kubernetes Node Image

kindest/node:v1.37.0@sha256:a1ed56cfb0e7b93589bdf97c8cd566405a265939e3620fc4f5de89adff580ae5

## Experimental Isolation

A dedicated Kind cluster will be created for this research.
Previous experimental clusters will not be reused.

## Pending Validation

The selected experimental stack is not yet operationally validated.

The following checks must be completed before formal experiments:

- Cosign registry storage format compatibility.
- Kyverno verification of Cosign keyless signatures.
- GitHub Artifact Attestation trust configuration.
- Cryptographic verification of SLSA provenance.
- Verification of provenance subject digest and build identity.
- Positive and negative admission control tests.

## Evidence

Raw host environment information is stored in:

evidence/environment/host-environment.txt

The final deployed environment and policy configurations will
be recorded after installation and pilot validation.
