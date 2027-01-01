# Instructions for coding agents

## Project Overview

Jekyll-based GitHub Pages site for **The Usual Suspects** (`theusualsuspects.io`) — a community project digitally preserving classic synthesizers through hardware-level DSP emulation. The site documents the [gearmulator](https://github.com/dsp56300/gearmulator) project (Motorola DSP563XX emulation powering Access Virus, Waldorf, Roland JP-8000, Nord Lead, etc. plugins).

## Build & Serve

```bash
./runLocalServer.sh         # macOS/Linux: bundle install if needed, then serve at http://localhost:4001
runLocalServer.bat          # Windows
bundle exec jekyll build    # production build → _site/ (gitignored)
```

`runLocalServer.sh` uses Homebrew's `ruby@3.3` when it is installed, because the github-pages gem needs Ruby 3, which macOS does not ship.

GitHub Pages builds and deploys automatically on push to the default branch.

## Architecture

### Navigation is centralized in `_config.yml`

All site navigation (header dropdowns and links) is defined in the `navigation:` array in `_config.yml`. `_layouts/default.html` renders it via a Liquid loop. To add a page to the nav, add an entry to `_config.yml` — no layout changes needed.

The Downloads menu is split into sections, in the categories and order of `_data/products.yml`: an entry with only `heading: "Romplers"` starts a section, as a heading with a line above it in the menu and as a heading on the `downloads.md` hub page.

Divider lines in dropdown menus use `title: "──────────────"` (no `url:`). The `technical.md` hub page filters these out with `{% unless child.title contains "──" %}`.

### Two layouts

- **`_layouts/default.html`** — all regular pages; renders the nav, header, and `{{ content }}`
- **`_layouts/post.html`** — blog posts; wraps default, adds `<h1>`, formatted date, and optional tags

Pages under `/downloads/` get `class="download-page"` on `#main_content`, for their wider spacing.

### Includes

- **`head-custom.html`**: custom `<head>` content (the favicon).
- **`product-grid.html`**: the home page's product cards, from `_data/products.yml`.
- **`plugin-manager-callout.html`**: the "get the TUS Plugin Manager" banner, on the home page and on every product download page. Its parameters are described at the top of the file.
- **`emulator-downloads.html`**: the direct downloads of a product page, from the `products:` list in the page's front matter (documented at the top of the file). Plugins get a folded section with a tab per system; products with one file per system get a plain row.
- **`os-downloads.html`**: one row of per-system download buttons for a product and format, e.g. `{% include os-downloads.html product="88emuPlayer" format="CLAPHeadless" %}`. Used for performance tests, tools and the Plugin Manager.
- **`plugin-manager-release.html`**: the shared script behind all of them (`window.tusPluginManager`): system detection, the newest version of a product, and the URL of a release file.

### `builds/` caches GitHub Release data

`builds/` holds `versions.json` (every release tag, newest first), one `<version>.json` per release as the GitHub API returns it (assets with names, sizes and download counts, and the release notes in `body`), and `latest.json` (the newest release that carries each product). The browser never calls the GitHub API from the product pages, which allows 60 requests per hour per IP address.

- `builds/downloads.md` (`/builds/downloads`) is the filterable list of every file of every release; buttons fall back to it without JavaScript.
- The download buttons build their links as `https://github.com/dsp56300/gearmulator/releases/download/<version>/TheUsualSuspects-<product>[-<format>]-<version>-<os>.zip`, with `<version>` from `latest.json`. `<os>` is `win64`, `MacOS`, `Linux_x86_64` or `Linux_aarch64`; plugin formats are VST3, VST2, CLAP, LV2, Standalone and AU (macOS only); test consoles and tools have no format.
- `.github/workflows/refresh-release-cache.yml` runs every hour: it writes `versions.json`, fetches any missing `<version>.json`, runs `.github/scripts/write-latest.py` and commits. It can also be started by hand (Actions → Refresh release cache → Run workflow).

## When a new release ships

The release notes (`body` in `builds/<version>.json`, or the release on GitHub) say what changed. Work through this list:

1. **Release cache.** Within an hour the workflow adds `builds/<version>.json`, updates `versions.json` and `latest.json`, and commits. Pull first. If someone added the cache file by hand, `latest.json` is not regenerated until the workflow's next run, so the buttons still link to the previous release: run `python3 .github/scripts/write-latest.py` and commit `builds/latest.json`.
2. **Run `python3 .github/scripts/release-check.py`** after building the site (`./runLocalServer.sh` or `bundle exec jekyll build`). It lists the files the release added or dropped compared with the one before, prints the sections of the release notes, and checks that every download button on every page points to a file that exists. It exits with 1 if one does not.
3. **New or dropped files.**
   - A new format of an existing product (for example `88emuPlayer-CLAPHeadless` in 2.2.28): add buttons for it on the product's page, with `os-downloads.html` or the page's `products:` list, and a few lines on what it is.
   - A new product: a page in `downloads/` (copy one like `downloads/osirus.md` and adapt its front matter), an entry in `_config.yml` `navigation:`, a card in `_data/products.yml`, and its images in `images/products/`.
   - A dropped file: remove its buttons. `latest.json` keeps linking a product to the newest release that has it, so nothing breaks, but the page would offer an old version.
4. **Release notes, section by section.** Only user-visible changes need documenting; most fixes need nothing.
   - `Framework:` applies to every plugin: Lua (`docs/lua-scripting.md`), skins (`docs/rmlui-skinning.md`, `docs/canvas-scripting.md`), the patch manager (`docs/patch-manager.md`), MIDI learn (`docs/midi-learn.md`), installation and platforms (`docs/installation-guide.md`, `docs/faqs.md`). Entries about DSPBridge go into `docs/dsp-bridge.md` and `downloads/tus-tools.md`; when the bridge protocol changes, say there that server and plugins must be updated together.
   - One section per product (`Osirus:`, `OsTIrus:`, `88emuPlayer:`, ...): its page in `downloads/`, for example the supported devices table of `downloads/88emuplayer.md`, and its `technical/` page if there is one.
   - `Plugin Manager:`: `downloads/plugin-manager.md` (getting started and "Using it") and the Plugin Manager part of `docs/installation-guide.md` (options, folders, `tuspm`).
   - Say which version a feature arrived in ("since 2.2.28") where readers may still run an older one, as the Lua and canvas guides do.
5. **Sections written ahead of a release.** Documentation for a feature that is not released yet is kept in the page inside `{% comment %} Hidden until <version> is released ... {% endcomment %}`. Search for `Hidden until` and remove the tags for the version that shipped.
6. **Check it locally** at http://localhost:4001, the download pages and the pages you changed. A stylesheet change may need a hard refresh.

`installer/plugins.json` is an older product list that still names 2.1.4 for every product; it has not followed the releases since. Do not update it as part of a release without asking a maintainer.

Commit in steps that say what changed and for which version, as the history does: `Add download cache for release 2.2.28`, `Lua guide: lock regions, pitch bend ... (2.2.28)`.

## Conventions

### Blog posts (`_posts/`)

- **Filename:** `YYYY-MM-DD-kebab-slug.md`
- **Front matter:**
  ```yaml
  ---
  title: "Post Title"
  date: 2025-01-15
  layout: post
  tags: [optional, tag, array]   # omit if no tags
  ---
  ```
- Post images go in `/images/posts/<slug>/` (slug = filename without date prefix)
- For posts that move to a permanent doc page, use `redirect_to: /docs/target` with `layout: default` and an explicit `permalink:`

### Regular pages (`docs/`, `technical/`, `downloads/`)

```yaml
---
title: "Page Title"
layout: default
permalink: /section/page-name
---
```

Place the file in the matching directory (`docs/page-name.md` → `permalink: /docs/page-name`). Then add an entry under the appropriate `children:` in `_config.yml`.

### Images

- Post images: `/images/posts/<post-slug>/filename.ext`
- Shared/page images: `/images/filename.ext`
- Reference with root-relative paths: `![alt](/images/posts/slug/image.png)`
