# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow
[Semantic Versioning](https://semver.org/).

## Unreleased

- `clone`: mirror files scripts reference by path in any folder, including `./` and `?v=` paths
  and `.wasm`, `.riv`, `.bin`, `.glb`, `.gltf` files.
- `clone`: fix a `FileExistsError` crash on sites where one URL is both a file and a folder, such
  as `/a/app.js` and `/a/app.js/chunk.js`. Both files are kept in either download order. The file
  is saved as `a/app.js/__self__.js`, and `serve` returns it at `/a/app.js`.
- `clone`: show progress while assets download: one line updated in place on a terminal, or a
  line every 5 seconds when output is piped. The asset count printed at the end and written to
  `manifest.json` as `assets_fetched` is now the number of files saved, not URLs tried.
- `scripts/compat.py`: print each site's stage (cloning, serving, comparing) as it runs.

## 0.1.0

- Published on PyPI: `pip install perfectclone`, or `uvx perfectclone` to run it without installing.
- Releases publish to PyPI automatically from GitHub releases.
- Requires Python 3.10+.
- `clone`: crawl with Chromium, mirror server HTML, every asset the pages load and Next.js
  navigation payloads, make the site's own asset URLs local (fonts and module scripts need
  this), strip trackers, write `manifest.json`. `--extract` saves text, metadata and screenshots.
- `serve`: local static server with clean URLs, byte ranges for video, `/_next/image` mapping
  and RSC payloads for Next.js client-side navigation.
- `replace` and `rehost`: URL-safe text edits that keep Next.js hydration intact.
- `strip-trackers`: remove analytics and ad pixels from HTML, Next.js payloads and runtime
  loaders in JS bundles.
- Chromium is downloaded automatically on first run.
- `scripts/compat.py`: clone-and-compare check against real sites.
