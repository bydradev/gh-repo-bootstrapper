# Public-content checker compatibility

The bootstrapper and gh-agent-kit share a publication policy. Their checkers
retain their own entry points and file exemptions. The bootstrapper scans
PR titles and bodies, text files, commit messages, changed paths and added
lines. It exempts its checker and tests from the changed-file scan.

## References and method

The comparison used these revisions on 2026-11-30.

- [Python at `24537457c5fc51addeaed0849a7ff5fbbde951c4`](https://github.com/bydradev/gh-repo-bootstrapper/blob/24537457c5fc51addeaed0849a7ff5fbbde951c4/.github/scripts/check_public_content.py),
  committed 2026-11-29. The checker's blob at the implementation base,
  `d2a42cb466a5ceffeac5b53be7a015ee9caade32`, is identical.
- [JavaScript at `7f7fc9f14247c12d0c4e827136cd8e3f9803ea8e`](https://github.com/bydradev/gh-agent-kit/blob/7f7fc9f14247c12d0c4e827136cd8e3f9803ea8e/.github/scripts/public-content.mjs),
  which the `v0.9.1` tag resolves to, committed 2026-11-29.

A scratch harness loaded each pinned scanner and called `scan` with the same
synthetic strings, enabling the attribution exception only for the body
cases. It compared the resulting line numbers and finding kinds. It also ran
each script as a CLI from the same disposable Git repository and compared
exit status and diagnostics. The tag was resolved with
`git ls-remote https://github.com/bydradev/gh-agent-kit.git refs/tags/v0.9.1`.
Save the pinned sources in a scratch directory and run both CLIs there
with the same input file.

```sh
python3 -I reference.py --text=fixture.txt
node reference.mjs --text=fixture.txt
```

Use `--pr-body=fixture.txt` for the attribution cases and run the changed-file
case from a scratch Git repository. The checked-in
[Python tests](../tests/test_public_content.py) hold the synthetic detection
fixtures and reproduce the CLI and changed-file cases. The CI tests exercise
the Python checker with fixtures in the checkout.

## Observations and decisions

| Area and synthetic input | Pinned Python | Pinned JavaScript | Bootstrapper behavior and reason |
| --- | --- | --- | --- |
| Email characters. A U+674E local part and the synthetic non-example domain in `test_unicode_detection_and_ascii_boundaries`. | Finds the address. | ASCII word matching misses the Unicode local part. | Keep Unicode local parts and the existing ASCII domain and escaped-address rules. An ASCII-only local part would lose an existing finding. |
| Link characters. Use U+732B as the first path character, then append it to the generic code path in the same test. | Finds both links. | Misses the first link and treats the second as the generic link. | Keep Unicode link characters and the existing public-link boundaries. An ASCII-only match would lose existing findings. |
| Path characters and boundaries. Use U+732B as a home component and as a suffix on the example-user component. Prefix Unix and Windows paths with U+7A3F. | Finds both home components. Its Unicode leading boundary misses the prefixed paths. | Misses or exempts the home components. Its ASCII leading boundary finds the prefixed paths. | Use ASCII leading boundaries and keep Unicode path components and placeholder boundaries. This covers the kit's leading boundaries without dropping the existing findings. |
| Combining marks. Write a home component as "o" + U+0308, a letter with no precomposed form ("q" + U+0308), or a local part as "e" + U+0301. | Misses each: the mark ends the component or local part. | Misses each for the same reason. | Check each line as written, then also a copy with its accents composed (NFC) and any mark left on its own dropped, as both checkers now do ([#331](https://github.com/bydradev/gh-repo-bootstrapper/issues/331)). The copy only adds findings: a mark before a path prefix still bounds the path in the written line, and the footer exception can't widen. Line numbers are unchanged. |
| ID boundary. Prefix the synthetic ID in that test with U+7A3F. | Misses it. | Finds it. | Use the ASCII leading boundary with the existing ASCII ID syntax. |
| URL user-information separator. Compare the synthetic user and address in `test_unicode_whitespace_ends_url_user_information` with ordinary space, U+0085, or U+FEFF before the colon. | Flags the address after space or U+0085. | Flags the address after space or U+FEFF. | Treat all three as separators. The URL exception should apply only when both references keep the preceding characters in user information. |
| Attribution padding. Prefix the first line of the synthetic block with U+0085, U+FEFF, or U+00A0. | Allows U+0085 and U+00A0. | Allows U+FEFF and U+00A0. | Allow only padding that both references trim. The exception stays limited to the first two lines of a PR body. |
| Option syntax, order and errors. Run `--title clean`, `--ti=clean`, `--files=synthetic`, or `--unknown=synthetic`. Pass a text file followed by a title that each contains the synthetic session trailer in the CLI test. | Accepts spaced options and unambiguous abbreviations, groups sources by option, and can echo invalid arguments. | Requires full equals-form options, reports text sources in argument order, and uses generic syntax errors. | Keep both documented value forms for full options and keep `--help`. Require full option names, report text and commit sources in argument order, then scan files, and omit argument values from usage errors. |
| Diagnostic filename. Add `café.md` containing the synthetic session trailer, then run `--files=HEAD^!`. | Reports the filename. | Reports the numbered changed file. | Use the kit's ASCII filename display rule with the existing numbered fallback and line and kind format. |
| Malformed UTF-8. Run `--text` and `--pr-body` on a file containing byte `FF` followed by LF, with and without the synthetic trailer on line two. | Fails on both files with a decoding traceback. | Replaces invalid bytes and scans the result. It reports the trailer when present and passes otherwise. | Keep strict UTF-8 so malformed input still fails. Report a text-input error without the filename, bytes or traceback. |

[gh-agent-kit #124](https://github.com/bydradev/gh-agent-kit/issues/124)
tracks the JavaScript follow-up.

The padding decision applies to the two-line PR-body exemption. Whitespace
inside a session trailer or between the attribution marker and its colon
continues to use each checker's native whitespace matching.
