# Ransomware response guidance (short summaries of CISA advice)
Source: https://www.cisa.gov/stopransomware

## Identification
Determine which systems are affected. Record the ransom note, encrypted file extensions and the time the activity was noticed. Prioritise critical systems.

## Containment
Isolate affected systems from the network at once. If a device cannot be disconnected, power it down, knowing that this loses evidence held in memory. Communicate through phone or another channel the attacker cannot read.

## Evidence
Take disk images and memory captures of a sample of affected machines. Preserve logs before they are overwritten.

## Eradication
Remove malicious files and persistence. Rebuild infected machines from clean images. Reset credentials after the attacker's access is closed.

## Recovery
Restore from offline backups that have been checked for malware. Bring critical services back first. Monitor closely for reinfection.

## Reporting and lessons learned
Report the incident to the national authority (CERT-In in India). Paying the ransom is discouraged and does not guarantee recovery. Review what failed and update the plan.
