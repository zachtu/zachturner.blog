# My blog

## Preview locally
    python -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    python build.py
    python -m http.server -d _site  # open http://localhost:8000

## New post
Create posts/my-post/index.md with a `title` and `date`, then commit and push. Add `draft: true` to the header to leave it off the site.
