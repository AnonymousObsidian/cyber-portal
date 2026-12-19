# VigilCore Academy: Training Guide

**Cyber Security Professional Programme**, 26 weeks, from beginner to job-ready.

This guide lists every week, module, course, material, video, link, project, and event in the programme. Use it with the portal: the portal is where you submit work, take quizzes and earn badges.

## 1. Programme at a glance

- Duration: 26 weeks, 10-12 hours a week (about 6 guided + 4-6 lab hours)
- Format: Instructor-led, hands-on Linux labs
- Entry requirement: Basic computer literacy only
- Lab computer: 16 GB RAM, quad-core CPU with virtualisation, 100 GB disk
- Standards aligned: Cisco, ISC2, PTA, PISF, Pakistan National Cyber Security Policy, NIST CSF, ISO/IEC 27001

**To complete the programme you need:**

- 80%+ attendance
- All 5 Cisco badges
- All weekly evidence submitted
- Overall score 60%+

**Graduate outputs:** 5 Cisco badges, ISC2 CC exam readiness, 7 portfolio pieces, 5 entry-level roles.

## 2. How to use this programme

- Work in order: finish each week's lesson, lab and evidence before moving on.
- Mark a week complete only when its evidence is submitted. Each completed week earns a badge.
- Use the Library for videos and materials. Watch a video once for the idea, then repeat the lab from memory.
- Keep a learning log: one line per session with what you did, what broke and how you fixed it.
- Submit evidence through Assignments, using the week's number, so your instructor can review it.
- Take each module quiz after its module. The pass mark is 60%, and retakes are unlimited.
- Practise in the CTF Arena every week. Real-world challenges build the habits the labs teach.

## 3. Video guidelines

- Before you watch: read the week's topics so you know what to look for.
- While you watch: pause to predict the next step, then check it on screen.
- After you watch: do the lab without the video, and write down each step from memory.
- Pause and rewatch any section on subnetting, packet flow or permissions. These are the most common stumbling points.
- Only use videos from trusted sources. Check the channel name and the date, and prefer current material for tools that change often.
- Never copy commands or configurations from a video into a live system you do not own or are not authorised to test.

## 4. Phases and gates

### Phase 1 - Foundations (weeks 1-2)

Lab setup, threat actors, common attacks, OSINT and data protection.

### Phase 2 - Networking Core (weeks 3-13)

Networking project from Week 3: models, addressing, services, device configuration and a multi-LAN build.

### Phase 3 - Defend / Attack / Automate (weeks 14-26)

Defensive monitoring, ethical hacking, scripting for security, and a purple-team capstone.

**Gates:**

- Week 13: Network build capstone, two module badges and ISC2 CC readiness.
- Week 26: Full pen-test report presented to a client panel.

## 5. Assessment

| Component | Weight |
|---|---|
| Weekly evidence (labs, worksheets, reports) | 30% |
| Module checkpoint exams | 20% |
| Week 13 network build capstone | 15% |
| ISC2 CC practice exam | 5% |
| Week 26 purple-team capstone | 30% |

Grade bands: Distinction 85+, Merit 70+, Pass 60+, Refer below 60.

## 6. Modules

### Cybersecurity Foundations (weeks 1–2)

The groundwork: a working lab, the threat landscape, and the everyday habits (passwords, data handling, policy awareness) every security professional needs.

**Outcomes**

- Build and use a Linux virtual lab safely
- Describe threat actors and common attacks
- Apply basic OSINT and data-protection practice
- Explain PTA policy awareness and career paths

**Tools:** VirtualBox, Kali Linux, VirusTotal, Maltego, Bitwarden, OSINT Framework

### Networking Fundamentals, Devices & Configuration (weeks 3–13)

Hands-on networking from the ground up, ending in a multi-LAN build that you design, configure and document yourself.

**Outcomes**

- Explain the OSI and TCP/IP models and how traffic moves
- Subnet IPv4 and configure IPv6, DHCP and DNS
- Configure and harden switches, routers and wireless
- Build and verify a small multi-LAN network

**Tools:** Cisco Packet Tracer, GNS3, Wireshark, Nmap, PuTTY, Linux Terminal, Windows PowerShell

### Network Defense (weeks 14–18)

Think like a defender: detect, filter, encrypt and respond.

**Outcomes**

- Map adversary behaviour to MITRE ATT&CK
- Write ACLs and next-generation firewall policies
- Apply cryptography and cloud security basics
- Triage SIEM alerts and follow incident-response steps

**Tools:** Wazuh, Snort, Suricata, pfSense, OpenSSL, MITRE ATT&CK

### Ethical Hacking & Pen Testing (weeks 19–24)

Authorised attack practice, always inside a written scope and always reported clearly.

**Outcomes**

- Scope engagements and agree rules of engagement
- Run recon and vulnerability scans and rank findings with CVSS
- Exploit network, wireless and web weaknesses (OWASP Top 10)
- Analyse post-exploitation and lateral movement

**Tools:** Kali Linux, Nmap, Metasploit, Nikto, Gobuster, Aircrack-ng, CVSS, Greenbone OpenVAS

### Automation & Security Scripting (weeks 25–25)

Turn repeated security work into reliable, reviewable scripts.

**Outcomes**

- Script log analysis and alert triage
- Schedule scans and automate OSINT enrichment
- Use threat-intel APIs and handle secrets safely

**Tools:** Python, PowerShell, Git, GitHub, VS Code, Regex, VirusTotal, Shodan

### Purple-Team Capstone (weeks 26–26)

Bring the whole programme together for a client-facing result.

**Outcomes**

- Run a plan-attack-detect-contain exercise
- Produce a combined pen-test and incident report
- Brief a client panel and prepare CV and interview material

**Tools:** Kali Linux, Wazuh, MITRE ATT&CK, Git

## 7. Weekly lessons (all 26 weeks)

### Week 1: Foundations & Linux Lab

*Module: Cybersecurity Foundations*

**Topics**

- Install VirtualBox and Kali Linux
- Linux basics: navigation, users and permissions
- Snapshots and lab safety rules

**Hands-on lab:** Build a Kali VM, take a snapshot, and run 10 core Linux commands, recording the output.

**Evidence to submit:** Screenshot of the running VM, a command log (.txt) and a 150-word reflection.

**Videos:** see the Library in the portal, or search for the topic on YouTube.

### Week 2: Threats, OSINT, Data Protection & PTA

*Module: Cybersecurity Foundations*

**Topics**

- Threat actors and motivations
- Phishing, malware and social engineering
- OSINT with Maltego and OSINT Framework; PTA policy awareness

**Hands-on lab:** Map a public organisation's exposure with OSINT Framework and Maltego, check a sample file on VirusTotal, and set up Bitwarden.

**Evidence to submit:** A two-page OSINT report and a password-manager setup screenshot.

