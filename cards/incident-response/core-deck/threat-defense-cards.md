# Incident Zero: Sample Card Sheets

## Quick Reference
- **Threat Cards:** Represent attacker actions organized by kill chain step and attack vector
- **Defense Cards:** Player tools to counter attacks, costing 10/15/25 Budget based on tier
- **Print Tip:** Cut along dotted lines; consider printing on cardstock for durability

---

## THREAT CARDS

### Attack Chain Steps
- `INITIAL COMPROMISE` - First entry point
- `PIVOT & ESCALATE` - Movement and privilege escalation
- `PERSISTENCE` - Maintaining access
- `C2 & EXFIL` - Command & control and data theft

### Attack Vectors (Countermeasure Keywords)
- `SOCIAL ENGINEERING`
- `WEB EXPLOIT`
- `CREDENTIAL ABUSE`
- `MALWARE`
- `NETWORK`
- `DATA EXFIL`

---

## SAMPLE THREAT CARD DECK (12 Cards)

### INITIAL COMPROMISE THREATS

#### Card T-01: Phishing Campaign
```
┌─────────────────────────────────────┐
│ THREAT CARD                         │
├─────────────────────────────────────┤
│ PHISHING CAMPAIGN                   │
├─────────────────────────────────────┤
│ Step:    INITIAL COMPROMISE         │
│ Vector:  SOCIAL ENGINEERING         │
├─────────────────────────────────────┤
│ CLUE FOR THREAT ORCHESTRATOR:       │
│ "Your security team reports that    │
│ several employees have received     │
│ emails claiming to be from your     │
│ IT department requesting password   │
│ resets. One user has already        │
│ clicked the link. Email headers     │
│ show the domain is spoofed."        │
├─────────────────────────────────────┤
│ WHY THIS WORKS:                     │
│ Phishing exploits human psychology  │
│ rather than technical vulnerabilities.│
│ Attackers use social engineering to │
│ create urgency and bypass technical │
│ controls. With email authentication │
│ (DMARC/SPF) and user training, this │
│ attack is highly preventable.       │
└─────────────────────────────────────┘
```

#### Card T-02: Watering Hole Attack
```
┌─────────────────────────────────────┐
│ THREAT CARD                         │
├─────────────────────────────────────┤
│ WATERING HOLE ATTACK                │
├─────────────────────────────────────┤
│ Step:    INITIAL COMPROMISE         │
│ Vector:  WEB EXPLOIT                │
├─────────────────────────────────────┤
│ CLUE FOR THREAT ORCHESTRATOR:       │
│ "A popular industry blog your       │
│ employees frequently visit has      │
│ been compromised. Logs show that    │
│ your users' browsers were           │
│ redirected to a malicious domain    │
│ hosting an exploit kit targeting    │
│ unpatched browsers."                │
├─────────────────────────────────────┤
│ WHY THIS WORKS:                     │
│ Watering hole attacks target        │
│ trusted third-party sites to infect │
│ specific user groups. They bypass   │
│ email filters and exploit browser   │
│ vulnerabilities. Defense requires   │
│ rapid patching and endpoint         │
│ monitoring.                         │
└─────────────────────────────────────┘
```

#### Card T-03: Compromised Credentials
```
┌─────────────────────────────────────┐
│ THREAT CARD                         │
├─────────────────────────────────────┤
│ COMPROMISED CREDENTIALS             │
├─────────────────────────────────────┤
│ Step:    INITIAL COMPROMISE         │
│ Vector:  CREDENTIAL ABUSE           │
├─────────────────────────────────────┤
│ CLUE FOR THREAT ORCHESTRATOR:       │
│ "Your SIEM has detected a           │
│ successful VPN login from an        │
│ unusual geographic location at      │
│ 3 AM. The username belongs to an    │
│ employee who is currently on        │
│ vacation. The login attempt came    │
│ from an IP in a known cybercrime    │
│ hosting provider."                  │
├─────────────────────────────────────┤
│ WHY THIS WORKS:                     │
│ Credential stuffing uses passwords  │
│ leaked from third-party breaches.   │
│ If employees reuse passwords, their │
│ work accounts become compromised.   │
│ Multi-factor authentication (MFA)   │
│ is the primary defense.             │
└─────────────────────────────────────┘
```

---

### PIVOT & ESCALATE THREATS

