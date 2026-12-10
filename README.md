# rickmeros.com — Claude Design Handoff Repo

Dedicated design and rebuild repository for **https://rickmeros.com**, the official personal site and canonical entity hub for **Rick Meros** (Founder & Managing Director, Meros Group Limited; Board Member, Professionals New Zealand).

Live production currently serves from `Rick-Meros/rickmeros.com` (GitHub Pages, HTTPS enforced). Once the new design is approved, its built static output (`index.html`, CSS/JS, assets, `CNAME`, `llms.txt`, `robots.txt`, `sitemap.xml`) deploys straight to `Rick-Meros/rickmeros.com`.

## Files in this repo
- `design/Main.dc.html`, `design/canvas.json`: the design itself, a copy of the Claude Design canvas ([rickmeros.com redesign](https://claude.ai/artifact/BLV6qTXmNiFj1NzrkEyVxy)). This is the source of truth for layout and copy.
- `build.py`: turns the design into the static site. Run `python3 build.py`.
- `site/`: the built output (`index.html`, `assets/`, `CNAME`, `llms.txt`, `robots.txt`, `sitemap.xml`). This folder is what deploys to `Rick-Meros/rickmeros.com`.
- `assets/`: optimised photography, the self-hosted Inter fallback font and the share image. Sources are listed in `assets/README.md`.
- `static/`: files copied to the site root as they are: favicons, `site.webmanifest`, the `404.html` page and `.nojekyll`.
- `reference/meros-bio-snippet.html`: the bio block for `meros.co.nz/rick-meros/`. It used to sit in the public site, where it was served as a stray page; it is kept here instead.
- `DESIGN_BRIEF.md`: visual direction (`spaces.co.nz` architectural aesthetic), photography plan, layout goals, and non-negotiable SEO/AI/schema requirements.
- `CONTENT.md`: Rick-approved copy, all 4 Meros Group divisions, all 5 *Trends Property Insight Series* episodes, and the verified profile URLs.
- `schema.json`: the `Person` + `WebSite` + `Organization` JSON-LD entity graph. `build.py` embeds it verbatim in `<head>`.
- `llms.txt`: canonical AI/LLM reference file, copied to `/llms.txt`.

## Changing the design
Edit the canvas, save the updated `Main.dc.html` into `design/`, then run `python3 build.py`. A new photo needs its files in `assets/` and one line in the `IMAGES` table in `build.py`.

## Status
10 December 2026: version 2 approved by Rick and deployed to `Rick-Meros/rickmeros.com`. `main` here matches what is live. Three photographs from a single shoot, the type scale measured from spaces.co.nz, and typographic lists for divisions and episodes. The Google Search Console and Bing verification tags are written by `build.py`.
