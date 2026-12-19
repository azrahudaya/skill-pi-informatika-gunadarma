# Contributing

This repository is proprietary. Issues, bug reports, and documentation corrections are welcome; code or text contributions require permission from the owner before a pull request is opened.

## Report an issue

Use the issue templates:

- Bug report: a command, prompt, or agent behavior that failed.
- Feature request: a missing guideline rule, corpus pattern, diagram convention, or agent integration.

Include the skill version, the prompt or task, expected output, and actual output. Remove personal data, student names, NPM numbers, credentials, and full copyrighted PDFs before posting.

## Pull requests

Open a pull request only after the owner agrees to the change. Keep the scope small and explain:

- what changed and why;
- which files were updated;
- which checks were run.

Run the package checks before submitting:

```sh
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
```

## Writing conventions

- Skill instructions and references: Indonesian, direct, no em dash.
- README, metadata, and repository files: English, concise, no em dash.
- Mark claims as `WAJIB`, `SARAN`, `POLA`, `CONTOH`, or `AMBIGU`; do not turn empirical patterns into requirements.
- Never include credentials, private paths, copyrighted guideline PDFs, or student manuscripts.
- When adding a reference file, link it from `SKILL.md` and update `scripts/validate.py` and tests.
