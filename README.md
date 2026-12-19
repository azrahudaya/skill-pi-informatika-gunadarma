<div align="center">
  <img src="assets/logo-gunadarma.png" alt="Universitas Gunadarma" width="360">
  <h1>Gunadarma PI Skill</h1>
  <p><strong>Write, audit, and generate UML for Gunadarma Informatics Penulisan Ilmiah (PI).</strong><br>
  Based on the 2025 guideline and an empirical profile of 1,077 recent PI works from GDLib.</p>
</div>

> **Disclaimer:** This is an unofficial student project, built by a student for other students. It is not affiliated with, endorsed by, or sponsored by Universitas Gunadarma. Always verify final submission rules with your supervisor and study program.

<div align="center">
  <img alt="Unofficial student project" src="https://img.shields.io/badge/Unofficial-student%20project-57606A?style=flat-square">
  <img alt="CI" src="https://github.com/azrahudaya/skill-pi-informatika-gunadarma/actions/workflows/validate.yml/badge.svg">
  <img alt="Version 1.1.0" src="https://img.shields.io/badge/Version-1.1.0-6B7280?style=flat-square">
  <img alt="Python 3.10+" src="https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white">
  <img alt="Guidelines 2025" src="https://img.shields.io/badge/Guidelines-2025-1F6FEB?style=flat-square&logo=googledocs&logoColor=white">
  <img alt="Corpus 1,077 PI" src="https://img.shields.io/badge/Corpus-1%2C077%20PI-2EA44F?style=flat-square">
  <img alt="License Proprietary" src="https://img.shields.io/badge/License-Proprietary-orange?style=flat-square">
  <img alt="GitHub stars" src="https://img.shields.io/github/stars/azrahudaya/skill-pi-informatika-gunadarma?style=flat-square">
</div>

## Works with

