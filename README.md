# Builder Skills

A small library of product-development skills for AI coding agents (Codex, Claude Code).

- For people who build prototypes and small products with an agent and want light, repeatable steps.
- Build the smallest useful prototype first. Add deeper checks for maintained products and risky changes.
- 14 skills, adapted from Addy Osmani's agent-skills plus a copy of UI/UX Pro Max.

## Quick start
Install the starter into a real project from a checkout of this repo. Preview first, then apply:

```sh
git clone https://github.com/alialfredji/builder-skills.git
cd builder-skills
python3 scripts/install.py --project /absolute/path/to/project --profile starter
python3 scripts/install.py --project /absolute/path/to/project --profile starter --apply
```

Default destination: `.agents/skills/` for Codex. Add `--agent claude` for `.claude/skills/` or `--agent both`. The installer never replaces an existing skill, follows no destination symlinks, and does not modify project AGENTS.md, global configuration, or credentials. Existing copies are reported as preserved; update them by reviewing and applying a scoped diff, not by blind replacement.

Use `--profile web` or `--profile mobile` to add frontend engineering, UI/UX Pro Max, API design, and Git. They have the same available skills; the actual platform comes from project context, not the profile name. Use `--skills code-review-and-quality code-simplification` to install selected extras. `--profile full` installs all 14 and therefore adds more discovery metadata.

## First AI session
In Codex:

> Use $project-context-setup to inspect this project and set up concise root and useful nested AGENTS.md files. Preserve existing instructions, use real commands, and keep verification proportionate to the work.

Then use only what the task needs:

> Use $idea-definition to turn this voice-note idea into the smallest useful prototype. Ask the unanswered questions together, with your suggested answers.

> Use $planning-and-task-breakdown for one independently copyable task at a time.

> Use $frontend-ui-engineering with $ui-ux-pro-max for this interface. Target the actual web/native stack and verify mobile and desktop interactions where relevant.

Other hosts have different invocation syntax. A Markdown skill package does not guarantee discovery in every host; verify installation and invocation in the host you use.

## Effort levels
- **Prototype:** clarify enough, implement a usable slice, exercise the main journey, label simulations.
- **Working product:** add meaningful tests, focused review, maintained docs and handoff.
- **Consequential changes:** deepen relevant security, retry, data, provider, deployment and rollback verification.

These are choices about evidence and effort, not permission gates or a forced sequence. Respect existing authorization and explicit plan-only/milestone boundaries.

## Skills
See [selection](docs/selection.md) for why these were kept. Starter: idea-definition, planning-and-task-breakdown, incremental-implementation, browser-testing-with-devtools, context-and-handoff, project-context-setup. UI/API/Git additions: frontend-ui-engineering, ui-ux-pro-max, api-and-interface-design, git-workflow-and-versioning. Optional targeted workflows: code-review-and-quality, code-simplification, debugging-and-error-recovery, ci-cd-and-automation.

Every skill is self-contained. Individual installation does not require a repo-root references folder. Frontend guidance can use the existing Pro Max installation; its bundled copy is optional and never overwrites yours. Resolve Pro Max's script path from the installed skill directory. Python 3 is its only runtime requirement.

## Validation
```sh
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
```

Package validation and installer tests do not prove agent decision quality or automatic skill routing. See [validation status](docs/validation.md) for the evidence actually obtained. No benchmark claim is made.

## Sources
Adapted from [Addy Osmani's agent-skills](https://github.com/addyosmani/agent-skills), with a snapshot of the existing [UI/UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) installation. Attribution, exact source commit, and local snapshot hashes are in [NOTICE.md](NOTICE.md) and [provenance.json](provenance.json).

## License
MIT. See [LICENSE](LICENSE) and [NOTICE.md](NOTICE.md).
