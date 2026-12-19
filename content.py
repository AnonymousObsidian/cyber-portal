"""Seed content for the Professional Cyber Security Programme.

Loaded into the database on first run. Edit here, then reset the database
(or insert/update rows) to change the programme content.
"""

PROGRAMME = {
    "weeks": 26,
    "hours_per_week": "10-12 hours a week (about 6 guided + 4-6 lab hours)",
    "format": "Instructor-led, hands-on Linux labs",
    "entry_requirement": "Basic computer literacy only",
    "lab_hardware": "16 GB RAM, quad-core CPU with virtualisation, 100 GB disk",
    "standards": [
        "Cisco", "ISC2", "PTA", "PISF", "Pakistan National Cyber Security Policy",
        "NIST CSF", "ISO/IEC 27001",
    ],
    "completion": [
        "80%+ attendance",
        "All 5 Cisco badges",
        "All weekly evidence submitted",
        "Overall score 60%+",
    ],
    "graduate_outputs": "5 Cisco badges, ISC2 CC exam readiness, 7 portfolio pieces, 5 entry-level roles",
}

PHASES = [
    {"title": "Phase 1 - Foundations", "weeks": "1-2",
     "summary": "Lab setup, threat actors, common attacks, OSINT and data protection."},
    {"title": "Phase 2 - Networking Core", "weeks": "3-13",
     "summary": "Networking project from Week 3: models, addressing, services, device configuration and a multi-LAN build."},
    {"title": "Phase 3 - Defend / Attack / Automate", "weeks": "14-26",
     "summary": "Defensive monitoring, ethical hacking, scripting for security, and a purple-team capstone."},
]

GATES = [
    {"week": 13, "text": "Network build capstone, two module badges and ISC2 CC readiness."},
    {"week": 26, "text": "Full pen-test report presented to a client panel."},
]

MODULES = [
    {
        "slug": "foundations", "title": "Cybersecurity Foundations", "phase": 1, "week_start": 1, "week_end": 2,
        "outcomes": [
            "Build and use a Linux virtual lab safely",
            "Describe threat actors and common attacks",
            "Apply basic OSINT and data-protection practice",
            "Explain PTA policy awareness and career paths",
        ],
        "tools": ["VirtualBox", "Kali Linux", "VirusTotal", "Maltego", "Bitwarden", "OSINT Framework"],
        "extended": "The groundwork: a working lab, the threat landscape, and the everyday habits "
                    "(passwords, data handling, policy awareness) every security professional needs.",
    },
    {
        "slug": "networking", "title": "Networking Fundamentals, Devices & Configuration", "phase": 2,
        "week_start": 3, "week_end": 13,
        "outcomes": [
            "Explain the OSI and TCP/IP models and how traffic moves",
            "Subnet IPv4 and configure IPv6, DHCP and DNS",
            "Configure and harden switches, routers and wireless",
            "Build and verify a small multi-LAN network",
        ],
        "tools": ["Cisco Packet Tracer", "GNS3", "Wireshark", "Nmap", "PuTTY", "Linux Terminal", "Windows PowerShell"],
        "extended": "Hands-on networking from the ground up, ending in a multi-LAN build that you "
                    "design, configure and document yourself.",
    },
    {
        "slug": "defense", "title": "Network Defense", "phase": 3, "week_start": 14, "week_end": 18,
        "outcomes": [
            "Map adversary behaviour to MITRE ATT&CK",
            "Write ACLs and next-generation firewall policies",
            "Apply cryptography and cloud security basics",
            "Triage SIEM alerts and follow incident-response steps",
        ],
        "tools": ["Wazuh", "Snort", "Suricata", "pfSense", "OpenSSL", "MITRE ATT&CK"],
        "extended": "Think like a defender: detect, filter, encrypt and respond.",
    },
    {
        "slug": "pentest", "title": "Ethical Hacking & Pen Testing", "phase": 3, "week_start": 19, "week_end": 24,
        "outcomes": [
            "Scope engagements and agree rules of engagement",
            "Run recon and vulnerability scans and rank findings with CVSS",
            "Exploit network, wireless and web weaknesses (OWASP Top 10)",
            "Analyse post-exploitation and lateral movement",
        ],
        "tools": ["Kali Linux", "Nmap", "Metasploit", "Nikto", "Gobuster", "Aircrack-ng", "CVSS", "Greenbone OpenVAS"],
        "extended": "Authorised attack practice, always inside a written scope and always reported clearly.",
    },
    {
        "slug": "automation", "title": "Automation & Security Scripting", "phase": 3, "week_start": 25, "week_end": 25,
        "outcomes": [
            "Script log analysis and alert triage",
            "Schedule scans and automate OSINT enrichment",
            "Use threat-intel APIs and handle secrets safely",
        ],
        "tools": ["Python", "PowerShell", "Git", "GitHub", "VS Code", "Regex", "VirusTotal", "Shodan"],
        "extended": "Turn repeated security work into reliable, reviewable scripts.",
    },
    {
        "slug": "capstone", "title": "Purple-Team Capstone", "phase": 3, "week_start": 26, "week_end": 26,
        "outcomes": [
            "Run a plan-attack-detect-contain exercise",
            "Produce a combined pen-test and incident report",
            "Brief a client panel and prepare CV and interview material",
        ],
        "tools": ["Kali Linux", "Wazuh", "MITRE ATT&CK", "Git"],
        "extended": "Bring the whole programme together for a client-facing result.",
    },
]


def _lesson(week, module, title, topics, lab, evidence):
    return {"week": week, "module": module, "title": title, "topics": topics, "lab": lab, "evidence": evidence}


