# How to Build a Cyber Security Portfolio

A portfolio is the evidence that you can do the job. Employers and interviewers rarely read certificates
closely. They read your projects, and they judge how clearly you explain what you did, why, and what you learned.
This guide covers what to include, how to write it up, and how to keep it safe to publish.

## 1. What a strong portfolio contains

Aim for seven pieces, one per portfolio project in the programme, plus your certificates and badges.

| Piece | What it proves | Where it comes from |
|---|---|---|
| Home lab and threat brief | You can build an isolated lab and reason about threats | Week 2 |
| OSINT exposure report | You can gather public information responsibly and report risk | Week 2 |
| Subnetting and addressing plan | You can design and verify addressing | Week 4 |
| Multi-LAN network build | You can configure, verify and document a real network | Week 13 |
| Hardening and monitoring pack | You can harden systems and triage alerts | Week 17 |
| Penetration test report | You can test within scope and report findings clearly | Week 24 |
| Python log triage script | You can automate analysis and handle secrets safely | Week 25 |

Add your CTF write-ups and your purple-team capstone (Week 26) when you have them. Quality matters more than count:
three excellent write-ups beat ten thin ones.

## 2. The anatomy of a project write-up

Every project should answer six questions, in this order:

1. **Problem:** what were you trying to achieve, and for whom?
2. **Scope and constraints:** what was in and out of bounds, and what tools and time did you have?
3. **Approach:** what did you do, in steps? Include the commands, configurations or queries.
4. **Evidence:** screenshots, logs or output that prove each important claim.
5. **Result:** what worked, measured in plain numbers where possible.
6. **Lessons and next steps:** what you would change, and what you would test next.

Write for a reader who is smart but busy. Put the result in the first paragraph. Put the detail below it.

## 3. Writing it well

- Use short sentences and plain words. "The firewall blocked the scan" is better than "the perimeter enforcement mechanism mitigated reconnaissance."
- Explain your reasoning, not just your steps. Interviewers want to know why you chose the tool or the rule.
- Be honest about what failed. A short "this went wrong, and this is how I fixed it" paragraph builds more trust than a flawless story.
- Put every claim next to its evidence. If you say the scan found three open ports, show the output.
- Use consistent headings across projects, so a reader can compare them quickly.
- Proofread for typos and broken links. A careless error in a report is a warning sign to an employer.

## 4. Evidence rules (read this before you publish anything)

Publishing is a security decision too. Before anything goes public:

- **Never publish real customer data, personal data, credentials, API keys, tokens or private IP addresses** from a real environment. Redact or use lab data.
- **Test only what you own or are authorised to test.** Name the lab or the written scope in your write-up.
- **Check screenshots.** Crop out usernames, hostnames, browser tabs and notification pop-ups.
- **Check logs.** Replace real IP addresses with documentation ranges such as 192.0.2.0/24, 198.51.100.0/24 or 203.0.113.0/24.
- **Remove secrets from history too.** Deleting a file does not remove it from Git history. If a secret was ever committed, revoke it and rotate it.

## 5. Where to publish

- **A GitHub repository per project**, described in the GitHub showcase guide. This is the strongest format for technical roles.
- **A one-page portfolio site** (for example GitHub Pages) that links to your projects, with a short bio, your skills and your certificates.
- **A LinkedIn profile** with your certificates added (use the share buttons on your certificate page), and a featured post for your best project.
- **A PDF version** of your best two reports, for interviews and job applications.

## 6. Certificates and badges

Show your certificate verification link, not only an image. A verification link lets a reviewer confirm the
certificate was issued, the holder's name, the date, and who signed it. Your track certificates show depth in one area,
such as the SOC Analyst or GRC track, which matters when you apply for a specific role.

## 7. Matching the portfolio to the role

| Role you want | Lead with | Add |
|---|---|---|
| SOC Analyst Tier 1 | Triage log, Wazuh detections, incident playbook | SOC track certificate, CTF blue-team challenges |
| Junior Penetration Tester | Pen test report, CVSS-ranked findings | Recon notes, CTF write-ups, GitHub Actions scan |
| Junior Network Security Administrator | Multi-LAN build, hardening pack | Networking track certificate, diagrams |
| IT Support (Security Focus) | Account hardening evidence, playbook | OS track certificate, password and MFA setup |
| GRC / Compliance Assistant | Risk register, control mapping, policy | GRC track certificate, NIST CSF gap list |

## 8. A checklist before you apply

- [ ] Seven projects, each with the six-part write-up structure
- [ ] Every screenshot and log checked for secrets and personal data
- [ ] Repositories have a README, a licence and clear folder names
- [ ] Certificates and badges shared, with verification links
- [ ] One-page portfolio site live and tested on a phone
- [ ] Your CV links to the portfolio, not only to certificates
- [ ] You can explain every project in two minutes, out loud
