# Design Brief: rickmeros.com

## 1. Objective
Turn `https://rickmeros.com` from a text-only placeholder into a photography-led, editorial personal brand hub that feels genuinely like Rick Meros: polished, articulate, personable, modern, and understated. It is the canonical Entity Home for Google Search, Google Knowledge Graph, and AI engines (ChatGPT, Gemini, Perplexity, Claude).

## 2. Visual Direction
Anchor the visual language on **spaces.co.nz**:
- **Palette:** Pure architectural black (`#000000`), crisp white (`#ffffff`), warm stone/linen (`#dbd0c1`), warm off-white (`#f8f6f2`), muted charcoal (`#5e5a54`), hairline dividers (`rgba(0,0,0,0.16)`).
- **Typography:** Neue Haas Grotesk Display Pro / Helvetica Neue, light display weights (`300`), tight tracking (`-0.045em`), uppercase micro-kickers (`0.72rem`, `0.15em` tracking).
- **Geometry:** Sharp `0px` corners, hairline architectural grids, asymmetric two-column section heads (`1.35fr / 0.65fr`), generous whitespace, alternating linen / white / black bands.
- **What made v1 fail (do not repeat):** Text-only walls with zero photography, generic developer-template spacing, and pretentious words like "manifesto" or "honest".

## 3. Photography & Visual Rhythm (Critical)
The site needs real, high-craft photography integrated cleanly into the `spaces.co.nz` split-screen and editorial grid system:
1. **Hero:** Full-bleed or asymmetric 50/50 split featuring a natural, warm, non-corporate portrait of Rick (avoid stiff real-estate-agent suit cutouts).
2. **About / Story band:** Editorial split with candid portrait or Auckland studio/office photography.
3. **Meros Group 4-division band:** Visual tiles or architectural photography representing Sales, Rentals, Services (Spaces staging photography is a huge visual asset here), and Tech.
4. **Conversations / Podcasts band:** Clean editorial list with YouTube video thumbnails (`fMHqAJRiUzc`, `vq-2mzPmXhs`) and direct links to Trends Property, YouTube, Spotify, Apple Podcasts, Amazon Music, and iHeartRadio.
5. **Connect / Footer:** Dark `#000` architectural band with clean uppercase arrow links (`→`) to every verified profile and `macy@meros.co.nz` for speaking/media.

## 4. Voice & Copy Guardrails (Strict)
- Use Rick's exact approved headline and bio from `CONTENT.md` verbatim.
- **Banned words / tropes:** Never use "manifesto", "honest", em dashes (`—`), en dashes (`–`), horizontal divider lines, or AI filler ("game-changer", "synergy", "dive in", "It isn't just X, it's Y").
- **Confidentiality:** Never mention the quiet capital raise or the long-term Professionals NZ buyout ambition.
- **Pronunciation note:** Meros is pronounced "Meh-ross". Never write "Meros Group HQ" (always simply "Meros Group").

## 5. Non-Negotiable Technical / SEO / AI Requirements
- Static HTML/CSS/JS deployable to GitHub Pages (`CNAME`: `rickmeros.com`, HTTPS enforced).
- Embed `schema.json` verbatim inside `<script type="application/ld+json">` in `<head>`.
- Preserve `<meta name="google-site-verification" content="g5NhWFvOrsLWWyQKL3i9KNB3ulDRi7kYMn1kgOKfsiw" />` and `<meta name="msvalidate.01" content="22CA22D13B51F5F7FF6659862913C02E" />` in `<head>` so Google Search Console and Bing Webmaster Tools ownership stay verified.
- Preserve `/llms.txt`, `/robots.txt` (allowing `GPTBot`, `ClaudeBot`, `PerplexityBot`, `Google-Extended`), and `/sitemap.xml` at site root.
- Preserve `rel="me"` on social profile links for bidirectional entity verification.
- Keep Lighthouse performance in the 90s (optimised WebP/JPEG images, lazy loading below the fold, no heavy JS frameworks required).
