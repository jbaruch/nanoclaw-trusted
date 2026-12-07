"""Exercise the reader with the Core candidate's synthetic UTF-8 receipt."""

import json
import subprocess
import sys
from io import BytesIO
from pathlib import Path
from types import SimpleNamespace

import pytest

from .conftest import REPO_ROOT, load_script

SCRIPT_REL = "skills/trusted-memory/scripts/read-bootstrap-daily.py"
START = "DAILY_START café 😀\r\n".encode()
APPEND = "DAILY_APPEND 雪\n".encode()
REWRITE = "DAILY_START thé! 😀\r\n".encode() + APPEND
SHORTER = START[:22]


@pytest.fixture
def lookup(tmp_path):
    """Synthetic lookup with Core's byte count and digest, before any mutation."""
    today = tmp_path / "2026-04-27.md"
    today.write_bytes(START)
    receipt = {
        "version": 1,
        "coveredPaths": ["/workspace/trusted/RUNBOOK.md"],
        "dailyPrefix": {
            "path": str(today),
            "prefixBytes": 24,
            "sha256": "64d9fb874aad00ef9ca34073775ea2ed69bc723ce96465d1b523f83649d4fd17",
        },
    }
    return today, receipt


def run_reader(path, receipt=b""):
    return subprocess.run(
        [sys.executable, str(REPO_ROOT / SCRIPT_REL), str(path)],
        input=receipt,
        capture_output=True,
        check=False,
    )


@pytest.mark.parametrize(
    ("current", "expected"),
    [
        pytest.param(START, b"", id="unchanged"),
        pytest.param(START + APPEND, APPEND, id="append-after-lookup"),
        pytest.param(REWRITE, REWRITE, id="same-length-prefix-rewrite"),
        pytest.param(SHORTER, SHORTER, id="shorter"),
        pytest.param(START + b"\xff\r\n", b"\xff\r\n", id="raw-suffix"),
    ],
)
def test_cli_returns_exact_current_bytes(lookup, current, expected):
    today, receipt = lookup
    older = today.with_name("2026-04-26.md")
    older.write_bytes(b"OLDER_ONLY\n")
    payload = json.dumps(receipt).encode()
    today.write_bytes(current)

    result = run_reader(today, payload)
    assert (result.returncode, result.stdout, result.stderr) == (0, expected, b"")
    older_result = run_reader(older, payload)
    assert (older_result.returncode, older_result.stdout, older_result.stderr) == (
        0,
        b"OLDER_ONLY\n",
        b"",
    )


def test_daily_proof_does_not_require_runbook_coverage(lookup):
    today, receipt = lookup
    receipt["coveredPaths"] = []
    today.write_bytes(START + APPEND)
    result = run_reader(today, json.dumps(receipt).encode())
    assert (result.returncode, result.stdout, result.stderr) == (0, APPEND, b"")


@pytest.mark.parametrize(
    "payload",
    [
        pytest.param(b"", id="unavailable"),
        pytest.param(b"{", id="malformed-json"),
        pytest.param(b"\xff", id="invalid-receipt-encoding"),
        pytest.param(b"[]", id="not-an-object"),
        pytest.param(b'{"version":1,"coveredPaths":[]}', id="unacknowledged"),
        pytest.param(
            b'{"version":1,"coveredPaths":["/workspace/trusted/RUNBOOK.md"]}',
            id="old-runner-or-no-daily-proof",
        ),
    ],
)
def test_cli_without_usable_receipt_reads_full_file(lookup, payload):
    today, _ = lookup
    today.write_bytes(START + APPEND)
    result = run_reader(today, payload)
    assert (result.returncode, result.stdout, result.stderr) == (0, START + APPEND, b"")


def test_cli_does_not_treat_a_daily_path_in_covered_paths_as_proof(lookup):
    today, _ = lookup
    today.write_bytes(START + APPEND)
    payload = json.dumps({"version": 1, "coveredPaths": [str(today)]}).encode()
    result = run_reader(today, payload)
    assert (result.returncode, result.stdout, result.stderr) == (0, START + APPEND, b"")


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("version", 2),
        ("version", True),
        ("coveredPaths", None),
        ("coveredPaths", [0]),
        ("dailyPrefix", []),
        ("path", "/different/2026-04-27.md"),
        ("prefixBytes", True),
        ("prefixBytes", 0),
        ("prefixBytes", -1),
        ("prefixBytes", 24.0),
        ("prefixBytes", "24"),
        ("prefixBytes", 100000),
        ("sha256", "0" * 64),
        ("sha256", None),
    ],
)
def test_cli_rejects_invalid_fields(lookup, field, value):
    today, receipt = lookup
    target = receipt if field in receipt else receipt["dailyPrefix"]
    target[field] = value
    today.write_bytes(START + APPEND)
    result = run_reader(today, json.dumps(receipt).encode())
    assert (result.returncode, result.stdout, result.stderr) == (0, START + APPEND, b"")


@pytest.mark.parametrize(("current", "expected"), [(START + APPEND, APPEND), (REWRITE, REWRITE)])
def test_cli_uses_one_read_for_verification_and_output(
    lookup, current, expected, monkeypatch, capsysbinary
):
    today, receipt = lookup
    module = load_script("read_bootstrap_daily_once", SCRIPT_REL)
    today.write_bytes(current)
    real_read = Path.read_bytes
    reads = []

    def read_then_replace(path):
        reads.append(path)
        data = real_read(path)
        path.write_bytes(b"CONTENT FROM A SECOND OPEN\n")
        return data

    monkeypatch.setattr(Path, "read_bytes", read_then_replace)
    monkeypatch.setattr(sys, "stdin", SimpleNamespace(buffer=BytesIO(json.dumps(receipt).encode())))

    assert module.main([str(today)]) == 0
    assert reads == [today]
    assert capsysbinary.readouterr() == (expected, b"")


def test_cli_skips_a_missing_file(lookup):
    today, receipt = lookup
    today.unlink()
    result = run_reader(today, json.dumps(receipt).encode())
    assert (result.returncode, result.stdout, result.stderr) == (0, b"", b"")


def test_cli_reports_unreadable_path(lookup):
    today, receipt = lookup
    today.unlink()
    today.mkdir()
    result = run_reader(today, json.dumps(receipt).encode())
    assert (result.returncode, result.stdout) == (1, b"")
    assert b"Cannot read bootstrap daily log" in result.stderr