#### Card T-04: Lateral Movement via SMB
```
┌─────────────────────────────────────┐
│ THREAT CARD                         │
├─────────────────────────────────────┤
│ LATERAL MOVEMENT VIA SMB            │
├─────────────────────────────────────┤
│ Step:    PIVOT & ESCALATE           │
│ Vector:  NETWORK                    │
├─────────────────────────────────────┤
│ CLUE FOR THREAT ORCHESTRATOR:       │
│ "Network segmentation alerts show   │
│ unusual SMB traffic between a       │
│ compromised workstation and your    │
│ file server. Suspicious named pipe  │
│ activity detected. The attacker     │
│ appears to be enumerating shares    │
│ and attempting to access restricted │
│ resources."                         │
├─────────────────────────────────────┤
│ WHY THIS WORKS:                     │
│ SMB (Server Message Block) is a     │
│ legitimate protocol, so traffic     │
│ blends in. Flat network architecture│
│ allows attackers to move freely.    │
│ Without micro-segmentation and      │
│ strong authentication, lateral      │
│ movement is easy.                   │
└─────────────────────────────────────┘
```

#### Card T-05: Privilege Escalation via Kernel Exploit
```
┌─────────────────────────────────────┐
│ THREAT CARD                         │
├─────────────────────────────────────┤
│ PRIVILEGE ESCALATION VIA KERNEL     │
├─────────────────────────────────────┤
│ Step:    PIVOT & ESCALATE           │
│ Vector:  MALWARE                    │
├─────────────────────────────────────┤
│ CLUE FOR THREAT ORCHESTRATOR:       │
│ "EDR telemetry shows a low-privilege│
│ process loading a proof-of-concept  │
│ exploit for an unpatched local      │
│ privilege escalation vulnerability  │
│ in the Windows kernel. Seconds      │
│ later, the same process spawned a   │
│ child running as SYSTEM. Patch      │
│ reports show this host is three     │
│ months behind on kernel updates."   │
├─────────────────────────────────────┤
│ WHY THIS WORKS:                     │
│ Kernel exploits abuse memory-       │
│ corruption or logic flaws (think    │
│ Dirty Pipe or win32k CVEs) to jump  │
│ from a standard user to SYSTEM or   │
│ root. Public PoC code often appears │
│ within days of disclosure, so       │
│ unpatched hosts are easy targets.   │
│ Rapid patching, EDR behavioral      │
│ detection, and least privilege      │
│ limit the damage.                   │
└─────────────────────────────────────┘
```

#### Card T-06: Mimikatz Credential Dumping
```
┌─────────────────────────────────────┐
│ THREAT CARD                         │
├─────────────────────────────────────┤
│ MIMIKATZ CREDENTIAL DUMPING         │
├─────────────────────────────────────┤
│ Step:    PIVOT & ESCALATE           │
│ Vector:  CREDENTIAL ABUSE           │
├─────────────────────────────────────┤
│ CLUE FOR THREAT ORCHESTRATOR:       │
│ "Memory forensics analysis on the   │
│ Domain Controller reveals suspicious│
│ LSASS process manipulation. A tool  │
│ has dumped credential hashes from   │
│ memory. Several cached domain admin │
│ credentials have been extracted.    │
│ Attacker now has credentials to     │
│ move to critical systems."          │
├─────────────────────────────────────┤
│ WHY THIS WORKS:                     │
│ Mimikatz attacks Windows LSASS      │
│ (Local Security Authority Subsystem)│
│ memory to extract credentials.      │
│ Without proper Credential Guard and │
│ memory protection, domain admin     │
│ credentials become compromised,     │
│ enabling full infrastructure access.│
└─────────────────────────────────────┘
```

---

### PERSISTENCE THREATS

#### Card T-07: Scheduled Task Persistence
```
┌─────────────────────────────────────┐
│ THREAT CARD                         │
├─────────────────────────────────────┤
│ SCHEDULED TASK PERSISTENCE          │
├─────────────────────────────────────┤
│ Step:    PERSISTENCE                │
│ Vector:  MALWARE                    │
├─────────────────────────────────────┤
│ CLUE FOR THREAT ORCHESTRATOR:       │
│ "Log analysis shows a scheduled     │
│ task created by the compromised     │
│ account. The task is set to execute │
│ every 6 hours and runs a script     │
│ from a hidden directory. The        │
│ activity occurs outside normal      │
│ business hours. Timestamp metadata  │
│ indicates advanced timestomping."   │
├─────────────────────────────────────┤
│ WHY THIS WORKS:                     │
│ Scheduled tasks run with privileges │
│ of the owner account and survive    │
│ reboots. They blend in with         │
│ legitimate administrative tasks.    │
│ Windows Event Logs may not be       │
│ forwarded centrally, allowing this  │
│ persistence mechanism to hide.      │
└─────────────────────────────────────┘
```

