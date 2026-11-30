<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="Kaathihan Luxmachandran. A Sentinel query on an Azure honeynet returns 271 incidents while exposed and 0 after hardening." src="assets/banner-light.svg" width="100%">
</picture>

I like security work I can measure. In my Azure honeynet I left the environment open to the internet, counted what hit it, hardened it, and counted again. I bring the same habits to everything else I build: secrets stay out of the repo, setup steps actually work, and every number can be checked.

I'm an engineer moving into a security lead role. [LinkedIn](https://www.linkedin.com/in/kaathihan/)

## Featured work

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

## What I work with

| Area | Tools I've used in real projects |
| --- | --- |
| Detection and response | Microsoft Sentinel, Log Analytics (KQL), Defender for Cloud |
| Hardening and access | NSGs, host firewalls, ACLs, Private Endpoints, Key Vault, Active Directory, file permissions |
| Cloud and edge | Azure (VNets, VMs, Storage), Cloudflare Workers + KV, DigitalOcean, Firebase |
| Automation | Python, JavaScript, shell scripting, GitHub Actions |
| Application code | Java, Node/Express, Vue, Flutter/Dart, R |
| Platforms | Windows, Linux, macOS |

## Credentials

- M.S. Cybersecurity and Information Assurance, Western Governors University
- B.Sc. Computer Science, Ontario Tech University
- Google Cybersecurity Professional Certificate

## Recently pushed

<!-- recent:start -->
- `2026-11-30` [**EasyMed**](https://github.com/Kaathihan/EasyMed): [Move API keys and Firebase config out of source control](https://github.com/Kaathihan/EasyMed/commit/db5aa24f66ca65b981977e969b0e9fcef6a93c74)
- `2026-11-30` [**Web-App-Development**](https://github.com/Kaathihan/Web-App-Development): [Remove committed MongoDB credentials, add .env.example](https://github.com/Kaathihan/Web-App-Development/commit/b521a1136500646ca63737642cceb8f903153e07)
- `2026-11-30` [**Yearly-Fantasy-Football-Analysis**](https://github.com/Kaathihan/Yearly-Fantasy-Football-Analysis): [Fix broken code fences and setup steps in README](https://github.com/Kaathihan/Yearly-Fantasy-Football-Analysis/commit/7b5cd1616b770c8e51942258fb6506632342ac58)
- `2026-11-30` [**Data-Manipulation-Using-R**](https://github.com/Kaathihan/Data-Manipulation-Using-R): [Make the report reproducible: relative data path and accurate setup ste…](https://github.com/Kaathihan/Data-Manipulation-Using-R/commit/c0583f69c30fdcec010c3ee8edb5998918dc3741)
- `2026-11-30` [**Anonymous-Chat-Software**](https://github.com/Kaathihan/Anonymous-Chat-Software): [Add Gradle build with wrapper, CI workflow, and working setup steps](https://github.com/Kaathihan/Anonymous-Chat-Software/commit/d55f669033bbbe81dac8626c0e030eccea5095bc)
<!-- recent:end -->

<sub>Updated daily by a [small workflow](.github/workflows/recent-activity.yml) in this repo. The banner is a static SVG checked into the repo, so nothing here relies on third-party stat services.</sub>
