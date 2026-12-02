# Deploying the Quanta website

The site is published from the `quanta` repository by a GitHub Actions workflow, at
**https://mehedi-hasan29.github.io/quanta/**. Every push that changes `website/` rebuilds the
site, checks it, and publishes it. It stays hidden from search engines (`noindex` on every page,
robots.txt disallows everything) until launch day.

## One-time setup

1. Put the site into the repository and add the workflow:

       cd ~/quanta
       rm -rf /tmp/qs && unzip -q ~/Downloads/quanta-site.zip -d /tmp/qs
       mkdir -p website .github/workflows
       rsync -a --delete /tmp/qs/quanta-site/ website/
       cp website/_build/deploy/website.yml .github/workflows/website.yml
       git add website .github/workflows/website.yml
       git commit -m "Website: first version, hidden from search"
       git push

2. On GitHub: **quanta › Settings › Pages › Build and deployment › Source: GitHub Actions**.

3. Watch **Actions › Website**. When both jobs are green, the site is at the address above.

## Each update after that

       cd ~/quanta
       rm -rf /tmp/qs && unzip -q ~/Downloads/quanta-site.zip -d /tmp/qs
       rsync -a --delete /tmp/qs/quanta-site/ website/
       git add website && git commit -m "Website: <what changed>" && git push

## Good to know

- **Private repository:** GitHub Pages from a private repository needs a paid plan (GitHub Pro).
  On the free plan, make the repository public first. Either way the site itself is public to
  anyone who has the link; `noindex` only keeps it out of search results.
- **The check step** runs `_build/check_site.py` (links, duplicate ids, sideways scroll, contrast,
  script errors). If it fails, nothing is published and the live site stays as it was. Open the
  failed run to see which page and why.
- **The Electron CI** (`ci.yml`) runs on every push, website changes included. To skip it for
  website-only pushes, add this under `push:` and `pull_request:` in `.github/workflows/ci.yml`:

       paths-ignore:
         - 'website/**'
         - '.github/workflows/website.yml'

- **Launch day:** set `NOINDEX = False` at the top of `website/_build/build.py`, commit, push.
  The workflow rebuilds without `noindex` and opens robots.txt.
- **A custom domain** later: Settings › Pages › Custom domain, then change `SITE` at the top of
  `_build/build.py` so links, previews and the sitemap use it.
