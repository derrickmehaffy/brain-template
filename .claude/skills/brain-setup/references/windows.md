# On Windows

A brain runs on Windows as it is; WSL is not needed. Three things differ from a Mac or Linux, and
the person is told about each in plain words. Do every check yourself; ask them only for what needs
their hand: an installer's clicks, and the one Windows switch below.

## 1. The tools

- **Python:** run `py -3 --version` (3.9 or newer). Do not trust `python3 --version` or `python
  --version`: on a fresh Windows PC those names are a Microsoft Store placeholder that prints an
  advert and runs nothing. Missing: Python from python.org, with "py launcher" left ticked in its
  installer. The harness picks `py` by itself, and `scripts.python` in `brain.json` defaults to it.
- **git:** `git --version`. Missing: Git for Windows (git-scm.com). It also brings the shell (`sh`)
  that the brain's hooks and its commit guard start in, so it is needed even by someone who never
  opens a terminal.
- **Which command:** in Git Bash, and wherever a skill says `_meta/brain X`, it is `_meta/brain X`.
  In PowerShell or cmd it is `_meta\brain.cmd X`.

## 2. Line endings

Run `git config core.autocrlf` in the brain's folder. The folder's `.gitattributes` keeps one line
ending whatever that says, so nothing is needed for a folder that has that file. In an older copy
without it and with `true`: `_meta/brain` will not start and `doctor` reports every template file as
edited. Add the two lines of `_meta/skeleton/gitattributes` as `.gitattributes`, run `git config
core.autocrlf false` there, and check the files out again.

## 3. Mods need one Windows switch: Developer Mode

A mod (a pane, band or command inside Claude Code) is loaded through a link from `.claude/skills/`
to the mod's folder. Windows lets an ordinary account make such a link only when **Developer Mode**
is on. Everything else in a brain (skills, the gate, the commit guard, practices, scripts, updates)
works with it off.

**Check, never assume:** `_meta/brain mods ready` prints a line that says whether this account may
make links.

**When it may not**, say this before anything else, in these words or plainer ones:

> Add-on panels for Claude Code ("mods") need one Windows setting, called Developer Mode. It is off
> on this PC. Nothing else in your brain needs it, so you can skip this and turn it on later. Do
> you want to turn it on now?

On a no, go on: record nothing, and say that `mods ready` will show the same line whenever they
ask. On a yes, walk them through it, one step at a time, waiting after each:

1. Open the page for them: run `start ms-settings:developers` (PowerShell: `Start-Process
   ms-settings:developers`). If it does not open: Windows Settings, then **System**, then **For
   developers** (on Windows 10: **Update & Security**, then **For developers**).
2. They switch **Developer Mode** to **On**.
3. Windows shows a box that asks whether to turn on developer features. They choose **Yes**. If
   Windows asks for an administrator, that is this same step: on a work PC it may be their IT
   department's to approve, and then mods wait for that.
4. Run `_meta/brain mods ready` again. The line now says the account may make links. If it has
   not changed, they sign out of Windows and in again, and you run it once more.
5. In the brain's folder run `git config core.symlinks true`, so a link that is committed stays a
   link here, and then `_meta/brain mods link`.

Say what the switch does, since they are changing their own PC: it lets ordinary accounts make
links, and it lets apps be installed from outside the Microsoft Store. It can be switched off again
on the same page; mods already linked keep working, and new links need it on again.

Never switch it on for them by another route (the registry, an administrator shell): the Windows
box in step 3 is the person's own yes to a change on their computer.
