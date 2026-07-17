"""Markdown catalog for ``intern-cli explain <path>``.

Each entry is verbatim markdown. Keys are command-path tuples. The empty tuple
and ``("intern-cli",)`` both resolve to the root entry.

Keep bodies self-contained: an agent reading one entry should get enough
context without chaining reads.
"""

from __future__ import annotations

_ROOT = """\
# intern-cli

A clonable template for AgentCulture mesh agents. It carries an agent-first CLI
(cited from the teken `python-cli` reference), a mesh identity (`culture.yaml` +
`CLAUDE.md`), the canonical guildmaster skill kit under `.claude/skills/`, and a
buildable/deployable package baseline. Clone it, rename the package, edit
`culture.yaml`, and you have a new agent.

## Verbs

- `intern-cli whoami` — identity probe from `culture.yaml`.
- `intern-cli learn` — structured self-teaching prompt.
- `intern-cli explain <path>` — markdown docs for any noun/verb.
- `intern-cli overview` — descriptive snapshot of the agent.
- `intern-cli doctor` — check the agent-identity invariants.
- `intern-cli cli overview` — describe the CLI surface.

## Exit-code policy

- `0` success
- `1` user-input error
- `2` environment / setup error
- `3+` reserved

## See also

- `intern-cli explain whoami`
- `intern-cli explain doctor`
"""

_WHOAMI = """\
# intern-cli whoami

Reports the agent's identity from `culture.yaml`: nick (`suffix`), backend,
served model, and the package version. Read-only.

## Usage

    intern-cli whoami
    intern-cli whoami --json
"""

_LEARN = """\
# intern-cli learn

Prints a structured self-teaching prompt covering purpose, command map,
exit-code policy, `--json` support, and the `explain` pointer.

## Usage

    intern-cli learn
    intern-cli learn --json
"""

_EXPLAIN = """\
# intern-cli explain <path>

Prints markdown documentation for any noun/verb path. Unlike `--help` (terse,
positional), `explain` is global and addressable by path.

## Usage

    intern-cli explain intern-cli
    intern-cli explain whoami
    intern-cli explain --json <path>
"""

_OVERVIEW = """\
# intern-cli overview

Read-only descriptive snapshot of the agent: identity (from `culture.yaml`), the
verb surface, and the sibling-pattern artifacts the template carries. Accepts an
ignored `target` so a stray path never hard-fails.

## Usage

    intern-cli overview
    intern-cli overview --json
"""

_DOCTOR = """\
# intern-cli doctor

Checks the agent-identity invariants `steward doctor` verifies:
prompt-file-present and backend-consistency (`colleague` → `AGENTS.colleague.md`), plus a
skills-present check. Exits 1 when unhealthy.

## Usage

    intern-cli doctor
    intern-cli doctor --json
"""

_CLI = """\
# intern-cli cli

Noun group for CLI-surface introspection. `cli overview` describes the CLI
itself (distinct from the global `overview`, which describes the agent).

## Usage

    intern-cli cli overview
    intern-cli cli overview --json
"""


ENTRIES: dict[tuple[str, ...], str] = {
    (): _ROOT,
    ("intern-cli",): _ROOT,
    ("intern",): _ROOT,
    ("whoami",): _WHOAMI,
    ("learn",): _LEARN,
    ("explain",): _EXPLAIN,
    ("overview",): _OVERVIEW,
    ("doctor",): _DOCTOR,
    ("cli",): _CLI,
    ("cli", "overview"): _CLI,
}
