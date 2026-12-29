# Changelog — VoxTools

All notable changes to VoxTools (formerly KillerTools) will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- `voxtools run [plugin] [operation] [args...] [--json]`: run read-only `files`, `crypto`, and `devtools` operations from the CLI. `--json` prints one `{"ok", "data"}` object, and failures return `{"ok": false, "class", "reason", "next"}` with exit codes 1/2 (agent-native CLI pattern from HKUDS/CLI-Anything and goodnight000/api-anything)

## [0.2.2] - 2026-10-05

### Changed
- `.gitignore`: ignore Cursor indexing config (`.cursorindexingignore`)

### Fixed
- CI: stabilize Ubuntu and Windows runners (OpenGL/EGL system libs; ThemeManager and plugins tolerate missing PyQt6 EGL)
- CI: install Poetry via `pip` so Windows runners resolve `poetry` on PATH

### Notes
- Git history retains two consecutive commits with the same subject (`fix: install Poetry via pip in CI for Windows PATH`). Trees differ: `31dfd72` applies the workflow fix; `5aa8ed1` only tweaks CHANGELOG wording. Left as-is (no force-push).

## [0.2.1] - 2026-10-05

### Fixed
- CI lint job: Black/isort formatting plus Ruff config aligned so `ruff check` / format checks pass on the shipped codebase
- Headless imports: ThemeManager no longer hard-fails when PyQt6 system libraries (e.g. `libEGL`) are missing
- CI: install OpenGL/EGL libs on Ubuntu; install Poetry via `pip` so Windows runners resolve `poetry` on PATH

## [0.2.0] - 2026-10-05

### Added
- Brand rename to **VoxTools** with package `vox_tools`, CLI `voxtools`, config dir `~/.voxtools/`, and env prefix `VOXTOOLS_`
- Legacy CLI alias `killertools` and legacy config fallback from `~/.killertools/config.json`
- Documentation kit alignment: `docs_improvement` issue template; accurate configuration/CLI/usage docs
- Roadmap rewritten against the shipped 0.2.x feature set

### Changed
- Bumped Typer to `^0.16.0` for Click 8.2+ compatibility (`voxtools --help` no longer crashes)
- Cleaned `.gitignore` for a Python-focused project (removed unrelated Node/Next/Prisma noise)
- MkDocs navigation now matches the documentation kit pages that exist in-repo
- GitHub repository metadata/topics intended for the VoxTools identity

### Fixed
- CLI `--help` failure caused by Typer 0.9.x + Click 8.5 `make_metavar(ctx)` incompatibility
- Docs that described non-existent `voxtools <plugin>` subcommands; documented Python plugin APIs instead

### Removed
- `DEVELOPMENT_GOALS.md` (outside the documentation kit; goals live in `ROADMAP.md`)
- Stray `vox_tools/utilities/README.md` and unused `question` issue template

## [0.1.2] - 2026-03-12

### Added
- Comprehensive documentation structure in docs/
- ROADMAP.md for project milestones
- DEVELOPMENT_GOALS.md for technical goals
- SUPPORT.md for support information
- Expanded documentation with getting-started, quick-start, installation, usage, configuration, CLI, architecture, API, troubleshooting, and FAQ guides
- Improved plugin discovery to check for plugin instances first
- Enhanced CLI integration for TUI and GUI commands
- Modernized CI/CD release workflow with cross-platform binary builds

### Changed
- Updated documentation structure and organization
- Improved CI/CD workflows
- Enhanced .gitignore with comprehensive patterns
- Updated plugin discovery logic to prioritize plugin instances over classes

### Fixed
- Fixed CLI `tui()` and `gui()` commands to actually launch applications
- Fixed type annotations in GUI closeEvent handler
- Removed unused imports (QTimer, Path) from GUI module
- Removed print statements from devtools plugin in favor of silent parsing

### Removed
- Removed GITHUB_TOPICS.md (topics should be managed via GitHub UI)
- Removed MERGE_SUMMARY.md (temporary documentation)
- Removed unused simple_cli.py

## [0.1.1] - 2024-12-19

### Added
- Image Generator plugin with OpenAI DALL-E integration
- Git change tracking in devtools plugin
- Utilities directory with templates and scripts

### Changed
- Enhanced devtools plugin with git tracking functionality

## [0.1.0] - 2024-12-19

### Added
- **Core Architecture**: Plugin-based architecture with dynamic loading
- **Multiple Interfaces**: CLI, TUI, and GUI applications
- **Cross-Platform Support**: Windows, macOS, and Linux compatibility
- **Theme System**: System theme detection with manual switching
- **Settings Management**: Pydantic-based configuration with .env support
- **Rich Output**: Beautiful terminal output with Rich library
- **Icon System**: Custom SVG logo with multi-format export

### Core Features
- **Plugin Registry**: Dynamic plugin discovery and registration
- **Settings Persistence**: Configuration saved to `~/.killertools/config.json` (migrated to `~/.voxtools/` in 0.2.0)
- **Theme Detection**: Automatic system theme detection (Windows/macOS/Linux)
- **Logging System**: Rich console output with file logging
- **Type Safety**: Full type hints with mypy support
- **Code Quality**: Ruff, Black, isort, and pre-commit hooks

### Plugins
- **Files Plugin**: File hashing, duplicate detection, size formatting
- **Crypto Plugin**: Hash functions, UUID generation, Base64 encoding
- **DevTools Plugin**: Regex testing, README badge generation, JSON/YAML/TOML formatting

### User Experience
- **CLI Interface**: Rich command-line interface with Typer
- **TUI Interface**: Textual-based terminal user interface
- **GUI Interface**: PyQt6-based graphical interface
- **Theme Support**: Light, dark, and system theme modes
- **Cross-Platform**: Consistent experience across all platforms

---

[Unreleased]: https://github.com/VoxHash/VoxTools/compare/v0.2.1...HEAD
[0.2.1]: https://github.com/VoxHash/VoxTools/compare/v0.2.0...v0.2.1
[0.2.0]: https://github.com/VoxHash/VoxTools/compare/v0.1.2...v0.2.0
[0.1.2]: https://github.com/VoxHash/VoxTools/compare/v0.1.1...v0.1.2
[0.1.1]: https://github.com/VoxHash/VoxTools/compare/v0.1.0...v0.1.1
[0.1.0]: https://github.com/VoxHash/VoxTools/releases/tag/v0.1.0