**Videos:** see the Library in the portal, or search for the topic on YouTube.

### Week 3: OSI & TCP/IP

*Module: Networking Fundamentals, Devices & Configuration*

**Topics**

- OSI seven layers compared with TCP/IP
- Encapsulation and PDUs
- Networking project kickoff

**Hands-on lab:** Capture a DNS and an HTTP exchange in Wireshark and label each layer.

**Evidence to submit:** Annotated Wireshark capture (.pcap) and a layer diagram.

**Videos:** see the Library in the portal, or search for the topic on YouTube.

### Week 4: IPv4 Subnetting

*Module: Networking Fundamentals, Devices & Configuration*

**Topics**

- Binary and address classes
- CIDR and subnet masks
- VLSM basics

**Hands-on lab:** Split a /24 into four networks in Packet Tracer and document each range.

**Evidence to submit:** Subnet table and the Packet Tracer file.

**Videos:**

- [Professor Messer: Seven Second Subnetting (lesson page)](https://www.professormesser.com/professor-messer-archives/n10-007/seven-second-subnetting-2/)
- [Professor Messer: Subnetting, Network+ N10-005 (lesson page)](https://www.professormesser.com/network-plus/n10-005/subnetting/)

### Week 5: IPv6 & DHCP

*Module: Networking Fundamentals, Devices & Configuration*

**Topics**

- IPv6 addressing and notation
- SLAAC versus DHCPv6
- The DHCP DORA lease process

**Hands-on lab:** Configure a DHCP pool on a router in Packet Tracer and verify IPv6 addressing.

**Evidence to submit:** Configuration output (.txt) and a verification screenshot.

**Videos:** see the Library in the portal, or search for the topic on YouTube.

### Week 6: DNS & ARP

*Module: Networking Fundamentals, Devices & Configuration*

**Topics**

- DNS hierarchy and record types
- ARP resolution and ARP spoofing risk
- Static versus dynamic name resolution

**Hands-on lab:** Use nslookup and arp -a, and watch ARP table changes in GNS3.

**Evidence to submit:** Command log and a short explanation of how to defend against ARP spoofing.

**Videos:** see the Library in the portal, or search for the topic on YouTube.

### Week 7: TCP, UDP & Ports

*Module: Networking Fundamentals, Devices & Configuration*

**Topics**

- The TCP three-way handshake and teardown
- UDP use cases
- Port states and common services

**Hands-on lab:** Scan a lab host with Nmap and compare TCP and UDP behaviour in Wireshark.

**Evidence to submit:** Nmap output and a capture-filter screenshot.

**Videos:** see the Library in the portal, or search for the topic on YouTube.

### Week 8: Wireless

*Module: Networking Fundamentals, Devices & Configuration*

**Topics**

- 802.11 standards and WPA2/WPA3
- Access point configuration
- Wireless threats and rogue APs

**Hands-on lab:** Configure a secure SSID with WPA2/WPA3 in Packet Tracer and list the risks.

**Evidence to submit:** Configuration file and a risk table.

**Videos:** see the Library in the portal, or search for the topic on YouTube.

### Week 9: Troubleshooting

*Module: Networking Fundamentals, Devices & Configuration*

**Topics**

- A structured troubleshooting method
- Ping, traceroute and show commands
- Common layer-based faults

**Hands-on lab:** Find and fix three seeded faults in a broken topology.

**Evidence to submit:** Fault log with cause, fix and verification for each fault.

**Videos:** see the Library in the portal, or search for the topic on YouTube.

### Week 10: Switch Configuration

*Module: Networking Fundamentals, Devices & Configuration*

**Topics**

- VLANs and trunking
- Port security
- Spanning Tree basics

**Hands-on lab:** Configure two VLANs with a trunk and port security on a switch.

**Evidence to submit:** Running-config excerpt and verification output.

**Videos:** see the Library in the portal, or search for the topic on YouTube.

### Week 11: Router Configuration & Routing

*Module: Networking Fundamentals, Devices & Configuration*

**Topics**

- Router-on-a-stick
- Static routing
- OSPF basics

**Hands-on lab:** Connect three routers, configure static routes and confirm reachability.

**Evidence to submit:** Routing table output and a topology diagram.

**Videos:** see the Library in the portal, or search for the topic on YouTube.

### Week 12: Hardening Devices, OS & Accounts

*Module: Networking Fundamentals, Devices & Configuration*

**Topics**

- Disable unused services
- Strong AAA and SSH
- OS and account hardening baselines

**Hands-on lab:** Harden a router and a Windows VM against a checklist.

**Evidence to submit:** Hardening checklist with before-and-after evidence.

**Videos:** see the Library in the portal, or search for the topic on YouTube.

### Week 13: Network Build Capstone

*Module: Networking Fundamentals, Devices & Configuration*

**Topics**

- Requirements and an addressing plan
- Build a multi-LAN network
- Verification and documentation

**Hands-on lab:** Build and document a multi-LAN network from your own plan.

**Evidence to submit:** Network build capstone (15% of the grade) and the Networking Devices badge.

**Videos:** see the Library in the portal, or search for the topic on YouTube.

### Week 14: MITRE ATT&CK & Threat Intelligence

*Module: Network Defense*

**Topics**

- ATT&CK tactics and techniques
- Mapping an incident to ATT&CK
- Threat-intel sources and IOCs

**Hands-on lab:** Map a sample attack chain to ATT&CK using the Navigator.

**Evidence to submit:** ATT&CK mapping table with at least eight techniques.

**Videos:** see the Library in the portal, or search for the topic on YouTube.

### Week 15: ACLs & Next-Gen Firewalls

*Module: Network Defense*

**Topics**

- Standard and extended ACLs
- pfSense rules and NAT
- Next-generation firewall features

**Hands-on lab:** Write ACLs on a router and pfSense rules that allow only HTTP to one server.

**Evidence to submit:** ACL configuration, rule screenshots and test results.

**Videos:** see the Library in the portal, or search for the topic on YouTube.

### Week 16: Cryptography & Cloud Security

*Module: Network Defense*

**Topics**

- Symmetric versus asymmetric cryptography
- Hashing and TLS with OpenSSL
- The cloud shared-responsibility model

**Hands-on lab:** Create a self-signed certificate with OpenSSL, verify a hash, and review a cloud checklist.

**Evidence to submit:** Certificate, hash output and the cloud checklist.

**Videos:** see the Library in the portal, or search for the topic on YouTube.

### Week 17: SIEM & Alert Triage (Wazuh)

*Module: Network Defense*

**Topics**

- Wazuh agents and rules
- The alert triage workflow
- Snort and Suricata alerts

**Hands-on lab:** Deploy a Wazuh agent, trigger three alerts and triage them.

**Evidence to submit:** Triage log with alert, verdict and action for each.

**Videos:** see the Library in the portal, or search for the topic on YouTube.

### Week 18: Incident Response, Compliance & EDR

*Module: Network Defense*

**Topics**

- The NIST incident-response lifecycle
- EDR concepts
- NCSP, NIST CSF and ISO 27001 overview

**Hands-on lab:** Write a ransomware playbook mapped to NIST CSF.

**Evidence to submit:** Playbook and a compliance mapping table. Includes the Network Defense badge.

**Videos:** see the Library in the portal, or search for the topic on YouTube.

### Week 19: Pen-Test Scoping & Ethics

*Module: Ethical Hacking & Pen Testing*

**Topics**

- Scope and rules of engagement
- Legal and ethical boundaries
- PTES and OWASP methodology

**Hands-on lab:** Draft a scope and rules-of-engagement document for a fictional client.

**Evidence to submit:** Completed rules-of-engagement template with scope and exclusions.

**Videos:** see the Library in the portal, or search for the topic on YouTube.

### Week 20: Recon & Vulnerability Scanning

*Module: Ethical Hacking & Pen Testing*

**Topics**

- Active and passive reconnaissance
- Nmap scripting and OpenVAS scans
- CVSS scoring

**Hands-on lab:** Scan the lab target with Nmap and Greenbone OpenVAS and score five findings with CVSS.

**Evidence to submit:** Scan report and a CVSS table.

**Videos:** see the Library in the portal, or search for the topic on YouTube.

### Week 21: Exploiting Network Services

*Module: Ethical Hacking & Pen Testing*

**Topics**

- Service enumeration
- Metasploit modules
- Exploit risk and safe lab use

**Hands-on lab:** Exploit a deliberately vulnerable lab service with Metasploit and document the path.

**Evidence to submit:** Exploit write-up with commands and screenshots.

**Videos:** see the Library in the portal, or search for the topic on YouTube.

### Week 22: Wireless & Web Attacks (OWASP)

*Module: Ethical Hacking & Pen Testing*

**Topics**

- Handshake capture in the lab with Aircrack-ng
- OWASP Top 10 categories
- Nikto and Gobuster enumeration

**Hands-on lab:** Run Nikto and Gobuster against DVWA in the lab and identify two OWASP risks.

**Evidence to submit:** Findings list mapped to the OWASP Top 10.

**Videos:** see the Library in the portal, or search for the topic on YouTube.

### Week 23: Post-Exploitation & Forensics

*Module: Ethical Hacking & Pen Testing*

**Topics**

- Privilege escalation basics
- Lateral movement concepts
- Evidence handling and chain of custody

**Hands-on lab:** Enumerate a compromised lab host and record evidence with hashes.

**Evidence to submit:** Evidence log with hashes and timestamps.

**Videos:** see the Library in the portal, or search for the topic on YouTube.

### Week 24: AI-Assisted Testing & Reporting

*Module: Ethical Hacking & Pen Testing*

**Topics**

- Using AI agents to assist recon and triage
- Verifying AI output
- Writing findings clearly

**Hands-on lab:** Draft a pen-test finding with AI help, then verify every claim by hand.

**Evidence to submit:** Finding report and verification notes. Includes the Ethical Hacker badge.

**Videos:** see the Library in the portal, or search for the topic on YouTube.

### Week 25: Automation & Scripting (Python)

*Module: Automation & Security Scripting*

**Topics**

- Python and PowerShell for log parsing
- Scheduled tasks with cron and Task Scheduler
- Threat-intel enrichment with VirusTotal and Shodan

**Hands-on lab:** Write a script that parses logs with regex and enriches IPs through an API, with the key read from an environment variable.

**Evidence to submit:** Script (.py or .ps1), a Git repository link and sample output.

**Videos:** see the Library in the portal, or search for the topic on YouTube.

### Week 26: Purple-Team Capstone

*Module: Purple-Team Capstone*

**Topics**

- The plan-attack-detect-contain cycle
- A combined pen-test and incident report
- A 15-minute client briefing and CV review

**Hands-on lab:** Run a purple-team exercise end to end and brief a client panel.

**Evidence to submit:** Pen-test and incident report, briefing slides or recording, and an updated CV.

**Videos:** see the Library in the portal, or search for the topic on YouTube.

## 8. Training materials (cheat sheets and templates)

### Linux command cheat sheet

```text
ls -la          list files, including hidden ones
cd /path         change directory
pwd              show where you are
mkdir / rm -r    create and remove directories (rm -r is permanent)
cat, less, head, tail   read files
chmod 640 file   owner read/write, group read, others nothing
sudo apt update  refresh package lists
ps aux | grep x  find running processes
ip a             show network interfaces and addresses
```

### Threat actors at a glance

```text
Script kiddies: low skill, use existing tools, often seek attention.
Cybercriminals: financially motivated, running ransomware and fraud.
Hacktivists: politically or socially motivated, often defacement or leaks.
Nation-state actors: espionage or disruption, well resourced, patient.
Insiders: staff or contractors with legitimate access who misuse it.
```

### Subnetting cheat sheet

```text
/24 = 256 addresses, 254 usable hosts
/25 = 128 addresses, 126 usable
/26 = 64 addresses, 62 usable
/27 = 32 addresses, 30 usable
/28 = 16 addresses, 14 usable
/30 = 4 addresses, 2 usable (typical point-to-point link)
Usable hosts = 2^(host bits) - 2. The network and broadcast addresses are not usable.
```

### OSI and TCP/IP, side by side

```text
OSI 7 Application, 6 Presentation, 5 Session  ->  TCP/IP Application
OSI 4 Transport  ->  TCP/IP Transport (TCP, UDP)
OSI 3 Network  ->  TCP/IP Internet (IP, ICMP)
OSI 2 Data link  ->  TCP/IP Network access (Ethernet, ARP)
OSI 1 Physical  ->  TCP/IP Network access (cables, signals)
```

### Wazuh alert triage checklist

```text
1. Confirm the alert source, time and rule.
2. Check the affected host and user account.
3. Look for related alerts in the same time window.
4. Decide: true positive, benign true positive, or false positive.
5. Record the verdict and the evidence you used.
6. Escalate confirmed activity with its MITRE ATT&CK technique IDs.
```

### Pen-test report structure

```text
1. Executive summary: the risk in plain language, for a non-technical reader.
2. Scope and rules of engagement.
3. Methodology and tools used.
4. Findings: title, CVSS score, evidence, business impact, recommended fix.
5. Remediation priorities, highest risk first.
6. Appendix: raw scan output with timestamps.
```

### Secrets handling checklist

```text
Never hard-code API keys or passwords in scripts.
Read secrets from environment variables or a secrets manager.
Add .env and key files to .gitignore before the first commit.
If a secret leaks, revoke and rotate it. Deleting the commit is not enough.
Give each script its own least-privilege key.
```

### Purple-team exercise plan

```text
Objectives: which detections are you testing?
Scope: systems, accounts and time window agreed in writing.
Attack plan: map each step to an ATT&CK technique.
Detection checks: which alert should fire, and did it?
Containment: how you stop the activity once confirmed.
Lessons learned: gaps, owners and deadlines.
```

## 9. Reference links (official documentation)

- [Kali Linux documentation](https://www.kali.org/docs/)
- [ISC2 Certified in Cybersecurity](https://www.isc2.org/certifications/cc)
- [Cisco Networking Academy](https://www.netacad.com/)
- [Wireshark documentation](https://www.wireshark.org/docs/)
- [Nmap reference guide](https://nmap.org/book/man.html)
- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [MITRE ATT&CK knowledge base](https://attack.mitre.org/)
- [NIST Cybersecurity Framework](https://www.nist.gov/cyberframework)
- [Python documentation](https://docs.python.org/3/)
- [Channel: Professor Messer (free CompTIA A+ and Security+ training)](https://www.youtube.com/c/professormesser)
- [Channel: NetworkChuck (IT and cyber fundamentals)](https://www.youtube.com/c/NetworkChuck)
- [Channel: Professor Messer (CompTIA Network+)](https://www.youtube.com/c/professormesser)
- [Channel: David Bombal (networking and Cisco labs)](https://www.youtube.com/results?search_query=David+Bombal+networking)
- [Channel: Black Hills Information Security (blue team and defence)](https://www.youtube.com/c/BlackHillsInformationSecurity)
- [Channel: Hak5 (security tools and labs)](https://www.youtube.com/c/hak5)
- [Channel: 13Cubed (digital forensics and incident response)](https://www.youtube.com/results?search_query=13Cubed+digital+forensics)
- [Channel: John Hammond (CTFs, malware and pentesting)](https://www.youtube.com/c/JohnHammond010)
- [Channel: The Cyber Mentor (practical ethical hacking)](https://www.youtube.com/results?search_query=The+Cyber+Mentor+ethical+hacking)
- [Channel: IppSec (Hack The Box walkthroughs)](https://www.youtube.com/results?search_query=IppSec+hack+the+box)
- [Channel: Null Byte (hacking tools and tutorials)](https://www.youtube.com/c/NullByteWHT)
- [Channel: LiveOverflow (security and reverse engineering)](https://www.youtube.com/results?search_query=LiveOverflow+security)
- [Channel: Cyberspatial (careers and the business of security)](https://www.youtube.com/c/Cyberspatial)
- [Channel: Day Cyberwox (cloud security)](https://www.youtube.com/c/DayCyberwox)

## 10. Recommended English YouTube channels

Channel links are a starting point. Check each channel once, and prefer recent videos for fast-changing tools.

- [Professor Messer (free CompTIA A+ and Security+ training)](https://www.youtube.com/c/professormesser)
- [NetworkChuck (IT and cyber fundamentals)](https://www.youtube.com/c/NetworkChuck)
- [Professor Messer (CompTIA Network+)](https://www.youtube.com/c/professormesser)
- [David Bombal (networking and Cisco labs)](https://www.youtube.com/results?search_query=David+Bombal+networking)
- [Black Hills Information Security (blue team and defence)](https://www.youtube.com/c/BlackHillsInformationSecurity)
- [Hak5 (security tools and labs)](https://www.youtube.com/c/hak5)
- [13Cubed (digital forensics and incident response)](https://www.youtube.com/results?search_query=13Cubed+digital+forensics)
- [John Hammond (CTFs, malware and pentesting)](https://www.youtube.com/c/JohnHammond010)
- [The Cyber Mentor (practical ethical hacking)](https://www.youtube.com/results?search_query=The+Cyber+Mentor+ethical+hacking)
- [IppSec (Hack The Box walkthroughs)](https://www.youtube.com/results?search_query=IppSec+hack+the+box)
- [Null Byte (hacking tools and tutorials)](https://www.youtube.com/c/NullByteWHT)
- [LiveOverflow (security and reverse engineering)](https://www.youtube.com/results?search_query=LiveOverflow+security)
- [Cyberspatial (careers and the business of security)](https://www.youtube.com/c/Cyberspatial)
- [Day Cyberwox (cloud security)](https://www.youtube.com/c/DayCyberwox)

## 11. Portfolio projects

### Week 2: Home Lab & Threat Brief

Build your Kali Linux lab and write a one-page brief on the threats most relevant to a small business.

**Deliverables**

- Lab screenshot and snapshot proof
- One-page threat brief with three sources

**Skills:** VirtualBox, Kali Linux, Threat modelling

### Week 2: OSINT Exposure Report

Map what a public organisation reveals about itself online, using only public sources.

**Deliverables**

- Maltego graph export
- Two-page report with risk ranking and mitigations

**Skills:** OSINT, Maltego, Data protection

### Week 4: Subnetting & IP Addressing Plan

Design an addressing plan for a three-department office with room to grow.

**Deliverables**

- Subnet table with ranges and usable hosts
- Packet Tracer file that pings across subnets

**Skills:** IPv4, CIDR, Packet Tracer

### Week 13: Multi-LAN Network Build

Build, configure and document a multi-LAN network from your own requirements.

**Deliverables**

- Topology diagram
- Device configurations
- Verification outputs and a test log

**Skills:** VLANs, Routing, Switch and router configuration

### Week 17: Hardening & Monitoring Pack

Harden a device against a checklist, then show a Wazuh alert you triaged end to end.

**Deliverables**

- Before-and-after hardening evidence
- Triage log with three alerts and verdicts

**Skills:** Hardening, Wazuh, Alert triage

### Week 24: Penetration Test Report

Test an authorised lab target within scope and report the findings the way a client needs them.

**Deliverables**

- Full pen-test report
- CVSS-ranked findings with evidence and fixes

**Skills:** Nmap, Metasploit, CVSS, Report writing

### Week 25: Python Log Triage Script

Write a script that parses logs, flags suspicious IPs and enriches them through a threat-intel API.

**Deliverables**

- Script in a Git repository
- README and sample output
- API key read from environment

**Skills:** Python, Regex, Git, Threat-intel APIs

## 12. Career tracks and courses

Each track has beginner, intermediate and advanced courses. A track certificate is issued automatically when every course in the track is complete.

### IT & Operating Systems

*Start here: everyone new to IT.* How computers, operating systems and user accounts really work, from first principles to hardening and forensic evidence.

**Beginner**

- **How computers work.** Hardware parts, memory, storage, and how software talks to hardware.
  - Topics: CPU, RAM, storage and what each one does; The boot process from power-on to login; Drivers, firmware and BIOS/UEFI
  - Hands-on: Open a VM's settings and identify every virtual component and its specification.
- **Operating system essentials.** What an OS does: processes, memory, files and users across Windows, Linux and macOS.
  - Topics: Kernel versus user space; Processes, services and scheduling; Installing and updating an OS safely
  - Hands-on: Install a Linux VM and a Windows VM, then compare their process lists.
- **Files, users and permissions.** How an operating system decides who can read, change or run what.
  - Topics: NTFS permissions versus Linux rwx modes; Users, groups and administrator rights; Least privilege on a workstation
  - Hands-on: Create a standard user on Linux and on Windows and test which actions are denied.

**Intermediate**

- **Windows for defenders.** Services, the registry, scheduled tasks and Event Viewer, read from a security angle.
  - Topics: Services and scheduled tasks as persistence points; Run keys and what normal looks like; Key event IDs: logon 4624 and 4625, process creation 4688
  - Hands-on: Export Security event logs and find one failed and one successful logon.
- **Linux administration.** systemd, packages, cron and journald for day-to-day administration.
  - Topics: systemctl and service units; Package management and updates; journalctl logs and cron schedules
  - Hands-on: Create a systemd service that writes a timestamp to a log, then read it with journalctl.
- **Active Directory fundamentals.** Domains, OUs, Group Policy and authentication for IT and security staff.
  - Topics: Forests, domains, sites and OUs; Group Policy objects and inheritance; Kerberos versus NTLM basics
  - Hands-on: Build a small lab domain, create an OU and apply a password policy through Group Policy.

**Advanced**

- **Process, memory and privilege internals.** How processes are created, memory is mapped and privileges are enforced, and what attackers abuse.
  - Topics: Virtual memory, paging and ASLR; Privilege levels: user, kernel, SYSTEM and root; Injection and hooking concepts at a high level
  - Hands-on: Inspect a process's parent-child tree, memory maps and privileges with Process Explorer or /proc.
- **Operating system hardening.** Harden Windows and Linux against recognised baselines with mandatory access controls.
  - Topics: CIS Benchmarks and Microsoft security baselines; AppArmor or SELinux enforcement; auditd rules and Windows audit policy
  - Hands-on: Apply a CIS-based checklist to a Linux VM and show the audit records it produces.
- **Forensic artefacts across operating systems.** Where Windows and Linux record evidence of what happened, and how to collect it safely.
  - Topics: Prefetch, Amcache and event logs on Windows; auth.log, journald and shell history on Linux; Hashing and chain of custody
  - Hands-on: Collect logs from a lab host, hash them with SHA-256 and document the collection.

### Networking

*Foundation for every security role.* Addressing, routing, core services and secure architecture, from a home network to encrypted, zero-trust designs.

**Beginner**

- **What a network is.** Devices, media and addresses that let computers talk, from home Wi-Fi to the internet.
  - Topics: Hosts, switches, routers and access points; IP addresses, MAC addresses and what each identifies; The role of your ISP
  - Hands-on: Find your IP address, gateway and DNS server, then draw the path to a website.
- **Everyday network tools.** ping, traceroute and ipconfig/ip: the first commands for diagnosing a connection.
  - Topics: ICMP echo and reachability; Tracing the route to find where latency appears; Reading ARP and DNS results
  - Hands-on: Ping your gateway, a public IP and a domain name, and explain each result.
- **Home and office network anatomy.** How a small network is built, and where security starts.
  - Topics: Modem, router, switch and access point roles; NAT and private address ranges; Guest networks and default password risk
  - Hands-on: Document your own home or lab network as a diagram listing every device.

**Intermediate**

- **Subnetting and VLANs.** Dividing networks into subnets and separating traffic with VLANs.
  - Topics: Binary, CIDR and subnet masks; Network, broadcast and usable ranges; 802.1Q tagging on trunks
  - Hands-on: Design a /24 with three VLANs in Packet Tracer and verify inter-VLAN routing.
- **Routing and switching in practice.** How traffic is forwarded between devices and networks.
  - Topics: MAC tables and switch forwarding; Static routes and default gateways; Spanning Tree and loop prevention
  - Hands-on: Build a three-router topology and confirm every host can reach every other host.
- **DNS, DHCP and NAT.** The three services that make a network usable, and how each one fails.
  - Topics: DNS record types and the resolution flow; DHCP leases and options; NAT and port forwarding effects
  - Hands-on: Trace a DNS query with dig or nslookup and watch a DHCP lease renew.
- **Firewalls and segmentation.** Controlling traffic between zones with stateful firewalls.
  - Topics: Stateful inspection and rule order; Inside, DMZ and outside zones; Default-deny and rule review
  - Hands-on: Write a pfSense rule set that allows web traffic from the LAN and blocks everything else.

**Advanced**

- **Routing protocols and routing security.** How OSPF and BGP build routes, and how route hijacks happen.
  - Topics: OSPF areas and link-state basics; BGP path selection and AS paths; Route filtering, RPKI and hijack risk
  - Hands-on: Configure OSPF across three routers, filter one route and verify the routing table changes.
- **TLS, certificates and PKI.** How encrypted sessions are established, and where trust can break.
  - Topics: TLS 1.2 versus 1.3 handshakes; Certificate chains, CAs and revocation; Misconfigurations and downgrade risks
  - Hands-on: Inspect a site's certificate chain with openssl s_client and check its protocol versions.
- **Advanced packet analysis.** Reading traffic in Wireshark to find faults and attacks.
  - Topics: Display filters and follow-TCP-stream; Retransmissions, resets and latency; Spotting scans, ARP spoofing and DNS anomalies
  - Hands-on: Capture an Nmap scan in the lab and identify it from the packets alone.
- **Zero trust network architecture.** Designing networks that verify every request instead of trusting the perimeter.
  - Topics: Identity-based access and continuous verification; Microsegmentation and enforcement points; Monitoring east-west traffic
  - Hands-on: Write a segmentation plan for a three-tier application and justify each allowed flow.

### SOC Analyst

*Target role: Tier 1 to Tier 2 analyst.* Monitor, triage, investigate and hunt. Turn raw logs into confirmed incidents and clear decisions.

**Beginner**

- **SOC roles and workflow.** How a Security Operations Centre runs: tiers, shifts, tickets and escalation.
  - Topics: Tier 1, 2 and 3 responsibilities; Ticket lifecycle: detect, triage, escalate, close; Shift handover standards
  - Hands-on: Write a ticket for a suspicious login with severity, evidence and next steps.
- **Log sources and event context.** The logs that matter most, and what normal looks like in them.
  - Topics: Windows Security, Sysmon and firewall logs; Linux auth, syslog and web server logs; Timestamps, time zones and time sync
  - Hands-on: Collect five log types from a lab and list the fields you would search on.
- **Alert basics and false positives.** Why alerts fire, and how to separate noise from risk.
  - Topics: Rule logic and thresholds; Common false-positive patterns; Baselining normal behaviour
  - Hands-on: Tune one noisy alert in a lab rule set and record the before-and-after volume.
- **Phishing and email triage.** Recognising phishing and handling reported emails safely.
  - Topics: Headers, SPF, DKIM and DMARC results; Safe analysis of links and attachments; Containment: purge, block and notify
  - Hands-on: Analyse a sample phishing email's headers and write the sender path and verdict.

**Intermediate**

- **SIEM queries and correlation.** Searching and correlating events to answer "what happened?"
  - Topics: Field-based searches and time windows; Correlating logons, process starts and connections; Shift monitoring dashboards
  - Hands-on: Write a query that finds a successful logon followed by a suspicious process within 10 minutes.
- **Malware triage basics.** First-pass analysis of suspicious files, without running them unsafely.
  - Topics: Static indicators: hashes, strings, imports; Dynamic behaviour in an isolated sandbox; IOCs for blocking and hunting
  - Hands-on: Look up a sample hash in a sandboxed lab and write an IOC list.
- **Endpoint detection and response.** Using EDR telemetry to see process trees, network activity and containment actions.
  - Topics: Process trees and parent-child anomalies; Isolating a host and collecting artefacts; Writing detections from EDR events
  - Hands-on: Review a process tree from a lab EDR or Sysmon and identify the initial access step.
- **Vulnerability alert handling.** Turning scanner output into prioritised, owned remediation tasks.
  - Topics: Severity versus exploitability versus exposure; Deduplication and false-positive checks; SLA-based tracking with owners
  - Hands-on: Triage ten scanner findings into a prioritised list with owners and due dates.

**Advanced**

- **Threat hunting with ATT&CK.** Proactively searching for adversary behaviour that alerts miss.
  - Topics: Hypothesis-driven hunts from ATT&CK techniques; Stack counting and anomaly searches; Turning hunts into detections
  - Hands-on: Hunt for scheduled-task persistence across lab hosts and convert the query into a detection.
- **Incident handling and escalation.** Running an incident from detection to lessons learned.
  - Topics: Severity matrix and escalation paths; Evidence preservation and communication; Post-incident review with MTTD and MTTR
  - Hands-on: Run a ransomware tabletop exercise and write the timeline and decisions.
- **SOC metrics and automation.** Measuring SOC performance and automating repetitive triage with SOAR playbooks.
  - Topics: MTTD, MTTR and false-positive rate; Playbook design: trigger, enrich, decide, act; Guardrails for automated containment
  - Hands-on: Design a playbook that enriches an IP with threat intel and opens a ticket only if it is malicious.
- **Applied threat intelligence.** Using intelligence to prioritise detection and defence.
  - Topics: Strategic, operational and tactical intelligence; STIX and TAXII sharing basics; Intelligence-driven detection priorities
  - Hands-on: Map three public campaign reports to ATT&CK and choose the top two detections to build.

### Security Engineer

*Target role: engineers who build and run controls.* Secure architecture, identity, cloud, secure code and detection engineering, built as code.

**Beginner**

- **Security principles and design.** Principles that shape secure systems: least privilege, defence in depth, secure defaults.
  - Topics: Least privilege and separation of duties; Defence in depth layers; Reducing attack surface
  - Hands-on: Review a simple web application architecture and list five changes that reduce its attack surface.
- **Identity and access management.** Authentication, MFA, single sign-on and access reviews.
  - Topics: Passwords, MFA and passkeys; SSO and federation basics (SAML, OIDC); Joiner-mover-leaver processes
  - Hands-on: Enable MFA on a lab account and document an access review for three users.
- **Secure configuration and encryption basics.** Keep systems in a known secure state, and use encryption correctly.
  - Topics: Baselines and configuration drift; Hashing versus encryption versus encoding; Key management responsibilities
  - Hands-on: Encrypt a file with OpenSSL and explain why the key must be stored separately.

**Intermediate**

- **Network security architecture.** Segmented, monitored networks with secure remote access.
  - Topics: DMZ and zone design; VPN and remote access patterns; Logging and inspection points
  - Hands-on: Draw a segmented architecture with a DMZ web tier and justify each firewall rule.
- **Cloud security configuration.** Securing cloud accounts, identity, storage and logging.
  - Topics: IAM roles and least-privilege policies; Public storage exposure checks; Cloud audit logging and alerting
  - Hands-on: Review a sample cloud policy and fix one overly broad permission.
- **Secure coding and code review.** Spotting common flaws in code and fixing them before release.
  - Topics: Input validation and output encoding; Injection and broken access control; Dependency and secret scanning in pipelines
  - Hands-on: Find and fix a SQL injection in a deliberately vulnerable lab application.
- **Container and endpoint hardening.** Securing workloads and endpoints in modern stacks.
  - Topics: Minimal base images and image hygiene; Container privileges; Device compliance baselines
  - Hands-on: Scan a container image for vulnerabilities and remove two high-risk packages.

**Advanced**

- **Threat modelling.** Systematically finding design-level threats before they are built.
  - Topics: STRIDE and data-flow diagrams; Attack trees and risk ranking; Turning threats into requirements
  - Hands-on: Threat-model a login service with a data-flow diagram and list ten threats with mitigations.
- **Detection engineering as code.** Writing, testing and versioning detections like software.
  - Topics: Detection rules in version control; Unit tests with sample logs; ATT&CK coverage mapping
  - Hands-on: Store three detection rules in Git, test them against sample logs and record ATT&CK coverage.
- **Secure SDLC and DevSecOps.** Building security into delivery pipelines without blocking every release.
  - Topics: Security gates and risk-based exceptions; SAST, DAST and software composition analysis; Developer feedback loops
  - Hands-on: Add a dependency scan to a CI pipeline and fail the build only on critical findings.
- **Zero trust engineering at scale.** Identity-aware access, device posture and resilient architecture.
  - Topics: Device posture and identity-aware proxies; Blast radius reduction; Recovery-oriented design
  - Hands-on: Write a zero-trust access design for an internal application and list the controls it depends on.

### GRC Expert

*Target role: governance, risk and compliance.* Risk, policy, frameworks, audit evidence and business resilience, including the Pakistani regulatory context.

**Beginner**

- **Risk basics.** Identifying, assessing and recording risk in plain language.
  - Topics: Likelihood and impact scoring; Risk registers and owners; Inherent versus residual risk
  - Hands-on: Build a risk register with five risks for a small business and score each one.
- **Policies, standards and controls.** How governance documents fit together, and how controls prove they work.
  - Topics: Policy, standard, procedure and guideline; Control objectives and evidence; Ownership and review cycles
  - Hands-on: Write a one-page acceptable use policy and map two of its clauses to controls.
- **Governance and accountability.** Why security governance exists, and who is accountable for what.
  - Topics: Board and management responsibilities; CISO, data owner and custodian roles; Security metrics for executives
  - Hands-on: Draft a three-metric dashboard for an executive audience.
- **Privacy and data protection basics.** Handling personal data responsibly under common frameworks.
  - Topics: Classifying personal data; Consent, purpose limitation and retention; Data subject rights and breach notification concepts
  - Hands-on: Classify a sample customer dataset and set a retention rule for each field.

**Intermediate**

- **NIST CSF in practice.** Using the framework's functions to assess and improve a security programme.
  - Topics: Govern, Identify, Protect, Detect, Respond and Recover (CSF 2.0); Current versus target profiles; Gap analysis and roadmaps
  - Hands-on: Assess a sample organisation against CSF categories and produce a prioritised gap list.
- **ISO/IEC 27001 and the ISMS.** The management system for information security, and how audits test it.
  - Topics: ISMS scope and risk assessment; The Statement of Applicability; Internal audit and management review
  - Hands-on: Write a Statement of Applicability for ten Annex A controls with justifications.
- **Pakistan's cyber regulatory context.** Themes from Pakistan's National Cyber Security Policy and the PTA and PISF frameworks. This course summarises themes only: always check the current official texts.
  - Topics: Objectives of the National Cyber Security Policy; What telecom and ISP licensees must consider; How PISF-style frameworks guide critical information infrastructure
  - Hands-on: Map a sample organisation's controls to the national policy objectives they touch.
- **Third-party and vendor risk.** Assessing suppliers who handle your data or systems.
  - Topics: Due diligence questionnaires and evidence; Security clauses in contracts; Ongoing monitoring of critical suppliers
  - Hands-on: Assess one cloud supplier with a questionnaire and list the findings you would negotiate.

**Advanced**

- **Audit readiness and evidence.** Preparing controls and records so audits pass on evidence, not memory.
  - Topics: Evidence types: configurations, logs, approvals; Sampling and audit trails; Remediating findings with owners and dates
  - Hands-on: Prepare an evidence pack for one control, including a sample and its audit trail.
- **Business continuity and resilience.** Keeping critical services running and recovering within agreed limits.
  - Topics: Business impact analysis; RTO and RPO targets; ISO 22301 concepts and exercise testing
  - Hands-on: Run a business impact analysis for three services and set an RTO and RPO for each.
- **Risk quantification and board reporting.** Expressing cyber risk in money and probability for leaders.
  - Topics: Annualised loss expectancy (SLE x ARO); FAIR concepts at an introductory level; Risk appetite and tolerance statements
  - Hands-on: Calculate the annualised loss for one scenario with stated assumptions and write a two-line recommendation.
- **Compliance programme management.** Keeping a compliance programme current as rules and frameworks change.
  - Topics: Regulatory horizon scanning; Mapping controls across frameworks; Continuous compliance monitoring
  - Hands-on: Map five controls across NIST CSF and ISO 27001 and identify where one control satisfies both.

### OSINT & Dark Web Intelligence

*Investigators, SOC and threat intelligence analysts.* Gather and verify public information legally and ethically, from search skills to dark web threat research.

**Beginner**

- **OSINT fundamentals.** What OSINT is, its legal and ethical limits, and how to plan an investigation.
  - Topics: Intelligence cycle: direction, collection, processing, analysis; Legal and ethical limits for public-source research; Documenting sources in a research log
  - Hands-on: Write an investigation plan for a fictional company and record every source you would use.
- **Search engines and public records.** Advanced search operators, public registries and archives that show what organisations publish.
  - Topics: Search operators: site, filetype, intitle and quotes; Company registries, WHOIS and DNS history; Web archives and cached pages
  - Hands-on: Trace a sample organisation's domains, registrations and archived pages, and list what they reveal.

**Intermediate**

- **OSINT tools in practice.** Using Maltego, theHarvester and SpiderFoot to map people, domains and infrastructure.
  - Topics: Entity graphs in Maltego; Email and subdomain discovery with theHarvester; Automated recon with SpiderFoot
  - Hands-on: Map the public footprint of a lab domain you own and export the graph.
- **Social media and image intelligence.** Verifying identities, locations and timelines from social media and photos.
  - Topics: Reverse image search and EXIF metadata; Geolocation from visual clues; Account correlation and profile verification
  - Hands-on: Verify a photo's date and location using metadata, reverse image search and visual clues, and record your reasoning.

**Advanced**

- **Dark web OSINT (safe, legal research).** How threat researchers monitor the dark web for leaked data and threats, safely and within the law.
  - Topics: What the dark web is, and what it is not; Threat intelligence sources: leak monitoring and public reports; Safe research: isolated VMs, no purchases, no contact with sellers, legal review first
  - Hands-on: Review a public report on leaked credentials and write a monitoring plan for an organisation, without accessing any marketplace.
- **Threat actor profiling with OSINT.** Linking infrastructure, handles and TTPs into an actor profile that helps defenders.
  - Topics: Infrastructure pivoting: domains, certificates and IP addresses; Handle reuse and attribution confidence levels; Writing an intelligence report for defenders
  - Hands-on: Build a profile of a published threat actor from public reports, and rate your confidence in each claim.

### GitHub for Security

*Everyone building a security portfolio.* Use Git and GitHub like a security professional: version control, secure repositories, automated security checks and a public portfolio.

**Beginner**

- **Git and GitHub basics.** Version control, repositories, commits, branches and pull requests.
  - Topics: git init, add, commit, status and log; Remote repositories: push and pull; Branches and pull requests
  - Hands-on: Create a repository, make three commits on a branch and open a pull request into main.
- **Secure repository setup.** Protect repositories from leaked secrets and unsafe defaults.
  - Topics: A .gitignore for secrets, keys and build files; Branch protection and required reviews; Two-factor authentication and SSH keys
  - Hands-on: Turn on two-factor authentication, add a .gitignore and protect the main branch.

**Intermediate**

- **GitHub security features.** Dependabot, secret scanning, code scanning and security advisories.
  - Topics: Dependency alerts and Dependabot updates; Secret scanning and push protection; Code scanning results
  - Hands-on: Turn on Dependabot alerts and secret scanning for a practice repository, then review one alert.
- **Automating checks with GitHub Actions.** Run tests and security scanners automatically on every push.
  - Topics: Workflow structure: on, jobs and steps; Running a linter and a dependency audit in CI; Least-privilege tokens for workflows
  - Hands-on: Add a workflow that runs a Python linter and a dependency audit on every push.

**Advanced**

- **Secure software supply chain.** Pinning, signing and verifying what your code depends on.
  - Topics: Pinning actions to commit SHAs; Generating a software bill of materials (SBOM); Signed commits and artifact attestations
  - Hands-on: Pin every action in a workflow to a commit SHA and generate an SBOM for a sample project.
- **Portfolio publishing with GitHub Pages.** Publish a professional portfolio site from a repository, safely.
  - Topics: GitHub Pages sources and custom domains; Portfolio structure with one page per project; Keeping private data and credentials out of public sites
  - Hands-on: Publish a one-page portfolio that links to three of your project repositories.

## 13. CTF Arena challenges

Challenge titles, categories and difficulty are listed here. The scenarios and flags are only shown inside the portal, so you have to work them out yourself.

| Challenge | Category | Difficulty | Points |
|---|---|---|---|
| Base64 Breadcrumb | Encoding | easy | 50 |
| Who Is Brute-Forcing? | Blue team | easy | 100 |
| Shifted Analyst Note | Cryptography | easy | 50 |
| Crack the Hash | Forensics | medium | 150 |
| The Public Bucket | Cloud | medium | 150 |
| Exposed Database | Network | medium | 100 |
| Look-Alike Sender | Email | medium | 200 |
| Hidden Command | Endpoint | hard | 300 |

**Real-world CTF platforms to practise on:**

- [picoCTF](https://picoctf.org/): Beginner-friendly challenges for students.
- [OverTheWire](https://overthewire.org/wargames/): Linux and security wargames, from basics up.
- [PortSwigger Web Security Academy](https://portswigger.net/web-security): Free web security labs.
- [TryHackMe](https://tryhackme.com/): Guided rooms and hands-on labs.
- [Hack The Box](https://www.hackthebox.com/): Machines and challenges for all levels.
- [CyberDefenders](https://cyberdefenders.org/): Blue team labs: logs, forensics and SOC work.

## 14. Hackathons and CTF competitions

Dates change. Always check the event page before you plan around a date.

- **Mountain West Cyber Challenge 2027** (ctf), 2027-02-06. Teams of up to 4 students, one 4-hour CTF round. Registration closes 20 January 2027. [Event page](https://crisp.cs.du.edu/news/mwcc-feb-6-2027/)
- **XPLOITX 2.0 Cybersecurity CTF 2027** (ctf), 2027-02-10 to 2027-02-11. 24-hour hybrid CTF. Registration opens 1 December 2026. [Event page](https://internshala.com/competitions/xploitx-2-0-cybersecurity-ctf-2027/)
- **Microsoft x WiCyS Capture the Flag 2027** (ctf), 2027-01-14. For WiCyS members, aimed at early-career and career-changing professionals. Application closes 21 December 2026. [Event page](https://www.wicys.org/benefits/amazon-security-capture-the-flag)
- **@Hack 2027** (hackathon), 2027-03-27 to 2027-03-28. In-person cybersecurity hackathon for post-secondary students. [Event page](https://technationcanada.ca/en/events/hack-challenge/)
- **IEEE SA Cybersecurity Hackathon 2027** (hackathon), date to be confirmed. Sign up for official dates, rules and preview webinars. [Event page](https://engagestandards.ieee.org/cybersecurity-hackathon-2027)
- **MITRE Embedded CTF (eCTF) 2027** (ctf), date to be confirmed. Team hardware-security challenge. Eligibility rules apply: US citizens and permanent residents 13+, others 18+. [Event page](https://ectf.mitre.org/)
- **TU Delft CTF 2027** (ctf), date to be confirmed. Free, beginner-friendly team CTF. The 2026 registration has closed; watch for 2027. [Event page](https://ctf.ewi.tudelft.nl/)

## 15. Certification path

- Week 2: Intro to Cybersecurity (Cisco)
- Week 9: Networking Basics (Cisco)
- Week 13: Networking Devices & Initial Configuration (Cisco)
- Week 13: Certified in Cybersecurity (CC) exam readiness (ISC2)
- Week 18: Network Defense (Cisco)
- Week 24: Ethical Hacker (Cisco)

Your certificate is issued when you complete the programme, and it can be verified in the portal. It is signed by Ahmed Ali, Chief Executive Officer, Eclipox.

## 16. Careers

### SOC Analyst Tier 1

Watch SIEM and EDR alerts, triage them and escalate real incidents.

**Portfolio evidence:** Alert triage log; Wazuh detection write-up

### Junior Network Security Administrator

Configure and harden switches, routers, firewalls and wireless networks.

**Portfolio evidence:** Multi-LAN network build; Hardening checklist

### Junior Penetration Tester

Plan authorised tests, find and rank vulnerabilities, and report them clearly.

**Portfolio evidence:** Pen-test report; CVSS-ranked findings table

### IT Support (Security Focus)

Support users and devices while applying security baselines and incident steps.

**Portfolio evidence:** Incident response playbook; Account hardening evidence

### GRC / Compliance Assistant

Map controls to frameworks and help prepare evidence for audits.

**Portfolio evidence:** Compliance mapping table; Risk register sample

## 17. Six-month internship

After approval you can apply for the internship. Each month has three tasks. Upload one file per task and your trainer reviews it. When every task is approved, your internship is marked complete. The trainer's contact details are shown in the portal and are set by the admin.

- Month 1: **Lab and network baseline.** Build your lab, document the topology, and capture one hour of baseline traffic.
- Month 1: **Asset inventory.** List every device and service in your lab with owner, purpose and risk rating.
- Month 1: **Security awareness brief.** Write a one-page brief for non-technical staff on phishing and passwords.
- Month 2: **Hardening checklist.** Harden one Windows and one Linux host against a recognised baseline. Show before-and-after evidence.
- Month 2: **Access review.** Review accounts and permissions in your lab and remove or justify every excess right.
- Month 2: **Patch cycle.** Run one patch cycle with a documented test, rollout and rollback plan.
- Month 3: **SIEM ingestion.** Send logs from two sources into a SIEM and show the parsing is correct.
- Month 3: **Detection rules.** Write three detection rules and test each against sample logs.
- Month 3: **Alert triage log.** Triage ten alerts, recording verdict, evidence and action for each.
- Month 4: **Vulnerability assessment.** Scan an authorised lab target and produce a CVSS-ranked findings list.
- Month 4: **Web application review.** Find and document three OWASP Top 10 issues in a deliberately vulnerable lab app.
- Month 4: **Remediation tracking.** Track each finding to a fix with owner, due date and retest result.
- Month 5: **Incident response exercise.** Run a tabletop exercise and write the timeline, decisions and lessons learned.
- Month 5: **Forensic collection.** Collect and hash evidence from a lab host, and document chain of custody.
- Month 5: **Automation script.** Write a script that enriches alerts with threat intelligence, keeping keys in environment variables.
- Month 6: **Pen-test report.** Write a full report for one lab engagement, with an executive summary and findings.
- Month 6: **Portfolio publication.** Publish your projects in a Git repository and a one-page portfolio site.
- Month 6: **Final presentation.** Present your work to the trainer in 15 minutes and answer questions.

## 18. Further guides

- [Portfolio guide](/docs/PORTFOLIO_GUIDE.md)
- [GitHub showcase guide](/docs/GITHUB_SHOWCASE_GUIDE.md)
