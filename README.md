# Science Atlas 科學圖譜 — v0.1.0

Independent, bilingual Hong Kong applied-science educational prototype. All sample articles are drafts pending human review. No analytics, login, server, paid API or runtime dependencies.

## Publish on GitHub Pages (free public repository)
1. Create a new public repository called `science-atlas` under your GitHub account. Do not initialize it if pushing via Git; for web upload, a README initialization is fine (replace it with this README).
2. Upload the **contents** of this folder, preserving paths (not the enclosing folder). GitHub Desktop or Git CLI is recommended to retain `.nojekyll` and nested folders.
3. Settings → Pages → Build and deployment → Deploy from a branch → main → /(root) → Save.
4. Open the URL displayed by GitHub Pages after deployment succeeds.

## Preview locally
`python -m http.server 8000` from this folder; open `http://localhost:8000/`. No build is necessary for the included HTML.

## Edit / rebuild
`tools/content.json` contains the paired zh-hk/en article content and references. `tools/build.py` is a standard-library static site generator; run `python tools/build.py` after editing. Commit source and generated HTML together. Styles and interactive logic are under `assets/`. Separate language URLs and relative paths support project Pages. The food science discipline is reserved for later expansion.

## Editorial controls
Check primary sources and formal method references, formulas, dimensions, figure labels and both languages before promoting content from draft. No non-public workplace material. Verify copyright and current legal requirements before using legal content. The current site is not engineering or regulatory advice. The prototype uses a dependency-free generator rather than Astro, to enable direct branch-based Pages publishing; migration to Astro can be considered after review.

## Version history
0.1.0 — bilingual index, eight environmental categories, three draft articles, original SVGs, step controls, search, pollutant mass-removal calculator, mobile layout.


## V0.2.0 — Air Science: Back to Basics (2026-12-10)
Ten new bilingual topics: basics, PM, NOx, SO2, ozone, CO, VOC, lead, AQHI and standards. Official source links and phase dates; pending human review. Run `python tools/build.py` to regenerate. Educational, not compliance advice.


## V0.3.0 — Air Science deep dive and mobile navigation
Eleven new bilingual topics covering chemistry, instruments, six control/engineering topics, IAQ, dispersion and Hong Kong law. Category taps focus and scroll to results; result count, clear/back controls, and air subcategories are available. Existing standards are preserved. New content awaits human review. Run `python tools/build.py` to regenerate. No backend or tracking added.


## V0.3.1 — Native mobile category navigation
Category links now use URL query parameters and native #featured fragments. On load, the selected category is restored and a direct positional scroll is applied after layout. Versioned CSS/JS URLs avoid stale assets on the updated homepages. Existing content unchanged.


## V0.4.0 — Editorial field reference
Navy/ivory editorial layout, compact article index, 24 original bilingual SVG illustrations (48 language assets), full-size figure links, explicit concentration units and mobile expandable standards comparisons. All source links, article text and standards values retained. Figure captions updated for BOD and PM2.5 comparison. Illustrations are educational and pending expert review. Native category navigation retained.


## V0.4.1 — Hong Kong Traditional Chinese editorial review
All 24 Chinese topics revised for clear Hong Kong written Chinese, with terminology, captions, interface and standards presentation harmonised. English scientific content, citations and concentration values retained. Editorial revision, not independent scientific or legal verification.
