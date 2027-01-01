<!-- Nguyễn Huy Hiệu (Nguyen Huy Hieu) — Software Engineer @ OPSWAT, Founder of techjobs.vn. AI/LLM security, Kubernetes security (CKS), full-stack, DevSecOps. Hà Nội, Việt Nam. -->

<a href="https://techjobs.vn">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/banner-light.svg">
    <img alt="Nguyễn Huy Hiệu — Software Engineer at OPSWAT, Founder of techjobs.vn" src="./assets/banner-dark.svg" width="100%">
  </picture>
</a>

<h1 align="center">Hi, I'm Nguyễn Huy Hiệu 👋</h1>

<p align="center">
  <b>Software Engineer @ OPSWAT</b> · <b>Founder of <a href="https://techjobs.vn">techjobs.vn</a></b><br>
  I build secure systems and developer tools, and do open-source vulnerability research on AI/LLM and cloud-native software.
</p>

<p align="center">
  <a href="https://techjobs.vn"><img alt="techjobs.vn" src="https://img.shields.io/badge/techjobs.vn-IT%20jobs%20Vietnam-0A7F4F?style=for-the-badge&logo=googlechrome&logoColor=white"></a>
  <a href="https://www.linkedin.com/in/hieu-nguyen-huy"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-hieu--nguyen--huy-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white"></a>
  <a href="https://portfolio-taupe-three-91.vercel.app"><img alt="Portfolio" src="https://img.shields.io/badge/Portfolio-visit-111827?style=for-the-badge&logo=vercel&logoColor=white"></a>
  <a href="mailto:hhleas03@gmail.com"><img alt="Email" src="https://img.shields.io/badge/Email-say%20hi-B45309?style=for-the-badge&logo=gmail&logoColor=white"></a>
</p>

### ⚡ Now

