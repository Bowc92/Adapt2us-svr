# SVR and FreeGate lineage
**Architecture reconciliation — 2026-12-13.** Target design, not a production audit. Historical references are not competing product requirements. Current owner decisions and framework v1.1 govern.

Preserve FreeGate NVR/DVR, Free Gates, FreeGate-os, Surveillance/Security historical direction. Legacy repo remains historical source; recorded installation/USB/ISO/VM utilities are recovery candidates after license and exact source review. SVR owns authorized camera enrollment, local ingest, recording/playback, retention, health, events, evidence, privacy and access policy. Start with authorized lab camera and verified end-to-end recording. No unauthorized camera discovery, covert monitoring, credential bypass or tracking people. Current metadata prototype is not a camera recorder.

## Recovered architecture (Mermaid reconstruction)
```mermaid
flowchart TD
 A[Authorized camera operator] --> B[Camera enrollment and policy]
 B --> C[Local authorized camera ingest]
 C --> D[Recording and retention]
 D --> E[Evidence catalog and provenance]
 D --> F[Permissioned playback and export]
 C --> G[Health and event monitoring]
 G --> H[Optional reviewed AI adapter]
 G --> I[Audit and recovery]
```

## Historical register references
- P013 — ADAPT2US SVR (historical status: PLANNED)
- P014 — FreeGate-os (historical status: PARTIALLY WORKING)

These are scoped summaries and reconstructed diagrams, not a complete verbatim chat export. Retain original documents and existing repo architecture, test evidence, source, branches and licenses. Recover unavailable files in authorized private staging; never infer a source migration or current runtime readiness from this record. No production writes or paid resources. Product-owned data and independent operation take priority; use versioned authenticated adapters.