#### Card T-08: Registry Run Key Persistence
```
┌─────────────────────────────────────┐
│ THREAT CARD                         │
├─────────────────────────────────────┤
│ REGISTRY RUN KEY PERSISTENCE        │
├─────────────────────────────────────┤
│ Step:    PERSISTENCE                │
│ Vector:  MALWARE                    │
├─────────────────────────────────────┤
│ CLUE FOR THREAT ORCHESTRATOR:       │
│ "Registry analysis detects a new    │
│ entry under HKLM\Software\Microsoft\│
│ Windows\CurrentVersion\Run pointing │
│ to an executable in an unusual      │
│ location. The binary has            │
│ obfuscated metadata and a fake      │
│ digital signature. It executes at   │
│ every system startup."              │
├─────────────────────────────────────┤
│ WHY THIS WORKS:                     │
│ Registry Run keys execute at startup│
│ with persistence across reboots.    │
│ They're difficult to distinguish    │
│ from legitimate startup programs.   │
│ Endpoint detection solutions must   │
│ actively monitor registry writes.   │
└─────────────────────────────────────┘
```

---

### C2 & EXFIL THREATS

#### Card T-09: Beaconing to C2 Server
```
┌─────────────────────────────────────┐
│ THREAT CARD                         │
├─────────────────────────────────────┤
│ BEACONING TO C2 SERVER              │
├─────────────────────────────────────┤
│ Step:    C2 & EXFIL                 │
│ Vector:  NETWORK                    │
├─────────────────────────────────────┤
│ CLUE FOR THREAT ORCHESTRATOR:       │
│ "Your threat intelligence feed      │
│ alerts on suspicious outbound       │
│ HTTPS connections to a domain       │
│ associated with known malware.      │
│ Netflow shows regular 3-minute      │
│ intervals of encrypted traffic.     │
│ The pattern matches documented C2   │
│ beaconing behavior."                │
├─────────────────────────────────────┤
│ WHY THIS WORKS:                     │
│ Beaconing establishes command and   │
│ control communication with the      │
│ attacker's infrastructure. Encrypted│
│ HTTPS makes payload inspection      │
│ difficult. Threat intelligence and  │
│ behavioral analysis (unusual timing)│
│ are required for detection.         │
└─────────────────────────────────────┘
```

#### Card T-10: SQL Database Exfiltration
```
┌─────────────────────────────────────┐
│ THREAT CARD                         │
├─────────────────────────────────────┤
│ SQL DATABASE EXFILTRATION           │
├─────────────────────────────────────┤
│ Step:    C2 & EXFIL                 │
│ Vector:  DATA EXFIL                 │
├─────────────────────────────────────┤
│ CLUE FOR THREAT ORCHESTRATOR:       │
│ "Database audit logs show a large   │
│ SELECT query executed by a service  │
│ account retrieving customer data.   │
│ Results (500k+ records) were piped  │
│ to a temporary file. System logs    │
│ show this file was copied to cloud  │
│ storage via encrypted connection."  │
├─────────────────────────────────────┤
│ WHY THIS WORKS:                     │
│ Database exfiltration bypasses      │
│ endpoint controls. Attackers use    │
│ legitimate protocols (HTTPS, SFTP)  │
│ to trusted services (S3, Dropbox).  │
│ Without DLP (Data Loss Prevention),  │
│ and egress filtering, detection is  │
│ nearly impossible.                  │
└─────────────────────────────────────┘
```

#### Card T-11: Ransomware Payload Deployment
```
┌─────────────────────────────────────┐
│ THREAT CARD                         │
├─────────────────────────────────────┤
│ RANSOMWARE PAYLOAD DEPLOYMENT       │
├─────────────────────────────────────┤
│ Step:    C2 & EXFIL                 │
│ Vector:  MALWARE                    │
├─────────────────────────────────────┤
│ CLUE FOR THREAT ORCHESTRATOR:       │
│ "EDR alerts spike as multiple       │
│ processes begin encrypting files    │
│ on the file server. Hundreds of     │
│ files change extension to '.locked'.│
│ A ransom note appears on all        │
│ administrative workstations. Network│
│ traffic shows exfil before encryption│
│ began (double extortion tactic)."   │
├─────────────────────────────────────┤
│ WHY THIS WORKS:                     │
│ Modern ransomware exfiltrates data  │
│ first (to extort payment), then     │
│ encrypts. Fast detection during the │
│ exfil phase is critical. Once file  │
│ encryption begins, recovery becomes │
│ difficult. Segmentation and backups │
│ are essential.                      │
└─────────────────────────────────────┘
```

