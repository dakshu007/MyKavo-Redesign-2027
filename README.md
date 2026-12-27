# MyKavo

Responsive pixel-art marketing site for GitHub Pages. All eight pages work under a project subpath. MyKavo handles sign-in, registration, paid plan selection and AI connections on its own domain. The interactive reports and conversations use examples. The three free tools run locally, without submitting data.

## Develop

Run `python3 build.py` from the repository root to regenerate the HTML and SVG artwork. No packages are required. Start a local server with `python3 -m http.server 4173 --directory docs`.

- Edit page content and shared markup in `build.py`.
- Edit the pixel sprites and city generator in `art.py`.
- Edit the CSS and client-side behavior in `docs/style.css` and `docs/app.js`.
- Commit the regenerated `docs` files along with your changes. GitHub Pages serves the root of the `gh-pages` branch. A push to `main` alone does not deploy changes.

Outfit, DM Sans and Press Start 2P are self-hosted. Interface icons are from Lucide. License files are in `docs/assets`.


## Publish

After building, checking the pages, and committing the site on `main`, publish the exact contents of the committed `docs` tree. This fast-forward update preserves previous deployments.

```sh
git fetch origin gh-pages
release=$(git commit-tree HEAD:docs -p origin/gh-pages -m "Publish MyKavo $(git rev-parse --short HEAD)")
git push origin "$release:refs/heads/gh-pages"
```

Check the Pages deployment in the repository’s Actions tab. The project URL is https://dakshu007.github.io/MyKavo-Redesign-2027/.