- 🛡️ Software Engineer at [OPSWAT](https://www.opswat.com), a cybersecurity company protecting critical infrastructure.
- 🧠 Building [`aivulndb`](https://github.com/zohuyhieuzo03/aivulndb): one record per AI/LLM vulnerability, merged from GHSA, OSV, NVD, huntr and vendor advisories.
- 🚀 Running [techjobs.vn](https://techjobs.vn), a job board for Vietnamese developers.
- ☸️ Preparing for CKS (Certified Kubernetes Security Specialist).

### 🔓 Security research

Independent vulnerability research on open-source projects, disclosed privately through GitHub Security Advisories. Updated daily from the advisories I'm credited on:

<!-- advisories:start -->
**45 published advisories** (1 critical, 11 high, 23 medium, 10 low).

| Severity | Project | Issue | CVE |
|---|---|---|---|
| 🔴 Critical 9.8 | [PraisonAI](https://github.com/MervinPraison/PraisonAI/security/advisories/GHSA-9426-q567-pc36) | Security hardening across servers, file and network access in PraisonAI 4.8.0 | – |
| 🟠 High 7.8 | [tree-sitter-language-pack](https://github.com/xberg-io/tree-sitter-language-pack/security/advisories/GHSA-2r66-mx56-cpj6) | ts-pack loads native grammar libraries from a repo-local language-pack.toml cache_dir, giving code execution when run inside an untrusted repository | – |
| 🟠 High 7.8 | [MeshLib](https://github.com/MeshInspector/MeshLib/security/advisories/GHSA-xmwj-w6m9-4mmm) | Zip-Slip in decompressZip_ allows arbitrary file write when opening a crafted .mru/.3mf/.zip file | – |
| 🟠 High 7.7 | [MikroDash](https://github.com/SecOps-7/MikroDash/security/advisories/GHSA-mcwr-rm79-fr4h) | A delegated device manager could redirect a router and receive its stored RouterOS password | – |
| 🟠 High 7.5 | [ImageScript](https://github.com/imagescript/ImageScript/security/advisories/GHSA-6wqx-h379-jg8r) | Unbounded WOFF table allocation / decompression bomb in fromWOFF() lets a small SVG or font exhaust memory (bypasses maxPixels) | – |
| 🟠 High 7.5 | [fast-csv](https://github.com/C2FO/fast-csv/security/advisories/GHSA-5c2q-v5mr-xv2r) | @fast-csv/parse is vulnerable to denial of service via unterminated rows and quoted fields | – |
| 🟠 High 7.4 | [go-fsimpl](https://github.com/hairyhenderson/go-fsimpl/security/advisories/GHSA-xfhg-q3xp-g7gx) | GHSL-2026-360: Base-prefix escape and GET→POST request injection via ValidPath/SubURL parser mismatch (vaultfs, consulfs, httpfs) | – |
| 🟠 High 7.1 | [sharp](https://github.com/code16/sharp/security/advisories/GHSA-qjrw-7726-v758) | Embed form endpoints act as a signing oracle for upload path signatures, allowing arbitrary file read (bypass of GHSA-4qrp-9h7g-2ppj) | – |
| 🟠 High 7.1 | [sharp](https://github.com/code16/sharp/security/advisories/GHSA-hf69-p9w2-m92c) | Quick creation endpoints do not authorize the form entity, allowing records to be created in any entity (bypass of GHSA-vmwx-m75v-qvch) | – |
| 🟠 High 7.1 | [llama-stack](https://github.com/ogx-ai/ogx/security/advisories/GHSA-x2xp-mpwv-4hjg) | Cross-tenant broken object level authorization in the built-in Skills provider | – |

Full list: [greyscope.fyi/research](https://greyscope.fyi/research) (35 more).
<!-- advisories:end -->

### 🧰 Projects

| Project | What it does |
|---|---|
| [**aivulndb**](https://github.com/zohuyhieuzo03/aivulndb) | Cross-linked database of AI/LLM vulnerabilities (infra, model, artifact and agent layers) |
| [**techjobs.vn**](https://techjobs.vn) | IT job board and developer community for Vietnam |
| [**security-notes**](https://github.com/zohuyhieuzo03/security-notes) | Notes from my security research |

### 🛠️ Stack

<p>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=py,go,ts,react,nodejs,fastapi,docker,kubernetes,aws,postgres,linux&perline=11&theme=dark">
    <img alt="Python, Go, TypeScript, React, Node.js, FastAPI, Docker, Kubernetes, AWS, PostgreSQL, Linux" src="https://skillicons.dev/icons?i=py,go,ts,react,nodejs,fastapi,docker,kubernetes,aws,postgres,linux&perline=11&theme=light">
  </picture>
</p>

### 💼 Experience

| When | Where | Role |
|---|---|---|
| 2026 – now | **OPSWAT** | Software Engineer |
| 2024 – 2026 | **Remitano** | Full-stack Developer (KYC service, anomaly detection on AWS CloudWatch) |
| 2023 – 2024 | **Teko** | Software Engineer (FastAPI, Go monorepo, Flutter, CI/CD) |
| 2022 – 2023 | **VNU-UET SE Lab** | Researcher (source code dependency analysis) |

🎓 B.Sc. Information Technology, VNU University of Engineering and Technology (UET), Hà Nội.
🏆 Champion Vietnam National Procon 2023 · Special Prize Naprock Procon Japan 2024 · ICPC Asia Hanoi Regional 2021 (Third Prize).

<details>
<summary><b>🇻🇳 Giới thiệu bằng tiếng Việt</b></summary>
<br>

Mình là **Nguyễn Huy Hiệu**, kỹ sư phần mềm tại Hà Nội, hiện làm tại **OPSWAT** và là founder của **[techjobs.vn](https://techjobs.vn)**, nền tảng việc làm IT cho lập trình viên Việt Nam. Mình quan tâm bảo mật AI/LLM, bảo mật Kubernetes, DevSecOps và phát triển full-stack.
</details>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/zohuyhieuzo03/zohuyhieuzo03/output/github-snake-dark.svg">
  <img alt="Contribution graph snake animation of zohuyhieuzo03" src="https://raw.githubusercontent.com/zohuyhieuzo03/zohuyhieuzo03/output/github-snake.svg">
</picture>
