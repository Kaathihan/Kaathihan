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
| Hardening and risk | Security baselines and audits, vulnerability scanning, patch programs, risk-based prioritisation |
| Infrastructure | Windows Server, networking and firewalls, VLANs and VPNs, virtualisation, backup and disaster recovery |
| Cloud | Azure (VNets, NSGs, Private Endpoints, Key Vault), tenant and on-prem-to-cloud migrations, Cloudflare Workers |
| Code | Python, JavaScript, Java, Node/Express, Vue, Flutter/Dart, R, GitHub Actions |

## Featured work

Most of my day job happens inside client tenants I can't publish. These are the projects I can share.

### [Azure SOC + Honeynet](https://github.com/Kaathihan/Azure-SOC-HoneyNet)

**Problem:** what does leaving cloud resources open to the internet actually cost?\
**What I did:** I built a honeynet of 2 Windows VMs, a Linux VM, Key Vault and Storage, all logging into Log Analytics with Microsoft Sentinel on top. I ran it fully exposed for 24 hours, then locked it down with NSGs, host firewalls and Private Endpoints and ran it for another 24.\
**Result:** Sentinel incidents went from 271 to 0, malicious inbound flows from 490 to 0, and Linux syslog volume from 10,345 events to 23.\
**Stack:** Microsoft Sentinel, Log Analytics, Defender for Cloud, NSGs, Private Endpoints, Key Vault

### [Hoppy Critters](https://github.com/Kaathihan/Hoppy-Critters)

**Problem:** my niece can't read yet, and she tunes out anything that feels like homework. I also wanted family members to be able to play it on their phones without it being public.\
**What I did:** I built a no-build, offline browser arcade with spoken prompts and quietly adaptive maths. For family sharing it sits behind my own Cloudflare Worker with a passcode gate, HttpOnly/Secure cookies, timing-safe token checks, security headers and `noindex`. Secrets live in Worker bindings, never in the repo.\
**Stack:** JavaScript (Canvas, Web Audio), Cloudflare Workers + KV, Python tooling, 9 unit test suites

### [Anonymous Chat](https://github.com/Kaathihan/Anonymous-Chat-Software)

**Problem:** a university project on multi-client socket programming.\
**What I did:** I built a threaded Java server with JavaFX clients, a shared room and direct messages. I've since added the Gradle build and CI it was missing, plus a plain list of its weak spots: no TLS, and identity is just a display name.\
**Stack:** Java 17, JavaFX, TCP sockets, Gradle, GitHub Actions

<details>
<summary>Other projects</summary>

- [Phonics Critters](https://github.com/Kaathihan/Phonics-Critters): companion letter-sounds game, tap-first with an optional mic. JavaScript, Web Audio.
- [Post-It](https://github.com/Kaathihan/Web-App-Development): social posting app, team project. Vue 3, Express, Passport, MongoDB, DigitalOcean.
- [EasyMed](https://github.com/Kaathihan/EasyMed): medication reminder app, team project. Flutter, Firebase, Google Maps.
- [Renewable energy in R](https://github.com/Kaathihan/Data-Manipulation-Using-R): World Bank data reshaped and mapped with tidyverse and sf.
- [Fantasy football analysis](https://github.com/Kaathihan/Yearly-Fantasy-Football-Analysis): volume and volatility across NFL seasons with pandas and matplotlib.

</details>

## Credentials

- M.S. Cybersecurity and Information Assurance, Western Governors University
- B.Sc. Computer Science, Ontario Tech University
- Google Cybersecurity Professional Certificate

## Recently pushed

<!-- recent:start -->
- `2026-11-30` [**EasyMed**](https://github.com/Kaathihan/EasyMed): [Move API keys and Firebase config out of source control](https://github.com/Kaathihan/EasyMed/commit/b3a65c26108f8466930dab71a41d47788ed9849a)
- `2026-11-30` [**Web-App-Development**](https://github.com/Kaathihan/Web-App-Development): [Remove committed MongoDB credentials, add .env.example](https://github.com/Kaathihan/Web-App-Development/commit/25c83c05cdf2400e588aa60da711c4c1fefeb7a1)
- `2026-11-30` [**Yearly-Fantasy-Football-Analysis**](https://github.com/Kaathihan/Yearly-Fantasy-Football-Analysis): [Fix broken code fences and setup steps in README](https://github.com/Kaathihan/Yearly-Fantasy-Football-Analysis/commit/342ef8bd40e52e2d7b20ca02ae8c6a7db1f449e8)
- `2026-11-30` [**Data-Manipulation-Using-R**](https://github.com/Kaathihan/Data-Manipulation-Using-R): [Make the report reproducible: relative data path and accurate setup ste…](https://github.com/Kaathihan/Data-Manipulation-Using-R/commit/f32ebb3b8fad9fa959026a786e5fae3419052af9)
- `2026-11-30` [**Anonymous-Chat-Software**](https://github.com/Kaathihan/Anonymous-Chat-Software): [Allow manual CI runs](https://github.com/Kaathihan/Anonymous-Chat-Software/commit/635fb449dc50a7a5a72ac4c45d156872029aa149)
<!-- recent:end -->

<sub>Updated daily by a [small workflow](.github/workflows/recent-activity.yml) in this repo. The banner is a static SVG checked into the repo, so nothing here relies on third-party stat services.</sub>
