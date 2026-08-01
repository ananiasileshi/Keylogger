# Memory Forensics Detection — Memory-Based Detection Techniques

Committee item: "Memory Forensics: include memory-based detection techniques."

Signature/static detection fails when a keylogger is obfuscated on disk (the packed
payload only "unpacks" into a normal process at runtime). Memory forensics detects the
**runtime** artifact: what the process actually looks like in RAM.

This is your **third detection layer** (after static YARA and behavioral/SIEM). It
answers *"did this technique slip past disk scanning?"* — which is exactly what your
evasion analysis needs.

## 1. What you look for in memory
| Artifact | What it reveals |
|----------|-----------------|
| Suspicious process list (PIDs, names, parent PIDs) | Masquerading, unusual processes |
| Injected memory regions (RWX / private commit) | Code injection, process hollowing, packing |
| Loaded modules (DLLs) | `win32k` / hook DLLs, unusual module sets |
| Process command lines & open handles | Persistence, exfil file handles |
| Dump + `strings`/`volatility yarascan` | Unpacked keylogger strings that weren't on disk |
| `psxview` (Volatility) | Hidden/rootkit processes |

## 2. Typical toolchain (free / standard)
- **Acquisition:** `MemProcFS`, `DumpIt` (Moonsols), `winpmem`, or a VM memory snapshot.
- **Analysis:** **Volatility 3** (recommended) or Volatility 2, plus `strings`/`grep`.

## 3. Concrete Volatility 3 commands (run in your lab on a Windows dump)
```bash
# List processes (look for svchost.exe NOT in System32, or odd PIDs)
python3 vol.py -f memory.raw windows.pslist

# Find hidden/unlinked processes (masquerading / rootkits)
python3 vol.py -f memory.raw windows.psxview

# List loaded modules per process
python3 vol.py -f memory.raw windows.dlllist

# Scan for injected / anomalous memory regions
python3 vol.py -f memory.raw windows.malfind

# Search memory for keylogger strings (unpacked payload)
python3 vol.py -f memory.raw windows.yarascan.YaraScan --yara-rules ../detection/yara/keyloggers.yar

# Dump a process for offline strings analysis
python3 vol.py -f memory.raw windows.memmap --pid <PID> --dump
```

## 4. Detection rule you should add to the metrics harness
Create a memory detector plugin that returns True if a *memory scan* of the process
found keylogger strings that were NOT present in the on-disk file. This demonstrates
**disk-vs-memory divergence** — the proof that evasion (packing/obfuscation) defeats
static detection but is caught in memory.

Pseudo-plugin:
```python
def memory_forensics_detector(file_path):
    # In your lab: dump the process, run Volatility yarascan with your rules,
    # and return True if a hit is found that the on-disk YARA scan missed.
    yara_on_disk_hit = yara_scan(file_path)
    yara_in_memory_hit = volatility_yarascan(process_of(file_path))
    return yara_in_memory_hit and not yara_on_disk_hit
```

## 5. Expected finding (use in thesis)
> "The obfuscated variant was **missed on disk** (YARA TPR 0%) but its unpacked payload
> was **detected in memory** (Volatility yarascan). This demonstrates that memory
> forensics closes the gap that static detection leaves open — a central result of this
> project."

## Lab notes
- You must **acquire memory while the process is running** (kill the VM / freeze it, then
  dump RAM). Volatility needs a *suspended* or frozen system, not a normal shutdown.
- Keep dumps on your own machine; delete after analysis (they contain sensitive data).
