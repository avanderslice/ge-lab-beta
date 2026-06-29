"""
GeoEngineers Lab Paperless System — File Integrity Checker
===========================================================
Verifies that all _Tools files match the checksums recorded
at the time of IT approval (June 2026 — v8 corrected merge).

Usage:
    python verify_checksums_2026-06-11.py              # verify all files
    python verify_checksums_2026-06-11.py --update     # generate fresh checksums

No external libraries required — Python standard library only.
Python 3.6+ required.

Contact: Aaron Van Derslice (avanderslice@geoengineers.com)
         Puget Sound Lab | GeoEngineers
"""

import hashlib
import os
import sys


# ── Expected checksums (recorded at IT approval, June 2026 — v8 merge) ───────
# If any file is updated, run: python verify_checksums_2026-06-11.py --update
# Update the values below and in README_2026-06-11.txt, then notify IT.
#
# jszip.min.js and exceljs.min.js are pulled from Teams (not bundled in this
# package). Place the IT-approved copies in this folder, then run --update
# to record their checksums here.

EXPECTED = {
    "GeoEngineers_Lab_Paperless_System_v8_2026-06-16.html": {
        "description": (
            "GeoEngineers Lab Paperless System v8 — main lab tool\n"
            "             Corrected merge (2026-06-16): config.js API key auto-fill\n"
            "             removed, combined MC sections, full Atterberg LL/PL/PI calc,\n"
            "             3-point ASTM validation threshold."
        ),
        "sha256": "fdbc06ddbf97fb23422db833e106f8381990c2f90a120176fa988f46c454d0be",
        "md5":    "c5814dfaff6fba5520657c559ad35305",
        "size":   238268,
    },
    "pdf-lib.annotated.js": {
        "description": (
            "pdf-lib v1.17.1 — MIT licensed PDF generation library\n"
            "             Annotated version; minified source UNMODIFIED from CDN.\n"
            "             CDN: https://cdn.jsdelivr.net/npm/pdf-lib@1.17.1/dist/pdf-lib.min.js"
        ),
        "sha256": "87d14354ee639d8d1e91e6ba63f8e0b2b855cc6e87cb5c579ba0c36660e17173",
        "md5":    "fb92bdaf84b928a398d10bcefe06f743",
        "size":   531645,
    },
    "jszip.min.js": {
        "description": (
            "JSZip v3.10.1 — MIT/GPLv3 licensed ZIP generation library\n"
            "             Extracted from inline HTML in v7 to reduce AV false positives.\n"
            "             CDN: https://cdn.jsdelivr.net/npm/jszip@3.10.1/dist/jszip.min.js\n"
            "             NOTE: Update checksums after IT places approved file in folder."
        ),
        "sha256": None,   # ← IT to fill in after placing approved file
        "md5":    None,   # ← IT to fill in after placing approved file
        "size":   None,   # ← IT to fill in after placing approved file
    },
    "exceljs.min.js": {
        "description": (
            "ExcelJS — MIT licensed Excel read/write library\n"
            "             Replaces xlsx (SheetJS CDN) as of v7 — now bundled locally.\n"
            "             CDN: https://cdn.jsdelivr.net/npm/exceljs/dist/exceljs.min.js\n"
            "             NOTE: Update checksums after IT places approved file in folder."
        ),
        "sha256": None,   # ← IT to fill in after placing approved file
        "md5":    None,   # ← IT to fill in after placing approved file
        "size":   None,   # ← IT to fill in after placing approved file
    },
}


# ── Helpers ───────────────────────────────────────────────────────────────────

