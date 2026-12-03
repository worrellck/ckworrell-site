# Source for ckworrell.com

`artifact.html` is the single-page version of the site (the Claude artifact). It is the file to edit.

`build.py` turns it into the published site at the repo root:
- one page per URL: `/`, `/about/`, `/sprinklr/`, `/integrate/`, `/project/`, plus `404.html`
- titles, descriptions, canonical URLs, link-preview tags and structured data
- `assets/site.css`, `assets/site.js`, `sitemap.xml`, `robots.txt`, `CNAME`

Images live in the repo's `/assets` folder and are shared by both versions.

To publish a change: edit `artifact.html`, run `python3 _source/build.py` from the repo root, commit and push to `main`.
GitHub Pages republishes within a couple of minutes. Page titles and descriptions are set in `build.py`.

This folder is not published: GitHub Pages skips folders whose names start with an underscore.
