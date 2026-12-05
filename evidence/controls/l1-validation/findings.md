# L1 Validation Findings

- Trusted signed image: ACCEPT
- Alternative signer image: ACCEPT
- Unsigned image with signed provenance: ACCEPT (unexpected)
- Unsigned image without provenance: REJECT

The unexpected acceptance was reproduced during preliminary testing.
Signed provenance may influence signature verification.
The exact root cause has not been confirmed.

Kyverno v1.20.0 is retained without source code modifications.
Both unsigned image variants will be evaluated within S1.
These findings are preliminary controls, not final attack results.
