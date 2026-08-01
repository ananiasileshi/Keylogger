# Lab Setup Guide

Everything here runs in an **isolated, consenting lab only**. Create the consent
marker file below before any capture tool will run.

## Layout
```
lab/
├── README.md          <- you are here
├── .lab_consent       <- create this to arm the capture demos (your own VM only)
└── samples/           <- copy benign control files here for false-positive tests
```

## Steps

### 1. Create the consent marker
```bash
# Run on the machine you own. Confirms you are on YOUR OWN lab VM.
echo "I am on my own isolated lab VM. Educational detection research." > lab/.lab_consent
```

### 2. Pick a victim guest OS (Windows or Linux)
- **Windows 10/11 VM (recommended):** most keylogger detection rules target Windows
  (WinAPI hooks, Sysmon, registry Run keys).
- **Linux VM (alternative):** use `keystroke_capture_linux.py` reading `/dev/input`.
- Snapshot the VM **before** each run so you can revert cleanly.

### 3. Install the detection stack (on a SEPARATE box/host, not the victim)
- **YARA:** `pip install yara-python`
- **Sigma:** clone SigmaHQ/sigma, drop rules into `rules/windows/`
- **Sysmon (Windows host):** `sysmon -accepteula -i ../detection/sysmon/sysmon-config.xml`
- **SIEM/hunting:** any log tool (Elastic, Splunk, Wazuh, or just grep) for the queries in
  `detection/hunting/hunting_queries.sql`

### 4. Run the experiment
1. Copy the built demo `src/keystroke_capture.py` onto the **victim VM**.
2. Run it: `python keystroke_capture.py --duration 30`.
3. On the detection box, scan the file with YARA:
   ```bash
   yara -r ../detection/yara/keyloggers.yar .
   ```
4. Review Sysmon/SIEM logs for the Sigma/query hits.
5. Fill `analysis/results_matrix.csv` and run `analysis/run_detection_test.py`.

### 5. False-positive control
Drop plain `.txt` and benign Python files into `lab/samples/` and confirm your rules do
**not** fire on them. Report this in the thesis — it makes your detection credible.

## Safety checklist
- [ ] `.lab_consent` exists only on my own machine
- [ ] Victim VM is snapshotted and isolated (no shared production network)
- [ ] No persistence, no AV-killing, no real-world targets, no publication of weaponized code
- [ ] Ethics section written before any live testing
