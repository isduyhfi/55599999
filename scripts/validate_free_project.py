#!/usr/bin/env python3
"""Static checks for the free personal-signing variant."""
from pathlib import Path
import re, sys
root=Path(__file__).resolve().parents[1]
spec=(root/'project.yml').read_text(encoding='utf-8')
assert 'YoujinBroadcastExtension' not in spec, 'Free build must not compile the ReplayKit extension'
assert re.search(r'^\s+- path: Shared\s*$', spec, re.M) is None, 'Free build must not compile App Group shared container code'
assert 'CODE_SIGN_ENTITLEMENTS' not in spec, 'Free build must not attach App Group entitlements'
app=(root/'App/DashboardView.swift').read_text(encoding='utf-8')
assert 'BroadcastControl()' not in app and 'SharedFrameStore' not in app
assert '免费个人签名测试版' in app
assert re.search(r'PRODUCT_BUNDLE_IDENTIFIER:\s*[A-Za-z0-9.-]+', spec)
for required in ['App/Info.plist','App/YoujinMahjongAIApp.swift','App/DashboardView.swift','scripts/configure_free_bundle_id.py']:
    assert (root/required).exists(), f'Missing {required}'
print('Free-signing project preflight OK: main app only; no ReplayKit extension or App Group entitlement.')