LESSONS = [
    _lesson(1, "foundations", "Foundations & Linux Lab",
            ["Install VirtualBox and Kali Linux", "Linux basics: navigation, users and permissions",
             "Snapshots and lab safety rules"],
            "Build a Kali VM, take a snapshot, and run 10 core Linux commands, recording the output.",
            "Screenshot of the running VM, a command log (.txt) and a 150-word reflection."),
    _lesson(2, "foundations", "Threats, OSINT, Data Protection & PTA",
            ["Threat actors and motivations", "Phishing, malware and social engineering",
             "OSINT with Maltego and OSINT Framework; PTA policy awareness"],
            "Map a public organisation's exposure with OSINT Framework and Maltego, check a sample file on "
            "VirusTotal, and set up Bitwarden.",
            "A two-page OSINT report and a password-manager setup screenshot."),
    _lesson(3, "networking", "OSI & TCP/IP",
            ["OSI seven layers compared with TCP/IP", "Encapsulation and PDUs", "Networking project kickoff"],
            "Capture a DNS and an HTTP exchange in Wireshark and label each layer.",
            "Annotated Wireshark capture (.pcap) and a layer diagram."),
    _lesson(4, "networking", "IPv4 Subnetting",
            ["Binary and address classes", "CIDR and subnet masks", "VLSM basics"],
            "Split a /24 into four networks in Packet Tracer and document each range.",
            "Subnet table and the Packet Tracer file."),
    _lesson(5, "networking", "IPv6 & DHCP",
            ["IPv6 addressing and notation", "SLAAC versus DHCPv6", "The DHCP DORA lease process"],
            "Configure a DHCP pool on a router in Packet Tracer and verify IPv6 addressing.",
            "Configuration output (.txt) and a verification screenshot."),
    _lesson(6, "networking", "DNS & ARP",
            ["DNS hierarchy and record types", "ARP resolution and ARP spoofing risk",
             "Static versus dynamic name resolution"],
            "Use nslookup and arp -a, and watch ARP table changes in GNS3.",
            "Command log and a short explanation of how to defend against ARP spoofing."),
    _lesson(7, "networking", "TCP, UDP & Ports",
            ["The TCP three-way handshake and teardown", "UDP use cases", "Port states and common services"],
            "Scan a lab host with Nmap and compare TCP and UDP behaviour in Wireshark.",
            "Nmap output and a capture-filter screenshot."),
    _lesson(8, "networking", "Wireless",
            ["802.11 standards and WPA2/WPA3", "Access point configuration", "Wireless threats and rogue APs"],
            "Configure a secure SSID with WPA2/WPA3 in Packet Tracer and list the risks.",
            "Configuration file and a risk table."),
    _lesson(9, "networking", "Troubleshooting",
            ["A structured troubleshooting method", "Ping, traceroute and show commands",
             "Common layer-based faults"],
            "Find and fix three seeded faults in a broken topology.",
            "Fault log with cause, fix and verification for each fault."),
    _lesson(10, "networking", "Switch Configuration",
            ["VLANs and trunking", "Port security", "Spanning Tree basics"],
            "Configure two VLANs with a trunk and port security on a switch.",
            "Running-config excerpt and verification output."),
    _lesson(11, "networking", "Router Configuration & Routing",
            ["Router-on-a-stick", "Static routing", "OSPF basics"],
            "Connect three routers, configure static routes and confirm reachability.",
            "Routing table output and a topology diagram."),
    _lesson(12, "networking", "Hardening Devices, OS & Accounts",
            ["Disable unused services", "Strong AAA and SSH", "OS and account hardening baselines"],
            "Harden a router and a Windows VM against a checklist.",
            "Hardening checklist with before-and-after evidence."),
    _lesson(13, "networking", "Network Build Capstone",
            ["Requirements and an addressing plan", "Build a multi-LAN network", "Verification and documentation"],
            "Build and document a multi-LAN network from your own plan.",
            "Network build capstone (15% of the grade) and the Networking Devices badge."),
    _lesson(14, "defense", "MITRE ATT&CK & Threat Intelligence",
            ["ATT&CK tactics and techniques", "Mapping an incident to ATT&CK", "Threat-intel sources and IOCs"],
            "Map a sample attack chain to ATT&CK using the Navigator.",
            "ATT&CK mapping table with at least eight techniques."),
    _lesson(15, "defense", "ACLs & Next-Gen Firewalls",
            ["Standard and extended ACLs", "pfSense rules and NAT", "Next-generation firewall features"],
            "Write ACLs on a router and pfSense rules that allow only HTTP to one server.",
            "ACL configuration, rule screenshots and test results."),
    _lesson(16, "defense", "Cryptography & Cloud Security",
            ["Symmetric versus asymmetric cryptography", "Hashing and TLS with OpenSSL",
             "The cloud shared-responsibility model"],
            "Create a self-signed certificate with OpenSSL, verify a hash, and review a cloud checklist.",
            "Certificate, hash output and the cloud checklist."),
    _lesson(17, "defense", "SIEM & Alert Triage (Wazuh)",
            ["Wazuh agents and rules", "The alert triage workflow", "Snort and Suricata alerts"],
            "Deploy a Wazuh agent, trigger three alerts and triage them.",
            "Triage log with alert, verdict and action for each."),
    _lesson(18, "defense", "Incident Response, Compliance & EDR",
            ["The NIST incident-response lifecycle", "EDR concepts",
             "NCSP, NIST CSF and ISO 27001 overview"],
            "Write a ransomware playbook mapped to NIST CSF.",
            "Playbook and a compliance mapping table. Includes the Network Defense badge."),
    _lesson(19, "pentest", "Pen-Test Scoping & Ethics",
            ["Scope and rules of engagement", "Legal and ethical boundaries", "PTES and OWASP methodology"],
            "Draft a scope and rules-of-engagement document for a fictional client.",
            "Completed rules-of-engagement template with scope and exclusions."),
    _lesson(20, "pentest", "Recon & Vulnerability Scanning",
            ["Active and passive reconnaissance", "Nmap scripting and OpenVAS scans", "CVSS scoring"],
            "Scan the lab target with Nmap and Greenbone OpenVAS and score five findings with CVSS.",
            "Scan report and a CVSS table."),
    _lesson(21, "pentest", "Exploiting Network Services",
            ["Service enumeration", "Metasploit modules", "Exploit risk and safe lab use"],
            "Exploit a deliberately vulnerable lab service with Metasploit and document the path.",
            "Exploit write-up with commands and screenshots."),
    _lesson(22, "pentest", "Wireless & Web Attacks (OWASP)",
            ["Handshake capture in the lab with Aircrack-ng", "OWASP Top 10 categories",
             "Nikto and Gobuster enumeration"],
            "Run Nikto and Gobuster against DVWA in the lab and identify two OWASP risks.",
            "Findings list mapped to the OWASP Top 10."),
    _lesson(23, "pentest", "Post-Exploitation & Forensics",
            ["Privilege escalation basics", "Lateral movement concepts", "Evidence handling and chain of custody"],
            "Enumerate a compromised lab host and record evidence with hashes.",
            "Evidence log with hashes and timestamps."),
    _lesson(24, "pentest", "AI-Assisted Testing & Reporting",
            ["Using AI agents to assist recon and triage", "Verifying AI output", "Writing findings clearly"],
            "Draft a pen-test finding with AI help, then verify every claim by hand.",
            "Finding report and verification notes. Includes the Ethical Hacker badge."),
    _lesson(25, "automation", "Automation & Scripting (Python)",
            ["Python and PowerShell for log parsing", "Scheduled tasks with cron and Task Scheduler",
             "Threat-intel enrichment with VirusTotal and Shodan"],
            "Write a script that parses logs with regex and enriches IPs through an API, with the key "
            "read from an environment variable.",
            "Script (.py or .ps1), a Git repository link and sample output."),
    _lesson(26, "capstone", "Purple-Team Capstone",
            ["The plan-attack-detect-contain cycle", "A combined pen-test and incident report",
             "A 15-minute client briefing and CV review"],
            "Run a purple-team exercise end to end and brief a client panel.",
            "Pen-test and incident report, briefing slides or recording, and an updated CV."),
]

QUIZZES = [
    {"module": "foundations", "title": "Quiz: Cybersecurity Foundations", "questions": [
        {"q": "What term describes a person or group that attempts to exploit systems?",
         "options": ["Threat actor", "Firewall", "Hash", "VLAN"], "answer": 0,
         "why": "A threat actor is the person or group behind an attack."},
        {"q": "Which tool checks files and URLs against malware databases?",
         "options": ["Wireshark", "VirusTotal", "Nmap", "Packet Tracer"], "answer": 1,
         "why": "VirusTotal aggregates scanner results for files, hashes and URLs."},
        {"q": "Phishing is best described as:",
         "options": ["Scanning open ports", "Tricking users into revealing credentials",
                     "Encrypting a disk", "Subnetting a network"], "answer": 1,
         "why": "Phishing deceives people, usually through fake messages, into giving up secrets."},
        {"q": "What does OSINT stand for?",
         "options": ["Open Source Intelligence", "Operating System Integration Network",
                     "Online Secure Information Node", "Official Security Incident Notice"], "answer": 0,
         "why": "OSINT means intelligence gathered from publicly available sources."},
        {"q": "Which is the strongest password practice?",
         "options": ["Reusing one password across sites", "Unique long passphrases in a password manager",
                     "Short words with a number added", "Writing it on a sticky note"], "answer": 1,
         "why": "Unique, long passphrases stored in a password manager resist reuse and guessing."},
    ]},
    {"module": "networking", "title": "Quiz: Networking Fundamentals", "questions": [
        {"q": "How many layers does the OSI model have?",
         "options": ["5", "7", "4", "8"], "answer": 1,
         "why": "The OSI model has seven layers."},
        {"q": "Which subnet mask corresponds to /24?",
         "options": ["255.255.0.0", "255.255.255.0", "255.255.255.128", "255.0.0.0"], "answer": 1,
         "why": "/24 means 24 network bits, which is 255.255.255.0."},
        {"q": "Which protocol resolves names to IP addresses?",
         "options": ["DHCP", "ARP", "DNS", "ICMP"], "answer": 2,
         "why": "DNS maps domain names to IP addresses."},
        {"q": "Which transport protocol is connectionless?",
         "options": ["TCP", "UDP", "HTTP", "SSH"], "answer": 1,
         "why": "UDP sends datagrams without a handshake or acknowledgement."},
        {"q": "ARP maps which two things?",
         "options": ["IP address to MAC address", "Domain name to IP address",
                     "MAC address to hostname", "IP address to port"], "answer": 0,
         "why": "ARP finds the MAC address that belongs to a known IP address on the local network."},
    ]},
    {"module": "defense", "title": "Quiz: Network Defense", "questions": [
        {"q": "MITRE ATT&CK is best described as:",
         "options": ["A firewall vendor", "A knowledge base of adversary tactics and techniques",
                     "A cryptographic standard", "A SIEM product"], "answer": 1,
         "why": "ATT&CK catalogues real-world adversary behaviour."},
        {"q": "Which tool is a network intrusion detection system?",
         "options": ["Snort", "pfSense", "OpenSSL", "Gobuster"], "answer": 0,
         "why": "Snort inspects traffic and raises alerts on suspicious patterns."},
        {"q": "An access control list (ACL) typically:",
         "options": ["Filters traffic based on rules", "Encrypts disks",
                     "Assigns IP addresses", "Scans for vulnerabilities"], "answer": 0,
         "why": "ACLs permit or deny traffic according to matching rules."},
        {"q": "Alert triage in a SIEM means:",
         "options": ["Deleting all logs", "Prioritising and investigating alerts to decide if they are real",
                     "Patching servers only", "Creating user accounts"], "answer": 1,
         "why": "Triage decides which alerts are true positives and what to do about them."},
        {"q": "AES is which kind of cryptographic primitive?",
         "options": ["Hash function", "Symmetric block cipher", "Asymmetric cipher", "Network protocol"],
         "answer": 1,
         "why": "AES encrypts fixed-size blocks with one shared key."},
    ]},
    {"module": "pentest", "title": "Quiz: Ethical Hacking & Pen Testing", "questions": [
        {"q": "Rules of engagement define:",
         "options": ["Scope, timing and permitted actions", "The price of the test",
                     "The attacker's identity", "Malware signatures"], "answer": 0,
         "why": "They set what may be tested, when, and how, before any testing starts."},
        {"q": "CVSS is used to:",
         "options": ["Score vulnerability severity", "Scan wireless networks",
                     "Encrypt email", "Manage DNS zones"], "answer": 0,
         "why": "CVSS gives a standard 0-10 severity score."},
        {"q": "The OWASP Top 10 is a list of:",
         "options": ["Common web application risks", "Router models", "Cloud vendors", "Kali tools"],
         "answer": 0,
         "why": "It lists the most critical web application security risks."},
        {"q": "Metasploit is primarily used for:",
         "options": ["Exploit development and testing", "Log storage",
                     "DNS hosting", "Password hashing"], "answer": 0,
         "why": "Metasploit is a framework for developing and running exploits."},
        {"q": "Which tool brute-forces directories and files on a web server?",
         "options": ["Gobuster", "Aircrack-ng", "Wireshark", "PuTTY"], "answer": 0,
         "why": "Gobuster enumerates paths and files using wordlists."},
    ]},
    {"module": "automation", "title": "Quiz: Automation & Security Scripting", "questions": [
        {"q": "Which tool schedules recurring jobs on Linux?",
         "options": ["cron", "Task Manager", "Regedit", "Notepad"], "answer": 0,
         "why": "cron runs commands on a schedule; Task Scheduler does the same on Windows."},
        {"q": "Git is used for:",
         "options": ["Version control", "Network routing", "Disk encryption", "Password cracking"],
         "answer": 0,
         "why": "Git tracks changes to files and supports collaboration."},
        {"q": "The safest way to supply an API key to a script is:",
         "options": ["Hard-coding it in the script", "An environment variable or secrets manager",
                     "Posting it in a public repository", "Emailing it to a colleague"], "answer": 1,
         "why": "Secrets kept out of code and out of version control are far less likely to leak."},
        {"q": "Regular expressions are used to:",
         "options": ["Match and extract text patterns", "Compile C code",
                     "Route packets", "Render graphics"], "answer": 0,
         "why": "Regex finds and extracts patterns, such as IP addresses, in log lines."},
        {"q": "What does SOAR stand for?",
         "options": ["Security Orchestration, Automation and Response", "Secure Online Access Router",
                     "System Operations And Recovery", "Security Output Analysis Report"], "answer": 0,
         "why": "SOAR platforms automate and coordinate security response steps."},
    ]},
    {"module": "capstone", "title": "Quiz: Purple-Team Capstone", "questions": [
        {"q": "Purple teaming combines:",
         "options": ["Red and blue team collaboration", "Two firewalls",
                     "Marketing and sales", "Backup and restore only"], "answer": 0,
         "why": "Attackers (red) and defenders (blue) work together to improve detection."},
        {"q": "The containment step of an incident is intended to:",
         "options": ["Limit the spread of the incident", "Delete evidence",
                     "Publish the data", "Ignore affected systems"], "answer": 0,
         "why": "Containment stops further damage while evidence is preserved."},
        {"q": "A pen-test report should include:",
         "options": ["Findings with severity, evidence and remediation", "Only a list of tools",
                     "Source code of malware", "Marketing claims"], "answer": 0,
         "why": "Clients need to know what was found, how serious it is, and how to fix it."},
        {"q": "Chain of custody refers to:",
         "options": ["Documenting who handled evidence and when", "The physical server location",
                     "Cable colour codes", "Network cable length"], "answer": 0,
         "why": "A documented chain shows evidence was not altered or mishandled."},
        {"q": "In the purple-team cycle, which step comes after detect?",
         "options": ["Plan", "Contain", "Attack", "Recon"], "answer": 1,
         "why": "The cycle runs plan, attack, detect, then contain."},
    ]},
]

