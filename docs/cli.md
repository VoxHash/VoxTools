# CLI Reference

Command-line interface for VoxTools (Typer + Rich).

## Global Commands

| Command | Description |
| --- | --- |
| `voxtools --help` | Show help |
| `voxtools version` | Print version |
| `voxtools info` | Product overview and quick tips |
| `voxtools list-plugins` | Discover and list registered plugins |
| `voxtools run [plugin] [operation] [args...] [--json]` | Run a plugin operation; without an operation, list them |
| `voxtools tui` | Launch the Textual TUI |
| `voxtools gui` | Launch the PyQt6 GUI |

Legacy install alias: `killertools` runs the same entry point as `voxtools`.

## Running plugin operations

`voxtools run` exposes the read-only operations of the `files`, `crypto`, and `devtools` plugins. Add `--json` to get exactly one JSON object on stdout, which scripts and AI agents can parse:

```bash
voxtools run                                   # all runnable operations
voxtools run crypto                            # operations of one plugin
voxtools run crypto hash hello --json
# {"ok": true, "plugin": "crypto", "operation": "hash", "data": "2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824"}
voxtools run files tree-size docs --json
voxtools run devtools validate-json pyproject.toml --json
```

Failures keep the same shape, with a reason and the next command to try:

```json
{"ok": false, "class": "bad_arguments", "reason": "Usage: voxtools run crypto hmac <text> <key> [algorithm]", "next": "voxtools run crypto"}
```

Exit codes: `0` success, `1` the operation failed, `2` unknown plugin/operation or wrong argument count. Operations that rename files, commit or push git changes, or print `.env` values (`bulk-rename`, `track-git`, `parse-env`) are not exposed through `run`.

## Python usage

Dedicated `voxtools <plugin> …` Typer sub-apps are still on the [roadmap](../ROADMAP.md); every plugin method can also be called from Python.

```bash
# Inspect what is loaded
voxtools list-plugins

# Programmatic example (files hash)
python - <<'PY'
from pathlib import Path
from vox_tools.plugins.files.plugin import FilesPlugin
print(FilesPlugin().hash_file(Path("README.md")))
PY
```

```bash
# Crypto helpers
python - <<'PY'
from vox_tools.plugins.crypto.plugin import CryptoPlugin
p = CryptoPlugin()
print(p.generate_uuid())
print(p.hash_text("hello"))
PY
```

```bash
# DevTools helpers
python - <<'PY'
from vox_tools.plugins.devtools.plugin import DevToolsPlugin
print(DevToolsPlugin().test_regex(r"\d+", "abc123"))
PY
```

## Environment

See [Configuration](configuration.md) for `VOXTOOLS_*` variables and config paths.

## See Also

- [Usage Guide](usage.md)
- [Examples](examples/example-01.md)
