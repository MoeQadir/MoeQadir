"""Compare a local file with a trusted SHA-256 reference."""

import argparse
import hashlib
from pathlib import Path
import re


def file_digest(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for chunk in iter(lambda: source.read(64 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("reference", help="Trusted SHA-256 digest in hexadecimal")
    args = parser.parse_args()
    if not re.fullmatch(r"[0-9a-fA-F]{64}", args.reference):
        parser.error("the reference must contain exactly 64 hexadecimal characters")

    try:
        actual = file_digest(args.file)
    except OSError as error:
        parser.error(str(error))

    matches = actual == args.reference.lower()
    print("MATCH" if matches else "MISMATCH")
    return 0 if matches else 1


if __name__ == "__main__":
    raise SystemExit(main())
