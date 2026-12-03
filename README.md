# ckworrell.com — GitHub Pages setup

This folder is the whole site. Upload it to GitHub, turn on Pages, point your domain at it, and turn off Figma Sites hosting.

## 1. Create the repository and upload the files

1. Sign in to github.com and click **New repository**.
2. Name it anything (for example `ckworrell-site`) and set it to **Public**. Free GitHub Pages requires a public repo.
3. Click **Create repository**, then **uploading an existing file**.
4. Open this folder, select everything inside it (including `CNAME` and `.nojekyll`), and drag it into the upload area.
   - On a Mac, hidden files like `.nojekyll` don't show in Finder. Press **Cmd + Shift + .** to show them before you select.
   - Drag the folder's contents, not the folder itself: `index.html` must end up at the top level of the repo.
5. Click **Commit changes**.

## 2. Turn on GitHub Pages

1. In the repo, go to **Settings → Pages**.
2. Under **Build and deployment**, set **Source** to **Deploy from a branch**, branch **main**, folder **/ (root)**, then **Save**.
3. Under **Custom domain**, enter `www.ckworrell.com` and click **Save**. Do this *before* changing DNS.

## 3. Point your domain at GitHub (at your domain registrar)

First remove the DNS records that point ckworrell.com at Figma Sites. Then add:

| Type | Name / Host | Value |
|------|-------------|-------|
| CNAME | `www` | `YOUR-GITHUB-USERNAME.github.io` |
| A | `@` | `185.199.108.153` |
| A | `@` | `185.199.109.153` |
| A | `@` | `185.199.110.153` |
| A | `@` | `185.199.111.153` |

The CNAME target is your username only, without the repo name. With these records, `ckworrell.com` without the www also redirects to the www address.

DNS changes can take a few minutes to a few hours. Once GitHub shows the domain as verified, tick **Enforce HTTPS** in Settings → Pages. That box can take up to 24 hours to appear.

## 4. Disconnect Figma Sites

In Figma, open the site's publish settings and remove the custom domain, so Figma stops serving ckworrell.com.

## 5. Get it into Google

1. Go to Google Search Console (search.google.com/search-console) and add the property `https://www.ckworrell.com/`. Verify it with the DNS TXT record Google gives you.
2. Under **Sitemaps**, submit `sitemap.xml`.
3. Use **URL Inspection** on the home page and click **Request indexing**.
4. Add `https://www.ckworrell.com` to your LinkedIn profile (Contact info → Website). Links from your own profiles help Google connect your name to the site.

Indexing usually takes a few days to a couple of weeks.

## What's in the folder

- `index.html`, `about/`, `sprinklr/`, `integrate/`, `project/`: one real page per URL, each with its own title, description, link-preview tags and canonical URL.
- `assets/`: images, `site.css`, `site.js`, the favicon and `og-image.png` (the preview image shown when the link is shared).
- `sitemap.xml` and `robots.txt`: tell search engines the site can be indexed and list its pages.
- `CNAME`: tells GitHub which domain the site uses.
- `.nojekyll`: tells GitHub to serve the files as-is.
- `404.html`: page for broken links.

## Making changes later

Edit a file on GitHub (pencil icon) or upload a replacement file, then commit. The site updates within a minute or two.