CERTIFICATIONS = [
    {"key": "c0", "week": 2, "name": "Intro to Cybersecurity", "provider": "Cisco"},
    {"key": "c1", "week": 9, "name": "Networking Basics", "provider": "Cisco"},
    {"key": "c2", "week": 13, "name": "Networking Devices & Initial Configuration", "provider": "Cisco"},
    {"key": "c3", "week": 13, "name": "Certified in Cybersecurity (CC) exam readiness", "provider": "ISC2"},
    {"key": "c4", "week": 18, "name": "Network Defense", "provider": "Cisco"},
    {"key": "c5", "week": 24, "name": "Ethical Hacker", "provider": "Cisco"},
]

CAREERS = [
    {"title": "SOC Analyst Tier 1",
     "summary": "Watch SIEM and EDR alerts, triage them and escalate real incidents.",
     "portfolio": ["Alert triage log", "Wazuh detection write-up"]},
    {"title": "Junior Network Security Administrator",
     "summary": "Configure and harden switches, routers, firewalls and wireless networks.",
     "portfolio": ["Multi-LAN network build", "Hardening checklist"]},
    {"title": "Junior Penetration Tester",
     "summary": "Plan authorised tests, find and rank vulnerabilities, and report them clearly.",
     "portfolio": ["Pen-test report", "CVSS-ranked findings table"]},
    {"title": "IT Support (Security Focus)",
     "summary": "Support users and devices while applying security baselines and incident steps.",
     "portfolio": ["Incident response playbook", "Account hardening evidence"]},
    {"title": "GRC / Compliance Assistant",
     "summary": "Map controls to frameworks and help prepare evidence for audits.",
     "portfolio": ["Compliance mapping table", "Risk register sample"]},
]

ASSESSMENT = [
    {"key": "weekly", "label": "Weekly evidence (labs, worksheets, reports)", "weight": 30},
    {"key": "exams", "label": "Module checkpoint exams", "weight": 20},
    {"key": "capstone13", "label": "Week 13 network build capstone", "weight": 15},
    {"key": "isc2", "label": "ISC2 CC practice exam", "weight": 5},
    {"key": "capstone26", "label": "Week 26 purple-team capstone", "weight": 30},
]

GRADE_BANDS = [
    {"min": 85, "label": "Distinction"},
    {"min": 70, "label": "Merit"},
    {"min": 60, "label": "Pass"},
    {"min": 0, "label": "Refer"},
]


# ---------------------------------------------------------------- library

from urllib.parse import quote_plus  # noqa: E402

MATERIALS = [
    {"kind": "material", "module": "foundations", "week": 1, "title": "Linux command cheat sheet",
     "body": "ls -la          list files, including hidden ones\n"
             "cd /path         change directory\n"
             "pwd              show where you are\n"
             "mkdir / rm -r    create and remove directories (rm -r is permanent)\n"
             "cat, less, head, tail   read files\n"
             "chmod 640 file   owner read/write, group read, others nothing\n"
             "sudo apt update  refresh package lists\n"
             "ps aux | grep x  find running processes\n"
             "ip a             show network interfaces and addresses"},
    {"kind": "material", "module": "foundations", "week": None, "title": "Threat actors at a glance",
     "body": "Script kiddies: low skill, use existing tools, often seek attention.\n"
             "Cybercriminals: financially motivated, running ransomware and fraud.\n"
             "Hacktivists: politically or socially motivated, often defacement or leaks.\n"
             "Nation-state actors: espionage or disruption, well resourced, patient.\n"
             "Insiders: staff or contractors with legitimate access who misuse it."},
    {"kind": "material", "module": "networking", "week": 4, "title": "Subnetting cheat sheet",
     "body": "/24 = 256 addresses, 254 usable hosts\n"
             "/25 = 128 addresses, 126 usable\n"
             "/26 = 64 addresses, 62 usable\n"
             "/27 = 32 addresses, 30 usable\n"
             "/28 = 16 addresses, 14 usable\n"
             "/30 = 4 addresses, 2 usable (typical point-to-point link)\n"
             "Usable hosts = 2^(host bits) - 2. The network and broadcast addresses are not usable."},
    {"kind": "material", "module": "networking", "week": None, "title": "OSI and TCP/IP, side by side",
     "body": "OSI 7 Application, 6 Presentation, 5 Session  ->  TCP/IP Application\n"
             "OSI 4 Transport  ->  TCP/IP Transport (TCP, UDP)\n"
             "OSI 3 Network  ->  TCP/IP Internet (IP, ICMP)\n"
             "OSI 2 Data link  ->  TCP/IP Network access (Ethernet, ARP)\n"
             "OSI 1 Physical  ->  TCP/IP Network access (cables, signals)"},
    {"kind": "material", "module": "defense", "week": 17, "title": "Wazuh alert triage checklist",
     "body": "1. Confirm the alert source, time and rule.\n"
             "2. Check the affected host and user account.\n"
             "3. Look for related alerts in the same time window.\n"
             "4. Decide: true positive, benign true positive, or false positive.\n"
             "5. Record the verdict and the evidence you used.\n"
             "6. Escalate confirmed activity with its MITRE ATT&CK technique IDs."},
    {"kind": "material", "module": "pentest", "week": None, "title": "Pen-test report structure",
     "body": "1. Executive summary: the risk in plain language, for a non-technical reader.\n"
             "2. Scope and rules of engagement.\n"
             "3. Methodology and tools used.\n"
             "4. Findings: title, CVSS score, evidence, business impact, recommended fix.\n"
             "5. Remediation priorities, highest risk first.\n"
             "6. Appendix: raw scan output with timestamps."},
    {"kind": "material", "module": "automation", "week": None, "title": "Secrets handling checklist",
     "body": "Never hard-code API keys or passwords in scripts.\n"
             "Read secrets from environment variables or a secrets manager.\n"
             "Add .env and key files to .gitignore before the first commit.\n"
             "If a secret leaks, revoke and rotate it. Deleting the commit is not enough.\n"
             "Give each script its own least-privilege key."},
    {"kind": "material", "module": "capstone", "week": 26, "title": "Purple-team exercise plan",
     "body": "Objectives: which detections are you testing?\n"
             "Scope: systems, accounts and time window agreed in writing.\n"
             "Attack plan: map each step to an ATT&CK technique.\n"
             "Detection checks: which alert should fire, and did it?\n"
             "Containment: how you stop the activity once confirmed.\n"
             "Lessons learned: gaps, owners and deadlines."},
]