<div align="center">
  <img alt="Claude Code" src="https://img.shields.io/badge/Claude_Code-D97706?style=flat-square&logo=claudecode&logoColor=white">
  <img alt="OpenAI Codex" src="https://img.shields.io/badge/OpenAI_Codex-412991?style=flat-square&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyBmaWxsPSJ3aGl0ZSIgcm9sZT0iaW1nIiB2aWV3Qm94PSIwIDAgMjQgMjQiIHhtbG5zPSJodHRwOi8vd3d3LnczLm9yZy8yMDAwL3N2ZyI%2BPHRpdGxlPk9wZW5BSTwvdGl0bGU%2BPHBhdGggZD0iTTIyLjI4MTkgOS44MjExYTUuOTg0NyA1Ljk4NDcgMCAwIDAtLjUxNTctNC45MTA4IDYuMDQ2MiA2LjA0NjIgMCAwIDAtNi41MDk4LTIuOUE2LjA2NTEgNi4wNjUxIDAgMCAwIDQuOTgwNyA0LjE4MThhNS45ODQ3IDUuOTg0NyAwIDAgMC0zLjk5NzcgMi45IDYuMDQ2MiA2LjA0NjIgMCAwIDAgLjc0MjcgNy4wOTY2IDUuOTggNS45OCAwIDAgMCAuNTExIDQuOTEwNyA2LjA1MSA2LjA1MSAwIDAgMCA2LjUxNDYgMi45MDAxQTUuOTg0NyA1Ljk4NDcgMCAwIDAgMTMuMjU5OSAyNGE2LjA1NTcgNi4wNTU3IDAgMCAwIDUuNzcxOC00LjIwNTggNS45ODk0IDUuOTg5NCAwIDAgMCAzLjk5NzctMi45MDAxIDYuMDU1NyA2LjA1NTcgMCAwIDAtLjc0NzUtNy4wNzI5em0tOS4wMjIgMTIuNjA4MWE0LjQ3NTUgNC40NzU1IDAgMCAxLTIuODc2NC0xLjA0MDhsLjE0MTktLjA4MDQgNC43NzgzLTIuNzU4MmEuNzk0OC43OTQ4IDAgMCAwIC4zOTI3LS42ODEzdi02LjczNjlsMi4wMiAxLjE2ODZhLjA3MS4wNzEgMCAwIDEgLjAzOC4wNTJ2NS41ODI2YTQuNTA0IDQuNTA0IDAgMCAxLTQuNDk0NSA0LjQ5NDR6bS05LjY2MDctNC4xMjU0YTQuNDcwOCA0LjQ3MDggMCAwIDEtLjUzNDYtMy4wMTM3bC4xNDIuMDg1MiA0Ljc4MyAyLjc1ODJhLjc3MTIuNzcxMiAwIDAgMCAuNzgwNiAwbDUuODQyOC0zLjM2ODV2Mi4zMzI0YS4wODA0LjA4MDQgMCAwIDEtLjAzMzIuMDYxNUw5Ljc0IDE5Ljk1MDJhNC40OTkyIDQuNDk5MiAwIDAgMS02LjE0MDgtMS42NDY0ek0yLjM0MDggNy44OTU2YTQuNDg1IDQuNDg1IDAgMCAxIDIuMzY1NS0xLjk3MjhWMTEuNmEuNzY2NC43NjY0IDAgMCAwIC4zODc5LjY3NjVsNS44MTQ0IDMuMzU0My0yLjAyMDEgMS4xNjg1YS4wNzU3LjA3NTcgMCAwIDEtLjA3MSAwbC00LjgzMDMtMi43ODY1QTQuNTA0IDQuNTA0IDAgMCAxIDIuMzQwOCA3Ljg3MnptMTYuNTk2MyAzLjg1NThMMTMuMTAzOCA4LjM2NCAxNS4xMTkyIDcuMmEuMDc1Ny4wNzU3IDAgMCAxIC4wNzEgMGw0LjgzMDMgMi43OTEzYTQuNDk0NCA0LjQ5NDQgMCAwIDEtLjY3NjUgOC4xMDQydi01LjY3NzJhLjc5Ljc5IDAgMCAwLS40MDctLjY2N3ptMi4wMTA3LTMuMDIzMWwtLjE0Mi0uMDg1Mi00Ljc3MzUtMi43ODE4YS43NzU5Ljc3NTkgMCAwIDAtLjc4NTQgMEw5LjQwOSA5LjIyOTdWNi44OTc0YS4wNjYyLjA2NjIgMCAwIDEgLjAyODQtLjA2MTVsNC44MzAzLTIuNzg2NmE0LjQ5OTIgNC40OTkyIDAgMCAxIDYuNjgwMiA0LjY2ek04LjMwNjUgMTIuODYzbC0yLjAyLTEuMTYzOGEuMDgwNC4wODA0IDAgMCAxLS4wMzgtLjA1NjdWNi4wNzQyYTQuNDk5MiA0LjQ5OTIgMCAwIDEgNy4zNzU3LTMuNDUzN2wtLjE0Mi4wODA1TDguNzA0IDUuNDU5YS43OTQ4Ljc5NDggMCAwIDAtLjM5MjcuNjgxM3ptMS4wOTc2LTIuMzY1NGwyLjYwMi0xLjQ5OTggMi42MDY5IDEuNDk5OHYyLjk5OTRsLTIuNTk3NCAxLjQ5OTctMi42MDY3LTEuNDk5N1oiLz48L3N2Zz4%3D&logoColor=white">
  <img alt="Cursor" src="https://img.shields.io/badge/Cursor-000000?style=flat-square&logo=cursor&logoColor=white">
  <img alt="Windsurf" src="https://img.shields.io/badge/Windsurf-0B996E?style=flat-square&logo=windsurf&logoColor=white">
  <img alt="GitHub Copilot" src="https://img.shields.io/badge/GitHub_Copilot-24292F?style=flat-square&logo=githubcopilot&logoColor=white">
  <img alt="Gemini CLI" src="https://img.shields.io/badge/Gemini_CLI-4285F4?style=flat-square&logo=googlegemini&logoColor=white">
  <img alt="Hermes Agent" src="https://img.shields.io/badge/Hermes_Agent-7C3AED?style=flat-square">
</div>

Suitable for: drafting Bab I-IV, formatting and content audits, reference checks, Use Case / Activity / Class / ERD diagram generation, prior-research tables, and defense preparation. Works with any agent that can read Markdown; no MCP or vendor API required.

## Corpus at a glance

| Layer | Scale |
| --- | ---: |
| GDLib PI records (Informatics, 2025-2026 index) | 1,077 |
| Works downloaded with five core PDFs | 148 |
| Full texts (Bab I-IV) analyzed | 64 |
| UML diagram captions from 56 works | 567 |
| Diagram pages inspected visually | 72 |

