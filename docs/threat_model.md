# Threat Model

Committee item: "Threat Modeling: expand threat model with specific attack scenarios."

## 1. Assets at risk (what a keylogger is after)
| Asset | Sensitivity | Why targeted |
|-------|-------------|--------------|
| Credentials (login/password) | Critical | Account takeover, lateral movement |
| Financial data (cards, banking) | Critical | Direct theft / fraud |
| Personal communications | High | Blackmail, espionage |
| Corporate secrets (if targeted org) | Critical | IP theft |

## 2. Adversary profiles
| Adversary | Capability | Goal | Example |
|-----------|-----------|------|---------|
| Script kiddie / amateur | Uses off-the-shelf keyloggers | Quick credential theft | Buys a RAT online |
| Commodity malware (banking trojan) | Medium, evades basic AV | Mass credential harvesting | Zeus, RedLine, Raccoon |
| Advanced Persistent Threat (APT) | High, custom tooling, obfuscation, persistence | Targeted espionage | State-sponsored groups |
| Insider / cybercriminal operator | Medium, delivers payloads | Credential resale on darknet | Stolen log auctions |

## 3. Attack vectors (how a keylogger reaches the victim)
- **Phishing email** with malicious attachment or link.
- **Malicious downloads** (cracked software, fake installers).
- **Browser exploits / drive-by downloads** -> injected form-capture script (browser-based variant).
- **USB / supply chain** (hardware keylogger).
- **Compromised application** repackaged with a keylogger.

## 4. Keylogger implementation classes (our variants)
| Class | Technique | Evasion difficulty | Detection difficulty |
|-------|-----------|--------------------|----------------------|
| User-level (polling) | `GetAsyncKeyState` loop | Low | Low–medium |
| User-level (hook) | `SetWindowsHookEx` WH_KEYBOARD_LL | Medium | Medium (detectable behaviorally) |
| Browser-based | Injected script captures form fields | Medium | High (looks like normal web traffic) |
| Kernel-level | Keyboard filter driver at ring-0 | High | High (needs memory/EDR) |
| Hardware | Physical device in keyboard cable | N/A | N/A (out of scope) |

## 5. Specific attack scenarios (use these in your demo + demo scenarios)
**Scenario A — Phishing + user-level keylogger (credential theft)**
1. Victim opens a phishing attachment on a personal PC.
2. Payload drops a polling keylogger in `%Temp%`.
3. Keylogger captures the victim's own bank login.
4. Detection: Sysmon catches process from `%Temp%`; YARA catches the known payload.

**Scenario B — Browser keylogger via injected script (stealthy)**
1. Victim visits a compromised page.
2. A script silently records the login form fields.
3. Data POSTed to attacker endpoint (C2 beacon pattern).
4. Detection: network beacon detection flags the regular outbound POSTs.

**Scenario C — Obfuscated keylogger (AV bypass)**
1. Keylogger is packed/encrypted so no signature matches on disk.
2. Static YARA misses it (TPR 0%).
3. At runtime it unpacks; Volatility memory scan finds the strings.
4. Detection: memory forensics catches what disk scanning missed.

## 6. Trust boundaries
- **Lab VM boundary:** all malicious behavior confined to isolated VM(s) we control.
- **No network exfiltration to third parties:** C2 is simulated to our own localhost/log endpoint only.
- **Consent boundary:** only our own typing/data is captured; no third-party devices.

## 7. Residual risks / what we do NOT model
- Hardware keyloggers (physical, out of scope).
- Full kernel-level rootkit development (documented conceptually only).
- Deployment against any real third party (ethically and legally prohibited).
