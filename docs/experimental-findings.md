# Experimental Findings

## 1. Experimental Scope

The study evaluates three cumulative container image
verification layers:

- L1: Image signature verification.
- L2: Image signature and authorized signer verification.
- L3: Image signature, authorized signer, and SLSA
  provenance verification.

Four attack scenarios were evaluated through five
experimental conditions, including two variants of S1.

## 2. Final Experimental Results

| Condition | L1 | L2 | L3 |
|---|---|---|---|
| S1a - Unsigned image | REJECT | REJECT | REJECT |
| S1b - Signed provenance without an independent image signature | ACCEPT | REJECT | REJECT |
| S2 - Unauthorized signer | ACCEPT | REJECT | REJECT |
| S3 - Unexpected build workflow | ACCEPT | ACCEPT | REJECT |
| S4 - Rollback | ACCEPT | ACCEPT | ACCEPT |

## 3. Scenario-Based Findings

### S1 - Mutable Tag Tampering

S1a demonstrated that an image without an image signature
or signed provenance was rejected by all three policies.

S1b demonstrated that an image without an independent
image signature but with signed provenance was accepted
by L1 and rejected by L2 and L3.

The L1 acceptance was inconsistent with the intended
signature-only verification expectation.

The exact software-level root cause of this behavior
was not established. No specific vulnerability is
claimed.

The initial measurements used a mutable tag. Two
additional measurements used direct digest references
and reproduced the same admission decisions.

### S2 - Unauthorized Signer

An image carrying a valid signature from an unauthorized
signing workflow was accepted by L1.

L2 and L3 rejected the image because the signer did not
satisfy the authorized identity requirement.

This demonstrates that signature validity alone does
not establish signer authorization.

### S3 - Unexpected Build Workflow

An image produced by an alternative build workflow and
signed by the authorized signing workflow was accepted
by L1 and L2.

L3 rejected the image during trusted provenance signer
verification.

The repository, branch, and workflow payload conditions
were not independently isolated and tested.

The findings demonstrate the additional protection
provided by trusted build provenance verification.

### S4 - Rollback

A previously authorized image with valid signatures
and provenance was accepted by all three policies.

A real deployment transition from application version
2.0.0 to version 1.0.0 was also completed successfully
in all three namespaces.

Runtime version and health endpoints confirmed the
transition.

The evaluated policies did not enforce version freshness
or rollback prevention.

## 4. Layer-Based Comparison

| Layer | Conditions | Rejected | Accepted |
|---|---:|---:|---:|
| L1 | 5 | 1 | 4 |
| L2 | 5 | 3 | 2 |
| L3 | 5 | 4 | 1 |

Compared with L1, L2 rejected two additional conditions.

Compared with L2, L3 rejected one additional condition.

Rollback remained accepted by all three layers.

These counts describe the selected experimental
conditions and must not be interpreted as general
attack prevention rates.

## 5. Measurement Consistency

The initial experimental round included 15 admission
measurements across the five conditions and three layers.

Two additional rounds included:

- 30 experimental condition measurements.
- 30 positive control measurements.
- 60 admission requests in total.
- 60 decisions consistent with the recorded first-round
  decisions.
- Zero classified technical errors.

All additional positive controls were accepted.

The additional rounds reused the same images and
policies and were not independent image builds.

S1 used different reference methods between the initial
and additional measurements.

S4 runtime deployment transitions were performed in
the initial round only.

## 6. Limitations

- Findings are specific to the evaluated tool versions,
  policies, images, and laboratory environment.
- Additional measurements reused the same image digests.
- S1 tag-based and digest-based measurements are not
  identical experimental procedures.
- The root cause of the unexpected S1b acceptance
  remains unconfirmed.
- Individual provenance payload conditions were not
  independently evaluated.
- Runtime rollback was evaluated in one experimental
  round across three namespaces.
- Performance overhead was not measured.
- The selected conditions do not represent all possible
  software supply chain attacks.

## 7. Conclusion

The experimental findings demonstrate that signature
verification, signer authorization, and trusted build
provenance verification provide complementary protection.

Increasing verification depth rejected additional
experimental conditions in the evaluated environment.

However, valid signatures, authorized signer identities,
and trusted provenance did not prevent the reintroduction
of a previously authorized image.

Additional release authorization or version freshness
policies are necessary to address rollback risks.

## 8. Supporting Evidence

- evidence/s1-tag-tampering/
- evidence/s2-unauthorized-signer/
- evidence/s3-unexpected-build/
- evidence/s4-rollback/
- evidence/repeated-trials/
- results/final-experiment-matrix.csv
- results/layer-summary.csv

The final matrix uses the recorded first-round decisions
from the repeated measurement dataset. Original
first-round evidence remains preserved separately.
