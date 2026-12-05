# Container Trust Verification Lab

Experimental Evaluation of Container Image Signature,
Signer Identity, and Provenance Verification Layers
Against Software Supply Chain Attacks.

## 1. Research Objective

This repository contains an experimental study of
container software supply chain security in DevSecOps
environments.

The objective is to evaluate the protection capabilities
and limitations of three cumulative container image
verification layers against controlled attack scenarios.

## 2. Research Questions

- Which experimental attack conditions are rejected
  by image signature verification?
- What additional protection does authorized signer
  verification provide?
- What additional protection does trusted build
  provenance verification provide?
- Which risks remain unresolved after applying all
  three verification layers?

## 3. Experimental Architecture

```mermaid
flowchart TD
    A[Application Source Code] --> B[GitHub Actions]
    B --> C[Container Image Build]
    C --> D[SLSA Provenance]
    C --> E[Cosign Image Signing]
    D --> F[GitHub Container Registry]
    E --> F
    F --> G[Kubernetes Admission Request]
    G --> H[Kyverno]
    H --> I[L1 Signature]
    H --> J[L2 Signature and Identity]
    H --> K[L3 Signature Identity and Provenance]
    I --> L[Accept or Reject]
    J --> L
    K --> L
```

The three verification policies operate in separate
Kubernetes namespaces. Each namespace represents
one cumulative verification level.

Build and signing workflows are separated to isolate
builder identity from image signer identity.

## 4. Experimental Environment

| Component | Version / Configuration |
|---|---|
| Host operating system | Windows 11 Pro |
| Processor | Intel Core i5-10300H |
| Host memory | 16 GB |
| Docker Desktop | 4.98.0 |
| Docker Engine | 29.9.2 |
| Docker Buildx | 0.38.1 |
| Kind | 0.33.0 |
| Kubernetes | 1.37.0 |
| kubectl | 1.36.1 |
| Helm | 4.3.2 |
| Kyverno | 1.20.0 |
| Kyverno Helm chart | 3.10.0 |
| Cosign experimental runtime | 3.1.6 |
| GitHub CLI | 2.106.0 |
| Python | 3.14.5 |
| PowerShell | 5.1 |
| Container architecture | linux/amd64 |
| Container registry | GHCR |
| CI/CD platform | GitHub Actions |
| Provenance format | SLSA provenance v1 |

Toolchain details and environment evidence are
available under `evidence/environment/`.

The SLSA provenance v1 predicate format does not
constitute a claim of SLSA Build Level 3 compliance.

## 5. Verification Layers

| Layer | Namespace | Verification Requirements |
|---|---|---|
| L1 | signature-lab | Image signature verification with GitHub OIDC issuer |
| L2 | identity-lab | L1 plus authorized signing workflow identity |
| L3 | provenance-lab | L2 plus signed provenance, trusted builder identity, and source constraints |

All policies use Kyverno NamespacedImageValidatingPolicy
resources with admission enforcement.

The evaluated policies do not include version freshness
or rollback prevention requirements.

## 6. Experimental Scenarios

| Scenario | Description |
|---|---|
| S1a | Mutable tag redirected to an image without signatures or signed provenance |
| S1b | Mutable tag redirected to an image with signed provenance but without an independent image signature |
| S2 | Valid image signature from an unauthorized signing workflow |
| S3 | Image produced by an alternative build workflow and signed by the authorized signing workflow |
| S4 | Reintroduction of a previously authorized application version |

S1a and S1b are two variants of the same primary
attack scenario.

The study therefore contains four primary attack
scenarios and five experimental conditions.

## 7. Repository Structure

```text
.github/workflows/    Build and signing workflows
app/                  Versioned Python application
Dockerfile            Container build definition
infrastructure/       Laboratory infrastructure
policies/             L1, L2 and L3 verification policies
evidence/
  environment/        Environment and toolchain records
  controls/           Positive and negative controls
  s1-tag-tampering/   S1 experimental evidence
  s2-unauthorized-signer/
  s3-unexpected-build/
  s4-rollback/        Admission and runtime evidence
  repeated-trials/    Additional admission measurements
results/              Comparative result datasets
docs/                 Research documentation
```

## 8. Reproduction Guide

### 8.1 Prerequisites

Install Docker Desktop, Git, GitHub CLI, Kind,
kubectl, Helm, and Cosign.

Use the versions recorded in Section 4 where possible.

Authenticate GitHub CLI if new GitHub Actions runs
or registry writes are required.

### 8.2 Clone the Repository

```powershell
git clone https://github.com/yusufcan65/container-trust-verification-lab.git
cd container-trust-verification-lab
```

The recorded experimental evidence and published
container images can be inspected without rebuilding
the original images, subject to their continued
availability.

### 8.3 Create the Kubernetes Laboratory

```powershell
kind create cluster --name container-trust-lab --image "kindest/node:v1.37.0@sha256:a1ed56cfb0e7b93589bdf97c8cd566405a265939e3620fc4f5de89adff580ae5" --wait 180s

$labContext = "kind-container-trust-lab"

kubectl --context $labContext get nodes
```

Use an isolated laboratory cluster rather than
a production Kubernetes environment.

### 8.4 Install Kyverno

