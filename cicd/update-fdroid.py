#!/usr/bin/env python3
"""Fetch the recommended official F-Droid APK and commit-ready metadata."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tempfile
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
APP = "org.fdroid.fdroid"
APK = ROOT / "common/proprietary/product/app/FDroid/FDroid.apk"
META = ROOT / "cicd/fdroid-release.json"
SIGNER = "43238d512c1e5eb2d6569f4a3afbf5523418b82e0a3ed1552770abb9a9c9ccab"

def get(url):
    with urllib.request.urlopen(url, timeout=120) as response:
        return response.read()

def verify(path):
    certs = subprocess.check_output(
        ["apksigner", "verify", "--print-certs", str(path)], text=True
    )
    signers = re.findall(r"^(?:Signer #\d+|V\d+(?:\.\d+)? Signer(?: #\d+)?:) certificate SHA-256 digest:\s*([0-9a-fA-F:]+)[ \t]*$", certs, re.M)
    if not signers or {s.replace(":", "").lower() for s in signers} != {SIGNER}:
        raise ValueError(f"Unexpected F-Droid APK signer; apksigner output:\n{certs}")
    badging = subprocess.check_output(["aapt2", "dump", "badging", str(path)], text=True)
    match = re.search(r"^package: name='([^']+)' versionCode='(\d+)' versionName='([^']*)'", badging, re.M)
    if not match or match[1] != APP:
        raise ValueError("Unexpected APK package")
    return int(match[2]), match[3]

def release_metadata(path, version, name):
    return {
        "package": APP,
        "versionCode": version,
        "versionName": name,
        "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "signerSha256": SIGNER,
        "source": f"https://f-droid.org/repo/{APP}_{version}.apk",
    }

def check_metadata():
    version, name = verify(APK)
    expected = release_metadata(APK, version, name)
    try:
        actual = json.loads(META.read_text())
    except (OSError, ValueError) as exc:
        raise ValueError(f"Cannot read F-Droid release metadata: {exc}") from exc
    if not isinstance(actual, dict):
        raise ValueError("F-Droid release metadata must be a JSON object")
    mismatches = [
        f"{key}: recorded={actual.get(key)!r}, expected={value!r}"
        for key, value in expected.items()
        if type(actual.get(key)) is not type(value) or actual.get(key) != value
    ]
    if mismatches:
        raise ValueError("F-Droid release metadata mismatch:\n" + "\n".join(mismatches))
    print(f"Verified bundled F-Droid {name} ({version}) and release metadata")
    return version

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Verify committed APK and metadata without network access")
    args = parser.parse_args()
    if args.check:
        check_metadata()
        return
    current = check_metadata() if APK.exists() else None
    release = json.loads(get("https://f-droid.org/api/v1/packages/" + APP))
    version = int(release["suggestedVersionCode"])
    if version <= 0 or not any(int(p["versionCode"]) == version for p in release["packages"]):
        raise ValueError("Invalid recommended release")
    if current is not None and current >= version:
        print(f"Already at {current}; recommended {version}; no downgrade")
        return
    url = f"https://f-droid.org/repo/{APP}_{version}.apk"
    print(f"Downloading official recommended version {version}: {url}", flush=True)
    APK.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=APK.parent) as tmp:
        path = Path(tmp) / "FDroid.apk"
        data = get(url)
        path.write_bytes(data)
        actual, name = verify(path)
        if actual != version:
            raise ValueError("Version code mismatch")
        if len(data) >= 99 * 1024 * 1024:
            raise ValueError("APK exceeds repository single-file limit")
        path.replace(APK)
    META.write_text(json.dumps(release_metadata(APK, actual, name), indent=2) + "\n")
    check_metadata()

if __name__ == "__main__":
    main()
