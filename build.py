"""Turns posts/<name>/index.md into a static site in _site/."""
import shutil
from datetime import date, datetime, time, timezone
from email.utils import format_datetime
from html import escape
from pathlib import Path

import frontmatter
import markdown
from pygments.formatters import HtmlFormatter

# --- Edit these ---
NAME = "Zach Turner"
SITE_URL = "https://zachturner.blog"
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
<link rel="alternate" type="application/rss+xml" href="{root}feed.xml">
</head>
<body>
<header><a class="name" href="{root or './'}">{NAME}</a>
<nav><a href="{GITHUB}">GitHub</a> <a href="{root}feed.xml">RSS</a></nav></header>
<main>
{body}
</main>
</body>
</html>"""


def build():
    shutil.rmtree(OUT, ignore_errors=True)
    shutil.copytree("static", OUT)
    posts = []
    for source in Path("posts").glob("*/index.md"):
        post = frontmatter.load(source)
        if post.get("draft"):
            continue
        slug = source.parent.name
        html = markdown.markdown(
            post.content,
            extensions=["fenced_code", "codehilite", "tables", "footnotes"],
            extension_configs={"codehilite": {"guess_lang": False}},
        )
        dest = OUT / "blog" / slug
        # copies images that sit next to the post
        shutil.copytree(source.parent, dest, ignore=shutil.ignore_patterns("*.md"))
        title, day = post["title"], post["date"]
        body = (f"<article><h1>{escape(title)}</h1>"
                f'<time datetime="{day}">{day:%b %d, %Y}</time>{html}</article>')
        (dest / "index.html").write_text(page(title, body, "../../"), encoding="utf-8")
        posts.append((day, title, slug))
    posts.sort(reverse=True)

    items = "\n".join(
        f'<li><time datetime="{d}">{d:%b %d, %Y}</time><a href="blog/{s}/">{escape(t)}</a></li>'
        for d, t, s in posts)
    (OUT / "index.html").write_text(
        page(NAME, f'<ul class="posts">\n{items}\n</ul>', ""), encoding="utf-8")

    feed = "".join(
        f"<item><title>{escape(t)}</title><link>{SITE_URL}/blog/{s}/</link>"
        f"<guid>{SITE_URL}/blog/{s}/</guid>"
        f"<pubDate>{format_datetime(datetime.combine(d, time(), timezone.utc))}</pubDate></item>"
        for d, t, s in posts)
    (OUT / "feed.xml").write_text(
        f'<?xml version="1.0" encoding="utf-8"?><rss version="2.0"><channel>'
        f"<title>{escape(NAME)}</title><link>{SITE_URL}</link>"
        f"<description>{escape(NAME)}’s blog</description>{feed}</channel></rss>",
        encoding="utf-8")

    css = HtmlFormatter(style="friendly").get_style_defs(".codehilite")
    dark = HtmlFormatter(style="github-dark").get_style_defs(".codehilite")
    with open(OUT / "style.css", "a", encoding="utf-8") as f:
        f.write(f"\n{css}\n@media (prefers-color-scheme: dark) {{\n{dark}\n}}\n")
    print(f"Built {len(posts)} post(s) into {OUT}/")


if __name__ == "__main__":
    build()
