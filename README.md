# MyKavo

Responsive pixel-art marketing site for GitHub Pages. All eight pages work under a project subpath. MyKavo handles sign-in, registration, paid plan selection and AI connections on its own domain. The interactive reports and conversations use examples. The three free tools run locally, without submitting data.

## Develop

Run `python3 build.py` from the repository root to regenerate the HTML and SVG artwork. No packages are required. Start a local server with `python3 -m http.server 4173 --directory docs`.

- Edit page content and shared markup in `build.py`.
- Edit the plan badges and laptop in `art.py`. The custom daylight scenery, Kavo, and feature sprites are built separately with `python3 landscape.py` using Pillow. Generated assets are checked in.
- Edit the CSS and client-side behavior in `docs/style.css` and `docs/app.js`.
- Commit the regenerated `docs` files along with your changes. GitHub Pages serves the root of the `gh-pages` branch. A push to `main` alone does not deploy changes.

Google Sans and Poppins are self-hosted. Interface icons are from Lucide. License files are in `docs/assets`.


## Checks and search

With the local server running, use `python3 tests/browser.py` with Python Playwright and Chromium. Set `CHROME_PATH` if Chromium is installed outside `/usr/bin`. Override `BASE_URL` to exercise a mounted subpath, including its trailing slash. Tests cover all eight routes, 17 viewport widths, interactive demo states and the three free tools.

The homepage targets **AI website monitoring**. The primary keyword is **website monitoring**. Secondary phrases include AI site engineer, uptime monitoring, website performance and SEO monitoring. Edit the per-page keyword map in `TERMS` and the visible copy in `build.py`. Regenerating updates the titles, descriptions, canonical URLs, JSON-LD, sitemap and AI reference files. Update `SITE` before publishing to a different domain. The Open Graph image is a 1200 × 630 capture of the homepage.

The Pages project lives below the host root, so origin-level crawlers may not see the project’s `robots.txt` and `llms.txt`. Each page links the project catalog and guide explicitly. Supported browsers can expose the read-only `read_mykavo_guide` WebMCP tool. It only reads the public product summary. No analytics scripts are included.

## Publish

After building, checking the pages, and committing the site on `main`, publish the exact contents of the committed `docs` tree. This fast-forward update preserves previous deployments.

```sh
git fetch origin refs/heads/gh-pages:refs/remotes/origin/gh-pages
release=$(git commit-tree HEAD:docs -p origin/gh-pages -m "Publish MyKavo $(git rev-parse --short HEAD)")
git push origin "$release:refs/heads/gh-pages"
```

Check the Pages deployment in the repository’s Actions tab. The project URL is https://dakshu007.github.io/MyKavo-Redesign-2027/.
