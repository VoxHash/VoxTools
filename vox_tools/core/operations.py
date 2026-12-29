"""Agent-callable plugin operations for ``voxtools run``.

Every operation returns plain JSON-serialisable data so the CLI can emit a
stable ``{"ok": ..., "data": ...}`` envelope with ``--json``. Operations that
mutate files, commit/push git state, or print secret values (bulk-rename,
track-git, parse-env) are intentionally not exposed here.
"""

from __future__ import annotations

import importlib
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from typing import Any


class OperationError(Exception):
    """Raised when an operation runs but reports a failure."""


@dataclass(frozen=True)
class Operation:
    """A single plugin operation callable from the CLI."""

    name: str
    summary: str
    required: tuple[str, ...]
    optional: tuple[str, ...]
    call: Callable[[Any, list[str]], Any]

    def usage(self) -> str:
        parts = [f"<{a}>" for a in self.required] + [f"[{a}]" for a in self.optional]
        return " ".join([self.name, *parts])

    def accepts(self, count: int) -> bool:
        return len(self.required) <= count <= len(self.required) + len(self.optional)


def _formatted(result: str) -> str:
    if result.startswith("Error formatting"):
        raise OperationError(result)
    return result


def _files_tree_size(plugin: Any, args: list[str]) -> dict[str, Any]:
    size = plugin.get_directory_size(Path(args[0]))
    return {"path": args[0], "bytes": size, "human": plugin.format_size(size)}


def _files_duplicates(plugin: Any, args: list[str]) -> dict[str, list[str]]:
    found = plugin.find_duplicates(Path(args[0]))
    return {digest: [str(p) for p in paths] for digest, paths in found.items()}


OPERATIONS: dict[str, dict[str, Operation]] = {
    "files": {
        op.name: op
        for op in (
            Operation(
                "hash",
                "Hash a file (default sha256)",
                ("file",),
                ("algorithm",),
                lambda p, a: p.hash_file(Path(a[0]), *a[1:]),
            ),
            Operation(
                "find-duplicates",
                "Group identical files under a directory by content hash",
                ("directory",),
                (),
                _files_duplicates,
            ),
            Operation(
                "tree-size",
                "Total size of a directory",
                ("directory",),
                (),
                _files_tree_size,
            ),
        )
    },
    "crypto": {
        op.name: op
        for op in (
            Operation(
                "hash",
                "Hash text (default sha256)",
                ("text",),
                ("algorithm",),
                lambda p, a: p.hash_text(*a),
            ),
            Operation(
                "hmac",
                "HMAC of text with a key (default sha256)",
                ("text", "key"),
                ("algorithm",),
                lambda p, a: p.generate_hmac(*a),
            ),
            Operation(
                "jwt-decode",
                "Decode a JWT without verifying its signature",
                ("token",),
                (),
                lambda p, a: p.decode_jwt(a[0]),
            ),
            Operation(
                "uuid", "Generate a UUID4", (), (), lambda p, a: p.generate_uuid()
            ),
            Operation(
                "base64-encode",
                "Base64-encode text",
                ("text",),
                (),
                lambda p, a: p.base64_encode(a[0]),
            ),
            Operation(
                "base64-decode",
                "Base64-decode text",
                ("text",),
                (),
                lambda p, a: p.base64_decode(a[0]),
            ),
            Operation(
                "random",
                "URL-safe random string (default 32 bytes)",
                (),
                ("length",),
                lambda p, a: p.generate_random_string(*(int(x) for x in a)),
            ),
        )
    },
    "devtools": {
        op.name: op
        for op in (
            Operation(
                "format-json",
                "Pretty-print a JSON file",
                ("file",),
                (),
                lambda p, a: _formatted(p.format_json(Path(a[0]))),
            ),
            Operation(
                "format-yaml",
                "Normalise a YAML file",
                ("file",),
                (),
                lambda p, a: _formatted(p.format_yaml(Path(a[0]))),
            ),
            Operation(
                "format-toml",
                "Normalise a TOML file",
                ("file",),
                (),
                lambda p, a: _formatted(p.format_toml(Path(a[0]))),
            ),
            Operation(
                "validate-json",
                "Check whether a file is valid JSON",
                ("file",),
                (),
                lambda p, a: p.validate_json(Path(a[0])),
            ),
            Operation(
                "regex-test",
                "Run a regex against text and list matches",
                ("pattern", "text"),
                (),
                lambda p, a: p.test_regex(a[0], a[1]),
            ),
            Operation(
                "badges",
                "README badge Markdown for a GitHub project",
                ("project", "github_user"),
                (),
                lambda p, a: p.generate_readme_badges(a[0], a[1]),
            ),
        )
    },
}


def load_plugin(name: str) -> Any:
    """Import a plugin instance directly, without registry console output."""
    module = importlib.import_module(f"vox_tools.plugins.{name}.plugin")
    return module.plugin
