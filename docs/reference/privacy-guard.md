# The privacy guard

Every commit in a brain passes a pre-commit hook first. It is the only check between a secret, a private name or a
project repo and a history that may be pushed somewhere public, so it is never skipped (`--no-verify`).

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="../images/privacy-guard-dark.svg"><img src="../images/privacy-guard.svg" width="100%" alt="What you are saving passes five checks: a .env file, a key or token, your private names, a file too big, another project's repo. All clear: saved. Otherwise blocked, naming the rule, file and line, never the value. It runs on every save."></picture></p>

A pre-commit hook, installed by `new`, `adopt` and `init`, blocks a commit that stages:

- a `.env` file (other than `.env.example`);
- a credential shape: a private key header, a common token prefix, `password=` followed by a value;
- a private term from `.brain-private` (ignored): one term per line, written as a person would say
  it (a hostname, an address, a client or project name), matched in any case as a whole word; a
  line starting `re:` is a regular expression instead, and an invalid one is a BLOCK. Or a match of
  the `deny_patterns` in `brain.json`;
- a file over `max_file_kb` that is not in `large_file_allow`;
- a path inside a nested git repo.

Text is read as UTF-8, or as UTF-16 or UTF-32 when it starts with a byte order mark. Every file with a
NUL byte is also searched, byte by byte, for private key headers and token prefixes, whatever its
encoding. In a binary file (a picture, a program, a database) that is the only search: `password=` and
your private terms are not looked for, because short words turn up there by chance. So a password or a
private term is missed in:

- UTF-16 or UTF-32 text with no byte order mark that holds a character outside Latin-1 (a curly quote,
  a bullet, Chinese);
- a file that mixes encodings, such as UTF-16 with UTF-8 lines added at the end;
- text with a NUL byte that also holds a control character or is not UTF-8.

In any file, a token written straight against another letter, with nothing between, can be missed.
Nothing is unpacked, so what is inside a `.zip`, `.docx` or `.pdf` is not seen.

Findings name the rule, file and line, never the value. A template file exactly as shipped (it
matches `_meta/MANIFEST.sha256`) is exempt from the private-term and deny-pattern scan, since the
person cannot edit it and template text should not block every commit; credential shapes and file
names are still checked, and an edited template file is scanned like any other.