Empirical defaults now built into the skill: Bab I median 1,226 words; Bab III median 7,347 words; 1.1 Latar Belakang median 5 paragraphs; abstract median 224 words (guideline still caps at 200); median 25 references; median 28 figures and 9 tables; UML used in 46% of works (web 73%, mobile 67%, ML 32%). Common defects flagged automatically: abstract over 200 words (70%), missing English abstract (51%), `Gambar 3. 1` caption spacing (32%), no DOI (70% of entries), and 4-level subsection numbering (17%).

## Quick start

```sh
git clone git@github.com:azrahudaya/skill-pi-informatika-gunadarma.git
cd skill-pi-informatika-gunadarma
SKILL=pedoman-pi-informatika-gunadarma-2025

# Claude Code
DEST="$HOME/.claude/skills/$SKILL"

# OpenAI Codex
# DEST="$HOME/.agents/skills/$SKILL"

# Hermes Agent
# DEST="$HOME/.hermes/skills/productivity/$SKILL"

mkdir -p "$DEST/references"
cp SKILL.md "$DEST/"
cp -R references/. "$DEST/references/"
```

For Cursor, Windsurf, or GitHub Copilot, copy `SKILL.md` and `references/` into `.pi-skill/` in your project and point the rules file to `.pi-skill/SKILL.md`. For any other agent, attach `SKILL.md` plus the relevant reference files as task context. Start a new session after installing.

## Quick prompts

- **audit:** "Audit this PI manuscript against the 2025 guideline and empirical profile. Return a matrix of rule, status, evidence location, guideline page, and action. Mark untestable items."
- **outline:** "Build a PI outline for [topic] using the 2025 guideline and corpus defaults. Separate WAJIB rules from POLA defaults. Do not invent data or references."
- **UML:** "Generate Use Case and Activity diagrams for [system] with actors [actors]. Follow uml-and-diagram-conventions.md, include PlantUML or Mermaid source, captions, and in-text references."
- **defense:** "Check my PI defense readiness from the attached files. Separate guideline requirements from administrative steps that need official confirmation. Do not send anything."

## What's inside

| File | Purpose |
| --- | --- |
| [`SKILL.md`](SKILL.md) | Core rule engine, empirical defaults, workflow, verification gates |
| [`references/empirical-corpus-profile.md`](references/empirical-corpus-profile.md) | Sampling method and all measured corpus statistics |
| [`references/writing-style-patterns.md`](references/writing-style-patterns.md) | Title, abstract, Bab I-IV structure, phrasing, common defects |
| [`references/uml-and-diagram-conventions.md`](references/uml-and-diagram-conventions.md) | UML frequency, anatomy, captions, PlantUML/Mermaid templates, audit checklist |
| [`references/agent-playbook.md`](references/agent-playbook.md) | Reading map, authority order, agent contract, ready prompts |
| [`references/visual-dan-lampiran-kode.md`](references/visual-dan-lampiran-kode.md) | Captions, tables, charts, code appendix rules |
| [`references/pedoman-visual-dan-evaluasi.md`](references/pedoman-visual-dan-evaluasi.md) | Visual standards and evaluation metrics |
| [`references/penelitian-terdahulu.md`](references/penelitian-terdahulu.md) | Prior-research comparison and gap synthesis |

Additional references cover audit flow, full draft generation, the 2025 guideline conflicts, page coverage, appendices, administration, and defense revision.

Project files: [CHANGELOG.md](CHANGELOG.md), [CONTRIBUTING.md](CONTRIBUTING.md), [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md), [SECURITY.md](SECURITY.md), [CITATION.cff](CITATION.cff), [LICENSE](LICENSE).

## Support

If this skill saves you time, give the repository a star.

<p align="center">
  <a href="https://github.com/azrahudaya/skill-pi-informatika-gunadarma">
    <img src="assets/give-star-banner.png" alt="Found this useful? Give it a star." width="760">
  </a>
</p>

## Check the package

```sh
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
```

The package checks validate structure and documentation contracts, not the quality of an agent's audit. See [`tests/skenario-agent.md`](tests/skenario-agent.md) for manual behavior test scenarios.

## License and reuse

No reuse license has been granted yet (`license: Proprietary`). Public availability and installation instructions are not permission to reuse, modify, or redistribute the skill text. Contact the owner for permission. The official university guideline PDF is not included and not relicensed here. Check official program channels for current submission procedures.

<p align="center">Built by <a href="https://github.com/azrahudaya">Azra Hudaya</a></p>
