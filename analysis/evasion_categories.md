# Keylogger Evasion Categories — the analysis backbone

This is the conceptual framework you analyze against. For each category you should
document: **what it is**, **why it defeats static/signature detection**, and **which
of your detection layers still catch it**. You describe these conceptually and evaluate
them; you do NOT need to (and should not) ship fully weaponized versions of all of them.

Use the template in the last section for your writeup. Fill the matrix in `results_matrix.csv`.

---

## 1. Process Masquerading
- **What:** naming/iconing the binary as a trusted process (`svchost.exe`, `explorer.exe`) or placing it in `C:\Windows\System32\`.
- **Why it evades:** AV + analysts whitelist signed/trusted names & paths; a human scrolling a process list won't notice.
- **Caught by:** Sysmon/Sigma `Image != canonical path` rule; EDR parent-child heuristics; hash reputation.
- **Your demo:** *Concept only.* The YARA rule `Keylogger_Proc_Masquerade_As_svchost` and Sigma rule #1 already encode this.

## 2. Obfuscation / Packing
- **What:** compressing/encrypting/encoding the payload (packers, custom XOR, base64) so signature strings don't exist on disk.
- **Why it evades:** signature detection matches literal byte strings; obfuscated bytes contain no known signature.
- **Caught by:** dynamic/behavioral detection (what it *does* at runtime), entropy heuristics, memory scanning.
- **Note:** This is why your project emphasizes **behavioral** rules, not just YARA.

## 3. Persistence
- **What:** surviving reboot via Run keys, Startup folders, services, scheduled tasks.
- **Why it evades:** a one-shot keylogger run in a VM dies on reboot — looks transient to analysts.
- **Caught by:** registry/Scheduled Task logging (Sigma #4); baseline change monitoring.
- **Your demo:** intentionally NON-persistent. Document that persistence is out-of-scope for safety.

## 4. Anti-sandbox / Delayed Execution
- **What:** refusing to run when it detects a VM, no user activity, or sleeps long before activating.
- **Why it evades:** automated sandboxes have short timeouts and obvious fingerprints; the sample looks clean.
- **Caught by:** behavioral analysis with human activity, long-timeout sandboxes, threat-intel.

## 5. Network Exfiltration (DNS/HTTPS tunneling)
- **What:** encoding keystrokes into DNS queries or HTTPS POSTs to a C2.
- **Why it evades:** DNS is often allowed by firewalls; small encrypted payloads look like normal traffic.
- **Caught by:** beaconing-frequency analytics, DNS query volume anomalies, JA3/JA3S TLS fingerprinting.
- **Your demo:** no exfil. Document conceptually; detection rules reference `Keylogger_DNS_Exfil_Hint`.

## 6. Defense against known AV brands
- **What:** actively checking for installed AV and mutating to avoid it.
- **Why it evades:** static AV can be studied and bypassed; the sample changes before a signature lands.
- **Caught by:** EDR with behavioral + response, not just signatures.

---

## Write-up template (for each category)
```
### Category: <name>
- Technique description: ...
- Why it defeats static detection: ...
- Which detection layers still catch it: (YARA? Sigma/Sysmon? Network? Memory?)
- Risk level if deployed (0-10): ...
- Recommendation for defenders: ...
- Included in demo?  YES (which rule) / NO (why out of scope)
```

> ⚠️ Project scope note: implement at most the benign/baseline keylogger and the
> *detection* layers. Describe the harder evasion categories (anti-sandbox, AV-killing,
> full process hollowing) only in writing. This keeps the project legitimate, passable,
> and safe to present.
