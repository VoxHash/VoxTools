"""Tests for the agent-callable `voxtools run` command."""

import hashlib
import json

from typer.testing import CliRunner

from apps.cli.main import app

runner = CliRunner()


def _json(args):
    result = runner.invoke(app, ["run", *args, "--json"])
    return result.exit_code, json.loads(result.stdout)


def test_catalog_lists_plugins():
    code, payload = _json([])
    assert code == 0
    assert payload["ok"] is True
    assert {"files", "crypto", "devtools"} <= set(payload["data"])


def test_crypto_hash_matches_hashlib():
    code, payload = _json(["crypto", "hash", "hello"])
    assert code == 0
    assert payload["data"] == hashlib.sha256(b"hello").hexdigest()
    assert payload["plugin"] == "crypto"
    assert payload["operation"] == "hash"


def test_files_hash_real_file(tmp_path):
    target = tmp_path / "a.txt"
    target.write_text("VoxTools")
    code, payload = _json(["files", "hash", str(target)])
    assert code == 0
    assert payload["data"] == hashlib.sha256(b"VoxTools").hexdigest()


def test_devtools_validate_json(tmp_path):
    bad = tmp_path / "bad.json"
    bad.write_text('{"key": ')
    code, payload = _json(["devtools", "validate-json", str(bad)])
    assert code == 0
    assert payload["data"]["valid"] is False


def test_format_json_failure_is_not_ok(tmp_path):
    bad = tmp_path / "bad.json"
    bad.write_text('{"key": ')
    code, payload = _json(["devtools", "format-json", str(bad)])
    assert code == 1
    assert payload["ok"] is False
    assert payload["class"] == "operation_failed"


def test_unknown_plugin_has_next_step():
    code, payload = _json(["nope"])
    assert code == 2
    assert payload["class"] == "unknown_plugin"
    assert payload["next"] == "voxtools run"


def test_wrong_arity_reports_usage():
    code, payload = _json(["crypto", "hmac", "only-text"])
    assert code == 2
    assert payload["class"] == "bad_arguments"
    assert "hmac <text> <key> [algorithm]" in payload["reason"]
