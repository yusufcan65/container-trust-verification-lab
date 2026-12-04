# Local Container Validation

## Purpose

Validate the local application images before introducing
registry, signature, identity and provenance verification.

## Observed Results

- Both image builds completed with exit code 0.
- Both images use the same pinned Python base image.
- Both images use the linux/amd64 platform.
- Both images have identical filesystem layers.
- Image identifiers and version configurations differ.
- Both containers run with UID 10001 and GID 10001.
- All functional HTTP tests returned the expected responses.

## Technical Observations

- Windows PowerShell displayed stderr access logs as
  NativeCommandError records during evidence collection.
- The original evidence file was preserved.
- Both containers exited with code 137 after docker stop.
- Docker reported OOMKilled=False for both containers.
- Forced termination after the stop timeout is the likely
  explanation, but the exact signal sequence was not verified.
- Graceful application shutdown is outside the experimental scope.

## Scope

- Local builds intentionally disabled provenance and SBOM generation.
- These local images are preparation artifacts, not the final
  registry-hosted security experiment images.
- Version differences are configuration-based, not source-code changes.
- Signature, signer identity and provenance verification
  have not yet been tested.
