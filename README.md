<div align="center">

<img src="docs/branding/app-icon.svg" width="112" alt="Adaptive Reader app icon">

# Adaptive Reader

**A reading and knowledge workspace for macOS.**

Read PDFs and EPUBs, capture what matters, and connect ideas across your books — in one native, offline-first app.

[![Download for macOS](https://img.shields.io/badge/Download_for_macOS-24272D?style=for-the-badge&logo=apple&logoColor=white)](https://github.com/karavaevflow/adaptive-reader/releases/tag/preview)

<sub>macOS 15+ · Apple silicon & Intel · Free and open source · Preview release</sub>

[Features](#features) · [Installation](#installation) · [Development](#development)

</div>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/v0.4/v04-Reader-en-1440-dark.png">
  <img alt="Adaptive Reader — EPUB reading workspace with a source-linked highlight" src="docs/v0.4/v04-Reader-en-1440-light.png" width="100%">
</picture>

## Features

<table>
  <tr>
    <td width="50%" valign="top">
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="docs/screenshots/Library-en-1440-dark.png">
        <img src="docs/screenshots/Library-en-1440-light.png" alt="Book library" width="100%">
      </picture>
      <h3>Your personal library</h3>
      Organize PDFs and EPUBs, search your books, and pick up exactly where you left off.
    </td>
    <td width="50%" valign="top">
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="docs/v0.4/v04-Notes-en-1440-dark.png">
        <img src="docs/v0.4/v04-Notes-en-1440-light.png" alt="Source-linked notes" width="100%">
      </picture>
      <h3>Active reading</h3>
      Highlight passages, write notes, create study cards, and revisit what you've learned. Every note stays connected to its source.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="docs/v0.5/v05-Canvas-en-1440-dark.png">
        <img src="docs/v0.5/v05-Canvas-en-1440-light.png" alt="Visual knowledge canvas" width="100%">
      </picture>
      <h3>Connected knowledge</h3>
      Find ideas across books, compare passages, and map relationships on a visual canvas.
    </td>
    <td width="50%" valign="top">
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="docs/v0.6/v06-Split-en-1440-dark.png">
        <img src="docs/v0.6/v06-Split-en-1440-light.png" alt="Split reading workspace" width="100%">
      </picture>
      <h3>Designed for focus</h3>
      Customize reading palettes, use focus modes, read side by side, or listen with on-device text-to-speech.
    </td>
  </tr>
</table>

### Private by design

Your library and study tools work offline. Optional AI assistance for PDFs is disabled by default and can use a local Ollama model or an explicitly configured HTTPS endpoint. AI answers reference source passages.

Also includes OCR, bilingual reading, Markdown export, reading sessions, and English and Russian interfaces.

## Installation

[**Download Adaptive Reader (.dmg)**](https://github.com/karavaevflow/adaptive-reader/releases/download/preview/Adaptive%20Reader.dmg) · [Release notes and SHA-256](https://github.com/karavaevflow/adaptive-reader/releases/tag/preview)

Requires macOS 15 or later. Open the disk image, drag **Adaptive Reader** onto **Applications**, eject the image, then launch it from Applications.

> **Preview release:** the current build is ad-hoc signed and not notarized. macOS may require an explicit first-open approval. Read the [installation and update guide](docs/distribution.md); [remaining release checks](https://github.com/karavaevflow/adaptive-reader/issues/8) are tracked openly.

## Development

Native Swift, SwiftUI, AppKit and PDFKit.

<details>
<summary>Build from source</summary>

Install full Xcode and select it in Xcode → Settings → Locations → Command Line Tools.

```sh
git clone https://github.com/karavaevflow/adaptive-reader.git
cd adaptive-reader
swift test --no-parallel
xcodebuild -project AdaptiveReader.xcodeproj -scheme AdaptiveReader -destination 'platform=macOS' build
```

Open `AdaptiveReader.xcodeproj` and run the AdaptiveReader scheme.

</details>

[Architecture](docs/reader-architecture.md) · [Design system](docs/adaptive-design-system.md) · [Changelog](CHANGELOG.md) · [Release status](docs/release-gates.md) · [Contributing](CONTRIBUTING.md)

---

<div align="center">

[MIT License](LICENSE) · [Privacy](PRIVACY.md) · [Security](SECURITY.md) · [Third-party notices](NOTICE.md)

</div>