#### Card T-12: Browser Extension Backdoor
```
┌─────────────────────────────────────┐
│ THREAT CARD                         │
├─────────────────────────────────────┤
│ BROWSER EXTENSION BACKDOOR          │
├─────────────────────────────────────┤
│ Step:    C2 & EXFIL                 │
│ Vector:  DATA EXFIL                 │
├─────────────────────────────────────┤
│ CLUE FOR THREAT ORCHESTRATOR:       │
│ "Browser logs show installation of  │
│ a suspicious extension claiming to  │
│ be a productivity tool. Traffic     │
│ analysis reveals the extension is   │
│ capturing keystrokes and session    │
│ cookies. User login credentials for │
│ sensitive portals are being sent to │
│ a server in a high-risk country."   │
├─────────────────────────────────────┤
│ WHY THIS WORKS:                     │
│ Browser extensions run with full    │
│ access to user activity. They can   │
│ capture credentials, intercept      │
│ HTTPS traffic (before encryption),  │
│ and persist across browser updates. │
│ Extension vetting and endpoint      │
│ protection are critical defenses.   │
└─────────────────────────────────────┘
```

---

## DEFENSE CARDS

The 24 defense cards (D-01 to D-24) are the shared defense deck, used by
both Incident Response and Hardening. They are defined once, in
[cards/hardening/core-deck/defense-cards.md](../../hardening/core-deck/defense-cards.md),
which is the canonical source. Edit them there; both modules' print
decks and bundles build from that file.

## Sample Printable Card Layouts

### Print Instructions
1. Print on cardstock (250 gsm minimum)
2. Cut along dotted lines
3. Optional: Laminate or use sleeves for durability
4. For color printing: Use the color-coded vectors (red for MALWARE, blue for CREDENTIAL ABUSE, etc.)

### Recommended Colors for Vectors
- **SOCIAL ENGINEERING:** Red
- **WEB EXPLOIT:** Orange
- **CREDENTIAL ABUSE:** Blue
- **MALWARE:** Purple
- **NETWORK:** Green
- **DATA EXFIL:** Cyan

---

## Card Deck Summary

### Threat Cards (12 Total)
- INITIAL COMPROMISE: 3 cards
- PIVOT & ESCALATE: 3 cards
- PERSISTENCE: 2 cards
- C2 & EXFIL: 4 cards

### Defense Cards (24 Total)
- BASIC (10 Budget): 8 cards — D-01, D-02, D-03, D-04, D-05, D-06, D-19, D-23
- ADVANCED (15 Budget): 8 cards — D-07, D-08, D-09, D-10, D-11, D-12, D-18, D-24
- ELITE (25 Budget): 8 cards — D-13, D-14, D-15, D-16, D-17, D-20, D-21, D-22

**Distribution by Countermeasure (v2.2):**
- SOCIAL ENGINEERING: 2 defenses (D-01, D-02)
- WEB EXPLOIT: 2 defenses (D-03, D-18)
- CREDENTIAL ABUSE: 4 defenses (D-07, D-12, D-16, D-20)
- MALWARE: 8 defenses (D-05, D-06, D-08, D-13, D-14, D-17, D-19, D-21)
- NETWORK: 7 defenses (D-04, D-09, D-10, D-15, D-22, D-23, D-24)
- DATA EXFIL: 2 defenses (D-11, D-24)

**Note:** 24 cards total. D-24 is dual-tagged (NETWORK + DATA EXFIL) and appears in both rows, so the vector rows sum to 25 tags across 24 cards.

---

## Suggested Play Scenarios

### Scenario 1: Startup Security Breach (3-card chain - Beginner)
1. Phishing Campaign → Deploy Email Authentication or User Training
2. Mimikatz Credential Dumping → Deploy MFA or Credential Guard
3. Data Exfiltration via Browser Extension → Deploy DLP or Threat Hunting

### Scenario 2: SMB Lateral Movement (4-card chain - Intermediate)
1. Compromised Credentials → Deploy MFA
2. Lateral Movement via SMB → Deploy Network Segmentation
3. Privilege Escalation → Deploy EDR or Threat Hunting
4. Beaconing to C2 → Deploy Firewall Rules or IPS

### Scenario 3: Advanced Ransomware Campaign (5-card chain - Expert)
1. Watering Hole Attack → Deploy Patching or IPS
2. Privilege Escalation via Kernel Exploit → Deploy EDR
3. Scheduled Task Persistence → Deploy Memory Forensics
4. Mimikatz Credential Dumping → Deploy Credential Guard
5. Ransomware Deployment → Deploy DLP and Deception Technology

---

## Expansion Decks

The ideas below have been built out as printable expansion cards:

### Expansion Threat Cards (T-13 to T-20)
Supply chain attacks, insider threats, IoT device compromise, cloud API abuse, DNS tunneling, and physical security bypass — see `../expansion-deck/advanced-threats.md`.

### Expansion Defense Cards (D-25 to D-43)
Application whitelisting, behavioral analytics, container security, cloud security posture management, response playbooks, and backup/DR variants — see `../expansion-deck/advanced-defenses.md`.

---

*Sample card sheets for Incident Zero board game*
*For complete game rules, see `docs/rules/core-rules.md` and `docs/rules/module-incident-response.md`*