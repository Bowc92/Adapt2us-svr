# ADAPT2US SVR
Independent local-first surveillance video recorder and management family. Owner-confirmed successor to FreeGate NVR/DVR, FreeGate-os, Free Gates naming. Recover historical Windows, USB/ISO and VM tooling only after exact license and source review. Original goals: authorized IP camera ingest, NVR/DVR recording/playback, health reporting, event monitoring, video evidence, permissions, privacy/retention and low-cost local operation; optional reviewed AI event detection. No camera discovery, credential bypass, tracking people or actual video capture in current prototype. Validate one authorized test camera end to end before claims. Source repository remains legacy evidence, not a second active product; current video components unverified.

Audience: Authorized camera-system owners and security operators. Proposed host: svr.adapt2us.com.

```mermaid
flowchart TD
 A[Authorized camera owner] --> B[Camera enrollment and permissions]
 B --> C[Local ingest and recording - planned]
 C --> D[Recording catalog and evidence metadata]
 D --> E[Playback and retention - planned]
 C --> F[Health and event monitoring - planned]
 F --> G[Optional authorized AI adapter]
```

Architecture target; no actual remote execution, paid services, production authentication or hosting configured. Historical source recovery and license review are required. Current implementation is a local metadata foundation only.
