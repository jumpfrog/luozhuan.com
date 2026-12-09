# Luozhuan

Luozhuan (`luozhuan.com`) is an independent English-language field atlas of
Chinese ethnic craft. The launch edition is Volume One: textiles and
embroidery, read through objects, techniques, motifs and places.

The visual direction is a fabric specimen book crossed with a field archive:
warm paper, indigo, vermilion and brass; documentary plates; editorial
captions; and clear source attribution. The site deliberately publishes
source-backed dossiers rather than empty category pages.

## Current build

- 38 static routes: 23 editorial dossiers, 14 index/reference routes and a
  404 page.
- 19 documentary plates derived from the supplied Chinese academic theses.
- Six regional studies: Guizhou, Hunan, Fujian, Guangdong, Sichuan and Yunnan.
- Search, mobile navigation, RSS, sitemap, structured data, canonical metadata,
  Open Graph metadata, editorial policy, corrections and privacy pages.
- All pages are generated HTML with no runtime framework and no third-party
  requests at launch.

The broader craft taxonomy is represented as a visible research register.
Do not turn every taxonomy row into a thin page; a route should exist only
when it has enough distinct, source-supported material.

## Project layout

```text
build.py                    static-site generator
src/content.py              editorial copy, image metadata and source register
src/render.py               page templates and JSON-LD
static/styles.css           design system and responsive layout
static/site.js              navigation, search and table-of-contents behaviour
static/fonts/               self-hosted WOFF2 fonts and licensing notes
assets/images/source/       cropped source plates
assets/images/rendered/     responsive WebP, JPEG fallbacks and manifest
scripts/                    image, validation, preview and Playwright QA tools
dist/                       generated deployable site (committed for static hosting)
```

The normal build uses the Python standard library only. The image extraction
and derivative scripts are separate one-off tools and require Pillow and
PyMuPDF; they are not needed to deploy an already-rendered image set.

## Local development

Prerequisites: Python 3.10 or newer. From the repository root:

```powershell
python build.py --local-images
python scripts/serve.py 4173
```

Open `http://127.0.0.1:4173/`. The local build copies the rendered plates into
`dist/images/` and points the HTML at `/images/`.

On Windows, stop the preview server before rebuilding, because the server
holds the `dist/` directory open while it is running.

To create the production build, use the CDN image base instead:

```powershell
python build.py
```

The production build omits image files from `dist/` and emits URLs such as:

```text
https://img.luozhuan.com/miao-red-dragon-1200.webp
https://img.luozhuan.com/miao-red-dragon-fallback.jpg
```

Set `LUOZHUAN_IMAGE_BASE` only if the image host changes. The default is
already `https://img.luozhuan.com`.

## Image hosting

The generated HTML expects the *contents* of `assets/images/rendered/` to be
available at the root of the image host. A Cloudflare R2 bucket with the custom
domain `img.luozhuan.com` is the intended launch setup.

1. Create an R2 bucket, for example `luozhuan-images`.
2. Upload the contents of `assets/images/rendered/` to the bucket root. Do not
   upload `assets/images/source/`.
3. Connect the bucket to the custom domain `img.luozhuan.com`.
4. Cache image responses for one year only while keys are immutable. If a
   plate is replaced, upload it under a new key or purge the image cache;
   otherwise long-lived caches will continue serving the old file.
5. Confirm that WebP and JPEG fallbacks both load before pointing production
   HTML at the host.

The generated `dist/_headers` already gives hashed CSS, JavaScript and font
files long-lived immutable caching on Cloudflare Pages. Image caching is
configured on the image host, not by `luozhuan.com`.

## Deploying to Cloudflare Pages

Build locally for determinism, then upload the output:

```powershell
python build.py
npx wrangler pages deploy dist --project-name luozhuan
```

Add `luozhuan.com` as the Pages custom domain and redirect `www.luozhuan.com`
to the apex domain. Upload the image bucket separately to
`img.luozhuan.com`. The generated deployment includes:

- `dist/_headers` for security and cache headers;
- `dist/_redirects` for `/feed/` and `/rss/`;
- `dist/404.html` for unknown paths;
- `sitemap.xml`, `rss.xml`, `robots.txt` and `search-index.json`.

For a VPS later, serve `dist/` with Nginx or Caddy and reproduce the security
and cache headers from `_headers`. The HTML does not need rebuilding if the
image host remains unchanged. Traffic growth does not change the content
architecture: keep the static output and move only the origin if needed.

## Content workflow

1. Add or revise an entry in `src/content.py`.
2. Attach every claim or plate to a source in the `SOURCES` register.
3. Add image metadata and keep the image credit and caption attached.
4. Run `python scripts/validate_content.py`.
5. Rebuild with `--local-images` and audit every route.

Do not publish full translations of the theses. The site uses independently
written English summaries, context and cross-links that point readers back to
the original research. The editorial policy describes the sourcing and AI-use
rules in more detail.

## Quality checks

The build and content checks use standard-library Python:

```powershell
python scripts/validate_content.py
python build.py --local-images
python scripts/serve.py 4173
```

In a second terminal, the Playwright audit checks every sitemap route plus
`/404.html` for HTTP errors, broken images, console errors, missing metadata,
duplicate or missing `h1` elements, horizontal overflow, mobile navigation
state, Escape-to-close behaviour, search results and mobile layout:

```powershell
node scripts/audit.cjs http://127.0.0.1:4173
```

If Playwright is not already available in a parent `node_modules` directory:

```powershell
npm install --no-save playwright
npx playwright install chromium
```

The optional screenshot helper accepts a URL, output path, scroll position,
viewport width and viewport height:

```powershell
node scripts/shoot.cjs http://127.0.0.1:4173/ .work/home.png 0 1440 1000
```

## Launch checklist

- Confirm written permission for every thesis-derived plate, or replace the
  plate. Attribution alone does not grant publication rights. Image credit is
  shown in the interface and the image-rights policy is documented on the
  site, but legal permission still has to be resolved before launch.
- Fact-check every editorial claim against the cited thesis page.
- Verify the `hello@luozhuan.com` mailbox or replace it everywhere in
  `src/content.py` and the generated pages.
- Upload the rendered image set and verify `img.luozhuan.com` over HTTPS.
- Deploy `dist/`, test the apex domain, `www` redirect, `404.html`, search,
  RSS, sitemap and social preview URLs.
- Do not commit stock-photo or other API credentials. The supplied Pexels,
  Unsplash and Pixabay credentials are not used by this build.
- Add analytics only after updating the privacy policy; the launch site is
  tracker-free.

## Licensing

Editorial text and site design are original work for this project. Image
rights remain with the authors and publishers of the source theses unless a
separate permission is recorded. Fraunces and IBM Plex Sans are distributed
under the SIL Open Font License 1.1; see `static/fonts/README.md`.
