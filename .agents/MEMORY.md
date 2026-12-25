# Project Memory (`claude-mem`)

Persistent cross-session observation index for **Humayoun Kobir Portfolio & Software HQ**.

## Architecture & Key Files
- **Pages**: `index.html` (Portfolio), `files.html` (Software HQ Explorer), `404.html` (Fallback).
- **Styles**: `style.css` (Core + Portfolio + Mobile Drawer), `files.css` (Software HQ Explorer).
- **Scripts**: `script.js` (Navigation, Glider, Theme/Lang, Scroll Lock, Perf HUD), `files.js` (Explorer Grid, Search, Detail View, Lightbox), `sw.js` (Offline PWA Service Worker).
- **Hosting & Security**: `vercel.json` (`cleanUrls: true`, security headers: `nosniff`, `SAMEORIGIN`, `Referrer-Policy`, `Permissions-Policy`, `HSTS`, `COOP`).
- **Active Cache Version**: `v=66` (synchronized across `index.html`, `files.html`, `404.html`, and `sw.js`).

## Design Tokens & Layout Decisions
- **Light Theme**: Teal gradient (`#165844` -> `#2a9d8f`), `--accent-ink: #ffffff`.
- **Dark Theme**: Amber/Gold gradient (`#ff7a00` -> `#ffba00`), `--accent-ink: #000000`.
- **Mobile Navigation (`<= 1024px`)**:
  - Fixed header (`66px`), `.nav-wrap` locked to `border-radius: 28px` across open/close states.
  - Hamburger morphs smoothly (`0.44s` open / `0.46s` close) synchronized with drawer expand/collapse.
  - Drawer contact icons (`.nav-expand-contacts .method-icon`) use `--vibrant-gradient` fill + `--accent-ink` glyph.
- **Mobile Sections (`#skills`, `#projects`, `#contact`)**:
  - `scroll-margin-top: 70px`, `padding-top: 1.25rem`, left-aligned `.section-title` and `::after` bar.
  - `#contact` uses `min-height: calc(100dvh - 66px)` so it scrolls cleanly under the navbar.
  - `.service-icon` matches `.project-visual-icon` (`2.4rem × 2.4rem`, `0.75rem` radius, left-aligned).

## Installed Workspace Skills (`.agents/skills/`)
1. `superpowers` (`obra/superpowers`) — Engineering discipline, TDD, systematic debugging, verification-before-completion.
2. `frontend-design` (`anthropics/claude-plugins-official`) — Intentional typography, palette, layout, and anti-cliché UI polish.
3. `code-review` (`anthropics/claude-plugins-official`) — High-signal diff review for bugs, regressions, and rule compliance.
4. `security-guidance` (`anthropics/claude-plugins-official`) — Automated `patterns.py` scanner (`scripts/scan_security.py`) + web security checklist.
5. `claude-mem` (`thedotmack/claude-mem`) — Cross-session memory index and 3-step lookup workflow.
6. `gstack` (`garrytan/gstack`) — Sprint lifecycle (`/office-hours`, `/plan-*-review`, `/review`, `/qa`, `/ship`).

