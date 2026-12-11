#!/usr/bin/env python3
"""Find private details in text bound for this public repository.

Checks commit messages, the lines commits add to files, a pull request's
title and body, or any other text for what AGENTS.md *Public repository
content* rules out: claude.ai session, project, artifact and chat links,
`Claude-Session:` trailers, session and thread IDs, paths from an agent's
machine or project storage, private email addresses, and `Signed-off-by:`
lines other than the exact public footer.
Keep this in step with gh-agent-kit's `.github/scripts/public-content.mjs`.

It reports only where a match is and what kind it is, never the matched text,
so its output cannot repeat a private detail or act as a workflow command.

    check_public_content.py --range BASE..HEAD   commit messages in a range
    check_public_content.py --files BASE..HEAD   lines the range adds to files
    check_public_content.py --title TEXT         a pull request title
    check_public_content.py --pr-body FILE       a pull request body
    check_public_content.py --text FILE          any other text (a comment)

`--files` reads each commit of the range, as `--range` does, so a line one
commit adds and a later one removes is still found, and takes REV^! for one
commit. It checks the path of each file a commit adds or changes and the
lines it adds (for a merge, the lines that are in none of its parents), but
not this script or its tests, which hold every pattern and example it finds.

Options combine. Exits 1 when anything is found, 2 on a usage or text-input
error. Uses only the standard library.
"""

import argparse
import itertools
import re
import subprocess
import sys
import unicodedata
from functools import partial

# Any claude.ai link with a path is found, so a new link format is too; only
# the generic footer link `https://claude.ai/code`, the Claude Code installer
# and its downloads host stay allowed. A trailer or marker is found with its
# value, so the rule that names it in backticks is not. A path is found when
# something follows the folder: under /mnt/, /workspace/, /root/, a home or
# user folder other than the runner's, Homebrew's or the placeholder `you`, a
# macOS volume or temporary folder, a Claude scratch folder, or a folder under
# `~/`, however many slashes follow the `~`.
PATTERNS = (
    ("a claude.ai link", re.compile(
        r"(?<!downloads\.)claude\.ai/(?!code(?![\w/-])|install\.(?:sh|ps1|cmd)(?![\w/-]))[\w-]", re.I
    )),
    ("a Claude-Session trailer", re.compile(r"Claude-Session:[ \t]*[^\s`]", re.I)),
    ("a project attribution marker", re.compile(r"claude-projects-attribution\s*:", re.I)),
    ("a session or thread ID", re.compile(r"\b(?:session|cse|cmsg|chan)_[A-Za-z0-9]{16,}", re.ASCII)),
    # The JavaScript checker uses ASCII word boundaries. Keep Python's
    # Unicode path characters and placeholder checks at the component end.
    ("a local or project-storage path", re.compile(
        r"(?<!(?a:[\w.-]))(?:/mnt/|/workspace/|/root/|/home/(?!(?:runner|linuxbrew|you)\b)|/Users/(?!you\b)"
        r"|/Volumes/|(?:/private)?/var/folders/)[\w.-]"
        r"|(?<!(?a:[\w.-]))(?:/tmp/claude|~/+[\w.-]+/)"
        r"|(?a:\b)[A-Za-z]:\\Users\\(?!you\b)[\w.-]"
    )),
)
# An address is found unless it is a noreply one, at an example domain, or
# the contact address CODE_OF_CONDUCT.md publishes; git@github.com is SSH's
# login, not a person's. A backslash before it is an escape such as `\n`.
# It ends where no letter or digit follows: `_` never appears in a domain,
# and a `-` after the letters-only top-level label opens a suffix
# (`sam@corp.example-related`) or Markdown emphasis closes it (`_..._`).
EMAIL = re.compile(r"(?<![\w.%+\\-])([\w.%+-]+(?:\[bot\])?)@((?:[A-Za-z0-9-]+\.)+[A-Za-z]{2,})(?![A-Za-z0-9])")
# The same address ending only where no word character or `-` follows. Where
# EMAIL stops early (before a `-` or `_`), this one keeps searching and can
# find an address that overlaps it (`noreply@x.example-sam@corp.example`)
# or the whole domain a `-` continues, so a line is checked with both and
# nothing this one finds is lost to the earlier end.
EMAIL_WHOLE = re.compile(r"(?<![\w.%+\\-])([\w.%+-]+(?:\[bot\])?)@((?:[A-Za-z0-9-]+\.)+[A-Za-z]{2,})(?![\w-])")
# An address right after a complete literal escape in a string, in JSON or
# source text (`"Contact:\nsam@corp.example"`), which the patterns above pass
# over: their start may not follow a backslash, so that `\n@AGENTS.md` stays
# quiet. escape_starts finds the positions where one may start, and this
# pattern is tried at each of them (anchored), so overlapping candidates such
# as `\012sam` (an octal escape) cannot hide each other. The local part is
# ASCII so that it agrees with the JavaScript copy, whose \w is ASCII.
EMAIL_AFTER_ESCAPE = re.compile(
    r'([A-Za-z0-9_.%+-]+(?:\[bot\])?)@((?:[A-Za-z0-9-]+\.)+[A-Za-z]{2,})(?![A-Za-z0-9])'
)


