# B2 Visuals website

## Ready-to-upload website (start here)

**`website.zip`** is the finished site: plain HTML, no WordPress needed. Upload it to `public_html` in cPanel and extract it. See **[UPLOAD-GUIDE.md](UPLOAD-GUIDE.md)**.
It's built from `build/tools/build_site.py`, `build/tools/content.py` and `build/site-src/`.

The WordPress/Elementor build guide below is still here if you ever want to move to WordPress.

Streaming-style WordPress site for B2 Visuals (Johannesburg video production), built with Hello Elementor + free Elementor and 5 free plugins.

- **Start here:** [`BUILD-GUIDE.md`](BUILD-GUIDE.md): install list, Rank Math setup, Elementor Site Settings, class map, page-by-page build with all copy, SEO table, schema, robots.txt, llms.txt
- `preview/index.html`: clickable preview of the homepage and a project page
- `build/b2-custom.css`: all custom CSS (paste into Appearance → Customize → Additional CSS)
- `build/snippets.html`: header-scroll and row-arrow scripts
- `build/schema/`: JSON-LD per page
- `build/robots.txt`, `build/llms.txt`
- `assets/b2-visuals-logo.png`: logo

FAQ copy, schema and the SEO table come from `build/tools/content.py`. After changing it, run `python3 build/tools/generate.py` to rebuild `BUILD-GUIDE.md` and `build/schema/` so the page text and schema stay identical.