LINKS = [
    {"kind": "link", "module": "foundations", "week": None, "title": "Kali Linux documentation",
     "url": "https://www.kali.org/docs/"},
    {"kind": "link", "module": "foundations", "week": None, "title": "ISC2 Certified in Cybersecurity",
     "url": "https://www.isc2.org/certifications/cc"},
    {"kind": "link", "module": "networking", "week": None, "title": "Cisco Networking Academy",
     "url": "https://www.netacad.com/"},
    {"kind": "link", "module": "networking", "week": None, "title": "Wireshark documentation",
     "url": "https://www.wireshark.org/docs/"},
    {"kind": "link", "module": "pentest", "week": None, "title": "Nmap reference guide",
     "url": "https://nmap.org/book/man.html"},
    {"kind": "link", "module": "pentest", "week": None, "title": "OWASP Top 10",
     "url": "https://owasp.org/www-project-top-ten/"},
    {"kind": "link", "module": "defense", "week": None, "title": "MITRE ATT&CK knowledge base",
     "url": "https://attack.mitre.org/"},
    {"kind": "link", "module": "defense", "week": None, "title": "NIST Cybersecurity Framework",
     "url": "https://www.nist.gov/cyberframework"},
    {"kind": "link", "module": "automation", "week": None, "title": "Python documentation",
     "url": "https://docs.python.org/3/"},
]


# Videos are not seeded: an admin links a specific video to each week (Admin > Library).
RESOURCES = MATERIALS + LINKS

PROJECTS = [
    {"week": 2, "title": "Home Lab & Threat Brief",
     "brief": "Build your Kali Linux lab and write a one-page brief on the threats most relevant to a small business.",
     "deliverables": ["Lab screenshot and snapshot proof", "One-page threat brief with three sources"],
     "skills": ["VirtualBox", "Kali Linux", "Threat modelling"]},
    {"week": 2, "title": "OSINT Exposure Report",
     "brief": "Map what a public organisation reveals about itself online, using only public sources.",
     "deliverables": ["Maltego graph export", "Two-page report with risk ranking and mitigations"],
     "skills": ["OSINT", "Maltego", "Data protection"]},
    {"week": 4, "title": "Subnetting & IP Addressing Plan",
     "brief": "Design an addressing plan for a three-department office with room to grow.",
     "deliverables": ["Subnet table with ranges and usable hosts", "Packet Tracer file that pings across subnets"],
     "skills": ["IPv4", "CIDR", "Packet Tracer"]},
    {"week": 13, "title": "Multi-LAN Network Build",
     "brief": "Build, configure and document a multi-LAN network from your own requirements.",
     "deliverables": ["Topology diagram", "Device configurations", "Verification outputs and a test log"],
     "skills": ["VLANs", "Routing", "Switch and router configuration"]},
    {"week": 17, "title": "Hardening & Monitoring Pack",
     "brief": "Harden a device against a checklist, then show a Wazuh alert you triaged end to end.",
     "deliverables": ["Before-and-after hardening evidence", "Triage log with three alerts and verdicts"],
     "skills": ["Hardening", "Wazuh", "Alert triage"]},
    {"week": 24, "title": "Penetration Test Report",
     "brief": "Test an authorised lab target within scope and report the findings the way a client needs them.",
     "deliverables": ["Full pen-test report", "CVSS-ranked findings with evidence and fixes"],
     "skills": ["Nmap", "Metasploit", "CVSS", "Report writing"]},
    {"week": 25, "title": "Python Log Triage Script",
     "brief": "Write a script that parses logs, flags suspicious IPs and enriches them through a threat-intel API.",
     "deliverables": ["Script in a Git repository", "README and sample output", "API key read from environment"],
     "skills": ["Python", "Regex", "Git", "Threat-intel APIs"]},
]


# ------------------------------------------------------------ career tracks

PROGRAMME["name"] = "VigilCore Academy"

TRACKS = [
    {"key": "it_os", "title": "IT & Operating Systems", "audience": "Start here: everyone new to IT",
     "summary": "How computers, operating systems and user accounts really work, from first principles "
                "to hardening and forensic evidence."},
    {"key": "networking", "title": "Networking", "audience": "Foundation for every security role",
     "summary": "Addressing, routing, core services and secure architecture, from a home network to "
                "encrypted, zero-trust designs."},
    {"key": "soc", "title": "SOC Analyst", "audience": "Target role: Tier 1 to Tier 2 analyst",
     "summary": "Monitor, triage, investigate and hunt. Turn raw logs into confirmed incidents and clear decisions."},
    {"key": "sec_eng", "title": "Security Engineer", "audience": "Target role: engineers who build and run controls",
     "summary": "Secure architecture, identity, cloud, secure code and detection engineering, built as code."},
    {"key": "grc", "title": "GRC Expert", "audience": "Target role: governance, risk and compliance",
     "summary": "Risk, policy, frameworks, audit evidence and business resilience, including the Pakistani "
                "regulatory context."},
]

LEVELS = ["beginner", "intermediate", "advanced"]


def _course(track, level, title, summary, topics, hands_on):
    return {"track": track, "level": level, "title": title, "summary": summary,
            "topics": topics, "hands_on": hands_on}


