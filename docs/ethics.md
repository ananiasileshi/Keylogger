# Ethics & Legal Statement (include this in your thesis)

## 1. Purpose
This project is **defensive and educational**. Its objective is to *improve detection* of
keylogging activity. The keystroke-capture component exists solely as a controlled baseline
against which detection rules (YARA, Sigma, Sysmon) are developed and evaluated.

## 2. Legal scope
- All testing is performed **exclusively on systems I own and control** (isolated lab VMs).
- No software is deployed to any device owned by another person or organization.
- No device is accessed without explicit written consent.
- Under computer-misuse and privacy law — including Ethiopia's computer-crime provisions
  and comparable international statutes — installing a keylogger without authorization is
  a criminal offense. This project never does that.

## 3. Consent
The capture tool includes a **lab-scope guard** (`lab/.lab_consent`) and refuses to run
unless the marker is present, reducing the chance of accidental misuse.

## 4. Risk-limiting design decisions
To keep the project safe and passable, the deliverable:
- Is **non-persistent** (no auto-start, no reboot survival).
- Has **no real stealth** (no process masquerading beyond a documented detection rule,
  no packing/obfuscation of the shipped binary, no AV-killing).
- Has **no network exfiltration**.
- Describes the harder evasion categories (anti-sandbox, persistence, tunneling) **only
  in writing** as part of the analysis, and does not ship weaponized versions.

## 5. Reporting & disclosure
- Findings are documented with detection rules and mitigations so defenders can benefit.
- The project does not publish working, weaponizable keylogger payloads.

## 6. Intended outcome
The deliverable is a **detection toolkit + analysis**, not a tool for intrusion. Value is
measured by how well an organization could *catch* keylogging, not by how stealthy the demo is.