## Session Observations
- **2026-12-25 (`v=48`) [audit/security]**: Integrated all 6 skills into `.agents/skills/`. Ran `scan_security.py` (all `innerHTML` sinks in `files.js` verified escaped via `escapeHtml()`/`escapeJsString()`), ran Playwright GStack `/qa` across desktop (`1440x900`) and mobile (`390x844`) for `/`, `/files.html`, `/404.html` (0 overflow, 0 missing alts, 0 console/page errors, 0 4xx), and hardened `vercel.json` with `Strict-Transport-Security` and `Cross-Origin-Opener-Policy`.
- **2026-12-25 (`v=49`) [refactor/a11y/security]**: Expanded mobile tap hit-areas to `44x44px` via `::before` (`inset: -6px`) on `.hamburger-btn`, `.copy-btn`, and `.photo-viewer-btn` with zero visual change; scoped `user-select: none` to interactive controls only; replaced all inline `onclick` attributes in `index.html`, `files.html`, `script.js`, and `files.js` with delegated event listeners; verified all flows in Playwright QA.
- **2026-12-25 (`v=50`) [fix/typography]**: Fixed Bengali (`Hind Siliguri`) ascender/descender clipping on `background-clip: text` elements (`.section-title`, `#typing`, `.tag`, hero & card headings) under `html[data-lang="bn"]` using `line-height: 1.55` + compensating negative margins so section spacing and card positions remain unchanged.
- **2026-12-25 (`v=55`) [feat/ui]**: Downloaded 26 real official software/company logos (`.webp` / `.svg`) from their official websites and open-source icon repositories into `assets/app-icons/` (`Everything.ico`, `win-rar.com`, `glarysoft.com`, `cpu-z.svg`, `hwinfo.com`, `diskanalyzer.com` WizTree, `bcuninstaller.com`, `qbittorrent.svg`, `microsoft.svg`, `adobe.svg`, `google-photos.svg`, `foxit.com`, `fontlab.com`, `revouninstaller.com`, `oo-software.com`, `crystalmark.info`, `easeus.com`, `hitmanpro.com`, `monitortests.com` CRU, `coderbag.com` QuickCPU, `xbox.svg` DirectX, `windows10.svg`, `windows11.svg`) and wired via `SHQ_ASSET_ICONS` in `files.js`. Verified 44/44 loaded cleanly in Dark & Light themes.
- **2026-12-25 (`v=56`) [fix/software-hq]**: Replaced 7 inaccurate/low-contrast favicons (`cdm`, `easeus-recovery`, `easeus-partition`, `throttlestop-quickcpu`, `ooshutup10`, `revo`, `win11-debloat-search`) with dedicated theme-harmonized brand SVGs in `SHQ_ICONS` while retaining 19 verified official logos in `assets/app-icons/`. Removed `decoding="async"` from `getSoftwareIconHtml()` in `files.js` and verified all 44/44 icons (`19` official logos + `25` SVGs) including scrolled `Creative & Design` cards (`adobe-suite`, `fontlab`, `foxit-pdf`) in Dark & Light themes.
- **2026-12-25 (`v=57`) [feat/software-hq]**: Downloaded and installed 12 real official software icons in `assets/app-icons/` (`autoruns.webp`, `avro.webp` with official gradient logo, `cdm.webp`, `directx.webp`, `easeus-partition.webp`, `easeus-recovery.webp`, `hitmanpro.webp`, `pic-recovery.webp` TestDisk/PhotoRec, `process-explorer.webp`, `process-monitor.webp`, `revo.webp`, `throttlestop-quickcpu.webp` — 29 official files total) with transparent backgrounds, updated `cursor` ("Win11 Rounded Cursor") to the exact tailless rounded pointer from the W11 Cursors Concept screenshot, and visually verified all 44 cards in Playwright.
- **2026-12-25 (`v=58`) [fix/software-hq]**: Regenerated 9 high-res icons via Nano Banana (`directx`, `hitmanpro`, `process-explorer`, `process-monitor`, `autoruns`, `cdm`, `pic-recovery`, `ooshutup10`, `throttlestop-quickcpu`) and cleanly alpha-matted/downsampled (1024->128px) to eliminate all jagged edges and halos; added official `goodbyedpi.webp` (`ValdikSS/GoodbyeDPI/src/icon.ico`) for 31 official files total; updated `godmode-creator` SVG to match the blue pie-chart/toggles/slider control panel icon; and made `cursor` theme-aware (`--shq-cursor-fill`/`--shq-cursor-stroke` in `files.css`) for Light (white/black) and Dark (black/white) modes. Verified all 44 cards in Dark and Light themes via Playwright.
- **2026-12-25 (`v=59`) [feat/software-hq]**: Restored exact original `hitmanpro.webp` geometry with smooth alpha-matting, updated `process-monitor.webp` to angled 3D silver gear, replaced `cdi.webp` with the exact CrystalDiskInfo HDD+magnifier icon, upgraded `easeus-recovery.svg` and `easeus-partition.svg` to crisp vector SVGs, trimmed `hwinfo.webp` outer white fringe, made `cursor` solid black in Light mode and solid white in Dark mode, and added **RustyFiles** (`https://rustyfiles.com/`, `https://github.com/gelenmedya/rustyfiles`) with official `rustyfiles.svg` to `utilities` (45 total tools). Verified all 45 cards in Light & Dark themes via Playwright.
- **2026-12-25 (`v=60`) [fix/software-hq]**: Replaced `cdm.webp`, `cdi.webp`, and square `directx.webp` with exact 256px rounded-square user-provided official graphics; replaced `hitmanpro` with razor-sharp vector `hitmanpro.svg` matching `HitmanPro_x64.exe`; flipped `process-monitor.webp` to tilt left; and extracted the real 256×256 PNG icon directly from `OOSU10.exe` for `ooshutup10.webp`. Verified all 45 cards in Playwright.
- **2026-12-25 (`v=61`) [fix/software-hq]**: Replaced `hitmanpro.svg` with `hitmanpro.webp` (`256×256`) extracted directly from the user's `HitmanPro_x64.exe` high-res graphic with smooth distance-based alpha matting and verified in Playwright.
- **2026-12-25 (`v=62`) [fix/software-hq]**: Replaced `autoruns.webp` (`256×256`) with the exact Windows 11 Sysinternals Autoruns skewed blue-window icon extracted from the user's image with smooth distance-based alpha matting and verified in Playwright.
- **2026-12-25 (`v=63`) [fix/software-hq]**: Seeded center hole in `process-monitor.webp` alpha matting so the gear's inner bore is cleanly transparent in both Light and Dark themes. Verified in Playwright.
- **2026-12-25 (`v=64`) [fix/software-hq]**: Eliminated the padding gap inside `.file-icon` and `.detail-icon` by adding `.is-fullbleed` edge-to-edge sizing (`width: 100%; height: 100%; object-fit: cover`) for square/rounded-square icons and scaling shaped icons to `84%`, plus trimmed outer screenshot bevels on `cdi.webp`, `cdm.webp`, and `directx.webp`. Verified in Playwright.
- **2026-12-25 (`v=65`) [fix/software-hq]**: Removed `.is-fullbleed` clipping/oversizing and instead tightened `.file-icon` (`3rem × 3rem` with `2.35rem` icon) and `.detail-icon` (`72px × 72px` with `54px` icon) so every icon stays at its crisp natural size with a clean, compact border gap. Verified in Playwright.
- **2026-12-25 (`v=66`) [fix/software-hq]**: Restored exact original `.file-icon` (`3.5rem`, icon `2.45rem`, mobile `1.9rem`) and `.detail-icon` (`80px`, icon `54px`) dimensions from `v=63` while keeping the trimmed `cdi.webp`, `cdm.webp`, and `directx.webp` assets.
