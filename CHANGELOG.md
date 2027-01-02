# 📜 Changelog (`CHANGELOG.md`)

<p align="center">
  <a href="README.md">🏠 README</a> ·
  <a href="docs/ARCHITECTURE.md">🏛 Architecture</a> ·
  <a href="docs/ALGORITHM.md">🧮 Algorithms</a> ·
  <a href="docs/API_REFERENCE.md">🔌 API</a> ·
  <a href="docs/CHANGELOG.md">📜 Changelog</a> ·
  <a href="docs/CONTEXT.md">🧭 Context</a> ·
  <a href="docs/CONTRIBUTING.md">🤝 Contributing</a> ·
  <a href="docs/CODE_OF_CONDUCT.md">🌈 Conduct</a> ·
  <a href="docs/SECURITY.md">🔐 Security</a>
</p>

---

<p>
  <img src="https://img.shields.io/badge/📜_Changelog-Keep_a_Changelog_1.1.0-0D9488?style=for-the-badge" alt="Keep a Changelog" />
  <img src="https://img.shields.io/badge/🔢_Versioning-SemVer_2.0.0-0284C7?style=for-the-badge" alt="SemVer" />
</p>

All notable changes to **LayoutLingua** are documented in this file.

---

## [2.0.0] — 2026-10-30

🎉 **Major Milestone Release** — LayoutLingua 2.0 introduces native standalone desktop executables for **3 Operating Systems** (Windows direct `.exe`, macOS dual-architecture `.dmg`, Linux native binary), the **Argos Offline AI Engine**, resilient **Gemini 404 Deprecation Auto-Healing**, and zero-loss layout geometry and formula preservation verified across 276 automated tests. 🚀✨

> 💡 *Note*: Web dev server mode (`npm run dev`) is strictly reserved for local developer testing. End-user distributions are exclusively standalone native desktop applications.

### 🖥️ Native Standalone Desktop Applications (Direct Download — Zero ZIP)
- **🪟 Windows (`LayoutLingua-windows-x86_64.exe`)**: Direct standalone executable file with embedded high-resolution brand icon (`icon.ico`). Double-click to launch the native desktop application immediately with zero extraction, zero terminal commands, and zero Python/Node setup requirements.
- **🍎 macOS Apple Silicon (`LayoutLingua-macos-apple-silicon.dmg`)**: Native Apple Silicon disk image bundling `LayoutLingua.app` compiled for ARM64 (M1/M2/M3/M4 chips) with official `.icns` brand icons and standard `/Applications` drag-and-drop installer.
- **🍎 macOS Intel (`LayoutLingua-macos-intel.dmg`)**: Native Intel Mac disk image bundling `LayoutLingua.app` compiled for x86_64 Intel Macs with official `.icns` brand icons and standard `/Applications` drag-and-drop installer.
- **🐧 Linux (`LayoutLingua-linux-x86_64.AppImage`)**: Standalone, portable AppImage package bundled with official desktop launcher integration and icon branding for any modern Linux distribution. Double-click to run on Ubuntu, Debian, Fedora, and Arch.
- **🎨 Brand Identity & Iconography**: Embedded official multi-resolution icon assets (16x16 to 256x256) into binaries, application window title bars, taskbars, and browser favicons.

### 📦 Argos Offline AI Engine & Privacy
- **100% Offline Translation**: Integrated CTranslate2 and Argos Translate runtime support for complete data confidentiality without sending a single byte to external clouds.
- **Language Pack Manager**: Added `GET /api/argos/status` and `POST /api/argos/install` endpoints enabling one-click download of language pairs directly from the UI (`en↔vi`, `en↔zh`, `en↔ja`, `en↔ko`, `en↔fr`, `en↔de`, `en↔es`).
- **Auto-Installation on Demand**: Automatically downloads and installs required offline model packages when missing during an offline translation run (`auto_install=True`).

### 🧠 Gemini 404 Deprecation Auto-Healing
- **Dynamic Model Alias Resolution**: Maps `auto`, `latest`, and `gemini-auto` to the highest-scoring active Flash model via `_score_gemini_model`.
- **Zero-Downtime Deprecation Recovery**: If Google sunsets an older model in the future, LayoutLingua intercepts HTTP 404 deprecation errors, queries `/v1beta/models`, switches to the newest active Flash model, and retries seamlessly without interrupting the user.
- **Live Model Discovery**: Added `GET /api/models?provider=gemini` with dynamic UI chip selection in `SettingsModal.tsx`.

