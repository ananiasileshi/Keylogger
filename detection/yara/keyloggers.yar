# YARA rules to detect the demo keylogger and common keylogger categories.
# These are the primary defensive deliverable. Test them against your built demo.
# Usage (lab):  yara -r keyloggers.yar <sample_dir>

rule Keylogger_Python_pynput_Demo
{
    meta:
        description = "Flags the educational Python/pynput keystroke demo"
        author      = "Graduate Project"
        reference   = "src/keystroke_capture.py"
        category    = "educational"
    strings:
        $a = "from pynput import keyboard" ascii nocase
        $b = "Listener(on_press" ascii nocase
        $c = "keystrokes.log" ascii nocase
        $d = "pynput" ascii nocase
        $f = "keyboard.Listener" ascii nocase
    condition:
        uint16(0) == 0x3A23 /* #! shebang */ and
        ( (#a >= 1 or #b >= 1 or #f >= 1) and (#c >= 1 or #d >= 1) )
}

rule Keylogger_Windows_API_GetAsyncKeyState
{
    meta:
        description = "Flags classic WinAPI keyloggers using GetAsyncKeyState loop"
        category    = "keylogger"
        strings:
        $api1 = "GetAsyncKeyState" ascii
        $api2 = "GetKeyState" ascii
        $api3 = "SetWindowsHookEx" ascii
        $api4 = "WH_KEYBOARD_LL" ascii
        $fn   = "keybd_event" ascii
    condition:
        filesize < 5MB and
        ( ( #api1 >= 2 ) or ( #api2 >= 2 ) or (#api3 >= 1 and #api4 >= 1) )
}

rule Keylogger_DNS_Exfil_Hint
{
    meta:
        description = "Detects tell-tale of keyloggers exfiltrating via DNS queries"
        category    = "exfiltration"
    strings:
        $a = "nslookup" ascii
        $b = ".nip.io" ascii
        $c = "dig @" ascii
        $d = "base64" ascii
    condition:
        (#a >= 1 or #c >= 1) and (#d >= 1) and filesize < 5MB
}

rule Keylogger_Reg_Persistence_Patterns
{
    meta:
        description = "Flags common keylogger registry persistence paths (concept check)"
        category    = "persistence"
    strings:
        $r1 = "HKCU\\Software\\Microsoft\\Windows\\CurrentVersion\\Run" ascii nocase
        $r2 = "HKLM\\Software\\Microsoft\\Windows\\CurrentVersion\\Run" ascii nocase
        $r3 = "CurrentVersion\\Run" ascii nocase
    condition:
        (#r1 >= 1 or #r2 >= 1 or #r3 >= 1)
}

rule Keylogger_Proc_Masquerade_As_svchost
{
    meta:
        description = "Flags the 'process masquerading' evasion category (as svchost.exe)"
        category    = "evasion-process-masquerade"
    strings:
        $name = "svchost.exe" ascii nocase
        $flag = "-k" ascii
        $sub  = "netsvcs" ascii nocase
    condition:
        #name >= 1 and (#flag >= 1 or #sub >= 1)
}
