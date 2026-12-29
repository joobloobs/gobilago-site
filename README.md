# gobilago.com

Plain pages: no framework, nothing loaded from elsewhere. The texts are in `build.py` (home), `ways.py` (the questions that answer themselves) and `text/` (support, privacy, terms), in English and French. Styles, scripts, font and icons are in `static/`.

    python3 build.py
    python3 -m http.server 8765 --directory site

The first line writes everything into `site/`: do not edit that folder by hand, and commit it with the change. The second shows it on this computer; links without `.html` only work online.

The font, the logo and the icons come from `design/` in the app's repository; the privacy policy and the terms from its `docs/next/`. The map of Africa is made by `text/map.py` from our own collection.

## Hosting on Cloudflare Pages

The same way as jubattapp.com, so this repository can be private. The domain is already at Cloudflare.

1. Cloudflare dashboard: Workers & Pages > Create > Pages > Connect to Git, and pick this repository.
2. Framework preset **None**, build command **empty**, output directory **`site`**.
3. Look at the `pages.dev` address it gives.
4. The project's Custom domains tab: add `gobilago.com` and `www.gobilago.com`. This replaces the records that point to GitHub.
5. GitHub, Settings > Pages of this repository: unpublish. Then the repository can become private.

Every push to the chosen branch then puts the site online. Old addresses such as `/privacy.html` still work: Cloudflare sends them to `/privacy`.