### 🔌 Universal Multi-Provider Pipeline
- **Zero-Setup Google Translate RPC**: High-speed, zero-cost Google RPC translation out of the box with Android Translate user-agent emulation and smart segment packing.
- **Live Connection Test**: Added `POST /api/test-provider` endpoint with live latency benchmarks and mathematical token invariance verification (`<b0></b0>`).
- **Zero-Dependency Native REST LLM Fallback**: Added standard-library `urllib.request` fallback in `OpenAITranslationProvider` and `GeminiTranslationProvider`, allowing cloud translation without requiring `pip install openai` or external SDKs.
- **Extended Language Support**: Added full support for Chinese Traditional (`zh-TW`), Chinese Simplified (`zh-CN`), Portuguese (`pt`), Italian (`it`), Dutch (`nl`), Polish (`pl`), Turkish (`tr`), Arabic (`ar`), and Thai (`th`).

### 🧮 Two-Pass Selective Prose Erasure & Formula Pinning
- **Selective Vector Preservation**: Only verified natural-language prose spans are redacted from the PDF stream; vector equations, diagrams, table rules, and curly braces remain 100% untouched.
- **Sub-Line Formula Pinning (`vflag`)**: Mathematical fonts (`Symbol`, `MT Extra`, TeX) and sub/superscript geometries ($\Delta y \ge 1.5\text{pt}$) are frozen as `MathObstacle`s with zero hardcoded word lists.
- **Anisotropic Font & Space Fitting**: Binary-search font scaling down to 64% condensation floor, guaranteeing lone words between formulas always fit without dropping lines.
- **Multi-Family Font Suite**: Bundled 21 TrueType font files in `layoutlingua/typesetting/assets/fonts/` (`DejaVuSans`, `DejaVuSerif`, `FreeSans`, `FreeSerif`, `DejaVuSansMono`) with bold/italic variants and CJK fallbacks (`Noto Sans SC/TC/JP/KR`).

### 🩹 PyMuPDF 2.0 Compatibility & Defensive Hardening
- **PyMuPDF 2.0 Layout Gating Bypass**: Resolved `AssertionError: 0 != 1` in `TableGridValidator` by setting `use_layout=False` with safe fallback, ensuring strict physical vector stroke corroboration ($\ge 90\%$ coverage) across PyMuPDF 1.25 through 2.0+.
- **Intra-Word Font Fallback Coalescing**: Solved mid-word font splits in non-Latin scripts, coalescing fragmented spans cleanly into single prose tokens.
- **VNI Spaced Composite Normalization**: Re-ordered VNI decoding replacements so circumflex and breve rules execute before acute/grave, preventing corruption of accented characters.
- **TOC Leader & Vector Pill Protection**: Preserved dot leaders during glossary replacement, prevented false skipping of headings, and added parent-background clearance for borderless code pills.

### 🧪 Automated Quality & Test Coverage
- **276 Automated Tests Passing (100%)**: Validated across all test suites on Ubuntu Linux, macOS, and Windows runners in continuous integration.
- **100% Fluent English Documentation**: Harmonized all documentation files (`docs/*.md`, `README.md`) into fluent English with rich Markdown badges and stickers.

---

## [1.1.0] — 2026-09-05

### 🚀 Added
- **Canonical Semantic Document IR (`pdf2zh/ir.py`)**: 3-stage intermediate representation (`DocumentIR`, `PageIR`, `ParagraphIR`, `TableIR`, `CellIR`, `FormulaIR`) conforming to modern Document AI standards.
- **Layout-Aware Reading Order Engine**: Vertical whitespace gutter detection and topological sorting over DAG spatial graphs, eliminating multi-column text leakage.
- **Structure-Aware Table Engine**: `TableGrid` and `TableCell` models with numerical, measurement, uncertainty (`±`), and currency protection.
- **Session Checkpoint Manager**: Atomic disk checkpointing (`.checkpoint.json`) enabling zero-loss resumption for large documents.
- **Enhanced Formula Recovery**: Heuristic normalization for MT formatting artifacts and automatic closure recovery for swallowed style tags.
- **Adaptive Typesetting Solver**: Multi-variable constraint optimization balancing font scaling, line height, and word spacing with Vietnamese diacritic headroom (`1.8pt`).
- **Global Terminology Memory**: Custom JSON/CSV glossary management with longest-match priority.
- **Bulk Translation Batcher**: Reduced network round-trips by up to 70% with mathematical segment isolation.