COURSES = [
    # IT & Operating Systems
    _course("it_os", "beginner", "How computers work",
            "Hardware parts, memory, storage, and how software talks to hardware.",
            ["CPU, RAM, storage and what each one does", "The boot process from power-on to login",
             "Drivers, firmware and BIOS/UEFI"],
            "Open a VM's settings and identify every virtual component and its specification."),
    _course("it_os", "beginner", "Operating system essentials",
            "What an OS does: processes, memory, files and users across Windows, Linux and macOS.",
            ["Kernel versus user space", "Processes, services and scheduling",
             "Installing and updating an OS safely"],
            "Install a Linux VM and a Windows VM, then compare their process lists."),
    _course("it_os", "beginner", "Files, users and permissions",
            "How an operating system decides who can read, change or run what.",
            ["NTFS permissions versus Linux rwx modes", "Users, groups and administrator rights",
             "Least privilege on a workstation"],
            "Create a standard user on Linux and on Windows and test which actions are denied."),
    _course("it_os", "intermediate", "Windows for defenders",
            "Services, the registry, scheduled tasks and Event Viewer, read from a security angle.",
            ["Services and scheduled tasks as persistence points", "Run keys and what normal looks like",
             "Key event IDs: logon 4624 and 4625, process creation 4688"],
            "Export Security event logs and find one failed and one successful logon."),
    _course("it_os", "intermediate", "Linux administration",
            "systemd, packages, cron and journald for day-to-day administration.",
            ["systemctl and service units", "Package management and updates", "journalctl logs and cron schedules"],
            "Create a systemd service that writes a timestamp to a log, then read it with journalctl."),
    _course("it_os", "intermediate", "Active Directory fundamentals",
            "Domains, OUs, Group Policy and authentication for IT and security staff.",
            ["Forests, domains, sites and OUs", "Group Policy objects and inheritance",
             "Kerberos versus NTLM basics"],
            "Build a small lab domain, create an OU and apply a password policy through Group Policy."),
    _course("it_os", "advanced", "Process, memory and privilege internals",
            "How processes are created, memory is mapped and privileges are enforced, and what attackers abuse.",
            ["Virtual memory, paging and ASLR", "Privilege levels: user, kernel, SYSTEM and root",
             "Injection and hooking concepts at a high level"],
            "Inspect a process's parent-child tree, memory maps and privileges with Process Explorer or /proc."),
    _course("it_os", "advanced", "Operating system hardening",
            "Harden Windows and Linux against recognised baselines with mandatory access controls.",
            ["CIS Benchmarks and Microsoft security baselines", "AppArmor or SELinux enforcement",
             "auditd rules and Windows audit policy"],
            "Apply a CIS-based checklist to a Linux VM and show the audit records it produces."),
    _course("it_os", "advanced", "Forensic artefacts across operating systems",
            "Where Windows and Linux record evidence of what happened, and how to collect it safely.",
            ["Prefetch, Amcache and event logs on Windows", "auth.log, journald and shell history on Linux",
             "Hashing and chain of custody"],
            "Collect logs from a lab host, hash them with SHA-256 and document the collection."),
    # Networking
    _course("networking", "beginner", "What a network is",
            "Devices, media and addresses that let computers talk, from home Wi-Fi to the internet.",
            ["Hosts, switches, routers and access points", "IP addresses, MAC addresses and what each identifies",
             "The role of your ISP"],
            "Find your IP address, gateway and DNS server, then draw the path to a website."),
    _course("networking", "beginner", "Everyday network tools",
            "ping, traceroute and ipconfig/ip: the first commands for diagnosing a connection.",
            ["ICMP echo and reachability", "Tracing the route to find where latency appears",
             "Reading ARP and DNS results"],
            "Ping your gateway, a public IP and a domain name, and explain each result."),
    _course("networking", "beginner", "Home and office network anatomy",
            "How a small network is built, and where security starts.",
            ["Modem, router, switch and access point roles", "NAT and private address ranges",
             "Guest networks and default password risk"],
            "Document your own home or lab network as a diagram listing every device."),
    _course("networking", "intermediate", "Subnetting and VLANs",
            "Dividing networks into subnets and separating traffic with VLANs.",
            ["Binary, CIDR and subnet masks", "Network, broadcast and usable ranges", "802.1Q tagging on trunks"],
            "Design a /24 with three VLANs in Packet Tracer and verify inter-VLAN routing."),
    _course("networking", "intermediate", "Routing and switching in practice",
            "How traffic is forwarded between devices and networks.",
            ["MAC tables and switch forwarding", "Static routes and default gateways",
             "Spanning Tree and loop prevention"],
            "Build a three-router topology and confirm every host can reach every other host."),
    _course("networking", "intermediate", "DNS, DHCP and NAT",
            "The three services that make a network usable, and how each one fails.",
            ["DNS record types and the resolution flow", "DHCP leases and options", "NAT and port forwarding effects"],
            "Trace a DNS query with dig or nslookup and watch a DHCP lease renew."),
    _course("networking", "intermediate", "Firewalls and segmentation",
            "Controlling traffic between zones with stateful firewalls.",
            ["Stateful inspection and rule order", "Inside, DMZ and outside zones", "Default-deny and rule review"],
            "Write a pfSense rule set that allows web traffic from the LAN and blocks everything else."),
    _course("networking", "advanced", "Routing protocols and routing security",
            "How OSPF and BGP build routes, and how route hijacks happen.",
            ["OSPF areas and link-state basics", "BGP path selection and AS paths",
             "Route filtering, RPKI and hijack risk"],
            "Configure OSPF across three routers, filter one route and verify the routing table changes."),
    _course("networking", "advanced", "TLS, certificates and PKI",
            "How encrypted sessions are established, and where trust can break.",
            ["TLS 1.2 versus 1.3 handshakes", "Certificate chains, CAs and revocation",
             "Misconfigurations and downgrade risks"],
            "Inspect a site's certificate chain with openssl s_client and check its protocol versions."),
    _course("networking", "advanced", "Advanced packet analysis",
            "Reading traffic in Wireshark to find faults and attacks.",
            ["Display filters and follow-TCP-stream", "Retransmissions, resets and latency",
             "Spotting scans, ARP spoofing and DNS anomalies"],
            "Capture an Nmap scan in the lab and identify it from the packets alone."),
    _course("networking", "advanced", "Zero trust network architecture",
            "Designing networks that verify every request instead of trusting the perimeter.",
            ["Identity-based access and continuous verification", "Microsegmentation and enforcement points",
             "Monitoring east-west traffic"],
            "Write a segmentation plan for a three-tier application and justify each allowed flow."),
    # SOC Analyst
    _course("soc", "beginner", "SOC roles and workflow",
            "How a Security Operations Centre runs: tiers, shifts, tickets and escalation.",
            ["Tier 1, 2 and 3 responsibilities", "Ticket lifecycle: detect, triage, escalate, close",
             "Shift handover standards"],
            "Write a ticket for a suspicious login with severity, evidence and next steps."),
    _course("soc", "beginner", "Log sources and event context",
            "The logs that matter most, and what normal looks like in them.",
            ["Windows Security, Sysmon and firewall logs", "Linux auth, syslog and web server logs",
             "Timestamps, time zones and time sync"],
            "Collect five log types from a lab and list the fields you would search on."),
    _course("soc", "beginner", "Alert basics and false positives",
            "Why alerts fire, and how to separate noise from risk.",
            ["Rule logic and thresholds", "Common false-positive patterns", "Baselining normal behaviour"],
            "Tune one noisy alert in a lab rule set and record the before-and-after volume."),
    _course("soc", "beginner", "Phishing and email triage",
            "Recognising phishing and handling reported emails safely.",
            ["Headers, SPF, DKIM and DMARC results", "Safe analysis of links and attachments",
             "Containment: purge, block and notify"],
            "Analyse a sample phishing email's headers and write the sender path and verdict."),
    _course("soc", "intermediate", "SIEM queries and correlation",
            "Searching and correlating events to answer \"what happened?\"",
            ["Field-based searches and time windows", "Correlating logons, process starts and connections",
             "Shift monitoring dashboards"],
            "Write a query that finds a successful logon followed by a suspicious process within 10 minutes."),
    _course("soc", "intermediate", "Malware triage basics",
            "First-pass analysis of suspicious files, without running them unsafely.",
            ["Static indicators: hashes, strings, imports", "Dynamic behaviour in an isolated sandbox",
             "IOCs for blocking and hunting"],
            "Look up a sample hash in a sandboxed lab and write an IOC list."),
    _course("soc", "intermediate", "Endpoint detection and response",
            "Using EDR telemetry to see process trees, network activity and containment actions.",
            ["Process trees and parent-child anomalies", "Isolating a host and collecting artefacts",
             "Writing detections from EDR events"],
            "Review a process tree from a lab EDR or Sysmon and identify the initial access step."),
    _course("soc", "intermediate", "Vulnerability alert handling",
            "Turning scanner output into prioritised, owned remediation tasks.",
            ["Severity versus exploitability versus exposure", "Deduplication and false-positive checks",
             "SLA-based tracking with owners"],
            "Triage ten scanner findings into a prioritised list with owners and due dates."),
    _course("soc", "advanced", "Threat hunting with ATT&CK",
            "Proactively searching for adversary behaviour that alerts miss.",
            ["Hypothesis-driven hunts from ATT&CK techniques", "Stack counting and anomaly searches",
             "Turning hunts into detections"],
            "Hunt for scheduled-task persistence across lab hosts and convert the query into a detection."),
    _course("soc", "advanced", "Incident handling and escalation",
            "Running an incident from detection to lessons learned.",
            ["Severity matrix and escalation paths", "Evidence preservation and communication",
             "Post-incident review with MTTD and MTTR"],
            "Run a ransomware tabletop exercise and write the timeline and decisions."),
    _course("soc", "advanced", "SOC metrics and automation",
            "Measuring SOC performance and automating repetitive triage with SOAR playbooks.",
            ["MTTD, MTTR and false-positive rate", "Playbook design: trigger, enrich, decide, act",
             "Guardrails for automated containment"],
            "Design a playbook that enriches an IP with threat intel and opens a ticket only if it is malicious."),
    _course("soc", "advanced", "Applied threat intelligence",
            "Using intelligence to prioritise detection and defence.",
            ["Strategic, operational and tactical intelligence", "STIX and TAXII sharing basics",
             "Intelligence-driven detection priorities"],
            "Map three public campaign reports to ATT&CK and choose the top two detections to build."),
    # Security Engineer
    _course("sec_eng", "beginner", "Security principles and design",
            "Principles that shape secure systems: least privilege, defence in depth, secure defaults.",
            ["Least privilege and separation of duties", "Defence in depth layers",
             "Reducing attack surface"],
            "Review a simple web application architecture and list five changes that reduce its attack surface."),
    _course("sec_eng", "beginner", "Identity and access management",
            "Authentication, MFA, single sign-on and access reviews.",
            ["Passwords, MFA and passkeys", "SSO and federation basics (SAML, OIDC)",
             "Joiner-mover-leaver processes"],
            "Enable MFA on a lab account and document an access review for three users."),
    _course("sec_eng", "beginner", "Secure configuration and encryption basics",
            "Keep systems in a known secure state, and use encryption correctly.",
            ["Baselines and configuration drift", "Hashing versus encryption versus encoding",
             "Key management responsibilities"],
            "Encrypt a file with OpenSSL and explain why the key must be stored separately."),
    _course("sec_eng", "intermediate", "Network security architecture",
            "Segmented, monitored networks with secure remote access.",
            ["DMZ and zone design", "VPN and remote access patterns", "Logging and inspection points"],
            "Draw a segmented architecture with a DMZ web tier and justify each firewall rule."),
    _course("sec_eng", "intermediate", "Cloud security configuration",
            "Securing cloud accounts, identity, storage and logging.",
            ["IAM roles and least-privilege policies", "Public storage exposure checks",
             "Cloud audit logging and alerting"],
            "Review a sample cloud policy and fix one overly broad permission."),
    _course("sec_eng", "intermediate", "Secure coding and code review",
            "Spotting common flaws in code and fixing them before release.",
            ["Input validation and output encoding", "Injection and broken access control",
             "Dependency and secret scanning in pipelines"],
            "Find and fix a SQL injection in a deliberately vulnerable lab application."),
    _course("sec_eng", "intermediate", "Container and endpoint hardening",
            "Securing workloads and endpoints in modern stacks.",
            ["Minimal base images and image hygiene", "Container privileges", "Device compliance baselines"],
            "Scan a container image for vulnerabilities and remove two high-risk packages."),
    _course("sec_eng", "advanced", "Threat modelling",
            "Systematically finding design-level threats before they are built.",
            ["STRIDE and data-flow diagrams", "Attack trees and risk ranking",
             "Turning threats into requirements"],
            "Threat-model a login service with a data-flow diagram and list ten threats with mitigations."),
    _course("sec_eng", "advanced", "Detection engineering as code",
            "Writing, testing and versioning detections like software.",
            ["Detection rules in version control", "Unit tests with sample logs", "ATT&CK coverage mapping"],
            "Store three detection rules in Git, test them against sample logs and record ATT&CK coverage."),
    _course("sec_eng", "advanced", "Secure SDLC and DevSecOps",
            "Building security into delivery pipelines without blocking every release.",
            ["Security gates and risk-based exceptions", "SAST, DAST and software composition analysis",
             "Developer feedback loops"],
            "Add a dependency scan to a CI pipeline and fail the build only on critical findings."),
    _course("sec_eng", "advanced", "Zero trust engineering at scale",
            "Identity-aware access, device posture and resilient architecture.",
            ["Device posture and identity-aware proxies", "Blast radius reduction", "Recovery-oriented design"],
            "Write a zero-trust access design for an internal application and list the controls it depends on."),
    # GRC Expert
    _course("grc", "beginner", "Risk basics",
            "Identifying, assessing and recording risk in plain language.",
            ["Likelihood and impact scoring", "Risk registers and owners", "Inherent versus residual risk"],
            "Build a risk register with five risks for a small business and score each one."),
    _course("grc", "beginner", "Policies, standards and controls",
            "How governance documents fit together, and how controls prove they work.",
            ["Policy, standard, procedure and guideline", "Control objectives and evidence",
             "Ownership and review cycles"],
            "Write a one-page acceptable use policy and map two of its clauses to controls."),
    _course("grc", "beginner", "Governance and accountability",
            "Why security governance exists, and who is accountable for what.",
            ["Board and management responsibilities", "CISO, data owner and custodian roles",
             "Security metrics for executives"],
            "Draft a three-metric dashboard for an executive audience."),
    _course("grc", "beginner", "Privacy and data protection basics",
            "Handling personal data responsibly under common frameworks.",
            ["Classifying personal data", "Consent, purpose limitation and retention",
             "Data subject rights and breach notification concepts"],
            "Classify a sample customer dataset and set a retention rule for each field."),
    _course("grc", "intermediate", "NIST CSF in practice",
            "Using the framework's functions to assess and improve a security programme.",
            ["Govern, Identify, Protect, Detect, Respond and Recover (CSF 2.0)",
             "Current versus target profiles", "Gap analysis and roadmaps"],
            "Assess a sample organisation against CSF categories and produce a prioritised gap list."),
    _course("grc", "intermediate", "ISO/IEC 27001 and the ISMS",
            "The management system for information security, and how audits test it.",
            ["ISMS scope and risk assessment", "The Statement of Applicability",
             "Internal audit and management review"],
            "Write a Statement of Applicability for ten Annex A controls with justifications."),
    _course("grc", "intermediate", "Pakistan's cyber regulatory context",
            "Themes from Pakistan's National Cyber Security Policy and the PTA and PISF frameworks. "
            "This course summarises themes only: always check the current official texts.",
            ["Objectives of the National Cyber Security Policy", "What telecom and ISP licensees must consider",
             "How PISF-style frameworks guide critical information infrastructure"],
            "Map a sample organisation's controls to the national policy objectives they touch."),
    _course("grc", "intermediate", "Third-party and vendor risk",
            "Assessing suppliers who handle your data or systems.",
            ["Due diligence questionnaires and evidence", "Security clauses in contracts",
             "Ongoing monitoring of critical suppliers"],
            "Assess one cloud supplier with a questionnaire and list the findings you would negotiate."),
    _course("grc", "advanced", "Audit readiness and evidence",
            "Preparing controls and records so audits pass on evidence, not memory.",
            ["Evidence types: configurations, logs, approvals", "Sampling and audit trails",
             "Remediating findings with owners and dates"],
            "Prepare an evidence pack for one control, including a sample and its audit trail."),
    _course("grc", "advanced", "Business continuity and resilience",
            "Keeping critical services running and recovering within agreed limits.",
            ["Business impact analysis", "RTO and RPO targets", "ISO 22301 concepts and exercise testing"],
            "Run a business impact analysis for three services and set an RTO and RPO for each."),
    _course("grc", "advanced", "Risk quantification and board reporting",
            "Expressing cyber risk in money and probability for leaders.",
            ["Annualised loss expectancy (SLE x ARO)", "FAIR concepts at an introductory level",
             "Risk appetite and tolerance statements"],
            "Calculate the annualised loss for one scenario with stated assumptions and write a two-line recommendation."),
    _course("grc", "advanced", "Compliance programme management",
            "Keeping a compliance programme current as rules and frameworks change.",
            ["Regulatory horizon scanning", "Mapping controls across frameworks",
             "Continuous compliance monitoring"],
            "Map five controls across NIST CSF and ISO 27001 and identify where one control satisfies both."),
]


