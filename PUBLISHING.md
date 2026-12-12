# Publishing the documentation site

The site uses MkDocs Material. The workflow in `.github/workflows/documentation.yml` builds strictly and deploys through GitHub Pages only after a push to `main` or a manual workflow run.

## Enable Pages

1. Open repository **Settings → Pages**.
2. Under **Build and deployment**, select **GitHub Actions** as the source.
3. Confirm the `github-pages` environment is available. The workflow creates/uses it when deploying.
4. Push or manually run **Documentation site** from Actions.
5. The configured URL is `https://mohanthamarai.github.io/LOOSY-AI/`. If repository Pages shows another URL, update `site_url` in `mkdocs.yml` and project links.

The workflow uploads only generated `site/` and deploys it with the repository Pages environment. It does not publish application source code.

## Local preview

Use Python 3.10 or newer:

```sh
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements-docs.txt
mkdocs serve
```

Open the local URL printed by MkDocs. For a release-style check, run `mkdocs build --strict`; CI runs the same strict build.

## Permissions

The workflow needs `contents: read`, `pages: write` and `id-token: write`. Configure Pages to use GitHub Actions; no personal access token is needed for deployment.
