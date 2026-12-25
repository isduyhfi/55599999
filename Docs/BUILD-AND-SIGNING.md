# Build and Signing Notes

1. `project.yml` is the XcodeGen source of truth. Do not commit generated `YoujinMahjongAI.xcodeproj` unless you deliberately choose to maintain it; Codemagic regenerates it on every build.
2. App target: `YoujinMahjongAI`. Extension target: `YoujinBroadcastExtension`. Unit-test scheme: `YoujinMahjongAITests`.
3. The extension is embedded in the app target. Both targets include the same App Group identifier in their entitlements.
4. Simulator validation uses `CODE_SIGNING_ALLOWED=NO`; it does not need Apple provisioning profiles and cannot create an installable signed iPhone IPA.
5. The `ios-development-ipa` workflow asks for two build inputs: the registered main App Bundle ID (`appBundleId`) and registered App Group ID (`appGroupId`). Do not enter `com.example.*`; those are sample identifiers only. The build runs `scripts/configure_ids.py` to set the app ID, the extension ID (`<appBundleId>.broadcast`), and the shared App Group throughout the source project.
6. In Apple Developer, register both App IDs:
   - `<appBundleId>`
   - `<appBundleId>.broadcast`

   Enable the same App Group capability on both App IDs.
7. In Codemagic Team settings → Code signing identities, upload/fetch:
   - an Apple Development certificate with its private key;
   - a Development provisioning profile for `<appBundleId>`;
   - a Development provisioning profile for `<appBundleId>.broadcast`.

   Both profiles must belong to the same Apple Developer team, be valid/current, use the appropriate App ID and Apple Development certificate, and include the shared App Group entitlement.
8. Codemagic's `ios_signing` entry matches the main Bundle ID and discovers associated extension identifiers. `xcode-project use-profiles` applies the profiles to the generated Xcode project before IPA export.
9. If the error says `No profiles for bundle identifier ... and distribution type development`, the requested profile is absent or does not match. Check the exact Bundle ID entered at build start, the profile distribution type, profile expiration, team, certificate and App Group. Recreate and re-upload a profile after changing an App ID capability.
10. A Development IPA can only be installed on devices permitted by its provisioning profile. Do not distribute it as an App Store/TestFlight build.
