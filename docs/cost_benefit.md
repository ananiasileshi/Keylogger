# Cost-Benefit Analysis — Detection Effectiveness vs. Resource Requirements

Committee item: "Cost-Benefit Analysis: evaluate resource requirements vs. detection effectiveness."

Frame: an organization must decide where to spend limited security budget. This analysis
quantifies the *cost* of each detection layer vs. the *detection benefit* it returns
(from your measured metrics).

## The three layers we evaluate
| Detection layer | Resource cost | Runtime overhead | Detection benefit (TPR) | Notes |
|-----------------|---------------|------------------|--------------------------|-------|
| Static (YARA) | Low (cheap to run, no agent) | Minimal | 0.50 | Weak vs obfuscation; cheap |
| Behavioral (Sysmon/Sigma + SIEM) | Medium (agent + logging + SIEM infra + analyst) | Low | 0.75 | Needs config + monitoring |
| Memory forensics | High (manual, needs a dump, not real-time) | High (offline) | 0.25 (unique value) | Not real-time but catches what others miss |
| Combined ensemble | Sum of above | Medium | **1.00** | Best detection, but needs all layers |

## Cost dimensions
- **Financial:** licenses (SIEM, EDR), storage for logs, hardware.
- **Operational:** staffing (analysts to tune rules, respond to alerts), training.
- **Performance:** agent overhead on endpoints; logging volume.
- **False-positive cost:** analyst time chasing false alarms (we measured FPR = 0, so low here).

## Cost-benefit interpretation
1. **Static detection is cheap but insufficient** (50% bypass). Relying on it alone is
   a poor investment *if* your threat includes evasive malware.
2. **Behavioral detection is the best value**: modest cost, raises TPR to 75%, handles
   unknown/obfuscated variants at runtime.
3. **Memory forensics is expensive and not real-time**, so it's a **targeted** capability
   (incident response / high-value cases), not a 24/7 layer — but it uniquely catches the
   obfuscated payload.
4. **The ensemble gives 100% detection**, but the *marginal* cost of going from 75% →
   100% is the memory layer, which is the most expensive. So the recommendation is:
   **deploy static + behavioral broadly; reserve memory forensics for high-value
   investigations.**

## Recommended allocation (sample decision table)
| Scenario / budget | Recommended investment |
|-------------------|------------------------|
| Low budget / SMB | Static + free behavioral (Wazuh/Sysmon) |
| Mid budget / enterprise | Full behavioral (SIEM + EDR) + endpoint memory on critical assets |
| High budget / critical infra | All three layers + hunting team |

## Takeaway for the thesis
> "Behavioral detection delivers the best cost-benefit ratio (75% TPR at moderate cost).
> Memory forensics is the most expensive but uniquely catches obfuscated payloads, making
> it a targeted capability. The optimal strategy is layered detection, with resources
> weighted toward behavioral monitoring and memory forensics reserved for high-value
> assets and incident response."
