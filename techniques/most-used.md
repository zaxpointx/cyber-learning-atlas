# Fifteen more techniques attackers really use

The [main map](README.md) covers 22 techniques. This page adds the most used ones it leaves out, picked by counting instead of guessing.

**How we picked:** in MITRE's ATT&CK Enterprise data, we counted how many of the 178 tracked groups use each technique or one of its sub-techniques. We took heavily used ones missing from the main map. Techniques with the same count share a rank. [KNOWN: counted from the [ATT&CK data](https://github.com/mitre-attack/attack-stix-data), checked 2026-12-22] We skipped two kinds: preparation you can't see from your side, and the simple "look around" commands, most of which are covered in one note below. A few others are used about as often but aren't here: Data Staged (T1074, 38 groups), Deobfuscate/Decode Files (T1140, 38), Hide Artifacts (T1564, 37) and Subvert Trust Controls (T1553, 33). [KNOWN: same count]

**Be careful with the counts.** They show what public reports wrote down. Techniques that are hard to notice are counted too low, and a group seen once years ago still counts. [INFERRED]

## [T1204](https://attack.mitre.org/techniques/T1204/) User Execution

**You run it for them: open the attachment, paste the command, install the fake update.**

- **Used by:** 100 of 178 groups, rank 2. Goal: execution. [KNOWN]
- **Make it harder:** [Behavior Prevention on Endpoint](https://attack.mitre.org/mitigations/M1040/), [Execution Prevention](https://attack.mitre.org/mitigations/M1038/), [Limit Software Installation](https://attack.mitre.org/mitigations/M1033/), [Network Intrusion Prevention](https://attack.mitre.org/mitigations/M1031/), [Restrict Web-Based Content](https://attack.mitre.org/mitigations/M1021/), [User Training](https://attack.mitre.org/mitigations/M1017/). [KNOWN: MITRE's own list]
- **Catch it:** A program starting right after a document or browser download opens. [INFERRED]
- **Try it safely:** Save a harmless script from your own page that just waits a minute. Run it, then find it with osquery: `SELECT name, cmdline FROM processes;` ([lab 7](../labs/07-endpoint-visibility-wazuh-osquery.md)). [INFERRED]

## [T1027](https://attack.mitre.org/techniques/T1027/) Obfuscated Files or Information

**The file is scrambled so a scanner can't read what it does.**

- **Used by:** 96 of 178 groups, rank 4. Goal: stealth. [KNOWN]
- **Make it harder:** [Antivirus/Antimalware](https://attack.mitre.org/mitigations/M1049/), [Audit](https://attack.mitre.org/mitigations/M1047/), [Behavior Prevention on Endpoint](https://attack.mitre.org/mitigations/M1040/), [User Training](https://attack.mitre.org/mitigations/M1017/). [KNOWN: MITRE's own list]
- **Catch it:** Long encoded text in commands, files that look like random noise. [INFERRED]
- **Try it safely:** Write a YARA rule for a long Base64 string in your own test file ([lab 6](../labs/06-detection-rules-sigma-yara.md)). [INFERRED]

## [T1036](https://attack.mitre.org/techniques/T1036/) Masquerading

**Bad file, trusted name: `svchost.exe` in the wrong folder, or `invoice.pdf.exe`.**

- **Used by:** 91 of 178 groups, rank 5. Goal: stealth. [KNOWN]
- **Make it harder:** [Antivirus/Antimalware](https://attack.mitre.org/mitigations/M1049/), [Audit](https://attack.mitre.org/mitigations/M1047/), [Behavior Prevention on Endpoint](https://attack.mitre.org/mitigations/M1040/), [Code Signing](https://attack.mitre.org/mitigations/M1045/), [Execution Prevention](https://attack.mitre.org/mitigations/M1038/), [Restrict File and Directory Permissions](https://attack.mitre.org/mitigations/M1022/), [User Account Management](https://attack.mitre.org/mitigations/M1018/), [User Training](https://attack.mitre.org/mitigations/M1017/). [KNOWN: MITRE's own list]
- **Catch it:** A system program name running from an odd folder. [INFERRED]
- **Try it safely:** Copy your own test file to a new name, then write a YARA rule that matches what's inside. It should catch both names ([lab 6](../labs/06-detection-rules-sigma-yara.md)). [INFERRED]

## [T1560](https://attack.mitre.org/techniques/T1560/) Archive Collected Data

**Stolen files get zipped, often with a password, before they leave.**

- **Used by:** 52 of 178 groups, rank 16. Goal: collection. [KNOWN]
- **Make it harder:** [Audit](https://attack.mitre.org/mitigations/M1047/). [KNOWN: MITRE's own list]
- **Catch it:** Zip tools run by an account that never uses them, large new archives. [INFERRED]
- **Try it safely:** Have Wazuh watch a test folder with `realtime="yes"` (otherwise it only scans every 12 hours by default). Make a zip in it from the command line and find the new-file alert ([lab 7](../labs/07-endpoint-visibility-wazuh-osquery.md)). [INFERRED]

## [T1070](https://attack.mitre.org/techniques/T1070/) Indicator Removal

**They wipe logs and delete their files to hide what happened.**

- **Used by:** 51 of 178 groups, rank 18. Goal: stealth. [KNOWN]
- **Make it harder:** [Encrypt Sensitive Information](https://attack.mitre.org/mitigations/M1041/), [Remote Data Storage](https://attack.mitre.org/mitigations/M1029/), [Restrict File and Directory Permissions](https://attack.mitre.org/mitigations/M1022/). [KNOWN: MITRE's own list]
- **Catch it:** A log that suddenly gets shorter, or a "log cleared" event. [INFERRED]
- **Try it safely:** With the Wazuh agent sending alerts to your sensor VM, clear a log on a clone of your target VM and see what the sensor still has ([lab 7](../labs/07-endpoint-visibility-wazuh-osquery.md)). [INFERRED]

## [T1218](https://attack.mitre.org/techniques/T1218/) System Binary Proxy Execution

**They use a program that came with the system to run their code, so nothing new shows up.**

- **Used by:** 48 of 178 groups, rank 20. Goal: stealth. [KNOWN]
- **Make it harder:** [Disable or Remove Feature or Program](https://attack.mitre.org/mitigations/M1042/), [Execution Prevention](https://attack.mitre.org/mitigations/M1038/), [Exploit Protection](https://attack.mitre.org/mitigations/M1050/), [Filter Network Traffic](https://attack.mitre.org/mitigations/M1037/), [Privileged Account Management](https://attack.mitre.org/mitigations/M1026/), [Restrict Web-Based Content](https://attack.mitre.org/mitigations/M1021/). [KNOWN: MITRE's own list]
- **Catch it:** Built-in tools that fetch from the internet or start odd programs. [INFERRED]
- **Try it safely:** Read which tools get abused at [LOLBAS](https://lolbas-project.github.io/) (Windows) or [GTFOBins](https://gtfobins.github.io/) (Linux and other Unix-like systems), then list the ones on your own machine. [INFERRED]

## [T1005](https://attack.mitre.org/techniques/T1005/) Data from Local System

**They search the computer for files worth taking.**

- **Used by:** 47 of 178 groups, rank 21. Goal: collection. [KNOWN]
- **Make it harder:** [Data Loss Prevention](https://attack.mitre.org/mitigations/M1057/). [KNOWN: MITRE's own list]
- **Catch it:** One process opening many documents in a short time. [INFERRED]
- **Try it safely:** On your Linux VM, install `auditd`, run `sudo auditctl -w /path/to/testfolder -p r -k testread`, open a file there, and look it up with `sudo ausearch -k testread`. No lab covers this one yet. [INFERRED]

## [T1047](https://attack.mitre.org/techniques/T1047/) Windows Management Instrumentation

**They use Windows' own management tool to run commands, on this machine or another one.**

- **Used by:** 43 of 178 groups, rank 24. Goal: execution. [KNOWN]
- **Make it harder:** [Behavior Prevention on Endpoint](https://attack.mitre.org/mitigations/M1040/), [Execution Prevention](https://attack.mitre.org/mitigations/M1038/), [Privileged Account Management](https://attack.mitre.org/mitigations/M1026/), [User Account Management](https://attack.mitre.org/mitigations/M1018/). [KNOWN: MITRE's own list]
- **Catch it:** `WmiPrvSE.exe` starting a shell. [INFERRED]
- **Try it safely:** Needs a Windows VM. Read the technique page first. [INFERRED]

## [T1090](https://attack.mitre.org/techniques/T1090/) Proxy

**Traffic hops through other machines so you can't see where it came from.**

- **Used by:** 42 of 178 groups, rank 26. Goal: command and control. [KNOWN]
- **Make it harder:** [Filter Network Traffic](https://attack.mitre.org/mitigations/M1037/), [Network Intrusion Prevention](https://attack.mitre.org/mitigations/M1031/), [SSL/TLS Inspection](https://attack.mitre.org/mitigations/M1020/). [KNOWN: MITRE's own list]
- **Catch it:** Your machine talking to known proxy addresses, or passing traffic on for others. [INFERRED]
- **Try it safely:** Send your own test traffic through an SSH tunnel and see how Zeek records it ([lab 5](../labs/05-network-sensor-zeek-suricata.md)). [INFERRED]

## [T1203](https://attack.mitre.org/techniques/T1203/) Exploitation for Client Execution

**A booby-trapped file or page uses a bug in your browser or reader to run code.**

- **Used by:** 42 of 178 groups, rank 26. Goal: execution. [KNOWN]
- **Make it harder:** [Application Isolation and Sandboxing](https://attack.mitre.org/mitigations/M1048/), [Exploit Protection](https://attack.mitre.org/mitigations/M1050/), [Update Software](https://attack.mitre.org/mitigations/M1051/). [KNOWN: MITRE's own list]
- **Catch it:** A browser or document reader starting a shell. [INFERRED]
- **Try it safely:** Check your browser and reader versions against the KEV list ([lab 10](../labs/10-kev-patch-priorities.md)). [INFERRED]

## [T1574](https://attack.mitre.org/techniques/T1574/) Hijack Execution Flow

**They swap in a library or path the program trusts, so the good program loads bad code.**

- **Used by:** 38 of 178 groups, rank 31. Goal: stealth, execution. [KNOWN]
- **Make it harder:** [Application Developer Guidance](https://attack.mitre.org/mitigations/M1013/), [Audit](https://attack.mitre.org/mitigations/M1047/), [Behavior Prevention on Endpoint](https://attack.mitre.org/mitigations/M1040/), [Execution Prevention](https://attack.mitre.org/mitigations/M1038/), [Restrict File and Directory Permissions](https://attack.mitre.org/mitigations/M1022/), [Restrict Library Loading](https://attack.mitre.org/mitigations/M1044/), [Restrict Registry Permissions](https://attack.mitre.org/mitigations/M1024/), [Update Software](https://attack.mitre.org/mitigations/M1051/), [User Account Control](https://attack.mitre.org/mitigations/M1052/), [User Account Management](https://attack.mitre.org/mitigations/M1018/). [KNOWN: MITRE's own list]
- **Catch it:** A trusted program loading a library from a folder users can write to. [INFERRED]
- **Try it safely:** On your Linux VM, check each folder on your PATH with `ls -ld` and fix any that other users can write to. This is an extra step you can add to [lab 3](../labs/03-linux-hardening-lynis.md). [INFERRED]

## [T1555](https://attack.mitre.org/techniques/T1555/) Credentials from Password Stores

**They pull saved passwords out of the browser or the system password store.**

- **Used by:** 37 of 178 groups, rank 34. Goal: credential access. [KNOWN]
- **Make it harder:** [Password Policies](https://attack.mitre.org/mitigations/M1027/), [Privileged Account Management](https://attack.mitre.org/mitigations/M1026/), [Update Software](https://attack.mitre.org/mitigations/M1051/). [KNOWN: MITRE's own list]
- **Catch it:** Something other than the browser reading the browser's password file. [INFERRED]
- **Try it safely:** Move your saved passwords to a password manager, check that it can log you in, and only then clear the browser's copy. [INFERRED]

## [T1102](https://attack.mitre.org/techniques/T1102/) Web Service

**Commands hide in a normal site, such as a paste page or a cloud drive.**

- **Used by:** 34 of 178 groups, rank 38. Goal: command and control. [KNOWN]
- **Make it harder:** [Network Intrusion Prevention](https://attack.mitre.org/mitigations/M1031/), [Restrict Web-Based Content](https://attack.mitre.org/mitigations/M1021/). [KNOWN: MITRE's own list]
- **Catch it:** A server or script contacting a site it has no reason to use. [INFERRED]
- **Try it safely:** Make a list of sites your lab server should reach, then look in Zeek's `dns.log` for names that aren't on it ([lab 5](../labs/05-network-sensor-zeek-suricata.md)). [INFERRED]

## [T1505](https://attack.mitre.org/techniques/T1505/) Server Software Component

**They leave a hidden page or plug-in on a server so they can come back. A web shell is the usual one.**

- **Used by:** 32 of 178 groups, rank 44. Goal: persistence. [KNOWN]
- **Make it harder:** [Audit](https://attack.mitre.org/mitigations/M1047/), [Boot Integrity](https://attack.mitre.org/mitigations/M1046/), [Code Signing](https://attack.mitre.org/mitigations/M1045/), [Disable or Remove Feature or Program](https://attack.mitre.org/mitigations/M1042/), [Privileged Account Management](https://attack.mitre.org/mitigations/M1026/), [Restrict Registry Permissions](https://attack.mitre.org/mitigations/M1024/), [User Account Management](https://attack.mitre.org/mitigations/M1018/). [KNOWN: MITRE's own list]
- **Catch it:** New files in a web folder, or the web server starting a shell. [INFERRED]
- **Try it safely:** Add a harmless new page to your own test server and catch it with file monitoring ([lab 7](../labs/07-endpoint-visibility-wazuh-osquery.md)). [INFERRED]

## [T1189](https://attack.mitre.org/techniques/T1189/) Drive-by Compromise

**Just visiting a hacked site is enough.**

- **Used by:** 31 of 178 groups, rank 45. Goal: initial access. [KNOWN]
- **Make it harder:** [Application Isolation and Sandboxing](https://attack.mitre.org/mitigations/M1048/), [Exploit Protection](https://attack.mitre.org/mitigations/M1050/), [Restrict Web-Based Content](https://attack.mitre.org/mitigations/M1021/), [Update Software](https://attack.mitre.org/mitigations/M1051/), [User Training](https://attack.mitre.org/mitigations/M1017/). [KNOWN: MITRE's own list]
- **Catch it:** A browser starting other programs, or sudden redirects to new sites. [INFERRED]
- **Try it safely:** Turn on automatic browser updates and check that they worked. [INFERRED]

## The "look around" commands

Once inside, attackers ask simple questions: what computer is this, who am I, what files are here, what else is on the network? [T1082](https://attack.mitre.org/techniques/T1082/) (59 groups), [T1083](https://attack.mitre.org/techniques/T1083/) (52 groups), [T1016](https://attack.mitre.org/techniques/T1016/) (49 groups), [T1018](https://attack.mitre.org/techniques/T1018/) (43 groups), [T1057](https://attack.mitre.org/techniques/T1057/) (42 groups), [T1033](https://attack.mitre.org/techniques/T1033/) (40 groups). [KNOWN]

MITRE lists no way to prevent these. [KNOWN: no mitigations are listed for these six] Normal users and admins do the same things, so blocking them would break real work. [INFERRED] The clue is several of them in a row, in seconds, from an account that never does that. [INFERRED]

## Next page

[Using the KEV list to decide what to patch first](kev.md)
