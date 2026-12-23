"""The few places where Windows and POSIX give different answers, kept in one file.

The harness is written for POSIX: a user id, folder modes, an interpreter called `python3`, `exec`. On Windows
(natively, no WSL) each of those has another answer, and every one of them is here, so the rest of the harness
asks this module and never tests the platform itself.
"""
from __future__ import annotations

import errno
import os
import shutil
import stat
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import List, Mapping

WINDOWS = os.name == "nt"


def user_tag() -> str:
    """What names this user in a folder name: the user id, or on Windows (which has none) a fixed word, since
    the temp folder there is already the user's own."""
    return "user" if WINDOWS else str(os.getuid())


def owned_by_user(info: os.stat_result) -> bool:
    """Whether the file `info` describes belongs to this user. Windows reports no owner in a stat result."""
    return True if WINDOWS else info.st_uid == os.getuid()


def verify_private_dir(folder: Path) -> None:
    """Raise unless `folder` is a real folder (not a link) of this user that nobody else can use.

    POSIX: owned by this user, mode 0700. Windows has neither, so the same promise is kept another way: a real
    folder (no link, no junction) inside this user's temp folder, which Windows keeps under the user's profile,
    where other accounts have no access."""
    info = os.lstat(str(folder))
    if not WINDOWS:
        if not stat.S_ISDIR(info.st_mode) or info.st_uid != os.getuid() or stat.S_IMODE(info.st_mode) != 0o700:
            raise PermissionError(errno.EPERM, "not a private folder of this user")
        return
    reparse = getattr(info, "st_file_attributes", 0) & getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0)
    if not stat.S_ISDIR(info.st_mode) or reparse:
        raise PermissionError(errno.EPERM, "not a real folder")
    temp = Path(tempfile.gettempdir()).resolve()
    home = Path.home().resolve()
    resolved = Path(folder).resolve()
    if temp != resolved and temp not in resolved.parents:
        raise PermissionError(errno.EPERM, "not inside this user's temp folder")
    if home != temp and home not in temp.parents:
        raise PermissionError(errno.EPERM, "the temp folder is not inside this user's profile")


def private_mode_ok(info: os.stat_result, mode: int) -> bool:
    """Whether a file has exactly the permission bits `mode`. Windows keeps no such bits (access there follows
    the folder the file is in), so nothing can be said against it."""
    return True if WINDOWS else stat.S_IMODE(info.st_mode) == mode


def same_exec_bit(info: os.stat_result, mode: int) -> bool:
    """Whether a file's executable bit matches `mode`. Windows derives that bit from the file's name, not from
    anything a checkout or an update can set, so it is not compared there."""
    return True if WINDOWS else bool(info.st_mode & 0o111) == bool(mode & 0o111)


def is_executable(path: Path) -> bool:
    """Whether git will run `path` as a hook. Git for Windows runs any hook file through its own shell."""
    return True if WINDOWS else os.access(str(path), os.X_OK)


def can_link() -> bool:
    """Whether this account may make a symbolic link. Always on POSIX. On Windows only with Developer Mode on,
    or as an administrator; found out by making one in a scratch folder, since no setting answers for both."""
    if not WINDOWS:
        return True
    try:
        with tempfile.TemporaryDirectory(prefix="brain-link-") as scratch:
            os.symlink("target", os.path.join(scratch, "probe"), target_is_directory=True)
    except OSError:
        return False
    return True


DEVELOPER_MODE = ("turn on Developer Mode (Windows Settings > System > For developers; on Windows 10, Update & "
                  "Security > For developers), then run this again")


def default_python() -> str:
    """The interpreter name a new brain's scripts run with. On Windows `python3` is often the Microsoft Store
    placeholder, which runs nothing; the `py` launcher, when installed, finds the real one."""
    if not WINDOWS:
        return "python3"
    return "py" if shutil.which("py") else "python"


def interpreter_names() -> List[str]:
    """The interpreter names `doctor` insists on finding. The harness is already running under one on Windows,
    whatever it is called there."""
    return [] if WINDOWS else ["python3"]


def _writable_then_retry(func, path, _exc) -> None:
    os.chmod(path, stat.S_IWRITE)
    func(path)


def write_text(path, text: str) -> None:
    """Write `text` as UTF-8 with the line endings it has. `Path.write_text` turns every newline into CRLF on
    Windows, which git then reports as a change to a file nobody edited."""
    with open(str(path), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def rmtree(path: str, ignore_errors: bool = False) -> None:
    """`shutil.rmtree`, which on Windows also removes read-only files: git writes its objects read-only, and
    Windows refuses to delete a read-only file where POSIX asks only about the folder."""
    if not WINDOWS:
        shutil.rmtree(path, ignore_errors=ignore_errors)
        return
    try:
        if sys.version_info >= (3, 12):
            shutil.rmtree(path, onexc=_writable_then_retry)
        else:
            shutil.rmtree(path, onerror=_writable_then_retry)
    except OSError:
        if not ignore_errors:
            raise


def replace_process(command: List[str], env: Mapping[str, str]) -> int:
    """Run `command` in place of this process, with `env`. POSIX: `exec`, which does not return. Windows has no
    real `exec` (its stand-in starts a second process and lets the caller carry on before it ends), so the
    command is run and waited for, and its exit code returned. Raises OSError when it cannot start."""
    if not WINDOWS:
        os.execvpe(command[0], command, dict(env))
    found = shutil.which(command[0], path=env.get("PATH"))
    return subprocess.run([found or command[0], *command[1:]], env=dict(env)).returncode


def text_editor_command(path: Path) -> List[str]:
    """The command that opens `path` in the desktop's text editor, or [] when this machine has none."""
    if sys.platform == "darwin":
        return ["open", "-t", str(path)]  # -t: the default text editor, whatever the file's name
    if WINDOWS:
        return ["notepad.exe", str(path)]  # `.env` has no program of its own; Notepad is always there
    if shutil.which("xdg-open"):
        return ["xdg-open", str(path)]
    return []