# ------------------------------------------------- CTF arena, events, videos

import base64 as _b64  # noqa: E402
import codecs as _codecs  # noqa: E402
import hashlib as _hashlib  # noqa: E402

_AUTH_LOG = "\n".join([
    "Dec 14 02:11:03 web01 sshd[2201]: Failed password for root from 203.0.113.45 port 52211 ssh2",
    "Dec 14 02:11:05 web01 sshd[2203]: Failed password for root from 203.0.113.45 port 52213 ssh2",
    "Dec 14 02:11:08 web01 sshd[2204]: Failed password for admin from 198.51.100.23 port 40102 ssh2",
    "Dec 14 02:11:09 web01 sshd[2206]: Failed password for root from 203.0.113.45 port 52219 ssh2",
    "Dec 14 02:11:12 web01 sshd[2209]: Accepted password for deploy from 192.0.2.10 port 50021 ssh2",
    "Dec 14 02:11:14 web01 sshd[2212]: Failed password for root from 203.0.113.45 port 52227 ssh2",
    "Dec 14 02:11:16 web01 sshd[2215]: Failed password for ubuntu from 198.51.100.23 port 40111 ssh2",
    "Dec 14 02:11:18 web01 sshd[2218]: Failed password for root from 203.0.113.45 port 52233 ssh2",
    "Dec 14 02:11:21 web01 sshd[2220]: Failed password for root from 203.0.113.45 port 52240 ssh2",
    "Dec 14 02:11:24 web01 sshd[2224]: Failed password for test from 198.51.100.23 port 40122 ssh2",
    "Dec 14 02:11:27 web01 sshd[2227]: Failed password for root from 203.0.113.45 port 52248 ssh2",
    "Dec 14 02:11:31 web01 sshd[2231]: Failed password for root from 203.0.113.45 port 52255 ssh2",
])