```powershell
helm repo add kyverno https://kyverno.github.io/kyverno/
helm repo update

helm install kyverno kyverno/kyverno --version 3.10.0 --namespace kyverno --create-namespace --kube-context $labContext --wait --timeout 5m

kubectl --context $labContext get pods -n kyverno
```

### 8.5 Create Experimental Namespaces

```powershell
kubectl --context $labContext create namespace signature-lab
kubectl --context $labContext create namespace identity-lab
kubectl --context $labContext create namespace provenance-lab
```

### 8.6 Apply Verification Policies

```powershell
kubectl --context $labContext apply -f policies/l1-signature/l1-signature-only.yaml

kubectl --context $labContext apply -f policies/l2-identity/l2-authorized-signer.yaml

kubectl --context $labContext apply -f policies/l3-provenance/l3-provenance.yaml
```

Confirm that all three policies report Ready before
performing admission measurements.

### 8.7 Build and Signing Workflows

The repository contains four manually triggered
GitHub Actions workflows:

- `build-trusted.yml`
- `build-alternative.yml`
- `sign-trusted.yml`
- `sign-alternative.yml`

The build workflows produce container images and
signed SLSA provenance.

The signing workflows independently sign container
images by digest using Cosign keyless signing.

The recorded image digests, build run identifiers,
signing run identifiers, and verification outputs
are available in:

- `evidence/controls/trusted-build-47380701904/`
- `evidence/controls/trusted-signing-47383806542/`
- `evidence/controls/provenance-validation/`
- `evidence/controls/experiment-image-validation/`

The policies contain identities associated with the
original research repository.

Researchers using a fork or another GitHub account
must adapt the expected identities, repository
constraints, and registry references consistently.

New builds will produce different image digests and
workflow run identifiers.

### 8.8 Admission Measurements

The original experimental procedure used Kubernetes
server-side dry-run requests to record admission
decisions without creating persistent test pods.

A successful trusted-image deployment was also
verified during the pilot experiment.

The original requests, responses, image references,
and recorded decisions are preserved in the
scenario-specific evidence directories.

The S4 experiment additionally includes real deployment
transitions and application runtime verification.

Independent reproduction on a separate host has not
yet been performed.

## 9. Experimental Results

| Condition | L1 | L2 | L3 |
|---|---|---|---|
| S1a | REJECT | REJECT | REJECT |
| S1b | ACCEPT | REJECT | REJECT |
| S2 | ACCEPT | REJECT | REJECT |
| S3 | ACCEPT | ACCEPT | REJECT |
| S4 | ACCEPT | ACCEPT | ACCEPT |

### Layer-Based Summary

| Layer | Conditions | Rejected | Accepted |
|---|---:|---:|---:|
| L1 | 5 | 1 | 4 |
| L2 | 5 | 3 | 2 |
| L3 | 5 | 4 | 1 |

These counts describe only the selected experimental
conditions, not general attack prevention rates.

## 10. Measurement Consistency

The initial experimental round included 15 admission
measurements across the five conditions.

Two additional rounds included:

- 30 experimental condition measurements.
- 30 positive control measurements.
- 60 additional admission requests.
- 60 consistent admission decisions.
- Zero classified technical errors.

All additional positive controls were accepted.

S1 used mutable tag references in the initial round
and direct digest references in the additional rounds.

The additional rounds reused the same images and
policies. They were not independent image builds.

## 11. Main Findings

- Signature validity alone does not establish signer
  authorization.
- Authorized signer verification does not establish
  trusted build provenance.
- Trusted provenance verification provides additional
  protection against unexpected build workflows.
- Valid signatures, authorized identities, and trusted
  provenance do not independently prevent rollback.
- An unexpected L1 acceptance was observed for an image
  carrying signed provenance without an independent
  image signature.

The exact root cause of the unexpected L1 behavior
was not established.

## 12. Limitations

- The findings are specific to the evaluated tool
  versions, policies, and laboratory environment.
- Additional measurements reused existing image digests.
- S1 measurement procedures differed between rounds.
- Individual provenance payload constraints were not
  independently isolated.
- Runtime rollback was evaluated in one round across
  three namespaces.
- Performance overhead was not measured.
- Independent reproduction has not yet been verified.
- The selected scenarios do not represent all software
  supply chain attacks.

## 13. Research Evidence

- [Experimental findings](docs/experimental-findings.md)
- [Final experiment matrix](results/final-experiment-matrix.csv)
- [Layer summary](results/layer-summary.csv)
- [Environment evidence](evidence/environment/)
- [Control experiments](evidence/controls/)
- [S1 evidence](evidence/s1-tag-tampering/)
- [S2 evidence](evidence/s2-unauthorized-signer/)
- [S3 evidence](evidence/s3-unexpected-build/)
- [S4 evidence](evidence/s4-rollback/)
- [Additional measurements](evidence/repeated-trials/)

## 14. Conclusion

The experimental results demonstrate the complementary
protection provided by container image signature,
signer identity, and trusted provenance verification.

Increasing verification depth rejected additional
experimental conditions.

However, rollback remained possible under all three
evaluated verification layers.

Additional release authorization and version freshness
mechanisms are required to address rollback risks.

## 15. Research Repository

Author: Yusuf Can

This repository is maintained as an academic research
artifact for experimental container supply chain
security evaluation.

The experimental environment and policies are intended
for controlled research and educational use.
