#!/usr/bin/env python3
"""Read a selected UTC-today group daily log for interactive bootstrap.

Pass the exact selected path as the argument. Stdin is the direct successful
Runner v1 receipt as JSON, or empty when unavailable. Stdout is the log content
as raw bytes, with no added newline. Omit only a verified prefix, using the same
read for verification and output. A missing file produces no output and exits
0. Other I/O failures produce a diagnostic on stderr and exit 1.
"""

import argparse
import hashlib
import json
import sys
from pathlib import Path


def uncovered_bytes(path: str, data: bytes, receipt_json: bytes) -> bytes:
    try:
        receipt = json.loads(receipt_json)
    except (ValueError, RecursionError):
        return data

    if not isinstance(receipt, dict):
        return data
    version = receipt.get("version")
    covered_paths = receipt.get("coveredPaths")
    if (
        type(version) is not int
        or version != 1
        or not isinstance(covered_paths, list)
        or not all(isinstance(entry, str) for entry in covered_paths)
    ):
        return data

    proof = receipt.get("dailyPrefix")
    if not isinstance(proof, dict) or proof.get("path") != path:
        return data
    size = proof.get("prefixBytes")
    if type(size) is not int or not 0 < size <= len(data):
        return data
    if hashlib.sha256(data[:size]).hexdigest() != proof.get("sha256"):
        return data
    return data[size:]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Read a group daily log for bootstrap.")
    parser.add_argument("path", help="The exact selected UTC-today group daily log path")
    args = parser.parse_args(argv)

    try:
        data = Path(args.path).read_bytes()
    except FileNotFoundError:
        return 0
    except (OSError, ValueError) as exc:
        print(
            f"Cannot read bootstrap daily log {args.path!r}: {exc}. "
            "Check that the selected path is readable.",
            file=sys.stderr,
        )
        return 1

    try:
        receipt_json = sys.stdin.buffer.read()
        sys.stdout.buffer.write(uncovered_bytes(args.path, data, receipt_json))
        sys.stdout.buffer.flush()
    except OSError as exc:
        print(
            f"Cannot transfer bootstrap daily log {args.path!r}: {exc}. "
            "Check the input and output pipes before retrying.",
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
