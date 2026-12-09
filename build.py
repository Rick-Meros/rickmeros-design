#!/usr/bin/env python3
"""Build the static rickmeros.com site from the approved design artboard.

Source of truth: design/Main.dc.html (the Claude Design artboard).
Output: site/ (index.html, assets/, llms.txt, robots.txt, sitemap.xml, CNAME),
ready to copy into Rick-Meros/rickmeros.com.

Usage: python3 build.py
"""
import datetime
import json
import pathlib
import re
import shutil

ROOT = pathlib.Path(__file__).resolve().parent
SITE = ROOT / "site"
ORIGIN = "https://rickmeros.com"
TITLE = "Rick Meros | Founder, Meros Group"
DESCRIPTION = ("Founder, Meros Group (Sales, Rentals, Services, Tech) | "
               "Board, Professionals NZ | Modernising NZ property.")

# Design-canvas blob id -> local asset. "widths" are the responsive files in
# assets/ (name-<w>.webp); "sizes" tells the browser how wide the slot is.
IMAGES = {
    "356fc431fffa9385308555abe6546505": ("hero-portrait", [800, 1400], "(min-width: 1000px) 50vw, 100vw"),
    "522583122198141a8e9ec3a1cd446b1c": ("about-candid", [700, 1200], "(min-width: 900px) 42vw, 92vw"),
    "1152ebdd1f2ae3543cd8070e14f8fafc": ("team-dusk", [1000, 2000], "100vw"),
    "c89ff90a7800d191b210a05c835e56e2": ("division-sales", [800, 1400], "(min-width: 1200px) 40vw, (min-width: 620px) 80vw, 170vw"),
    "3dc0985673d87901cf07619200145c76": ("division-rentals", [800, 1400], "(min-width: 1200px) 40vw, (min-width: 620px) 80vw, 170vw"),
    "5457b18c37933aa63079a1f50d0751e7": ("division-services", [800, 1400], "(min-width: 1200px) 40vw, (min-width: 620px) 80vw, 170vw"),
    "bbbd8d79db34795d282b2ab3c5282826": ("division-tech", [800, 1400], "(min-width: 1200px) 40vw, (min-width: 620px) 80vw, 170vw"),
    "f4e346754c4e3835f54e4a13cecbd29c": ("auckland-skyline", [1000, 2000], "100vw"),
    "41ffe8a0f42025cfa03d5d7a495d1e45": ("episode-beyond-the-sale", [640, 1280], "(min-width: 900px) 45vw, 92vw"),
    "428101e6f6f1445298c62d1dcd1bbcb2": ("episode-funnel-fundamentals", [640, 1280], "(min-width: 900px) 45vw, 92vw"),
}

FONT_FACE = ('@font-face{font-family:Inter;font-style:normal;font-weight:100 900;'
             'font-display:swap;src:url(assets/inter-latin.woff2) format("woff2")}')

ROBOTS = "\n\n".join(f"User-agent: {bot}\nAllow: /" for bot in
                     ["*", "GPTBot", "ChatGPT-User", "ClaudeBot", "PerplexityBot", "Google-Extended"])


def image_tag(match):
    name, widths, sizes = IMAGES[match.group(1)]
    srcset = ", ".join(f"assets/{name}-{w}.webp {w}w" for w in widths)
    return f'src="assets/{name}-{widths[-1]}.webp" srcset="{srcset}" sizes="{sizes}"'


def build():
    source = (ROOT / "design" / "Main.dc.html").read_text(encoding="utf-8")
    helmet = re.search(r"<helmet>(.*?)</helmet>", source, re.S).group(1)
    css = re.search(r"<style>(.*?)</style>", helmet, re.S).group(1).strip()
    body = re.search(r"</helmet>(.*?)</x-dc>", source, re.S).group(1).strip()

    unknown = set(re.findall(r'/_blob/([0-9a-f]+)', body)) - set(IMAGES)
    if unknown:
        raise SystemExit(f"Design uses images missing from IMAGES in build.py: {sorted(unknown)}")
    body = re.sub(r'src="/_blob/([0-9a-f]+)"', image_tag, body)

    schema = (ROOT / "schema.json").read_text(encoding="utf-8").strip()
    json.loads(schema)  # fail loudly if the entity graph is ever broken
    hero = IMAGES["356fc431fffa9385308555abe6546505"]
    hero_srcset = ", ".join(f"assets/{hero[0]}-{w}.webp {w}w" for w in hero[1])

    html = f"""<!DOCTYPE html>
<html lang="en-NZ">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{TITLE}</title>
<meta name="description" content="{DESCRIPTION}">
<link rel="canonical" href="{ORIGIN}/">
<meta property="og:type" content="profile">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="{DESCRIPTION}">
<meta property="og:url" content="{ORIGIN}/">
<meta property="og:site_name" content="Rick Meros">
<meta property="og:image" content="{ORIGIN}/assets/og-image.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Rick Meros, founder of Meros Group">
<meta property="profile:first_name" content="Rick">
<meta property="profile:last_name" content="Meros">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{TITLE}">
<meta name="twitter:description" content="{DESCRIPTION}">
<meta name="twitter:image" content="{ORIGIN}/assets/og-image.jpg">
<meta name="theme-color" content="#dbd0c1">
<link rel="preload" as="image" imagesrcset="{hero_srcset}" imagesizes="{hero[2]}" fetchpriority="high">
<style>
{FONT_FACE}
{css}
</style>
<script type="application/ld+json">
{schema}
</script>
</head>
<body>
{body}
</body>
</html>
"""

    if SITE.exists():
        shutil.rmtree(SITE)
    (SITE / "assets").mkdir(parents=True)
    (SITE / "index.html").write_text(html, encoding="utf-8")
    for asset in sorted((ROOT / "assets").iterdir()):
        if asset.suffix in {".webp", ".jpg", ".woff2"}:
            shutil.copy2(asset, SITE / "assets" / asset.name)
    shutil.copy2(ROOT / "llms.txt", SITE / "llms.txt")
    (SITE / "robots.txt").write_text(f"{ROBOTS}\n\nSitemap: {ORIGIN}/sitemap.xml\n", encoding="utf-8")
    (SITE / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"  <url>\n    <loc>{ORIGIN}/</loc>\n    <lastmod>{datetime.date.today().isoformat()}</lastmod>\n"
        "    <changefreq>weekly</changefreq>\n    <priority>1.0</priority>\n  </url>\n</urlset>\n",
        encoding="utf-8")
    (SITE / "CNAME").write_text("rickmeros.com\n", encoding="utf-8")

    missing = [m for m in re.findall(r'assets/[\w.-]+', html) if not (SITE / m).exists()]
    if missing:
        raise SystemExit(f"Missing asset files: {sorted(set(missing))}")
    print(f"Built {SITE / 'index.html'} ({len(html):,} bytes)")


if __name__ == "__main__":
    build()
