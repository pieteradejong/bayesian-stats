# Changelog

All notable changes to this project are documented here, in
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) shape.

## [Unreleased]

### Added

- `tests/test_main.py`: a headless smoke test of the sampling loop (20 plots, one per 50 samples).

### Changed

- `test.sh` runs on the verbose runner (dotfiles D111): preamble, [n/N] steps, last output lines, state emoji; `-v` streams (default under CI), `-q`, `--list`, `<step>`, `NO_EMOJI=1`.
- CI runs `./init.sh` and `./test.sh` on Python 3.12 with SHA-pinned actions, replacing its own
  black/ruff/pytest steps (D108).

### Fixed

- CI is green again (red since 2026-10-22: pytest exited 5 with no tests collected).
- `test.sh`: the pinned-packages check no longer races under `pipefail` (shellcheck SC2337).
