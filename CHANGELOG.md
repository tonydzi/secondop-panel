# Changelog

What shipped, in plain words. This file did not exist before 2026-11-06: the entry for 0.2.0 is
recorded after the fact from the tag, not backdated.

## [Unreleased]

## [1.0.4] - 2026-12-20
### Fixed
- **A `panel.json` in the folder you run from is found, and you decide whether to use it.** A config can run commands and send API keys, so one found only in the current folder is reported, not used, until you pass `--conf panel.json` or set `SECONDOP_PANEL_CONF`. The config beside the script works as before. The usage log follows the config that passed validation. Discovery by @Beehtrix (#6).
- **Command rails installed as `.cmd` shims (npm on Windows) start.** The executable is resolved through `PATH` before launch. Thanks to @Beehtrix (#7).


## [1.0.3] - 2026-12-12
### Fixed
- **Quorum is validated once, in the config and on the CLI.** A quorum of 0, a negative or non-integer value, or `true` now exits 2 with the field named instead of letting the gate pass with zero answers. Thanks to @Beehtrix (#5), who fixed #1.

## [1.0.2] - 2026-11-21

### Changed
- **Reviewer prompt gets an evidence rule.** A rail that was given only a path or a summary used to
  "review" files it had never seen and invent names. The system prompt now tells it to say
  "no artifact body given" and stop, and to never cite files or functions absent from the text.

## [1.0.1] - 2026-11-06

### Fixed
- **A diff and the files now share one prompt budget.** Before, a large `--diff` plus `--files`
  could push the prompt over the limit. Now the cut is announced ("NOT FULLY SEEN") and a diff
  that uses up the budget no longer makes the tool claim every file was unreadable.
- **Package version matches the CLI.** `pyproject.toml` said 0.x while the CLI already reported
  1.0; both now say 1.0.1, and the tag is `v1.0.1`.

## [0.2.0] - 2026-10-02

Recorded after the fact. See the `v0.2.0` release notes.
