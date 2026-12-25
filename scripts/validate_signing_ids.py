#!/usr/bin/env python3
"""Validate the user-supplied Apple identifiers after configure_ids.py has run."""
import re
import sys
from pathlib import Path

if len(sys.argv) != 3:
    raise SystemExit("Usage: validate_signing_ids.py <APP_BUNDLE_ID> <APP_GROUP_ID>")

app_id, group_id = sys.argv[1:]
pattern = re.compile(r"^[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+$")
if not pattern.fullmatch(app_id):
    raise SystemExit(f"ERROR: invalid APP_BUNDLE_ID: {app_id!r}")
if not pattern.fullmatch(group_id) or not group_id.startswith("group."):
    raise SystemExit(f"ERROR: invalid APP_GROUP_ID: {group_id!r}")
if app_id.startswith("com.example.") or group_id.startswith("group.com.example."):
    raise SystemExit(
        "ERROR: com.example.* is a sample identifier, not a usable signing identity. "
        "Enter IDs registered in your Apple Developer account when starting this workflow."
    )

root = Path(__file__).resolve().parents[1]
checks = {
    "project.yml": [
        f"PRODUCT_BUNDLE_IDENTIFIER: {app_id}",
        f"PRODUCT_BUNDLE_IDENTIFIER: {app_id}.broadcast",
        f"APP_GROUP_IDENTIFIER: {group_id}",
    ],
    "App/YoujinMahjongAI.entitlements": [group_id],
    "BroadcastExtension/YoujinBroadcastExtension.entitlements": [group_id],
    "Shared/AppGroupConfig.swift": [group_id],
    "App/BroadcastControl.swift": [f'"{app_id}.broadcast"'],
}
errors = []
for relative, required in checks.items():
    path = root / relative
    if not path.is_file():
        errors.append(f"missing file: {relative}")
        continue
    content = path.read_text(encoding="utf-8")
    for token in required:
        if token not in content:
            errors.append(f"{relative} does not contain expected value: {token}")

if errors:
    raise SystemExit("Signing configuration mismatch:\n" + "\n".join(f" - {e}" for e in errors))

print("Apple signing IDs are consistent:")
print(f"  App: {app_id}")
print(f"  Extension: {app_id}.broadcast")
print(f"  App Group: {group_id}")
print("Codemagic must also contain matching Apple Development profiles for the app and extension.")