# Escapes of a space or control character.
SPACE_ESCAPES = {"n": 10, "r": 13, "t": 9, "f": 12, "v": 11, "0": 0, "b": 8}


def escape_starts(line):
    """Where an address may start after an escape: the positions right after
    an escape inside a string (opened by ", ` or a ' that no letter or digit
    comes before other than a Python string prefix such as f or rb; a
    triple-quoted one ends at its own three quotes; a raw one, r'...' or
    String.raw`...`, has no escapes)
    that decodes to a character an address's local part cannot hold, mapped
    to whether it is in a URL's user information: from a scheme's :// (escaped
    or not) to the next space, slash, ?, # or quote, or escape of one or of a
    control character. The URL guard judges that part. An escaped letter
    (`\\u006e`) is part of the address, and an escaped backslash consumes its
    pair, so a run of them leaves the escape after it as it is. One pass over
    the line."""
    starts = {}
    quote, raw, url = None, False, False

    def scheme(j):
        """A scheme's :// as written or escaped (`:\\/\\/`,
        `\\u003a\\u002f\\u002f`): the index of its last character, or -1."""
        m = re.match(r"(?::|\\u003[aA]|\\x3[aA])(?:/|\\/|\\u002[fF]|\\x2[fF]){2}", line[j : j + 18])
        return j + len(m.group(0)) - 1 if m else -1

    j = 0
    while j < len(line):
        c = line[j]
        if quote:
            if scheme(j) >= 0:
                url, j = True, scheme(j) + 1
            elif c == "\\" and raw:
                j += 2
            elif c == "\\":
                length = 2
                nxt = line[j + 1 : j + 2]
                code = SPACE_ESCAPES.get(nxt, ord(nxt) if nxt else 0x100)
                u = re.match(r"\\u([0-9A-Fa-f]{4})", line[j : j + 6])
                x = re.match(r"\\x([0-9A-Fa-f]{2})", line[j : j + 4])
                o = re.match(r"\\([0-7]{1,3})", line[j : j + 4])
                if u:
                    length, code = 6, int(u.group(1), 16)
                elif x:
                    length, code = 4, int(x.group(1), 16)
                elif o:
                    length, code = 1 + len(o.group(1)), int(o.group(1), 8)
                # A space, or a slash, ? or # after the authority (the user
                # information is only between scheme:// and the first of them),
                # ends the URL's part.
                if code < 0x21 or code in (35, 47, 63):
                    url = False
                # Any character a local part cannot hold ends the text before
                # it, so an address may start after its escape (`\u003c` in
                # Go's JSON); an escaped backslash is followed by literal text
                # (`C:\\new`).
                if code != 92 and not re.match(r"[A-Za-z0-9_.%+-]", chr(code) if code < 0x110000 else "\0"):
                    starts[j + length] = url
                j += length
            elif line.startswith(quote, j):
                j, quote, raw, url = j + len(quote), None, False, False
            else:
                if c in " \t\r\n\f\v/?#":
                    url = False
                j += 1
        else:
            prefix = re.search(r"(?:^|[^A-Za-z0-9_])([rRbBuUfF]{0,2})$", line[max(0, j - 3) : j])
            if c in "\"`" or (c == "'" and prefix):
                # A Python triple-quoted string ends only at its own three quotes.
                quote = c * 3 if c != "`" and line.startswith(c * 3, j) else c
                # A raw string has no escapes: a Python r or R prefix, or
                # String.raw`...`.
                if c == "`":
                    raw = bool(re.search(r"String\.raw\s{0,8}$", line[max(0, j - 18) : j]))
                else:
                    raw = bool(re.search(r"[rR]", prefix.group(1) if prefix else ""))
                url = False
                j += len(quote)
                continue
            if scheme(j) >= 0:
                url, j = True, scheme(j)
            elif c in " \t\r\n\f\v'\"`/?#":
                url = False
            j += 1
    return starts
