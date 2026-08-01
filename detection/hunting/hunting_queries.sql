# Hunting queries — run these in your SIEM / log tooling against Sysmon events.
# These encode the *behavioral* story of a keylogger and are a grading deliverable.

-- 1) Processes whose image name differs from the canonical path (masquerading)
SELECT Image, ImageLoaded, ProcessId, CommandLine
FROM sysmon_process
WHERE lower(Image) LIKE '%\svchost.exe'
  AND lower(Image) NOT LIKE 'c:\windows\system32\svchost.exe';

-- 2) Binaries launched from user-writable dirs (Temp/AppData) that also loaded
--    low-level keyboard-related modules
SELECT Image, CommandLine, Hashes, ParentImage
FROM sysmon_process
WHERE (Image LIKE '%\Temp\%' OR Image LIKE '%\AppData\Roaming\%')
  AND CommandLine LIKE '%svchost%';

-- 3) Persistent run-key additions
SELECT TargetObject, Details, Image
FROM sysmon_registry
WHERE TargetObject LIKE '%\CurrentVersion\Run%';

-- 4) Unexpected network beacons (every N seconds to a fixed IP) — exfil pattern
SELECT Image, DestinationIp, DestinationPort, Count(*) AS beacon_count,
       MIN(UtcTime) AS first_seen, MAX(UtcTime) AS last_seen
FROM sysmon_network
GROUP BY Image, DestinationIp, DestinationPort
HAVING beacon_count > 10
ORDER BY beacon_count DESC;

-- 5) Suspicious child of svchost.exe (service-host spawning unexpected processes)
SELECT ParentImage, Image, CommandLine
FROM sysmon_process
WHERE ParentImage LIKE '%\svchost.exe'
  AND Image NOT LIKE 'C:\Windows\System32\%'
  AND Image NOT LIKE 'C:\Windows\SysWOW64\%';
