# Maintaining Builder Skills
This guidance applies to this library; do not copy it into consumer projects.

Keep skill entrypoints concise, references inside their own skill, and attribution bundled. Preserve prototype-scale defaults and user authorization. Add no mandatory router, global hooks, or automatic deployment.

Run `python3 scripts/validate.py` and `python3 -m unittest discover -s tests -v` after package or installer changes. UI/UX Pro Max is a local snapshot with its own data and tests; change it only for a demonstrated issue. Avoid storing private source material or run artifacts in this repository.