# A URL's user information (scheme://user@host or scheme://user:password@host),
# as tests of code that refuses credentials in URLs hold, is not an address:
# a match whose text before it ends as
# r"[A-Za-z][A-Za-z0-9+.-]*://(?:[^\s\ufeff/?#@:]*:)?$" matches is skipped.
# mailto: has no //, so an address after it is still found.
# userinfo_ends finds those positions of a line in one pass: testing the
# text before each match instead takes quadratic time on a line of many.
# A position follows a `://` whose scheme run (letters, digits, `+`, `.`
# and `-`) holds a letter, where the scheme can start, or follows that and
# a run without whitespace, `/`, `?`, `#`, `@` or `:`, then a `:`. Neither
# run can hold a `://`, so each character is read a bounded number of
# times.
SCHEME_CHAR = re.compile(r"[A-Za-z0-9+.-]")
# The kit also treats a BOM as whitespace. Keep Python's whitespace
# separators too, so the exception only covers user information in both.
USER_CHAR = re.compile(r"[^\s\ufeff/?#@:]")


def userinfo_ends(line):
    """The positions of line whose text before them ends in URL user information."""
    ends = set()
    k = line.find("://")
    while k != -1:
        i = k - 1
        letter = False
        while i >= 0 and SCHEME_CHAR.match(line[i]):
            if line[i].isascii() and line[i].isalpha():
                letter = True
                break
            i -= 1
        if letter:
            ends.add(k + 3)
            j = k + 3
            while j < len(line) and USER_CHAR.match(line[j]):
                j += 1
            if j < len(line) and line[j] == ":":
                ends.add(j + 1)
        k = line.find("://", k + 3)
    return ends



NOREPLY_LOCAL_PARTS = frozenset({"noreply", "no-reply"})
NOREPLY_DOMAINS = ("users.noreply.github.com", "example.com", "example.org", "example.net")
PUBLISHED_ADDRESSES = frozenset({"github@bydra.dev", "git@github.com"})

# Only this complete literal line exempts its email; it does not verify authorship.
DEPENDABOT_FOOTER = "Signed-off-by: dependabot[bot] <support@github.com>"
# A commit carries no Signed-off-by line but that footer (the
# public-content-check skill), whatever address it names. Anchored at the
# line's start, so prose that names the trailer stays clean. ASCII letters
# and spaces only, so that it agrees with the JavaScript copy, whose
# case-folding and \s differ from Python's.
SIGNOFF = re.compile(r"^[ \t]*[Ss][Ii][Gg][Nn][Ee][Dd]-[Oo][Ff][Ff]-[Bb][Yy][ \t]*:")
SIGNOFF_KIND = "a Signed-off-by line other than the public footer"

# The check's own script and tests hold every pattern and example it finds.
EXEMPT_FILES = frozenset({".github/scripts/check_public_content.py", "tests/test_public_content.py"})
# A changed file's path is printed only when it has no finding and only these
# characters, so it cannot repeat private details or start a workflow command.
PRINTABLE_PATH = re.compile(r"[\w./+@-]+", re.ASCII)

# The two lines a Claude project thread must put at the top of a pull request
# body. AGENTS.md lets them stay there and keeps them out of squash commits,
# so a body may open with them and a commit may not.
ATTRIBUTION = (
    re.compile(r'<!-- claude-projects-attribution: \{"github_login":"[A-Za-z0-9-]+"\} -->'),
    re.compile(
        r"_Requested by \*\*[^*\n]+\*\* · \[project thread\]"
        r"\(https://claude\.ai/code/project/chan_[A-Za-z0-9]+\?thread=cmsg_[A-Za-z0-9]+\)_"
    ),
)
# Strip padding that both references treat as whitespace. A character that
# only one of them strips must not make the attribution exception broader.
ATTRIBUTION_PADDING = (
    " \t\r\n\v\f\u00a0\u1680"
    "\u2000\u2001\u2002\u2003\u2004\u2005\u2006\u2007\u2008\u2009\u200a"
    "\u2028\u2029\u202f\u205f\u3000"
)


