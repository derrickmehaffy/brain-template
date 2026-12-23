# Changelog

## Unreleased

- A brain runs on Windows as it is, without WSL. `_meta/brain` no longer refuses there: its first lines pick the `py` launcher (plain `python3` on Windows is often the Microsoft Store placeholder, which runs nothing), so the hooks and the pre-commit guard start unchanged from Git for Windows' shell. In PowerShell or cmd the command is `_meta\brain.cmd`.
- What Windows answers differently is in one file, `_meta/brainlib/oscompat.py`: the skill gate keeps its state in a real folder inside the user's own temp folder (Windows has no user id and no 0700), `.env` is not asked for mode 600, folders that hold read-only git files are removed, `secret run` runs the command and waits for it, and `env-sync --open` opens Notepad.
- New brains get a `.gitattributes` that keeps one line ending everywhere: Git for Windows otherwise checks files out with Windows endings, which stops `_meta/brain` and makes `doctor` report every template file as edited. `new`, `init` and `adopt` default `scripts.python` to `py` on Windows.
- Mods on Windows need Developer Mode: a mod is reached through a link, and Windows lets an ordinary account make one only then. `mods ready` says whether this account may, `mods link` says what to do in place of failing, and `brain-setup` walks the person through the switch (or lets them skip it) from its new `references/windows.md`.
- The files the harness writes (`_meta/MANIFEST.sha256`, a new inbox, the hook's staging copies, the guides' list) keep one line ending on Windows too.
- Existing brains on Windows: add the two lines of `_meta/skeleton/gitattributes` as `.gitattributes`, set `git config core.autocrlf false`, and check the files out again.

## 0.4.3 — 2026-12-22

- landed: 2026-12-22-gate-record-can-be-faked — a Bash call that runs `_meta/brain gate record` is refused: only the hook notes a skill run. Text that mentions the command is not affected.
- landed: 2026-12-22-gate-waiver-folder-is-not-reserved — replacing, moving, removing or linking to `.brain` is refused, as writing the waiver or its log already was; other files in it can still be read and written. A waiver counts only while the log ends on it as armed, so one armed by `gate waive` works as before.
- landed: 2026-12-22-gate-drops-words-before-double-dash — `cp SRC -- DEST`, `cp SRC DEST --` and `tee FILE --` are checked like the same commands without `--`.
- landed: 2026-12-22-gate-misses-target-directory-spellings — `-tDIR`, `-ft DIR` and a shortened `--target-directory` are read as GNU does, for `cp`, `mv`, `ln` and now `install` too. A copy into the brain's own folder (`cp x/.mcp.json .`) is checked by the name it creates.
- landed: 2026-12-22-gate-misses-backticks-in-double-quotes — a write in backticks inside double quotes is checked like one in `$(...)`.
- landed: 2026-12-22-secret-scan-skips-files-with-a-nul-byte — the pre-commit guard reads UTF-16 and UTF-32 text with a byte order mark, and UTF-8 text with a stray NUL byte, like any text. Every file with a NUL byte is also searched by its bytes for private key headers and token prefixes, in any encoding. For pictures, programs and other binary files that is the only search, so they do not set the guard off by chance; a password or a private term in one is still missed, as in some UTF-16 text with no mark (`docs/reference/privacy-guard.md` in the template lists which).
- landed: 2026-12-22-allowed-doctor-runs-repo-code — the settings allow `doctor --quick` and `doctor --brief` without asking; a plain `doctor`, which runs the scripts' tests, asks.
- Existing brains: the first `update` brings the code, but an update writes the settings with the code it started with. Commit it, then run `update` once more: that takes out `Bash(_meta/brain doctor:*)` and leaves your own rules alone. `doctor` warns until then. To keep that rule, put it in `.claude/settings.local.json`.

## 0.4.2 — 2026-11-03

- A brain's own mods move to `.claude/mods/<prefix>-<name>/`, Claude's own space, linked as before from `.claude/skills/`. A top-level `mods/` folder belongs to the person again: it is never read or linted as one of the brain's mods, and the managed `.gitignore` block no longer saves it (`!/mods/` is gone), so adopting a folder that already has a `mods/` neither blocks the first commit nor starts saving what is in it. The gate rule for `brain-write-mod` moves to `.claude/mods/<prefix>-*/**`.
- Existing brains: `update` brings the new allowlist and gate rule. A mod made in `mods/` with 0.4.0 or 0.4.1 moves with `git mv mods/<name> .claude/mods/<name>`, then `_meta/brain mods link`. If your own `mods/` folder should still be saved, add `!/mods/` below the managed block.

