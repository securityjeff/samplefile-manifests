#!/usr/bin/env python3
"""Download sample files from SampleFile.com for use in tests and CI."""
import hashlib
import sys
from pathlib import Path

import requests

BASE = "https://samplefile.com/samples/api"


def random_file(format: str = None, category: str = None, use_case: str = None) -> dict:
    """Fetch metadata for a random sample file."""
    params = {k: v for k, v in {"format": format, "category": category, "use_case": use_case}.items() if v}
    return requests.get(f"{BASE}/random", params=params, timeout=10).json()


def download(meta: dict, dest: Path = None) -> Path:
    """Download a file described by a metadata record and verify its SHA256."""
    dest = dest or Path(meta["name"])
    resp = requests.get(meta["download_url"], timeout=30)
    resp.raise_for_status()
    actual = hashlib.sha256(resp.content).hexdigest()
    if actual != meta["sha256"]:
        raise ValueError(f"SHA256 mismatch for {meta['name']}: expected {meta['sha256']}, got {actual}")
    dest.write_bytes(resp.content)
    return dest


def list_files(format: str = None, category: str = None, use_case: str = None,
               min_size_mb: float = None, max_size_mb: float = None, limit: int = 100) -> list:
    """Return a filtered list of file metadata records."""
    params = {k: v for k, v in {
        "format": format, "category": category, "use_case": use_case,
        "min_size_mb": min_size_mb, "max_size_mb": max_size_mb, "limit": limit,
    }.items() if v is not None}
    return requests.get(f"{BASE}/files", params=params, timeout=10).json()["files"]


if __name__ == "__main__":
    fmt = sys.argv[1] if len(sys.argv) > 1 else "pdf"
    print(f"Fetching random {fmt.upper()} file...")
    meta = random_file(format=fmt)
    print(f"  name:     {meta['name']}")
    print(f"  size:     {meta['size_human']}")
    print(f"  mime:     {meta['mime_type']}")
    print(f"  sha256:   {meta['sha256']}")
    path = download(meta)
    print(f"  saved to: {path}")
    print("  ✓ SHA256 verified")
