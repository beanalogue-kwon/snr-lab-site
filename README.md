# S&R Lab — beanalogue.com

The lab's public website: **https://beanalogue.com** (English) with a Korean
mirror under `/ko/`. Replaces the old Google Sites page
(<https://sites.google.com/view/snr-lab/>), keeping its text and all 88 archived
images.

## What is here

| Path | What |
|---|---|
| `index.html`, `ko/`, `projects/`, `papers/`, `professor/`, `story/`, `team/`, `contact/` | The built static site (Cloudflare Pages serves the repository root) |
| `assets/` | The 88 images carried over from Google Sites, by original page |
| `data/papers.json`, `data/videos.json` | Generated daily by GitHub Actions |
| `_src/` | Build sources: templates (Jinja2), content modules, static files, `sync_content.py` |
| `build.py` | Renders everything from `_src/` into the repository root |

## Editing content

Content lives in `_src/content/*.py` (English and Korean side by side).

```bash
python3 build.py                     # rebuild all pages
python3 _src/sync_content.py --site  # refresh papers + videos now
```

Commit the result; Cloudflare Pages redeploys on push to `main`.

## Automation

`.github/workflows/sync-content.yml` runs every day at 07:30 KST: it downloads
the `SNR_Publications_DB` sheet CSV and the YouTube RSS feed for `@deuonp`,
rewrites `data/papers.json` and `data/videos.json`, and commits only when
something changed. Failures open an issue in this repository.

## PWA

`manifest.webmanifest` (`start_url` and `scope` = `/`) plus `sw.js` make the site
installable. The brand intro (`js/boot.js`) plays once per 24 hours, respects
`prefers-reduced-motion`, and never delays the content.

## Related

- Publications app: <https://papers.beanalogue.com> (repo `snr-papers-site`)
- Old site, kept as an archive for now: <https://sites.google.com/view/snr-lab/>