def private_address(local, domain):
    local, domain = local.lower(), domain.lower()
    return not (
        local in NOREPLY_LOCAL_PARTS
        or any(domain == allowed or domain.endswith("." + allowed) for allowed in NOREPLY_DOMAINS)
        or f"{local}@{domain}" in PUBLISHED_ADDRESSES
    )


def after_escape_candidates(line):
    """Addresses right after an escape, tried at each start escape_starts
    records, each with whether a hyphen and a letter or digit continue it
    (`sam@x.example-y.test`): the domain may go on, so only the local part's
    exemption applies then. Lazy, like the other patterns' matches."""
    if "\\" not in line or "@" not in line:
        return
    for start, url in escape_starts(line).items():
        m = None if url else EMAIL_AFTER_ESCAPE.match(line, start)
        if m:
            after = line[m.end() : m.end() + 2]
            yield m, len(after) == 2 and after[0] == "-" and after[1].isascii() and after[1].isalnum()


def line_kinds(line):
    """Return the kinds of finding in one line, in order."""
    kinds = [kind for kind, pattern in PATTERNS if pattern.search(line)]
    if line != DEPENDABOT_FOOTER and SIGNOFF.search(line):
        kinds.append(SIGNOFF_KIND)
    ends = None

    def after_userinfo(at):
        nonlocal ends
        if ends is None:
            ends = userinfo_ends(line)
        return at in ends

    candidates = itertools.chain(
        ((m, False) for m in EMAIL.finditer(line)),
        ((m, False) for m in EMAIL_WHOLE.finditer(line)),
        after_escape_candidates(line),
    )
    if line != DEPENDABOT_FOOTER and any(
        (match.group(1).lower() not in NOREPLY_LOCAL_PARTS if continued else private_address(*match.groups()))
        and not after_userinfo(match.start())
        for match, continued in candidates
    ):
        kinds.append("an email address other than a noreply one")
    return kinds


def scan(text, *, allow_attribution=False):
    """Return (line number, kind) for each finding in text, in order."""
    lines = re.split(r"\r?\n", text)
    # Each line is also checked with its accents composed (NFC) and any mark
    # still left on its own dropped, so a letter written as a base and a
    # combining mark ("o" + U+0308) can't end a name or path component early.
    # That copy only adds findings: the line as written is checked as before,
    # so an exception the copy alone meets (the exact footer, once a mark is
    # dropped) can't hide what the written line shows.
    # public-content.mjs does the same.
    composed = re.split(
        r"\r?\n",
        "".join(c for c in unicodedata.normalize("NFC", text) if not unicodedata.category(c).startswith("M")),
    )
    skip = 0
    if allow_attribution and len(lines) >= 2 and all(
        pattern.fullmatch(line.strip(ATTRIBUTION_PADDING)) for pattern, line in zip(ATTRIBUTION, lines)
    ):
        skip = 2
    found = []
    for number, (written, other) in enumerate(zip(lines, composed), 1):
        if number <= skip:
            continue
        kinds = line_kinds(written)
        if other != written:
            kinds += line_kinds(other)
        found += [(number, kind) for kind in dict.fromkeys(kinds)]
    return found


def git(*args):
    return subprocess.run(
        ["git", *args], check=True, capture_output=True
    ).stdout.decode("utf-8", "replace")


def commits(revision_range):
    fields = git("log", "--format=%H%x00%B%x00", "--end-of-options", revision_range).split("\0")
    return [(fields[i].strip(), fields[i + 1]) for i in range(0, len(fields) - 1, 2)]


def file_range(value):
    """BASE..HEAD or REV^!, as argparse reads --files."""
    base, dots, head = value.partition("..")
    if (dots and base and head and not head.startswith(".")) or (value.endswith("^!") and len(value) > 2):
        return value
    raise argparse.ArgumentTypeError("expected BASE..HEAD or REV^!")


def read_option(option, value):
    """Keep the option attached to its value in argparse's ordered list."""
    return option, file_range(value) if option == "files" else value


