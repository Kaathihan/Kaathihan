<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="Kaathihan Luxmachandran. A Sentinel query on an Azure honeynet returns 271 incidents while exposed and 0 after hardening." src="assets/banner-light.svg" width="100%">
</picture>

I started out writing software. Security kept pulling me in, so I moved into IT support at managed service providers. I worked my way up to senior there, and now I spend my time on cybersecurity. That covers incident response, hardening, and keeping identity, email and endpoints locked down across cloud, Microsoft 365 and on-prem.

Because I've worked with MSP clients in many different industries, I've seen how organisations actually get compromised, and I've had to clean it up on their real infrastructure, not just in a lab. I also research attacks on my own time and test what I learn in environments I build myself.

[LinkedIn](https://www.linkedin.com/in/kaathihan/)

## How I got here

```text
$ git log --oneline career
security    incident response, hardening baselines, vulnerability management
senior      escalation point for MSP clients across sectors; cloud, M365, on-prem
support     MSP service desk: users, endpoints, networks, everything in between
init        B.Sc. Computer Science; Java, web, mobile and data projects
```

## What I handle

| Area | Day-to-day work |
| --- | --- |
| Identity and access | Entra ID, Conditional Access, MFA and SSO, Active Directory, Group Policy, hybrid identity with Entra Connect |
| Email security | Exchange Online, SPF / DKIM / DMARC, phishing triage, business email compromise response |
| Endpoints | Intune enrolment, compliance and app deployment, Microsoft Defender for Endpoint |
| Detection and response | Defender XDR incident triage, Microsoft Sentinel, KQL, compromised-account and malware containment |
| Purple team & AppSec | Detection-as-code (MITRE ATT&CK coverage, Precision/Recall), CI/CD supply-chain hardening (`zizmor`, CodeQL), CSP/DOM security |
| Hardening and risk | Security baselines and audits, vulnerability scanning, patch programs, risk-based prioritisation |
| Infrastructure | Windows Server, networking and firewalls, VLANs and VPNs, virtualisation, backup and disaster recovery |
| Cloud | Azure (VNets, NSGs, Private Endpoints, Key Vault), tenant and on-prem-to-cloud migrations, Cloudflare Workers |
| Code | Python, JavaScript, Java, Node/Express, Vue, Flutter/Dart, R, GitHub Actions |

## Credentials

- **M.S. Cybersecurity and Information Assurance**, Western Governors University
- **B.Sc. Computer Science**, Ontario Tech University
- **Certifications:** CompTIA PenTest+ · CompTIA CySA+ · CompTIA Security+ · CompTIA Network+ · CompTIA A+ · ISC2 CC · Google Cybersecurity Professional

## Featured work

Most of my day job happens inside client tenants I can't publish. These are the projects I can share.

### [Azure SOC + Honeynet](https://github.com/Kaathihan/Azure-SOC-HoneyNet)

**Problem:** what does leaving cloud resources open to the internet actually cost?\
**What I did:** I built a honeynet of 2 Windows VMs, a Linux VM, Key Vault and Storage, all logging into Log Analytics with Microsoft Sentinel on top. I ran it fully exposed for 24 hours, then locked it down with NSGs, host firewalls and Private Endpoints and ran it for another 24. The KQL behind every metric and attack map is in the repo.\
**Result:** Sentinel incidents went from 271 to 0, malicious inbound flows from 490 to 0, and Linux syslog volume from 10,345 events to 23.\
**Stack:** Microsoft Sentinel, KQL, Log Analytics, Defender for Cloud, NSGs, Private Endpoints, Key Vault

### [Post-It: auditing my own web app](https://github.com/Kaathihan/Web-App-Development)

**Problem:** a university MEVN social app I helped build, reviewed years later the way I'd review a client's app.\
**What I found:** anyone could delete any post without logging in, posts could be made as other users, `/users` handed out every bcrypt hash, the session secret was in source, and the server dependencies had 23 advisories (2 critical).\
**What I did:** added session-based access control and ownership checks, removed the data exposure, set hardened cookies and session regeneration, a strict CSP with Helmet, and rate limiting. Production dependency advisories went to 0. Ten security regression tests run against MongoDB in CI, and the whole stack starts with `docker compose up`.\
**Stack:** Node/Express, MongoDB, Vue 3, Passport, Helmet, Docker, GitHub Actions

### [Anonymous Chat v2](https://github.com/Kaathihan/Anonymous-Chat-Software)

**Problem:** a course chat server that sent everything in plaintext, where one silent client could block every new connection.\
**What I did:** moved it to TLS 1.3 with certificate checks, took the handshake off the accept loop, added line limits, validated names and a strict message parser, and wrote a smoke test. The test proves TLS 1.2 and plaintext are refused and checks each fix, including that it catches the old DoS if it comes back.\
**Stack:** Java 17, JSSE (TLS 1.3), JavaFX, Gradle, OpenSSL, GitHub Actions

### [Hoppy Critters](https://github.com/Kaathihan/Hoppy-Critters) · [play it](https://kaathihan.github.io/Hoppy-Critters/)

**Problem:** my niece can't read yet, and she tunes out anything that feels like homework.\
**What I did:** I built a no-build, offline browser arcade with spoken prompts and quietly adaptive maths. For private family hosting it runs behind my own Cloudflare Worker with a passcode gate, HttpOnly/Secure cookies, timing-safe token checks and security headers. Unit and headless-browser tests run on every push.\
**Stack:** JavaScript (Canvas, Web Audio), Cloudflare Workers + KV, Python tooling

### [MSP, Cloud & Security Automation Suite](https://github.com/Kaathihan/msp-command-center)

**Problem:** MSP and security operations teams lose hours stitching together ad-hoc scripts for endpoint triage, DNS/email-auth cutovers, Entra ID permission audits, backup restore verification, and CI/CD egress monitoring.\
**What I built:** A cross-platform (Linux, macOS, Windows) suite of 15 modular CLI tools and 3 self-hosted web applications covering Blue/Red/Purple Team operations, cloud drift remediation, and zero-trust MSP workflows:
- **Flagship Web Apps:** [MSP Command Center](https://github.com/Kaathihan/msp-command-center) (multi-client dashboard & IAM graph), [Zero-Trust Workbench](https://github.com/Kaathihan/zt-workbench) (approval-gated playbooks & SHA-256 hash-chained audit logs), and [MCP Inspector Studio](https://github.com/Kaathihan/mcp-inspector-studio) (agent execution waterfall & replay debugger).
- **Blue, Red & Purple Team:** [blue-kql-hunt](https://github.com/Kaathihan/blue-kql-hunt) (M365/Entra BEC & AiTM detection + read-only Graph triage), [red-ad-probe](https://github.com/Kaathihan/red-ad-probe) (authorized external & Entra attack-surface prober), and [purple-replay](https://github.com/Kaathihan/purple-replay) (detection-as-code Precision/Recall & MITRE ATT&CK coverage validator).

<details>
<summary>12 modular MSP, Cloud &amp; Infra CLI tools</summary>

- **Identity, Cloud & Supply Chain:** [iam-blast](https://github.com/Kaathihan/iam-blast) (Entra/AD escalation path finder), [runner-guard](https://github.com/Kaathihan/runner-guard) (CI/CD egress proxy & credential-access monitor), [cloud-drift-diff](https://github.com/Kaathihan/cloud-drift-diff) (multi-cloud RFC 6902 drift patches), [restore-prove](https://github.com/Kaathihan/restore-prove) (Ed25519-signed Proof-of-Restore runner), and [msp-evidence](https://github.com/Kaathihan/msp-evidence) (CIS v8 / HIPAA / NIST CSF 2.0 evidence collector).
- **Operations & Diagnostics:** [msp-snap](https://github.com/Kaathihan/msp-snap) (PII-redacted endpoint flight recorder), [dns-flightcheck](https://github.com/Kaathihan/dns-flightcheck) (RFC 7208 SPF & cutover validator), [cutover-ops](https://github.com/Kaathihan/cutover-ops) (pre/post-cutover regression validator), [runbook-ops](https://github.com/Kaathihan/runbook-ops) (idempotent runbook engine), [ticket-triage-sim](https://github.com/Kaathihan/ticket-triage-sim) (SLA breach & routing simulator), [mcp-trace](https://github.com/Kaathihan/mcp-trace) (stdio JSON-RPC proxy & replay), and [cow-db-branch](https://github.com/Kaathihan/cow-db-branch) (APFS/reflink CoW local DB branching).

</details>

**Result:** 230+ cross-platform tests passing in CI (`ubuntu-latest` + `windows-latest`), 0 CodeQL/Dependabot alerts, 0 `zizmor --persona=pedantic` findings, and strict CSP + DOM-safe UIs across all web apps.\
**Stack:** Python 3.11+, SQLite, Ed25519/SHA-256, JSON-RPC, GitHub Actions, CodeQL

<details>
<summary>Other projects</summary>

- [Phonics Critters](https://github.com/Kaathihan/Phonics-Critters): companion letter-sounds game, tap-first with an optional mic. JavaScript, Web Audio.
- [Fantasy football analysis](https://github.com/Kaathihan/Yearly-Fantasy-Football-Analysis): volume and volatility across NFL seasons. Updated to run on pandas 3, with CI that runs every cell monthly.
- [EasyMed](https://github.com/Kaathihan/EasyMed): medication reminder app, team project. Flutter, Firebase, Google Maps.
- [Renewable energy in R](https://github.com/Kaathihan/Data-Manipulation-Using-R): World Bank data reshaped and mapped with tidyverse and sf.

</details>

## Recently pushed

<!-- recent:start -->
- `2026-11-30` [**EasyMed**](https://github.com/Kaathihan/EasyMed): [Move API keys and Firebase config out of source control](https://github.com/Kaathihan/EasyMed/commit/b3a65c26108f8466930dab71a41d47788ed9849a)
- `2026-11-30` [**Web-App-Development**](https://github.com/Kaathihan/Web-App-Development): [Remove committed MongoDB credentials, add .env.example](https://github.com/Kaathihan/Web-App-Development/commit/25c83c05cdf2400e588aa60da711c4c1fefeb7a1)
- `2026-11-30` [**Yearly-Fantasy-Football-Analysis**](https://github.com/Kaathihan/Yearly-Fantasy-Football-Analysis): [Fix broken code fences and setup steps in README](https://github.com/Kaathihan/Yearly-Fantasy-Football-Analysis/commit/342ef8bd40e52e2d7b20ca02ae8c6a7db1f449e8)
- `2026-11-30` [**Data-Manipulation-Using-R**](https://github.com/Kaathihan/Data-Manipulation-Using-R): [Make the report reproducible: relative data path and accurate setup ste…](https://github.com/Kaathihan/Data-Manipulation-Using-R/commit/f32ebb3b8fad9fa959026a786e5fae3419052af9)
- `2026-11-30` [**Anonymous-Chat-Software**](https://github.com/Kaathihan/Anonymous-Chat-Software): [Allow manual CI runs](https://github.com/Kaathihan/Anonymous-Chat-Software/commit/635fb449dc50a7a5a72ac4c45d156872029aa149)
<!-- recent:end -->

<sub>Updated daily by a [small workflow](.github/workflows/recent-activity.yml) in this repo. The banner is a static SVG checked into the repo, so nothing here relies on third-party stat services.</sub>

## Security

How this project is secured, its known limits, and how to report a vulnerability privately: [SECURITY.md](SECURITY.md).