## 0.4.1 — 2026-11-03

- `mods sync`, `mods new` and `mods link` refuse to act when a folder on the way (`mods/`, a mod's folder, its `hooks/`, `.claude/skills/`) is a link, so a mod copied from elsewhere cannot make them delete or write outside the brain. A `hooks/kit` that is itself a link is still replaced: only the link is removed.

## 0.4.0 — 2026-11-03

- Setup offers a quick setup or an interview ("grill me"): the brain's goals, the work that recurs, where it lives, its systems (names of keys only), the people involved, its words and what must never happen. Each answer lands through the skill that owns it: `CLAUDE.md` sections, the glossary (`brain-write-practice`), systems (`brain-write-script`), unclassified rows (`brain-retro`), a first skill (`brain-write-skill`). `brain-setup` keeps the question bank in `references/interview.md`.
- Four shapes of brain, picked at setup and laid out by `brain-setup` (`references/shapes.md`): a single project, several projects with a shared `work/` folder, a massive brain with an entry point per kind of work, and a brain of brains (a hub) beside the brains it knows, never above them.
- Hand-offs between brains: every brain has `docs/INBOX.md`; `doctor` (and so the session-start check) warns about each open entry, and the managed `CLAUDE.md` block says how to work one. A hub lists its brains in `brain.json` `brains` and uses `_meta/brain brains list`, `brains add` and `brains handoff`, which writes only the other brain's inbox and commits nothing there.
- `init --keep-guides` keeps the template's guides, pictures and reference (`docs/guides`, `docs/images`, `docs/reference`) in the new brain, listed in its `docs/README.md`; `brain-setup` removes them when asked.
- Mods: `_meta/modkit/` is a mod kit (pieces and layouts for every surface Claude Code draws, a `/modkit` gallery) and a starter mod. A brain keeps its mods in `mods/<prefix>-<name>/`, loaded through a link in `.claude/skills/`; `_meta/brain mods` starts, syncs, links and checks them, `lint` reports a missing link or a stale kit copy, and the new meta skill `brain-write-mod` writes them (gated on `mods/<prefix>-*/**`). The managed `.gitignore` block saves `mods/`.
- `brain-setup`'s doctor table moved to `references/doctor.md`, and its online-backup steps to `references/backup.md`.
- Existing brains: `update` brings the harness, the skills and the managed block; `docs/INBOX.md` is a skeleton file, so a brain without one gets it on its first hand-off (or copy the skeleton's).

## 0.3.1 — 2026-11-03

- The template is public, under the MIT License, at https://github.com/derrickmehaffy/brain-template, which is now its `template.source`. `_meta/LICENSE` carries the licence for the harness and the `brain-*` skills into every brain.
- `init` removes the public repository's own files from a copy, as it does the template's tests and docs: `LICENSE`, `CONTRIBUTING.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md` and `.github/`, so a brain made with "Use this template" does not run the template's CI or carry its issue forms.

## 0.3.0 — 2026-11-03

- Setup for people who do not use git or a terminal: `brain-setup` and `template-make-brain` check the computer first (Python, git, a name and email for the saved history), work out the name, prefix and description instead of asking, ask one plain question about what must never be saved, ask once about an online backup (`gh`, or a private, empty repository), and say how to open the brain's folder. The template has `docs/guides/start-here.md`.
- Private terms: each `.brain-private` line is a plain term, matched in any case as a whole word (a straight and a curly apostrophe alike); `re:` marks a regular expression, and a line that can only be one (it holds `\`, `.*`, `.+`, `|` or `[...]`) is still read as one, so an older file keeps its meaning. Setup refuses a term under 3 characters, one that looks like a pattern without `re:`, and one that matches the brain's own name, prefix or description, naming the term by number.
- `new`, `init` and `adopt` refuse up front, in plain words, when git has no name and email; every new history starts on `main`; a quoted `~` in the folder is expanded; a refused prefix comes with a suggestion.
- `adopt` lists the top-level folders and files the brain will not save, and says that a tracked `.env`'s values are already in the folder's history.
- `env-sync --open` opens `.env` in the person's text editor to fill in; `env-sync --add` says where the file is.
- `doctor`: "no online backup", in plain words, which `brain.json` `"backup": "local"` silences; `--brief` in a copy never set up shows only the setup line. The launcher says plainly when Python is older than 3.9, and that Windows needs WSL.
- Settings: the read-only `_meta/brain` commands (`doctor`, `lint`, `routing show`, `gate status`, `practices search` and `lint`, `upstream list`, `usage`, `env-sync --list`, `route`) are pre-approved; nothing that writes is.
- The managed `CLAUDE.md` block: talk in the person's terms and never ask them to run a command Claude can; a secret's value goes in through `env-sync --open`, never the chat. The skeleton `README.md` lists things to say.
- Skill gate: without `$XDG_RUNTIME_DIR` (on macOS, say), session state lives in a `brain-gate-<uid>` folder of the user's own (0700) in the temp folder, not one every account shares, and both that folder and the brain's inside it are checked before use.
- Existing brains: `update` refreshes the managed block and the settings; the skeleton `README.md` is the brain's own, so copy its new lines by hand if you want them.

## 0.2.0 — 2026-11-03

- Secrets: `_meta/brain secret run KEY[,KEY] COMMAND` runs a command with secrets in its environment, never printing one; a `.env` value can be an `op://` 1Password reference, read with `op read` (the scripts' loader in `brain-write-script` reads them too).
- MCP servers: `.mcp.json` is in the skeleton and the `.gitignore` allowlist; `brain-write-script` adds a server (probed, its secrets through `secret run`, a CAPABILITIES row), and the gate requires it for `.mcp.json`.
- Skill usage: the gate's record hook appends each skill run to `.brain/skill-usage.log` (ignored); `_meta/brain usage [--days N]` counts runs and lists skills that never ran; `brain-retro` uses it.
- Session start: a `SessionStart` hook runs `_meta/brain doctor --brief`, which prints only WARN and BLOCK lines and always exits 0; `doctor` warns when the hook is missing (`brain-setup` and `update` add it).
- Glossary: `docs/GLOSSARY.md` in the skeleton, loaded into every session by the managed `CLAUDE.md` block; `brain-write-practice` adds terms that misled.
- Agents: `.claude/agents/<prefix>-*.md`, written through `brain-write-skill` (a new gate rule) as report-only helpers with explicit tools and a model; `lint` checks their name, description, tools and model, and that a skill names each.
- `brain-write-skill`: work already under way (an unmerged branch, an open upstream suggestion) counts as covered; two patterns for skills that fix or run unattended.
- Existing brains: `update` refreshes the managed blocks and settings; `.mcp.json` and `docs/GLOSSARY.md` are skeleton files, so create them by hand if you want them (`{"mcpServers": {}}`, and the glossary format in `brain-write-practice`).

## 0.1.0 — 2026-11-02

- Setup: `new` makes a brain from a template checkout, building it aside and moving it into place so a failed run leaves nothing; `adopt` turns an existing folder into one without moving or overwriting a file; `init` turns a copy of the template into one; each has `--dry-run`.
- Updates: `update` pulls the template's committed history into a brain, touching only template-owned files, with a hash manifest to detect local edits; `upstream list` shows a brain's suggestions and the changelog entries that answer them.
- Harness: one `_meta/brain` command in standard-library Python 3.9+, with `doctor` (read-only health check), `lint`, `rename-skill` and `env-sync` (`--add KEY`, `--list`).
- Routing: a strict Mermaid routing map, read from `docs/ROUTING.md` and `_meta/ROUTING-META.md` as one graph; `routing sync` and `routing show`; `route` applies a router's rules file.
- Skill gate: hooks that refuse a skill's output until that skill ran in the session, shipped rules on the meta skills' files, brain rules in `brain.json`, a one-shot waiver and `gate status`.
- Privacy guard: a pre-commit hook for `.env` files, credential shapes, private terms, deny patterns, large files and nested repos; `hook self-test` proves each rule blocks.
- Practices: a store of verified facts in `docs/practices/` with a linter, a generated index, candidate matching and search.
- Skills: seven `brain-*` meta skills (`brain-write-skill`, `brain-write-script`, `brain-write-practice`, `brain-retro`, `brain-upstream`, `brain-sync`, `brain-setup`); `template-make-brain` and `template-intake` stay in the template.
- Skeleton: starter `CLAUDE.md`, `README.md`, `.gitignore` allowlist, `.env.example`, `docs/` (routing map, capabilities, logs, upstream, practices) and `scripts/` for each new brain.
