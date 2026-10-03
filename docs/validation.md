# Validation status

Checked on 2026-10-03 using Python 3.14 on macOS. GitHub CI uses Python 3.12 on Linux.

- Package validator: all 14 skills, catalog/profile membership, skill-local links, bundled license/attribution, portable paths, and Python syntax passed.
- Official Codex skill `quick_validate.py`: all 14 passed. PyYAML was installed only in a temporary validation environment, not as a package runtime dependency.
- Installer: 12 tests passed, including dry-run behavior, preservation of existing skill and AGENTS.md bytes, repeated installation, destination symlink rejection, both host locations, individual complete copies, and Pro Max search from an unrelated working directory.
- Bundled UI/UX Pro Max: 137 runtime/search/data tests passed. Four repository-maintenance modules were excluded from the installable snapshot because they require upstream catalog-refresh/evaluation scripts and repository layouts not included in a standalone skill. This boundary is documented in its NOTICE.md; runtime data and executable search code were preserved.
- Independent idea-definition smoke check: one realistic voice-note tool prompt yielded grouped needed/optional questions with suggested answers, a small proposed slice, and no product implementation.
- Independent project-context-setup smoke check: one Node.js prototype fixture retained existing root instructions, gained accurate root context and one API-specific nested AGENTS.md, and correctly reported that zero discovered tests and comment-only entry points do not prove functionality.

The two agent checks are qualitative smoke checks, not a baseline comparison or productivity benchmark. They do not prove automatic skill routing, fresh-host discovery, all platform/device coverage, native runtime behavior, or production/provider integration. The library does not claim to enforce its workflows through a runtime harness.

Run `python3 scripts/validate.py`, `python3 -m unittest discover -s tests -v`, and `python3 -m unittest discover -s skills/ui-ux-pro-max/scripts/tests -v` to reproduce the packaged checks.
