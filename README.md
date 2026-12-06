<h1 align="center">Adaptive Reader</h1>

<p align="center"><strong>Read deeply. Remember more. Connect ideas.</strong></p>

<p align="center">
A native macOS workspace for reading PDFs and EPUBs, taking source-linked notes, and building your personal knowledge library.
</p>

<p align="center">
  <a href="https://github.com/karavaevflow/adaptive-reader/releases"><strong>Download for macOS</strong></a> ·
  <a href="#features">Features</a> ·
  <a href="#development">Development</a>
</p>

<p align="center">macOS 15+ · Apple silicon & Intel · Open source</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/v0.4/v04-Reader-en-1440-dark.png">
  <img alt="Adaptive Reader EPUB reading workspace" src="docs/v0.4/v04-Reader-en-1440-light.png" width="100%">
</picture>

## Features

- **Read your way** — PDF and EPUB, customizable palettes, focus modes, auto-scroll and automatic reading position recovery.
- **Turn reading into knowledge** — highlights, source-linked notes, study cards, recall sessions and Markdown export.
- **Connect ideas across books** — cross-book search, visual knowledge canvas, comparisons and reading paths.
- **Go beyond the page** — split and bilingual reading, OCR, on-device text-to-speech and optional AI assistance for PDFs.
- **Keep control of your data** — read and study offline; AI is disabled by default and supports local Ollama or an explicitly configured HTTPS endpoint.

<table>
  <tr>
    <td width="50%"><img src="docs/screenshots/Library-en-1440-light.png" alt="Personal library"><br><sub><strong>Library</strong> — your books in one place.</sub></td>
    <td width="50%"><img src="docs/v0.4/v04-Notes-en-1440-light.png" alt="Source-linked notes"><br><sub><strong>Study</strong> — capture and revisit ideas.</sub></td>
  </tr>
  <tr>
    <td width="50%"><img src="docs/v0.5/v05-Canvas-en-1440-light.png" alt="Knowledge canvas"><br><sub><strong>Knowledge</strong> — connect ideas across books.</sub></td>
    <td width="50%"><img src="docs/v0.3/screenshots/v03-Companion-en-1440-light.png" alt="Optional PDF AI companion"><br><sub><strong>AI Companion</strong> — explore passages with source references.</sub></td>
  </tr>
</table>

## Get the app

[**Download DMG**](https://github.com/karavaevflow/adaptive-reader/releases/download/v1.0.0-rc.2/AdaptiveReader-v1.0.0-rc.2.dmg) · [All releases & checksums](https://github.com/karavaevflow/adaptive-reader/releases)

Open the disk image and move AdaptiveReader to Applications. Available in English and Russian.

The current build is a prerelease, ad-hoc signed and not notarized. See the [installation guide](docs/distribution.md) before installing or updating.

## Development

Built with Swift, SwiftUI, AppKit and PDFKit. Requires full Xcode.

<details>
<summary>Build from source</summary>

```sh
git clone https://github.com/karavaevflow/adaptive-reader.git
cd adaptive-reader
swift test --no-parallel
xcodebuild -project AdaptiveReader.xcodeproj -scheme AdaptiveReader -destination 'platform=macOS' build
```

Open `AdaptiveReader.xcodeproj` and run the AdaptiveReader scheme.

</details>

[Architecture](docs/reader-architecture.md) · [Changelog](CHANGELOG.md) · [Release status](docs/release-gates.md) · [Contributing](CONTRIBUTING.md) · [CI](.github/workflows/ci.yml)

---

[Privacy](PRIVACY.md) · [Security](SECURITY.md) · [MIT License](LICENSE) · [Third-party notices](NOTICE.md)
