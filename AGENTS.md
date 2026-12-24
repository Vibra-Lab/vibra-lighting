# AGENTS.md

Instructions for AI coding agents working in this repository. Humans: start
with [README.md](README.md). The engineering rules (the check-rule workflow,
what "fixed" means here) are in [CLAUDE.md](CLAUDE.md) and are not repeated
in this file.

## What this is

A lighting-show repository, not an app: XML data (QLC+ `.qxw` workspaces,
`.qxf` fixture definitions, one `.qxi` MIDI input profile) and the show's own
tests in `tests/`. The Python toolkit that generates and checks the show,
`qlctool` (Python >= 3.11, venv currently 3.14.7; lxml, pygdtf, pymvr), lives in
https://github.com/spectalive/qlctool since 2026-09-25 and is installed from a
pinned tag (`requirements.txt`) into the repo-root `.venv`. There is
no CI and no server; the "deploy" is the show Mac pulling this repo by hand.

## Blast radius

The generated workspaces are what a real venue runs. Two things can do real
damage:

- **The smoke pumps.** A scene that writes a value above zero to a fog
  machine's pump channel outside the smoke scenes is a tank emptying itself
  into a room. The check rules guard this (`rule_smoke`, `rule_smoke_light`);
  never weaken them to make a generator's output pass.
- **This repo is public.** Never commit machine access, addresses, accounts
  or credentials. Private context lives in the owner's notes, outside the
  repo.

Everything else is safe: generation always writes files, never DMX, and
tests never touch the `QLC+ Setups/` files in place (they build from the
reference workspace into a temp dir).

## Branch model

Work happens on `main` since 2026-09-22, when `qlctool` was merged into it
(`40f06f8`, `4fa1a74`); the branch still exists, fully merged. Push finished,
verified work to `origin/main`. A push is not a deploy - the show Mac pulls by
hand.

## Build and run

From the repository root:

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python -m pytest -q                 # the show's tests against the pinned toolkit
.venv/bin/python -m pytest -q -n 0            # serial, for a debugger
.venv/bin/qlctool check "QLC+ Setups/Vibra-split.qxw"
```

The toolkit's own suite, its quality gate and its docs (`toolkit.md`,
`checks.md`, `qxw-format.md`, `qlcplus-environment.md`,
`qlc5-verification.md`) are in https://github.com/spectalive/qlctool.

qlctool finds the rig's definitions through the repo-root `qlctool.toml`; a
rig elsewhere names them with `[rig] fixtures`, `QLCTOOL_FIXTURES` or
`qlctool --fixtures DIR`.

`qlctool check` (semantic rules) and `qlctool validate` (does QLC+ load it)
are different questions; run both sides via the recipe below before calling
show work done.

## Reinstalling after the extraction (2026-09-25)

```text
Every checkout that had the in-repo toolkit and its venv:
  git status --short && git stash    # FIRST: the show Mac saves workspaces in place; a reset erases them
  git fetch origin && git reset --hard origin/main   # not git pull: the history was rewritten on 2026-09-25
  (cd tools && rm -rf qlctool)    # only the ignored venv and caches are left there
  python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
  .venv/bin/qlctool install --check
Machines: the MacBook, the show Mac (vibra-oficina), the Mac mini. The Mac
mini's launcher (spectalive/qlc-launcher, ~/p/qlc-launcher) opens this
checkout's QLC+ Setups/Vibra.qxw (~/p/vibra-lighting since 2026-09-27; the
old DMX-Fixtures-qlctool worktree is gone).
Changing the toolkit: work in spectalive/qlctool, tag a release, bump the tag
in requirements.txt, reinstall, and run the show's tests here.
```

After the reset, `git stash pop` (or copy the saved workspace back) and diff it.

## Regenerating the show (verified recipe)

All three workspaces regenerate together or not at all, each from its own
patch and plot, from the repository root. Run against macOS with `/Applications/QLC+.app` installed,
2026-08-29, every command ended in `Validated: QLC+ loaded it with no
complaints`:

```bash
.venv/bin/qlctool newshow "QLC+ Setups/Vibra.qxw" \
  --plot "QLC+ Setups/vibra-stage-plot.json" \
  --out "QLC+ Setups/Vibra.qxw" --validate
.venv/bin/qlctool newshow "QLC+ Setups/Vibra.qxw" \
  --plot "QLC+ Setups/vibra-stage-plot.json" --beats \
  --out "QLC+ Setups/Vibra-beats.qxw" --validate
