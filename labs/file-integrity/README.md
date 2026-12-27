# File integrity lab

This standalone exercise demonstrates how to check a file against a trusted SHA-256 reference. It uses synthetic text and requires only Python 3.9 or later.

## Run the exercise

From the root of a local copy of this repository, run the commands below in a terminal. The first creates a new temporary directory for the sample. The reference is the SHA-256 digest of the three bytes `abc`.

```sh
lab_dir=$(mktemp -d)
printf 'abc' > "$lab_dir/sample.txt"
python3 labs/file-integrity/verify.py "$lab_dir/sample.txt" ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad
```

Expected result: `MATCH`, exit code 0.

Append a byte to the sample and run the same check again.

```sh
printf 'd' >> "$lab_dir/sample.txt"
python3 labs/file-integrity/verify.py "$lab_dir/sample.txt" ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad
```

Expected result: `MISMATCH`, exit code 1. An invalid reference or unreadable file returns exit code 2.

## What the result means

The script reads the file in chunks and leaves it untouched. A match supports an integrity check only when the reference came from a trusted source. A mismatch tells you the bytes differ. It cannot tell you who changed them or why.

[Back to the portfolio](../../README.md)
