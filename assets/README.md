# Photography

Every photo is an existing Meros asset, resized and exported to WebP. Nothing is stock or generated. Each image ships at two widths (`name-<width>.webp`).

| File | Used for | Source in the Agents workspace |
| --- | --- | --- |
| `hero-portrait` | Hero | `3. Outputs/3. Marketing/1. Website/Recruitment Page - Version 4/source/assets/team/rick-web.jpg` |
| `about-candid` | About | `carpetlab` theme, `theme/raw/img/rick-meros.jpg` (Fujifilm X-T50, 13 May 2026), cropped 4:5 |
| `team-dusk` | Full-width band above the numbers | `2. Code/meros-group-staging/dist/assets/edit-team-office.webp` (meros.co.nz `team-office-2000.webp`) |
| `division-sales` | Sales tile | `meros-group-staging/dist/assets/office.webp` (Meros Group sales office, Pt Chevalier) |
| `division-rentals` | Rentals tile | `meros-group-staging/dist/assets/house.webp` (a Meros-managed home) |
| `division-services` | Services tile | `meros-group-staging/dist/assets/edit-spaces-detail.webp` (Spaces styling detail) |
| `division-tech` | Tech tile | `3. Outputs/3. Marketing/1. Website/Work With Us Page/assets/meros-hq.jpg` (Greenlane office building) |
| `auckland-skyline` | Band above Connect | `meros-group-staging/dist/assets/edit-skyline.webp` |
| `episode-beyond-the-sale` | Conversations, episode 1 | YouTube thumbnail, `img.youtube.com/vi/fMHqAJRiUzc/maxresdefault.jpg` |
| `episode-funnel-fundamentals` | Conversations, episode 2 | YouTube thumbnail, `img.youtube.com/vi/vq-2mzPmXhs/maxresdefault.jpg` |
| `og-image.jpg` | Link preview when the site is shared | 1200 x 630 crop of the hero portrait |
| `inter-latin.woff2` | Fallback font where Helvetica Neue is not installed (Windows, Android) | `@fontsource-variable/inter`, SIL Open Font License |

To swap a photo, replace both width files under the same names and run `python3 build.py`.