def changed_files(revision_range):
    """Yield (commit, place, path, [(line number, text)]) for each file a commit in the range adds or changes.

    place is the file's place in `git show --format= --name-only COMMIT`.
    """
    for commit in git("rev-list", "--reverse", "--end-of-options", revision_range).split():
        show = ("show", "--format=", "--no-color", "--no-ext-diff", "--no-textconv", "--find-renames", commit)
        fields = iter(git(*show, "--name-status", "-z").split("\0"))
        place = 0
        for status in fields:
            if not status:
                break
            place += 1
            # A merge has a letter per parent and one path, even for a rename;
            # only a rename or copy in a plain commit, R or C with a score, has two.
            paths = [next(fields)] + ([next(fields)] if re.fullmatch(r"[RC]\d+", status) else [])
            if set(status) == {"D"}:
                continue
            added, columns, number = [], None, 0
            # With no context lines, a hunk holds only changed lines, each led
            # by a column per parent: + where the parent lacks the line, - where
            # only the parent has it. A line every parent lacks is added, even
            # one that reads "+++".
            diff_lines = git(*show, "--unified=0", "--", *paths).split("\n")
            for index, line in enumerate(diff_lines):
                header = re.match(r"(@@+) .*? \+(\d+)(?:,\d+)? \1", line)
                if header:
                    columns, number = len(header[1]) - 1, int(header[2])
                elif columns and not line.startswith("\\") and "-" not in line[:columns]:
                    if line[:columns] == "+" * columns:
                        ending = "" if diff_lines[index + 1].startswith("\\ No newline") else "\n"
                        added.append((number, line[columns:] + ending))
                    number += 1
            yield commit, place, paths[-1], added


def main(argv=None):
    parser = argparse.ArgumentParser(
        description=__doc__.splitlines()[0], allow_abbrev=False, exit_on_error=False
    )
    for option, metavar, help_text in (
        ("range", "RANGE", "commits BASE..HEAD"),
        ("files", "RANGE", "lines BASE..HEAD or REV^! adds to files"),
        ("title", "TITLE", "a pull request title"),
        ("pr-body", "FILE", "a file holding a pull request body"),
        ("text", "FILE", "a file holding other text"),
    ):
        parser.add_argument(
            f"--{option}", dest="checks", action="append", default=[],
            type=partial(read_option, option), metavar=metavar, help=help_text,
        )
    # argparse's errors can include arguments supplied for inspection.
    try:
        args, unknown = parser.parse_known_args(argv)
    except argparse.ArgumentError:
        parser.error("give valid values for --range, --files, --title, --pr-body or --text")
    if unknown:
        parser.error("unknown argument; use --help for options")
    if not args.checks:
        parser.error("give at least one of --range, --files, --title, --pr-body or --text")

    sources = []
    for option, value in args.checks:
        if option == "title":
            sources.append(("title", value, False))
        elif option == "range":
            sources.extend((f"commit {sha[:7]}", message, False) for sha, message in commits(value))
        elif option in ("pr-body", "text"):
            try:
                with open(value, encoding="utf-8", newline="") as stream:
                    content = stream.read()
            except (OSError, UnicodeError):
                print(f"error: --{option} requires a readable UTF-8 file", file=sys.stderr)
                return 2
            allow_attribution = option == "pr-body"
            source = "body" if allow_attribution else f"text {value}"
            sources.append((source, content, allow_attribution))

    findings = []
    for source, text, allow in sources:
        findings += [f"{source}, line {number}: {kind}" for number, kind in scan(text, allow_attribution=allow)]
    files = 0
    for option, revision_range in args.checks:
        if option != "files":
            continue
        for commit, place, path, added in changed_files(revision_range):
            if path in EXEMPT_FILES:
                continue
            files += 1
            in_name = [kind for _, kind in scan(path)]
            source = f"commit {commit[:7]}, file {path}"
            if in_name or not PRINTABLE_PATH.fullmatch(path):
                source = f"commit {commit[:7]}, changed file {place} (name not shown)"
            findings += [f"{source}, name: {kind}" for kind in in_name]
            for number, line in added:
                findings += [f"{source}, line {number}: {kind}" for _, kind in scan(line)]

    for finding in findings:
        print(f"::error title=Public repository content::{finding}")
    if findings:
        print(
            f"{len(findings)} finding(s). Reword them as AGENTS.md *Public repository content* says; "
            "this check never prints the matched text. A changed file's number is its place in "
            "`git show --format= --name-only COMMIT`."
        )
        return 1
    print(f"No private details found in {len(sources)} text(s) and {files} file change(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