CTF_CHALLENGES = [
    {"slug": "b64-breadcrumb", "title": "Base64 Breadcrumb", "category": "Encoding", "difficulty": "easy",
     "points": 50,
     "scenario": "A suspicious email carried this custom header. Decode it to recover the flag.",
     "artifact": "X-Debug-Token: " + _b64.b64encode(b"VC{BASE64_IS_NOT_ENCRYPTION}").decode(),
     "hint": "Base64 is an encoding, not encryption. Any Base64 decoder reverses it.",
     "flag": "VC{BASE64_IS_NOT_ENCRYPTION}"},
    {"slug": "auth-log-triage", "title": "Who Is Brute-Forcing?", "category": "Blue team", "difficulty": "easy",
     "points": 100,
     "scenario": "Review this SSH authentication log. Which source IP made the most failed login attempts? "
                 "The flag is VC{that-ip-address}.",
     "artifact": _AUTH_LOG,
     "hint": "Count the 'Failed password' lines for each source IP. Ignore the 'Accepted' line.",
     "flag": "VC{203.0.113.45}"},
    {"slug": "rot13-note", "title": "Shifted Analyst Note", "category": "Cryptography", "difficulty": "easy",
     "points": 50,
     "scenario": "An analyst hid a flag by shifting every letter. Undo the shift to read it.",
     "artifact": "Analyst note (ROT13): " + _codecs.encode("VC{ROT13_IS_JUST_A_SHIFT}", "rot13"),
     "hint": "ROT13 shifts each letter by 13 places. Applying it twice returns the original.",
     "flag": "VC{ROT13_IS_JUST_A_SHIFT}"},
    {"slug": "md5-wordlist", "title": "Crack the Hash", "category": "Forensics", "difficulty": "medium",
     "points": 150,
     "scenario": "A stolen account database stores this MD5 hash of a password. Find the word it came from "
                 "in the wordlist. The flag is VC{that-word}.",
     "artifact": "MD5: " + _hashlib.md5(b"sunshine").hexdigest()
                 + "\nWordlist: admin, letmein, welcome, sunshine, qwerty, dragon",
     "hint": "Hash each word in the wordlist with MD5 and compare. Tools such as hashcat or Python hashlib do this.",
     "flag": "VC{sunshine}"},
    {"slug": "s3-policy", "title": "The Public Bucket", "category": "Cloud", "difficulty": "medium",
     "points": 150,
     "scenario": "This bucket policy lets anyone download customer backups. Which element of the statement "
                 "grants access to everyone? The flag is VC{element-name}.",
     "artifact": '{\n  "Version": "2012-10-17",\n  "Statement": [{\n    "Sid": "PublicRead",\n'
                 '    "Effect": "Allow",\n    "Principal": "*",\n    "Action": "s3:GetObject",\n'
                 '    "Resource": "arn:aws:s3:::vc-customer-backups/*"\n  }]\n}',
     "hint": "The element that decides WHO the statement applies to.",
     "flag": "VC{Principal}"},
    {"slug": "nmap-exposure", "title": "Exposed Database", "category": "Network", "difficulty": "medium",
     "points": 100,
     "scenario": "This is an Nmap scan of a web server. Which open port is a database that should never face "
                 "the internet? The flag is VC{port-number}.",
     "artifact": "PORT      STATE    SERVICE    VERSION\n22/tcp    open     ssh        OpenSSH 8.9p1\n"
                 "80/tcp    open     http       nginx 1.24\n3306/tcp  open     mysql      MySQL 8.0.36\n"
                 "8080/tcp  filtered http-proxy",
     "hint": "Look at the service column for a database, then at its state.",
     "flag": "VC{3306}"},
    {"slug": "phish-headers", "title": "Look-Alike Sender", "category": "Email", "difficulty": "medium",
     "points": 200,
     "scenario": "The email headers below failed authentication. The sender domain is a look-alike of our brand. "
                 "The flag is VC{that-domain}.",
     "artifact": 'From: "IT Support" <support@vigi1core.com>\nReply-To: helpdesk.collect@mailbox.example\n'
                 "Authentication-Results: spf=fail; dkim=none; dmarc=fail\n"
                 "Subject: URGENT: your password expires today",
     "hint": "Compare the sender domain letter by letter with the real brand name. Check the digits too.",
     "flag": "VC{vigi1core.com}"},
    {"slug": "encoded-powershell", "title": "Hidden Command", "category": "Endpoint", "difficulty": "hard",
     "points": 300,
     "scenario": "EDR flagged this process. The PowerShell command is Base64 encoded. Decode it to find the flag. "
                 "PowerShell encodes -EncodedCommand as UTF-16LE then Base64.",
     "artifact": "PID   PPID  NAME         COMMAND\n4120  1880  WINWORD.EXE  WINWORD.EXE /n invoice.docm\n"
                 "4388  4120  powershell   powershell.exe -NoP -W Hidden -enc "
                 + _b64.b64encode("VC{ENCODED_COMMAND_DECODED}".encode("utf-16-le")).decode(),
     "hint": "Decode as Base64 first, then read the bytes as UTF-16 little-endian text, not plain ASCII.",
     "flag": "VC{ENCODED_COMMAND_DECODED}"},
]

CTF_PLATFORMS = [
    {"name": "picoCTF", "url": "https://picoctf.org/", "note": "Beginner-friendly challenges for students."},
    {"name": "OverTheWire", "url": "https://overthewire.org/wargames/", "note": "Linux and security wargames, from basics up."},
    {"name": "PortSwigger Web Security Academy", "url": "https://portswigger.net/web-security", "note": "Free web security labs."},
    {"name": "TryHackMe", "url": "https://tryhackme.com/", "note": "Guided rooms and hands-on labs."},
    {"name": "Hack The Box", "url": "https://www.hackthebox.com/", "note": "Machines and challenges for all levels."},
    {"name": "CyberDefenders", "url": "https://cyberdefenders.org/", "note": "Blue team labs: logs, forensics and SOC work."},
]

# Events confirmed from published pages. Dates can change: check the event page. Admins can edit them.
EVENTS = [
    {"kind": "ctf", "title": "Mountain West Cyber Challenge 2027", "organiser": "",
     "starts_on": "2027-02-06", "ends_on": "2027-02-06", "location": "Virtual",
     "url": "https://crisp.cs.du.edu/news/mwcc-feb-6-2027/",
     "note": "Teams of up to 4 students, one 4-hour CTF round. Registration closes 20 January 2027."},
    {"kind": "ctf", "title": "XPLOITX 2.0 Cybersecurity CTF 2027", "organiser": "Prathyusha Engineering College, Chennai",
     "starts_on": "2027-02-10", "ends_on": "2027-02-11", "location": "Chennai (offline) and online",
     "url": "https://internshala.com/competitions/xploitx-2-0-cybersecurity-ctf-2027/",
     "note": "24-hour hybrid CTF. Registration opens 1 December 2026."},
    {"kind": "ctf", "title": "Microsoft x WiCyS Capture the Flag 2027", "organiser": "Microsoft, SANS and WiCyS",
     "starts_on": "2027-01-14", "ends_on": "2027-01-14", "location": "Virtual",
     "url": "https://www.wicys.org/benefits/amazon-security-capture-the-flag",
     "note": "For WiCyS members, aimed at early-career and career-changing professionals. Application closes 21 December 2026."},
    {"kind": "hackathon", "title": "@Hack 2027", "organiser": "Technation Canada",
     "starts_on": "2027-03-27", "ends_on": "2027-03-28", "location": "Concordia University, Montreal",
     "url": "https://technationcanada.ca/en/events/hack-challenge/",
     "note": "In-person cybersecurity hackathon for post-secondary students."},
    {"kind": "hackathon", "title": "IEEE SA Cybersecurity Hackathon 2027", "organiser": "IEEE Standards Association",
     "starts_on": None, "ends_on": None, "location": "Online",
     "url": "https://engagestandards.ieee.org/cybersecurity-hackathon-2027",
     "note": "Sign up for official dates, rules and preview webinars."},
    {"kind": "ctf", "title": "MITRE Embedded CTF (eCTF) 2027", "organiser": "MITRE",
     "starts_on": None, "ends_on": None, "location": "Semester-long",
     "url": "https://ectf.mitre.org/",
     "note": "Team hardware-security challenge. Eligibility rules apply: US citizens and permanent residents 13+, others 18+."},
    {"kind": "ctf", "title": "TU Delft CTF 2027", "organiser": "TU Delft CTF Team",
     "starts_on": None, "ends_on": None, "location": "Online",
     "url": "https://ctf.ewi.tudelft.nl/",
     "note": "Free, beginner-friendly team CTF. The 2026 registration has closed; watch for 2027."},
]

# Two verified Professor Messer lesson pages on subnetting. More videos can be linked by admins.
VIDEOS = [
    {"kind": "video", "module": "networking", "week": 4,
     "title": "Professor Messer: Seven Second Subnetting (lesson page)",
     "url": "https://www.professormesser.com/professor-messer-archives/n10-007/seven-second-subnetting-2/"},
    {"kind": "video", "module": "networking", "week": 4,
     "title": "Professor Messer: Subnetting, Network+ N10-005 (lesson page)",
     "url": "https://www.professormesser.com/network-plus/n10-005/subnetting/"},
]

RESOURCES = RESOURCES + VIDEOS


# ------------------------------------------------- recommended YouTube channels (English)
# Channel addresses taken from published channel lists. Where an address was not confirmed,
# the link is a YouTube search for the channel name, so it still leads to the right channel.

_YT_SEARCH = "https://www.youtube.com/results?search_query="

CHANNELS = [
    {"kind": "link", "module": "foundations", "title": "Channel: Professor Messer (free CompTIA A+ and Security+ training)",
     "url": "https://www.youtube.com/c/professormesser"},
    {"kind": "link", "module": "foundations", "title": "Channel: NetworkChuck (IT and cyber fundamentals)",
     "url": "https://www.youtube.com/c/NetworkChuck"},
    {"kind": "link", "module": "networking", "title": "Channel: Professor Messer (CompTIA Network+)",
     "url": "https://www.youtube.com/c/professormesser"},
    {"kind": "link", "module": "networking", "title": "Channel: David Bombal (networking and Cisco labs)",
     "url": _YT_SEARCH + "David+Bombal+networking"},
    {"kind": "link", "module": "defense", "title": "Channel: Black Hills Information Security (blue team and defence)",
     "url": "https://www.youtube.com/c/BlackHillsInformationSecurity"},
    {"kind": "link", "module": "defense", "title": "Channel: Hak5 (security tools and labs)",
     "url": "https://www.youtube.com/c/hak5"},
    {"kind": "link", "module": "defense", "title": "Channel: 13Cubed (digital forensics and incident response)",
     "url": _YT_SEARCH + "13Cubed+digital+forensics"},
    {"kind": "link", "module": "pentest", "title": "Channel: John Hammond (CTFs, malware and pentesting)",
     "url": "https://www.youtube.com/c/JohnHammond010"},
    {"kind": "link", "module": "pentest", "title": "Channel: The Cyber Mentor (practical ethical hacking)",
     "url": _YT_SEARCH + "The+Cyber+Mentor+ethical+hacking"},
    {"kind": "link", "module": "pentest", "title": "Channel: IppSec (Hack The Box walkthroughs)",
     "url": _YT_SEARCH + "IppSec+hack+the+box"},
    {"kind": "link", "module": "pentest", "title": "Channel: Null Byte (hacking tools and tutorials)",
     "url": "https://www.youtube.com/c/NullByteWHT"},
    {"kind": "link", "module": "automation", "title": "Channel: LiveOverflow (security and reverse engineering)",
     "url": _YT_SEARCH + "LiveOverflow+security"},
    {"kind": "link", "module": "capstone", "title": "Channel: Cyberspatial (careers and the business of security)",
     "url": "https://www.youtube.com/c/Cyberspatial"},
    {"kind": "link", "module": "capstone", "title": "Channel: Day Cyberwox (cloud security)",
     "url": "https://www.youtube.com/c/DayCyberwox"},
]

