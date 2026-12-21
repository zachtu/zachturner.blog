# My blog

## Preview locally
    python -m venv .venv
    source .venv/bin/activate      # Windows: .venv\Scripts\activate
    pip install -r requirements.txt
    python build.py
    python -m http.server -d _site  # open http://localhost:8000

## Publish (first time)
1. Edit NAME, SITE_URL and GITHUB at the top of build.py.
2. Create a public repo called YOURUSERNAME.github.io.
3. In the repo: Settings > Pages > Source > GitHub Actions.
4. Push these files to the main branch (include the hidden .github folder).

## New post
Create posts/my-post/index.md (copy the header from hello-world), then commit and push.
Add `draft: true` to the header to leave it off the site (the file is still visible in a public repo).

## Custom domain, later
Buy the domain, enter it in Settings > Pages > Custom domain, add the DNS records
GitHub's docs list, tick Enforce HTTPS, and change SITE_URL in build.py.
