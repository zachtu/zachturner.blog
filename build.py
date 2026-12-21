"""Turns posts/<name>/index.md into a static site in _site/."""
import shutil
from html import escape
from pathlib import Path

import frontmatter
import markdown

NAME = "Zach Turner"
GITHUB = "https://github.com/zachtu"
OUT = Path("_site")


def page(title, body, root):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<link rel="stylesheet" href="{root}style.css">
</head>
<body>
<header><a class="name" href="{root or './'}">{NAME}</a>
<nav><a href="{GITHUB}">GitHub</a></nav></header>
<main>
{body}
</main>
</body>
</html>"""


shutil.rmtree(OUT, ignore_errors=True)
shutil.copytree("static", OUT)
posts = []

for source in Path("posts").glob("*/index.md"):
    post = frontmatter.load(source)
    if post.get("draft"):
        continue
    slug, title, day = source.parent.name, post["title"], post["date"]
    html = markdown.markdown(
        post.content,
        extensions=["fenced_code", "codehilite", "tables", "footnotes"],
        extension_configs={"codehilite": {"guess_lang": False}},
    )
    dest = OUT / "blog" / slug
    shutil.copytree(source.parent, dest, ignore=shutil.ignore_patterns("*.md"))
    body = f"<article><h1>{escape(title)}</h1><time>{day:%b %d, %Y}</time>{html}</article>"
    (dest / "index.html").write_text(page(title, body, "../../"), encoding="utf-8")
    posts.append((day, title, slug))

items = "".join(
    f'<li><time>{d:%b %d, %Y}</time><a href="blog/{s}/">{escape(t)}</a></li>'
    for d, t, s in sorted(posts, reverse=True))
(OUT / "index.html").write_text(
    page(NAME, f'<ul class="posts">{items}</ul>', ""), encoding="utf-8")