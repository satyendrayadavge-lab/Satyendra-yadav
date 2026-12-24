# Satyendra Yadav — Website Deployment Package

This package contains the complete self-contained portfolio website.

## Preview locally
Open `index.html` or `preview.html` directly in Chrome or Edge. All CSS, JavaScript, 3D renderer, portrait, résumé, certificate records and downloadable evidence used by the public website are embedded in the HTML.

## Publish with Netlify
1. Upload this ZIP or the extracted folder to https://app.netlify.com/drop.
2. Keep `index.html` at the published root.
3. Netlify will create a public `*.netlify.app` address after deployment.

## Publish with GitHub Pages
1. Create a repository and upload the contents of this folder to its root.
2. Keep the `.github/workflows/pages.yml` file.
3. In repository Settings → Pages, choose GitHub Actions if prompted.
4. Push to `main` or run the workflow manually.
5. Share the generated `https://<user>.github.io/<repo>/` address.

The website is a static HTML portfolio; no server-side environment variables or API keys are required. Its portfolio assistant works locally as a deterministic FAQ over the published content.
