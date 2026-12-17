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
| `data/papers.json`, `data/videos.json`, `data/blog.json` | Generated daily by GitHub Actions |
| `_src/` | Build sources: templates (Jinja2), content modules, static files, `sync_content.py` |
| `build.py` | Renders everything from `_src/` into the repository root |

## Editing content

Content lives in `_src/content/*.py` (English and Korean side by side). Never type the
paper count into content: write `{paper_count}` and `build.py` fills it from
`data/papers.json` (`stats.total`) — the same number the live stats read — and
`js/site.js` refreshes the visible sentence from that file on load.

```bash
python3 build.py                     # rebuild all pages
python3 _src/sync_content.py --site  # refresh papers + videos now
python3 _src/sync_blog.py --site     # refresh data/blog.json from the Naver blog
python3 _src/sync_blog.py --pending  # what is waiting for an Our Story photo
```

Commit the result; Cloudflare Pages redeploys on push to `main`.

## Automation

`.github/workflows/sync-content.yml` runs every day at 07:30 KST: it downloads
the `SNR_Publications_DB` sheet CSV, the YouTube RSS feed for `@deuonp` and the
Naver blog RSS for `beanalogue`, rewrites `data/papers.json`,
`data/videos.json` and `data/blog.json`, and commits only when something
changed. Failures open an issue in this repository.

## Our Story from the blog

`_src/content/story_blog.json` holds the Our Story entries taken from the blog:
`entries` are published (each needs an image already sitting in
`_src/assets/our-story/`), `pending` are talks the blog recorded without a
photo of the professor presenting — those are asked about, never filled with a
slide, a poster or a screen capture. `sync_blog.py --pending` prints the posts
that are not curated yet.

## Research trends & notices (`/briefings/`, `/ko/briefings/`)

A board of what the lab watches: Korean medicine mental health, sleep and dementia;
digital health and care robots; and policy and funding notices. `data/briefings.json`
is the whole content — `js/site.js` renders it with a category filter, a title/summary
search, 10 entries per page and an expandable detail card (summary, three key points,
source, original link).

Entries are collected with 모두의 AI (`bin/modu adot` / `ieum`) and merged only when the
source URL, date, source name and three key points are present:

```bash
python3 _src/briefings/merge.py new-items.json --dry-run   # validate + report
python3 _src/briefings/merge.py new-items.json             # merge into data/briefings.json
```

The page note names 모두의 AI as the summariser, so an entry without a checked public
source must not be added — check the URL before merging.

## PWA

`manifest.webmanifest` (`start_url` and `scope` = `/`) plus `sw.js` make the site
installable. The brand intro (`js/boot.js`) plays once per 24 hours, respects
`prefers-reduced-motion`, and never delays the content.

## Related

- Publications app: <https://papers.beanalogue.com> (repo `snr-papers-site`)
- Old site, kept as an archive for now: <https://sites.google.com/view/snr-lab/>
