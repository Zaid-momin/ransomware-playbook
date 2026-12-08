# MITRE ATT&CK techniques common in ransomware (short summaries)
Source: https://attack.mitre.org/

## Initial access
- T1566 Phishing: malicious attachments or links. Response: remove the email from all mailboxes, block the sender and link, reset affected passwords.
- T1190 Exploit Public-Facing Application: attacker exploits an internet-facing server. Response: take it offline, patch it, check for web shells.
- T1133 External Remote Services: access through VPN or remote desktop gateways. Response: disable exposed access, enforce multi-factor authentication.
- T1078 Valid Accounts: stolen but real credentials. Response: reset passwords, revoke sessions, review sign-in logs.

## Execution and movement
- T1059.001 PowerShell: scripts used to run tools. Detection: enable script block logging and review unusual commands.
- T1021.001 Remote Desktop Protocol: used to move between machines. Response: block RDP between workstations, review RDP logon events.

## Theft and impact
- T1048 Exfiltration Over Alternative Protocol and T1567 Exfiltration Over Web Service: data is copied out before encryption. Detection: look for large outbound transfers.
- T1489 Service Stop: databases and security services are stopped before encryption.
- T1490 Inhibit System Recovery: shadow copies and backups are deleted. Defence: keep offline, immutable backups.
- T1486 Data Encrypted for Impact: files are encrypted and a ransom is demanded. Response: isolate infected hosts immediately.