.venv/bin/qlctool newshow "QLC+ Setups/Vibra-split.qxw" \
  --plot "QLC+ Setups/vibra-stage-plot-split.json" \
  --out "QLC+ Setups/Vibra-split.qxw" --validate
```

Since the show-description refactor (2026-09-24) the same three regenerate from
their descriptions, which carry the patch, the plot and every show choice:

```bash
.venv/bin/qlctool newshow --description "QLC+ Setups/vibra.toml" --validate
.venv/bin/qlctool newshow --description "QLC+ Setups/vibra-beats.toml" --validate
.venv/bin/qlctool newshow --description "QLC+ Setups/vibra-split.toml" --validate
```

`.venv/bin/python tests/vibra_compare.py --descriptions --validate` does all
three into a temp dir and fails on any changed byte, check finding or QLC+
complaint. After a pull that touched `requirements.txt`, run
`.venv/bin/pip install -r requirements.txt`: `newshow` run from an older
toolkit writes an older show, and `tests/test_toolkit_pin.py` fails until the
installed release is the pinned one (`qlctool --version` does not exist, and
the package version does not follow the tags). The desk and pad checks are
found through the installed package's `qlctool.rules` entry points, and
`qlctool check` refuses to run without them.

When the rig's patch, plot or definitions change, re-export the 3D viewer's
package in the same pass; `tests/test_shipped_mvr.py` fails when it is stale:

```bash
.venv/bin/qlctool mvr "QLC+ Setups/Vibra-split.qxw"
```

If the SMC-PAD's map changed, regenerate its input profile in the same pass -
the shows carry the profile's _name_, the profile carries the numbers:

```bash
.venv/bin/qlctool input-profile "QLC+ InputProfiles/M-VAVE-SMC-PAD.qxi"
```

QLC+ runs on _copies_ of the repo's definitions, profile and gobos, and a
copy it was never handed is the silent failure here: the show loads, validates
and runs on last week's channel map. Before validating, and on the show Mac
after every pull:

```bash
.venv/bin/qlctool install --check   # exit 1 and a list when QLC+ is behind
.venv/bin/qlctool install           # copy what it lacks; restart QLC+ after
```

Smoke test, 2026-12-24, macOS, against the pinned `v0.2.7`:

```bash
.venv/bin/python -m pytest -q
# -> every test passes
.venv/bin/python tests/vibra_compare.py --validate
# -> Vibra-split.qxw: identical, 0 finding(s), QLC+ loaded it (and the other two)
.venv/bin/qlctool check "QLC+ Setups/Vibra-split.qxw"
# -> QLC+ Setups/Vibra-split.qxw: 501 botones revisados, ningun problema
```

## Traps

- **Never hand-edit a generated `.qxw`** (`Vibra*.qxw`): the next `newshow`
  erases the edit. A wanted change goes into the generator plus a test, or it
  does not survive the week.
- **`newshow` regenerates FROM the file it reads**: `Vibra.qxw` and
  `Vibra-split.qxw` are each their own patch source. Regenerating Vibra from
  `DeluxeEventos2.qxw` fails - that reference patch is two fixtures behind
  the rig (see docs/rig.md).
- `--validate` needs a QLC+ binary. `qlctool` finds `/Applications/QLC+
<version>.app` by itself, newest first, widgets build before QML, skipping a
  binary this CPU cannot run (the x86_64 `QLC+ 4.13.1.app` on an arm64 Mac
  without Rosetta). `QLCTOOL_QLCPLUS` still overrides it. Without any QLC+
  installed, `vibra_compare.py --validate` prints `NOT validated` and exits 1 -
  do not claim it passed.
- `*.autosave.qxw` files are QLC+'s transient editor state, gitignored;
  never read one as the show.
- **Installed copies drift.** On 2026-09-01 four of the eleven definitions
  in `~/Library/Application Support/QLC+/Fixtures` were a week behind the
  repo - among them the fog machine's pump group, which is what stops a
  released Flash from fogging on. `qlctool install --check` is the question;
  nothing else asks it, QLC+ least of all.
- **The MIDI input profile is generated, not written.** It comes from
  `qlctool/generate/smc_pad_device.py` in https://github.com/spectalive/qlctool via
  `qlctool input-profile "QLC+ InputProfiles/M-VAVE-SMC-PAD.qxi"`, and
  `tests/test_input_profile.py` fails if the shipped copy drifts. It must also
  be copied to the OS-level QLC+ folder to take effect locally (macOS:
  `~/Library/Application Support/QLC+/InputProfiles/`); the repo copy is the
  source of truth. Re-measuring the pad means editing `smc_pad_device.py` and
  regenerating - never hand-editing the `.qxi`, which is how it came to declare
  the pad's factory notes for a day while the show used different ones.
- Every generated name comes from the catalogue in `[show] language` (`en` or
  `es`, Spanish by default); a generator module may not spell a catalogue word
  itself, apart from ruling B6's listed exclusions. In the toolkit repository,
  `tests/test_generator_literals.py` holds every `generate/` module to that,
  and `tests/test_english_vibra.py` builds Vibra in English and requires
  every check to pass. Vibra itself is Spanish on purpose (the operator reads
  it), and so is `check` output for now (ruling B10); code, comments, commits
  and docs are English.

## Conventions

One exported unit per file (see repo CLAUDE.md chain); the toolkit keeps the
same rule in its own repository. Commits
are narrative English one-liners plus a body that names the cause, dated
regressions in tests ("date it and say which night it came from"). Finished,
verified work is committed and pushed without asking.

<!-- tadu:rule v6 -->

## Continuous TODO, Work Log, and History Coverage

Keep the active backlog and the searchable record of closed work with tadu. This
repository keeps one JSON file per task under `todo/` (format 2, `todo/tadu.json`).
Use `TODO_HISTORY_INDEX.jsonl`, when present, to avoid parsing unchanged
conversations more than once.

- For pending-work consultation, use the provided Tadu snapshot or `tadu prime .`
  once. A review does not authorize executing tasks. Query details only as needed;
  use `tadu list --open --json --compact --limit 20` for a bounded inventory.
- Never edit task files by hand. Use `tadu add` (with category, type and
  priority), `tadu set ID key=value`, `tadu claim ID --as agent:<name>` before
  working on a task, and `tadu close --id ID --evidence "<proof>"`
  (`--resolution`, or `--duplicate-of ID`). Close reports the tasks that no
  longer wait on it; decide for each whether it moves to pending. Every command
  is a dry run until `--write`.
- Do not read the backlog files whole: query them. `tadu list` filters with
  `--category`, `--type`, `--text`, `--due-within N`, `--overdue`,
  `--min-priority`, `--open` (pending work only) and `--history`; `tadu ready`
  lists what can start now; `tadu show KEY` prints one item. When more items
  follow, a list says so on stderr: page with `--offset` or narrow the filter.
- Before recording work or reopening an old task, run `tadu similar "<title>"`
  and update the existing item instead of creating a duplicate.
- Record actionable bugs, risks, blockers, deferred work, missing tests,
  validation, documentation, and product improvements as they are discovered.
  A task is pending, in_progress, blocked, done or cancelled. Keep blockers open
  and name the smallest action required to unblock them.
- Give a task a kind when it is clear what it is: `task` for work you can do,
  `decision` for a choice a person must make, `waiting` for something someone
  else owes, `later` for something not to do now. Leave it out when unclear.
  `due` is the deadline, `check_on` the day to look at the task again and
  `defer_until` the day before which it cannot start.
- Take work with `tadu next`; `tadu inbox` lists what waits on a person and
  `tadu urgent` what is urgent. When only a person can answer a question while
  you work alone, record it (`tadu add --kind decision`), add the decision to
  the `blocked_by` of the task it holds up with `tadu set`, and go on with the
  next task.
- In anything a person reads, such as a summary, a report or a question, name a
  task by its title, never by its ID; IDs stay in commands and tool calls.
- Before reviewing past conversations, consult the history index and skip
  unchanged records already marked `complete` or `irrelevant`. Update a record
  only after its findings are reconciled; interrupted work stays `partial`.
- Do not interrupt the active task for unrelated non-critical work, and do not
  implement unrelated TODO items unless requested. Immediately report critical
  security, destructive, or data-loss findings. Never put secrets in the
  backlog.
- Keep formatters and linters off the backlog (`todo/`,
  `TODO_HISTORY_INDEX.jsonl`): tadu writes its layout itself, so list it in
  `.prettierignore` and in the excludes of hooks and lint jobs. A commit that
  changes only the backlog needs `tadu doctor .` and no other check; let hooks
  and CI skip the rest of the gate for it.

Run `tadu doctor .` after changing the backlog and before committing. If `tadu`
is not on PATH, install it as https://github.com/syntopica/tadu#install
describes, or report that it is missing. Format: tadu spec v2,
https://github.com/syntopica/tadu/blob/main/spec/todo-format-v2.md. A connected
`tadu mcp` server offers the same tools. The tadu-create and tadu-work skills
automate these workflows and are optional.
<!-- /tadu:rule -->
