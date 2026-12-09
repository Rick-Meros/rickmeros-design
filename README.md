# rickmeros.com — Claude Design Handoff Repo

Dedicated design and rebuild repository for **https://rickmeros.com**, the official personal site and canonical entity hub for **Rick Meros** (Founder & Managing Director, Meros Group Limited; Board Member, Professionals New Zealand).

Live production currently serves from `Rick-Meros/rickmeros.com` (GitHub Pages, HTTPS enforced). Once the new design is approved, its built static output (`index.html`, CSS/JS, assets, `CNAME`, `llms.txt`, `robots.txt`, `sitemap.xml`) deploys straight to `Rick-Meros/rickmeros.com`.

## Files in this repo
- `DESIGN_BRIEF.md` — Visual direction (`spaces.co.nz` architectural aesthetic), photography plan, layout goals, and non-negotiable SEO/AI/schema requirements.
- `CONTENT.md` — Exact Rick-approved copy (word-for-word), all 4 Meros Group divisions, all 5 *Trends Property Insight Series* episodes, and all 11 verified profile URLs.
- `schema.json` — Exact `Person` + `WebSite` + `Organization` JSON-LD entity graph (must be preserved verbatim in `<head>`).
- `llms.txt` — Canonical AI/LLM reference file (must stay at `/llms.txt`).
- `assets/README.md` — Photography slots to populate with Rick's real portraits and Meros/Spaces imagery.
