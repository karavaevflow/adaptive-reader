# Distribution, installation and updates

## Current download

Download the current [Adaptive Reader DMG](https://github.com/karavaevflow/adaptive-reader/releases/download/preview/Adaptive%20Reader.dmg). It contains one application and an Applications shortcut. Open the image, drag **Adaptive Reader** onto **Applications**, eject the image, then launch the app from Applications. The release page contains its SHA-256 checksum. GitHub's automatic “Source code” links are source archives, not installers.

To verify a downloaded image, compare the result of this command to the checksum in the release notes:

```sh
shasum -a 256 'Adaptive Reader.dmg'
```

Quit any older Adaptive Reader before replacing it; keep the library and a separate backup.

## Current signing status

Candidate builds are universal (Apple silicon and Intel), target macOS 15.0+, use the stable `com.karavaevflow.AdaptiveReader` identity, and have a local ad-hoc signature. **They are not Developer ID signed or notarized.** A passing local codesign check is not an Apple trust/notarization assessment. Exact tested OS versions and open stable gates are in [current candidate acceptance](v1.0-rc.2.md).

Download only the intended repository release. The public installer is a read-only DMG built from a verified universal ZIP. The ZIP, metadata and checksums remain CI artifacts for release verification; they are not extra files in the installer. Compare the SHA-256 digest before opening the download. Move `Adaptive Reader.app` to Applications.

The DMG is a convenience wrapper, not a separate build or Apple notarization. A Homebrew cask and automatic updater are not published; use the DMG or build from source. Never run an install script from an unverified download.

macOS may block a direct-download candidate. Review the source/signing status and Apple's [Safely open apps on your Mac](https://support.apple.com/en-us/102445) instructions. If you knowingly trust that specific build, macOS may offer a per-app **Open Anyway** approval under System Settings → Privacy & Security. The project does not disable Gatekeeper, remove quarantine metadata, or provide a protection-bypass command. Do not proceed with an app macOS identifies as malicious or damaged; verify the archive and report the error instead.

A fresh CI account tests extraction, the unquarantined production app, native import and offline reading. It does not simulate a browser download or claim Gatekeeper will approve the build automatically.

## Update and preserve data

Quit Adaptive before replacing its app bundle. Keep the same application identity and retain the library. Managed sources and user records normally live at:

```text
~/Library/Containers/com.karavaevflow.AdaptiveReader/Data/Library/Application Support/AdaptiveReader
```

Preferences/window state also live in the application's sandbox preferences. API secrets are in Keychain, outside library JSON. Linked books remain in their selected external locations and may need reauthorization after moving to another Mac.

Before a candidate update, copy the library and preferences to a separate backup while the app is closed; also back up linked originals. Keep that backup until you have checked sources, positions, notes and links in the new app. Never replace your only copy with an unvalidated archive. Reinstalling or replacing the app does not require deleting its library. Downgrading across a future schema is not promised; unfamiliar records produce explicit errors rather than a silent reset.

The frozen v0.6 corpus tests both formats and all reader-owned record domains. It contains artificial records, never a contributor's private library. See [fixture provenance](../Research/Upgrade/v0.6/README.md).

## Reproduce a candidate

From a clean committed checkout with full Xcode selected:

```sh
swift test --no-parallel
xcodebuild -project AdaptiveReader.xcodeproj -scheme AdaptiveReader -configuration Release -destination 'generic/platform=macOS' -derivedDataPath /private/tmp/AdaptiveCandidate ONLY_ACTIVE_ARCH=NO 'ARCHS=arm64 x86_64' build
python3 scripts/package-release.py /private/tmp/AdaptiveCandidate/Build/Products/Release/AdaptiveReader.app --version v1.0.0-rc.2 --source "$(git rev-parse HEAD)" --acceptance docs/v1.0-rc.2.md --output /private/tmp/AdaptiveReader-v1.0.0-rc.2.zip
python3 -m venv /private/tmp/AdaptiveDMGVenv
/private/tmp/AdaptiveDMGVenv/bin/pip install -r scripts/requirements-dmg.txt
PATH="/private/tmp/AdaptiveDMGVenv/bin:$PATH" python3 scripts/package-dmg.py /private/tmp/AdaptiveReader-v1.0.0-rc.2.zip --output '/private/tmp/Adaptive Reader.dmg'
```

The packager refuses an existing output/checksum, dirty or untracked production source, wrong app identity/version/minimum OS, missing licenses, a non-universal executable, an output without the sandbox or with debugger entitlements. It verifies the extracted app signature and emits BUILD.json plus a SHA-256 sidecar. This verifies the build/package chain; it does not promise byte-identical compiler outputs on different Xcode versions.

The original icon is generated by `swift scripts/make-app-icon.swift /new/path/Adaptive.iconset`, then `iconutil -c icns /new/path/Adaptive.iconset -o Sources/AdaptiveReader/Resources/AppIcon.icns`. It uses original vector artwork and no external logo/font assets.

## Publication gates

A candidate may be marked as a GitHub prerelease with its open gates disclosed. A stable `v1.0.0` release requires the release ledger to be complete, green pinned-source CI, reviewed references, performance regression analysis, offline installation/update checks, licenses, checksum and accurate signing status. The binary source must match its pinned CI source. A tag may add later documentation-only evidence when its production tree is unchanged; BUILD.json records the compiled source and documentation commit separately. Never silently turn an RC into a stable tag.

A Developer ID Application identity with its private key and an authorized notarization profile would be needed for a Developer ID/notarized distribution. No such identity is installed now. Credentials are supplied through an owner's existing signing environment; they are never committed, printed or requested in chat. The current packager intentionally produces an ad-hoc build and does not make an untested notarization claim.

## Native library backups

Use File → Back up library (also More/Command Center) and select a new private ZIP filename. Existing archives are not replaced. The archive contains managed books, positions, notes, study, Knowledge, translations and optional history/metrics. It omits external originals, caches and global AI/appearance settings. Keep linked originals separately.

File → Restore library backup is available only when the library has no books or reader records. The app validates the manifest, canonical paths, CRC/SHA-256, limits and typed record versions before committing. Current local AI/appearance settings remain unchanged. History and tracking choices from the selected archive are restored. The old folder remains under an AdaptiveReader-BeforeRestore name and can be revealed from the result dialog. No current records are overwritten or silently merged.

To restore while retaining an existing library, first quit and move the current library folder to a separate safe backup location; then launch into an empty library and select Restore. Do not delete the existing copy. Backups and retained recovery folders are separate copies and are not removed by clearing the current app history/cache. Current archive limits are 8 GiB of uncompressed content, 2 GiB per managed asset, 48 MiB per metadata file and 100,000 payload files; unknown future records are not silently reset.
