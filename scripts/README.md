# scripts/

Everything that builds, checks or refreshes the site. Plain Python 3 (standard library) plus one Node script.

| Folder / file | What it does | When to run it |
|---|---|---|
| `build.py` | Rewrites generated blocks (nav, SEO, series footers, homepage strips), sitemap, robots, 404, README. `--check` is what CI runs. | After **any** change |
| `guard_validators.py` | Fails if a required validator in `loops/required-validators.txt` is no longer wired into `build.py`. | CI |
| `run_article_code.py` | Re-runs every stdlib script in `data/code/<slug>/` and fails if its output drifts from the article. | CI, and after editing article code |
| `update_readme.py` | Generates the README stats, maps and series sections (called by `build.py`). | Via `build.py` |
| `readme_shots.js` | Refreshes README screenshots in `assets/readme/` (serve the repo on :8765 first). | When a map changes |
| `diagrams/` | One script per series; writes SVG diagrams to `assets/diagrams/<series>/`. `diagrams_adlc.py` holds the shared drawing helpers. | When a series' figures or numbers change |
| `generators/` | Builders for articles and map pages (`<series>/gen.py N`, `map.py`, `story.py`), plus `lab_evolution.py`, `ring_timelines.py`, `wave_timelines.py`. | When a series or lab data changes |
| `data/` | Fetchers that refresh files in `data/` from outside sources (arXiv, OpenAlex, Hugging Face, Awesome-RSI, X). Run by GitHub Actions; `--selftest` works offline. | Scheduled workflows |

Run everything from the repository root, e.g. `python3 scripts/diagrams/diagrams_capstone.py`.