RESOURCES = RESOURCES + CHANNELS


# ------------------------------------------------------- OSINT and dark web OSINT

TRACKS.append({"key": "osint", "title": "OSINT & Dark Web Intelligence",
               "audience": "Investigators, SOC and threat intelligence analysts",
               "summary": "Gather and verify public information legally and ethically, from search skills to "
                          "dark web threat research."})

COURSES.extend([
    _course("osint", "beginner", "OSINT fundamentals",
            "What OSINT is, its legal and ethical limits, and how to plan an investigation.",
            ["Intelligence cycle: direction, collection, processing, analysis",
             "Legal and ethical limits for public-source research",
             "Documenting sources in a research log"],
            "Write an investigation plan for a fictional company and record every source you would use."),
    _course("osint", "beginner", "Search engines and public records",
            "Advanced search operators, public registries and archives that show what organisations publish.",
            ["Search operators: site, filetype, intitle and quotes",
             "Company registries, WHOIS and DNS history",
             "Web archives and cached pages"],
            "Trace a sample organisation's domains, registrations and archived pages, and list what they reveal."),
    _course("osint", "intermediate", "OSINT tools in practice",
            "Using Maltego, theHarvester and SpiderFoot to map people, domains and infrastructure.",
            ["Entity graphs in Maltego",
             "Email and subdomain discovery with theHarvester",
             "Automated recon with SpiderFoot"],
            "Map the public footprint of a lab domain you own and export the graph."),
    _course("osint", "intermediate", "Social media and image intelligence",
            "Verifying identities, locations and timelines from social media and photos.",
            ["Reverse image search and EXIF metadata",
             "Geolocation from visual clues",
             "Account correlation and profile verification"],
            "Verify a photo's date and location using metadata, reverse image search and visual clues, and record your reasoning."),
    _course("osint", "advanced", "Dark web OSINT (safe, legal research)",
            "How threat researchers monitor the dark web for leaked data and threats, safely and within the law.",
            ["What the dark web is, and what it is not",
             "Threat intelligence sources: leak monitoring and public reports",
             "Safe research: isolated VMs, no purchases, no contact with sellers, legal review first"],
            "Review a public report on leaked credentials and write a monitoring plan for an organisation, without accessing any marketplace."),
    _course("osint", "advanced", "Threat actor profiling with OSINT",
            "Linking infrastructure, handles and TTPs into an actor profile that helps defenders.",
            ["Infrastructure pivoting: domains, certificates and IP addresses",
             "Handle reuse and attribution confidence levels",
             "Writing an intelligence report for defenders"],
            "Build a profile of a published threat actor from public reports, and rate your confidence in each claim."),
])


# ------------------------------------------------------- GitHub for Security track

TRACKS.append({"key": "github", "title": "GitHub for Security",
               "audience": "Everyone building a security portfolio",
               "summary": "Use Git and GitHub like a security professional: version control, secure repositories, "
                          "automated security checks and a public portfolio."})

COURSES.extend([
    _course("github", "beginner", "Git and GitHub basics",
            "Version control, repositories, commits, branches and pull requests.",
            ["git init, add, commit, status and log",
             "Remote repositories: push and pull",
             "Branches and pull requests"],
            "Create a repository, make three commits on a branch and open a pull request into main."),
    _course("github", "beginner", "Secure repository setup",
            "Protect repositories from leaked secrets and unsafe defaults.",
            ["A .gitignore for secrets, keys and build files",
             "Branch protection and required reviews",
             "Two-factor authentication and SSH keys"],
            "Turn on two-factor authentication, add a .gitignore and protect the main branch."),
    _course("github", "intermediate", "GitHub security features",
            "Dependabot, secret scanning, code scanning and security advisories.",
            ["Dependency alerts and Dependabot updates",
             "Secret scanning and push protection",
             "Code scanning results"],
            "Turn on Dependabot alerts and secret scanning for a practice repository, then review one alert."),
    _course("github", "intermediate", "Automating checks with GitHub Actions",
            "Run tests and security scanners automatically on every push.",
            ["Workflow structure: on, jobs and steps",
             "Running a linter and a dependency audit in CI",
             "Least-privilege tokens for workflows"],
            "Add a workflow that runs a Python linter and a dependency audit on every push."),
    _course("github", "advanced", "Secure software supply chain",
            "Pinning, signing and verifying what your code depends on.",
            ["Pinning actions to commit SHAs",
             "Generating a software bill of materials (SBOM)",
             "Signed commits and artifact attestations"],
            "Pin every action in a workflow to a commit SHA and generate an SBOM for a sample project."),
    _course("github", "advanced", "Portfolio publishing with GitHub Pages",
            "Publish a professional portfolio site from a repository, safely.",
            ["GitHub Pages sources and custom domains",
             "Portfolio structure with one page per project",
             "Keeping private data and credentials out of public sites"],
            "Publish a one-page portfolio that links to three of your project repositories."),
])

PROGRAMME["issuer"] = "VigilCore Academy"
PROGRAMME["signatory"] = {
    "name": "Ahmed Ali",
    "title": "Chief Executive Officer",
    "organisation": "Eclipox",
    "signature": "/signature.png",
}


# ------------------------------------------------------------- six-month internship

INTERNSHIP_DEFAULTS = {
    "title": "VigilCore Six-Month Security Internship",
    "duration_months": 6,
    "guidelines": "Work through the three tasks for each month and upload the file for each task. "
                  "Keep your notes in a Git repository. Never use real customer data or credentials. "
                  "Your trainer reviews each task and sends feedback. Trainer details are set by the admin.",
    "trainer_name": "To be set by the admin",
    "trainer_phone": "+920000000000",
    "trainer_email": "trainer@example.com",
}

INTERNSHIP_TASKS = [
    {"month": 1, "title": "Lab and network baseline", "description": "Build your lab, document the topology, and capture one hour of baseline traffic."},
    {"month": 1, "title": "Asset inventory", "description": "List every device and service in your lab with owner, purpose and risk rating."},
    {"month": 1, "title": "Security awareness brief", "description": "Write a one-page brief for non-technical staff on phishing and passwords."},
    {"month": 2, "title": "Hardening checklist", "description": "Harden one Windows and one Linux host against a recognised baseline. Show before-and-after evidence."},
    {"month": 2, "title": "Access review", "description": "Review accounts and permissions in your lab and remove or justify every excess right."},
    {"month": 2, "title": "Patch cycle", "description": "Run one patch cycle with a documented test, rollout and rollback plan."},
    {"month": 3, "title": "SIEM ingestion", "description": "Send logs from two sources into a SIEM and show the parsing is correct."},
    {"month": 3, "title": "Detection rules", "description": "Write three detection rules and test each against sample logs."},
    {"month": 3, "title": "Alert triage log", "description": "Triage ten alerts, recording verdict, evidence and action for each."},
    {"month": 4, "title": "Vulnerability assessment", "description": "Scan an authorised lab target and produce a CVSS-ranked findings list."},
    {"month": 4, "title": "Web application review", "description": "Find and document three OWASP Top 10 issues in a deliberately vulnerable lab app."},
    {"month": 4, "title": "Remediation tracking", "description": "Track each finding to a fix with owner, due date and retest result."},
    {"month": 5, "title": "Incident response exercise", "description": "Run a tabletop exercise and write the timeline, decisions and lessons learned."},
    {"month": 5, "title": "Forensic collection", "description": "Collect and hash evidence from a lab host, and document chain of custody."},
    {"month": 5, "title": "Automation script", "description": "Write a script that enriches alerts with threat intelligence, keeping keys in environment variables."},
    {"month": 6, "title": "Pen-test report", "description": "Write a full report for one lab engagement, with an executive summary and findings."},
    {"month": 6, "title": "Portfolio publication", "description": "Publish your projects in a Git repository and a one-page portfolio site."},
    {"month": 6, "title": "Final presentation", "description": "Present your work to the trainer in 15 minutes and answer questions."},
]
