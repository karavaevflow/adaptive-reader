# Adaptive Reader

**A native reading workspace for macOS.** Read PDF and EPUB offline, keep your place across sessions, and turn passages into source-linked notes, cards, and connections.

[![macOS 15+](https://img.shields.io/badge/macOS-15%2B-111827?logo=apple&logoColor=white)](docs/distribution.md)
[![Swift](https://img.shields.io/badge/Swift-SwiftUI%20%2B%20AppKit-F05138?logo=swift&logoColor=white)](AdaptiveReader.xcodeproj)
[![MIT](https://img.shields.io/badge/license-MIT-2563EB)](LICENSE)
[![CI](https://github.com/karavaevflow/adaptive-reader/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/karavaevflow/adaptive-reader/actions/workflows/ci.yml)

![Adaptive Reader showing a reflowable EPUB with a source-linked highlight](docs/v0.4/v04-Reader-en-1440-light.png)

## Download

> **Current download: [v1.0.0-rc.2](https://github.com/karavaevflow/adaptive-reader/releases/tag/v1.0.0-rc.2).** It fixes repeated PDF page images and two-page navigation. The older rc.1 has that defect and is superseded. This is a validated **prerelease**, not stable v1.0; [remaining release gates](https://github.com/karavaevflow/adaptive-reader/issues/8) are tracked openly.

| Route | What you get |
| --- | --- |
| [Download DMG](https://github.com/karavaevflow/adaptive-reader/releases/download/v1.0.0-rc.2/AdaptiveReader-v1.0.0-rc.2.dmg) · [SHA-256](https://github.com/karavaevflow/adaptive-reader/releases/download/v1.0.0-rc.2/AdaptiveReader-v1.0.0-rc.2.dmg.sha256) | Open the disk image, then copy `AdaptiveReader.app` to Applications. |
| [Download ZIP](https://github.com/karavaevflow/adaptive-reader/releases/download/v1.0.0-rc.2/AdaptiveReader-v1.0.0-rc.2.zip) · [SHA-256](https://github.com/karavaevflow/adaptive-reader/releases/download/v1.0.0-rc.2/AdaptiveReader-v1.0.0-rc.2.sha256) | Expand the archive, then move `AdaptiveReader.app` to Applications. |
| [Build from source](#build-from-source) | Compile the development app locally with full Xcode. |

Use the matching checksum file for the format you choose (`shasum -a 256 -c <checksum-file>` in Terminal). The app requires **macOS 15.0 or later** and supports Apple silicon and Intel. This candidate is **ad-hoc signed, without Developer ID signing or notarization**. Read [installation, Gatekeeper, updates, and backup guidance](docs/distribution.md) before replacing an installed copy. No Homebrew cask or automatic updater is published yet.

## What it does

- **Read locally:** import a managed copy or keep a read-only link to a PDF/EPUB; verify the source checksum on reopen. Search, select, follow links, bookmark, switch PDF palettes, and restore your position.
- **Make room for reading:** Focus, Spotlight, Mini Reader, timed sessions, auto-scroll, scheduled palettes, and an offline Command Center (`⌘K`). A manual gesture stops auto-scroll; closing the reading window stops the session.
- **Study with the source in reach:** EPUB reflow, highlights, notes, editable cards, Recall, Markdown export, and on-device Listen & Read. Notes, citations, and cards use versioned source anchors.
- **Connect books:** local cross-book search, comparison, Canvas relationships, Timeline, and editable reading paths. Split and Bilingual Reading, per-page Vision OCR, and optional private Replay/Insights extend the workspace.
- **Choose AI explicitly:** the PDF Companion can use a configured local Ollama model or a consented HTTPS endpoint. It is off by default, makes no request when opening a book, and cites source passages. No model is bundled. [Data handling](PRIVACY.md) · [integration limits](docs/v0.3.md).

The interface supports English and Russian, System/Light/Dark shell themes, compact layouts, keyboard commands, and macOS accessibility settings. The PDF Color Engine keeps selection and links in PDFKit and returns complex pages to Original when selective recoloring is unsafe. [Design system](docs/adaptive-design-system.md) · [reader architecture](docs/reader-architecture.md) · [Color Engine research](Research/README.md).

<details>
<summary>Useful keyboard commands</summary>

| Shortcut | Action |
| --- | --- |
| `⌘O` / `⇧⌘O` | Import a copy / linked book |
| `⌘F` | Search the current book or library |
| `⌘D` | Toggle a bookmark |
| `⌘K` | Open Command Center |
| `⇧⌘F` / `Esc` | Enter / leave Focus |
| `⌘[` / `⌘]` | Smart Back / Forward |
| `⇧⌘L` | Open Study |
| `⇧⌘J` | Open Knowledge |
| `⇧⌘E` | Open Extended Reading |
| `⇧⌘W` | Close the current book |

</details>

## Build from source

Install full Xcode, select it in **Xcode → Settings → Locations → Command Line Tools**, then clone and build:

```sh
git clone https://github.com/karavaevflow/adaptive-reader.git
cd adaptive-reader
swift test --no-parallel
xcodebuild -project AdaptiveReader.xcodeproj -scheme AdaptiveReader -destination 'platform=macOS' build
```

Open `AdaptiveReader.xcodeproj` and run the shared `AdaptiveReader` scheme for a development app. The command-line test scheme, UI acceptance, and universal Release packaging run in [macOS CI](.github/workflows/ci.yml). `swift run AdaptiveReaderPreview` launches the development executable. [Reproducible candidate packaging](docs/distribution.md) records the release toolchain and checks.

## Project status and documentation

| Area | Evidence |
| --- | --- |
| Foundation, offline PDF, daily reading | [Phase 0](docs/phase-0.md) · [v0.1](docs/v0.1.md) · [v0.2](docs/v0.2.md) |
| AI, EPUB, study, connected knowledge, extended reading | [v0.3](docs/v0.3.md) · [v0.4](docs/v0.4.md) · [v0.5](docs/v0.5.md) · [v0.6](docs/v0.6.md) |
| Current 1.0 candidate | [rc.2 validation](docs/v1.0-rc.2.md) · [stable release gates](docs/release-gates.md) · [changelog](CHANGELOG.md) |
| Safety and contribution | [Privacy](PRIVACY.md) · [Security](SECURITY.md) · [Contributing](CONTRIBUTING.md) · [Licenses](NOTICE.md) |

The [rc.2 CI](https://github.com/karavaevflow/adaptive-reader/actions/runs/45453448848) passed all six jobs. Stable v1.0 remains gated on exact macOS 15.0 runtime, fresh system accessibility review, and downloaded installation/update checks. Real-model evaluation remains deferred. See the linked ledger for what has actually been tested; a prerelease label does not imply those gates passed.

**License:** [MIT](LICENSE). Third-party notices are in [NOTICE.md](NOTICE.md).
