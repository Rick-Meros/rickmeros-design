#!/usr/bin/env python3
"""Build the static rickmeros.com site from the approved design artboard.

Source of truth: design/Main.dc.html (the Claude Design artboard).
Output: site/ (index.html, 404.html, assets/, favicons, site.webmanifest,
llms.txt, robots.txt, sitemap.xml, CNAME),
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
    "272cdd213878587ccaea58baf1470d3d": ("hero", [1100, 2200], "(min-width: 761px) 70vw, 170vw"),
    "90e5fa61dca29fc513e6b850c6924233": ("about", [700, 1400], "(min-width: 900px) 36vw, 92vw"),
    "50e9809a596e26b19cbff3e59d5b97aa": ("connect", [1000, 2000], "(min-width: 900px) 60vw, 150vw"),
    "f0427fcd041cdb5af1edefd024e4417d": ("team-group", [900, 1800], "(min-width: 900px) 60vw, 92vw"),
    "752bc2751a84022b180fa058b4ef235e": ("team-onehunga", [600, 1200], "(min-width: 900px) 30vw, 92vw"),
    "4415a0d03ab27a87c471317b8a7f7afa": ("team-full", [1000, 2000], "(min-width: 900px) 90vw, 92vw"),
}

REVEAL = ("@keyframes rise{from{opacity:0;transform:translateY(26px)}to{opacity:1;transform:none}}"
          "@supports (animation-timeline:view()){@media (prefers-reduced-motion:no-preference){"
          ".rv{animation:rise linear both;animation-timeline:view();animation-range:entry 0% entry 30%}}}")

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
    hero = IMAGES["272cdd213878587ccaea58baf1470d3d"]
    hero_srcset = ", ".join(f"assets/{hero[0]}-{w}.webp {w}w" for w in hero[1])

    html = f"""<!DOCTYPE html>
<html lang="en-NZ">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{TITLE}</title>
<meta name="description" content="{DESCRIPTION}">
<link rel="canonical" href="{ORIGIN}/">
<meta name="google-site-verification" content="g5NhWFvOrsLWWyQKL3i9KNB3ulDRi7kYMn1kgOKfsiw">
<meta name="msvalidate.01" content="22CA22D13B51F5F7FF6659862913C02E">
<meta property="og:type" content="profile">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="{DESCRIPTION}">
<meta property="og:url" content="{ORIGIN}/">
<meta property="og:site_name" content="Rick Meros">
<meta property="og:locale" content="en_NZ">
<meta property="og:image" content="{ORIGIN}/assets/og-image.jpg">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Rick Meros, Founder, Meros Group">
<meta property="profile:first_name" content="Rick">
<meta property="profile:last_name" content="Meros">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{TITLE}">
<meta name="twitter:description" content="{DESCRIPTION}">
<meta name="twitter:image" content="{ORIGIN}/assets/og-image.jpg">
<meta name="twitter:image:alt" content="Rick Meros, Founder, Meros Group">
<meta name="twitter:site" content="@rickmeros">
<meta name="twitter:creator" content="@rickmeros">
<meta name="theme-color" content="#faf9f7">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preload" as="image" imagesrcset="{hero_srcset}" imagesizes="{hero[2]}" fetchpriority="high">
<style>
{FONT_FACE}
{css}
{REVEAL}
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
    for extra in sorted((ROOT / "static").iterdir()):  # favicons, manifest, 404 page, .nojekyll
        shutil.copy2(extra, SITE / extra.name)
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
