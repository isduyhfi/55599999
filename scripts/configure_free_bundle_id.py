#!/usr/bin/env python3
"""Set the app bundle ID for the free personal-signing build."""
import re, sys
from pathlib import Path
if len(sys.argv) != 2:
    raise SystemExit("Usage: configure_free_bundle_id.py <APP_BUNDLE_ID>")
app_id = sys.argv[1]
if not re.fullmatch(r"[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+", app_id):
    raise SystemExit("APP_BUNDLE_ID must be a reverse-DNS identifier, e.g. com.yourname.youjinmahjongai")
root = Path(__file__).resolve().parents[1]
p = root / "project.yml"
s = p.read_text(encoding="utf-8")
s, count = re.subn(r"(PRODUCT_BUNDLE_IDENTIFIER:\s*)[^\s#]+", lambda m: m.group(1) + app_id, s, count=1)
if count != 1:
    raise SystemExit("Could not find app PRODUCT_BUNDLE_IDENTIFIER in project.yml")
p.write_text(s, encoding="utf-8")
print(f"Free-signing app bundle ID configured: {app_id}")