def compute_hashes(filepath):
    """Read a file and return its SHA-256, MD5, and byte size."""
    sha256 = hashlib.sha256()
    md5    = hashlib.md5()
    size   = 0
    with open(filepath, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            sha256.update(chunk)
            md5.update(chunk)
            size += len(chunk)
    return sha256.hexdigest(), md5.hexdigest(), size


def check_file(filename, expected):
    """
    Verify a single file against expected checksums.
    Returns True if all checks pass, False if any fail.
    Skips checksum comparison if expected value is None (pending IT approval).
    """
    print(f"\nChecking {filename} ...")
    for line in expected["description"].split("\n"):
        print(f"  {line.strip()}")

    # Check file exists
    if not os.path.isfile(filename):
        print(f"\n  ERROR : File not found in current directory")
        print(f"          Make sure you are running this script from the _Tools folder")
        return False

    actual_sha256, actual_md5, actual_size = compute_hashes(filename)
    all_pass = True

    # SHA-256
    if expected["sha256"] is None:
        print(f"\n  SHA-256 : PENDING — run --update to record approved baseline")
    elif actual_sha256 == expected["sha256"]:
        print(f"\n  SHA-256 : PASS")
    else:
        print(f"\n  SHA-256 : FAIL")
        print(f"    Expected : {expected['sha256']}")
        print(f"    Actual   : {actual_sha256}")
        all_pass = False

    # MD5
    if expected["md5"] is None:
        print(f"  MD5     : PENDING — run --update to record approved baseline")
    elif actual_md5 == expected["md5"]:
        print(f"  MD5     : PASS")
    else:
        print(f"  MD5     : FAIL")
        print(f"    Expected : {expected['md5']}")
        print(f"    Actual   : {actual_md5}")
        all_pass = False

    # File size
    if expected["size"] is None:
        print(f"  Size    : PENDING — run --update to record approved baseline")
    elif actual_size == expected["size"]:
        print(f"  Size    : PASS  ({actual_size:,} bytes)")
    else:
        print(f"  Size    : FAIL")
        print(f"    Expected : {expected['size']:,} bytes")
        print(f"    Actual   : {actual_size:,} bytes")
        all_pass = False

    return all_pass


def generate_checksums():
    """
    Generate fresh checksums for all expected files present in the current directory.
    Use this after updating any file to record new IT-approved baselines.
    """
    print("\nGenerating checksums for files in current directory ...\n")
    any_found = False
    for filename in EXPECTED:
        if not os.path.isfile(filename):
            print(f"  {filename}: NOT FOUND — skipping")
            continue
        any_found = True
        sha256, md5, size = compute_hashes(filename)
        print(f"  File    : {filename}")
        print(f"  SHA-256 : {sha256}")
        print(f"  MD5     : {md5}")
        print(f"  Size    : {size:,} bytes")
        print()
    if not any_found:
        print("  No files found. Make sure you are running from the _Tools folder.")
        return
    print("Next steps:")
    print("  1. Update the EXPECTED dict in this script with the values above")
    print("  2. Update checksums in README_2026-06-11.txt")
    print("  3. Notify IT (Jon Stopchick / Derek Shaw) so they can record the new approval baseline")


# ── Main ──────────────────────────────────────────────────────────────────────

def main():
    if "--update" in sys.argv:
        generate_checksums()
        return

    print("=" * 72)
    print("  GeoEngineers Lab Paperless System — File Integrity Check  (v8)")
    print("  Comparing against IT-approved checksums from June 2026")
    print("=" * 72)

    # Change to script directory so relative paths work
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)

    results   = {}
    pending   = []
    for filename, expected in EXPECTED.items():
        passed = check_file(filename, expected)
        results[filename] = passed
        if expected["sha256"] is None:
            pending.append(filename)

    print("\n" + "=" * 72)
    failures = [f for f, ok in results.items() if not ok and f not in pending]
    all_passed = len(failures) == 0

    if all_passed and not pending:
        print("  RESULT: All checks passed. Files are unmodified.")
        print("  Safe to use on lab machines.")
    elif all_passed and pending:
        print("  RESULT: Known files verified. Awaiting IT baseline for:")
        for f in pending:
            print(f"    - {f}")
        print()
        print("  Once IT places approved copies, run --update to record baselines.")
    else:
        print("  RESULT: ONE OR MORE CHECKS FAILED.")
        print()
        print("  Files that failed:")
        for f in failures:
            print(f"    - {f}")
        print()
        print("  Do not use the tool until the files have been re-verified")
        print("  with Lab Management and IT.")
        print()
        print("  Contact: Aaron Van Derslice  avanderslice@geoengineers.com")
        print("           Jon Stopchick       jstopchick@geoengineers.com")

    print("=" * 72)
    sys.exit(0 if all_passed else 1)


if __name__ == "__main__":
    main()