---

## [1.0.0] — 2026-09-05

### 🚀 Added
- Initial public release of LayoutLingua.
- Core PDF layout parser and bounding box extraction.
- MuPDF vector rendering pipeline.
- Cross-platform CLI with JSON-RPC stdio IPC.

## [2.0.1] - 2026-11-23

### Bug Fixes and Performance

- bundle the Argos offline runtime (#62) ([a1442c2](https://github.com/ThanhNguyxnOrg/LayoutLingua/commit/a1442c2b0b0805932f2e65b61aba710eeb88d9c6))

## [2.0.2] - 2026-11-23

### Bug Fixes and Performance

- bound and diagnose frozen runtime smoke checks (#66) ([423f3e5](https://github.com/ThanhNguyxnOrg/LayoutLingua/commit/423f3e523978a5081dda765b35f11ba1fcd9eb1d))

### Other changes

- Fix multilingual prose detection, Argos routes, and translation chunking (#68) ([cf30615](https://github.com/ThanhNguyxnOrg/LayoutLingua/commit/cf306152130cdfdfb5ff4ddcae4789489e6635be))

## [2.0.3] - 2026-11-23

### Bug Fixes and Performance

- bundle sentencepiece binaries in Windows builds (#69) ([940c0cc](https://github.com/ThanhNguyxnOrg/LayoutLingua/commit/940c0cc4095bf1423223f2047abe238ae318277e))

## [2.0.4] - 2026-12-12

### Other changes

- chore(deps-dev): bump @types/node from 26.6.6 to 26.6.7 (#71) ([13ffa05](https://github.com/ThanhNguyxnOrg/LayoutLingua/commit/13ffa0503ee94c088bd5e7518062265dd643441e))
- chore(deps): bump lucide-react from 1.75.0 to 1.79.0 (#75) ([d3c5937](https://github.com/ThanhNguyxnOrg/LayoutLingua/commit/d3c593752b06a3b62a627a7707a522170ef30746))
- chore(deps-dev): bump @types/react from 19.3.0 to 19.3.1 (#73) ([0db4e57](https://github.com/ThanhNguyxnOrg/LayoutLingua/commit/0db4e5710fc2aee8538356a7b53c971c4ea1935a))
- chore(deps-dev): bump autoprefixer from 10.6.2 to 10.7.0 (#72) ([21fdf93](https://github.com/ThanhNguyxnOrg/LayoutLingua/commit/21fdf937d7a3adf1db5060767047999147d74235))
- chore(deps): bump @google/genai from 3.6.0 to 3.6.1 (#74) ([248373c](https://github.com/ThanhNguyxnOrg/LayoutLingua/commit/248373cff85252951c3514e2fbf0eebd53d92309))
- Restrict the dev server to localhost and remove filesystem PDF recovery (#76) ([3a12bec](https://github.com/ThanhNguyxnOrg/LayoutLingua/commit/3a12bece36874d9a644af101bf56b7395c0e0cd3))
- Fix scheduled glossary validation and macOS CI capacity ([a6bd51a](https://github.com/ThanhNguyxnOrg/LayoutLingua/commit/a6bd51ada4275648fb51592882ee2501e26f59c9))
- Use an ARM64 macOS runner compatible with ONNX Runtime ([77cd396](https://github.com/ThanhNguyxnOrg/LayoutLingua/commit/77cd396de57a31bdcf1ce667ce4d97b97101edb0))
- chore(deps): bump ws from 8.22.0 to 8.23.1 (#78) ([a3af731](https://github.com/ThanhNguyxnOrg/LayoutLingua/commit/a3af731149eb7e0e71139aba1f374365746d4628))
- chore(deps): bump lucide-react from 1.79.0 to 1.85.0 (#79) ([fbca7db](https://github.com/ThanhNguyxnOrg/LayoutLingua/commit/fbca7dbddc5a75e8949e61d61004b208cd0e4854))
- chore(deps): bump vite from 8.3.8 to 8.4.1 (#81) ([fb8c262](https://github.com/ThanhNguyxnOrg/LayoutLingua/commit/fb8c262c0cfa1b0e9457e7f8b6730bd96ae80df3))
- chore(deps-dev): bump @types/node from 26.6.7 to 26.6.11 (#80) ([e6d7b9c](https://github.com/ThanhNguyxnOrg/LayoutLingua/commit/e6d7b9cc5a4fbd5709cf363453843717a8f30c38))
- chore(deps-dev): bump autoprefixer from 10.7.0 to 10.7.1 (#83) ([18f31ab](https://github.com/ThanhNguyxnOrg/LayoutLingua/commit/18f31ab9c845b8e3dbb0559aa02d3eef8ee5f8fc))
- chore(deps-dev): bump @types/react from 19.3.1 to 19.3.3 (#82) ([26c6f13](https://github.com/ThanhNguyxnOrg/LayoutLingua/commit/26c6f13337de7f0b676f8806a76912fbb4d03876))
- chore(deps): bump lucide-react from 1.85.0 to 1.89.0 (#86) ([e6ba579](https://github.com/ThanhNguyxnOrg/LayoutLingua/commit/e6ba5799754b06085acb2de5745ae09ad6ff166b))
- chore(deps): bump vite from 8.4.1 to 8.4.2 (#85) ([cc16c39](https://github.com/ThanhNguyxnOrg/LayoutLingua/commit/cc16c3906882bc04ce28975fbb62fa65648784e4))
- chore(deps): bump @google/genai from 3.6.1 to 3.8.0 (#87) ([7591ecf](https://github.com/ThanhNguyxnOrg/LayoutLingua/commit/7591ecf59df832b88589a833b4fe707026b7b343))
- chore(deps): bump @vitejs/plugin-react from 6.3.0 to 6.3.1 (#88) ([ec484ea](https://github.com/ThanhNguyxnOrg/LayoutLingua/commit/ec484eaf2fde3390993b69ba635eb35b8e48a862))
- chore(deps): bump motion from 14.14.0 to 15.0.2 (#84) ([ce46fc6](https://github.com/ThanhNguyxnOrg/LayoutLingua/commit/ce46fc61e56d05b21b92fea5dafb76028362c3a6))

## [2.0.5] - 2026-12-26

### Other changes

- chore(deps): bump vite from 8.4.4 to 8.4.5 (#102) ([e7f8e07](https://github.com/ThanhNguyxnOrg/LayoutLingua/commit/e7f8e0713ef358ddc9aa628a2c853d971a388c19))
- chore(deps): bump @google/genai from 3.10.0 to 3.12.0 (#101) ([61c37f3](https://github.com/ThanhNguyxnOrg/LayoutLingua/commit/61c37f37c0b14e8f45e10a796f94690cde6b4809))
- chore(deps): bump lucide-react from 1.92.0 to 1.95.0 (#104) ([2322081](https://github.com/ThanhNguyxnOrg/LayoutLingua/commit/23220816050ce1d813ddc2ef418451561c9b7eda))
- chore(deps-dev): bump typescript from 7.0.2 to 7.1.2 (#103) ([ef8cb39](https://github.com/ThanhNguyxnOrg/LayoutLingua/commit/ef8cb39ad967b9a37eec467f206d2a827998cece))
- chore(deps): bump @vitejs/plugin-react from 6.3.1 to 6.4.0 (#105) ([b3d5213](https://github.com/ThanhNguyxnOrg/LayoutLingua/commit/b3d52131ecee0b3d937c5871f8ec47f37f67f964))

## [2.0.6] - 2027-01-02

### Other changes

- chore(deps-dev): bump tsx from 4.23.16 to 4.23.18 (#108) ([aa66cb2](https://github.com/ThanhNguyxnOrg/LayoutLingua/commit/aa66cb202c80929c72a45733058e5ee221fed8d4))
- chore(deps): bump lucide-react from 1.95.0 to 1.96.0 (#110) ([0dbe566](https://github.com/ThanhNguyxnOrg/LayoutLingua/commit/0dbe5664fd13e51f1f88f494d10e895ffcc30900))
- chore(deps): bump vite from 8.4.5 to 8.4.6 (#109) ([6542e23](https://github.com/ThanhNguyxnOrg/LayoutLingua/commit/6542e232883cab1a2394e94fe9d314af51c76810))
- chore(deps): bump ws from 8.23.1 to 8.23.4 (#111) ([7e9b228](https://github.com/ThanhNguyxnOrg/LayoutLingua/commit/7e9b228691bee6fa20763b5b870ce8610c9acd66))

