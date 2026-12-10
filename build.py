"""Build static site + RSS 2.0 feed from the Griffiths article markdown files.

Usage: python3 build.py <articles_dir> <out_dir> <base_url>
"""
import sys, re, html, glob, os
from datetime import datetime, timedelta, timezone
from email.utils import format_datetime
import markdown, random

src, out, base = sys.argv[1], sys.argv[2], sys.argv[3].rstrip("/") + "/"
# Usage: python3 build.py SRC OUT BASE [YYYY-MM-DD]   (date defaults to today, UTC)
TODAY = sys.argv[4] if len(sys.argv) > 4 else datetime.now(timezone.utc).strftime("%Y-%m-%d")
FEED_TITLE = "Griffiths QM, in plain English"
FEED_DESC = ("Plain-English articles walking through chapters 1-3 of Griffiths' "
             "Introduction to Quantum Mechanics, one idea at a time.")
CHAPTERS = {1: "Chapter 1: The Wave Function",
            2: "Chapter 2: The Time-Independent Schrödinger Equation",
            3: "Chapter 3: Formalism"}
START = datetime(2026, 12, 9, 12, 0, tzinfo=timezone.utc)

def parse(path):
    text = open(path, encoding="utf-8").read()
    m = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    meta = {}
    for line in m.group(1).splitlines():
        k, v = line.split(":", 1)
        v = v.strip()
        if v.startswith('"') and v.endswith('"'):
            v = v[1:-1]
        meta[k.strip()] = v
    meta["number"] = int(meta["number"]); meta["chapter"] = int(meta["chapter"])
    meta["body_md"] = m.group(2).strip()
    meta["slug"] = os.path.splitext(os.path.basename(path))[0]
    return meta

arts = sorted((parse(p) for p in glob.glob(os.path.join(src, "ch*", "*.md"))),
              key=lambda a: a["number"])
assert [a["number"] for a in arts] == list(range(1, len(arts) + 1))

def md(s):
    return markdown.markdown(s, extensions=["extra", "sane_lists"])

CSS = """body{font-family:Georgia,serif;max-width:42rem;margin:2rem auto;padding:0 1rem;line-height:1.6;color:#222}
blockquote{margin:1em 0;padding:.4em 1em;background:#f5f5f2;border-left:3px solid #bbb;font-family:Menlo,Consolas,monospace;font-size:.95em}
.meta{color:#666;font-size:.9em}nav{margin:2em 0;font-size:.95em}a{color:#1a5fb4}
li{margin:.3em 0}"""

def page(title, body):
    return (f'<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{html.escape(title)}</title>'
            f'<link rel="alternate" type="application/rss+xml" title="{html.escape(FEED_TITLE)}" href="{base}feed.xml">'
            f'<style>{CSS}</style></head><body>{body}</body></html>\n')

os.makedirs(os.path.join(out, "articles"), exist_ok=True)
for i, a in enumerate(arts):
    a["url"] = f"{base}articles/{a['slug']}.html"
    a["date"] = START + timedelta(minutes=i)
    a["html"] = md(a["body_md"])
for i, a in enumerate(arts):
    prev = arts[i - 1] if i else None
    nxt = arts[i + 1] if i + 1 < len(arts) else None
    nav = '<nav>'
    if prev: nav += f'← <a href="{prev["slug"]}.html">{html.escape(prev["title"])}</a><br>'
    if nxt: nav += f'→ <a href="{nxt["slug"]}.html">{html.escape(nxt["title"])}</a><br>'
    nav += '<a href="../index.html">All articles</a></nav>'
    body = (f'<p class="meta">Part {a["number"]} of {len(arts)} · {html.escape(CHAPTERS[a["chapter"]])} · {html.escape(a["source"])}</p>'
            f'<h1>{html.escape(a["title"])}</h1><p><em>{html.escape(a["summary"])}</em></p>'
            f'{a["html"]}{nav}')
    open(os.path.join(out, "articles", a["slug"] + ".html"), "w", encoding="utf-8").write(page(a["title"], body))

idx = f'<h1>{html.escape(FEED_TITLE)}</h1><p>{html.escape(FEED_DESC)}</p><p><a href="feed.xml">RSS feed</a></p>'
for ch, name in CHAPTERS.items():
    idx += f'<h2>{html.escape(name)}</h2><ol start="{min(a["number"] for a in arts if a["chapter"]==ch)}">'
    for a in arts:
        if a["chapter"] == ch:
            idx += f'<li><a href="articles/{a["slug"]}.html">{html.escape(a["title"])}</a></li>'
    idx += '</ol>'
idx += '<p class="meta">Study notes based on David J. Griffiths &amp; Darrell F. Schroeter, <em>Introduction to Quantum Mechanics</em>, 3rd ed. (Cambridge University Press).</p>'
open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(page(FEED_TITLE, idx))

def cdata(s):
    return "<![CDATA[" + s.replace("]]>", "]]]]><![CDATA[>") + "]]>"

# Daily repost: every article gets a fresh guid and a pubDate on TODAY, in a random
# order seeded by the date, so readers show the whole set as new, shuffled, each day.
order = list(arts)
random.Random(TODAY).shuffle(order)
day0 = datetime.strptime(TODAY, "%Y-%m-%d").replace(tzinfo=timezone.utc)
items = []
for j, a in enumerate(order):  # first in list = newest
    full = f'<p><em>{html.escape(a["summary"])}</em></p>{a["html"]}<p class="meta">Part {a["number"]} of {len(arts)} · {html.escape(a["source"])}</p>'
    items.append(
        "<item>"
        f"<title>{html.escape(f'{a['number']:02d}. ' + a['title'])}</title>"
        f"<link>{a['url']}</link><guid isPermaLink=\"false\">{a['url']}#{TODAY}</guid>"
        f"<pubDate>{format_datetime(day0 + timedelta(minutes=len(order) - j))}</pubDate>"
        f"<category>{html.escape(CHAPTERS[a['chapter']])}</category>"
        f"<description>{html.escape(a['summary'])}</description>"
        f"<content:encoded>{cdata(full)}</content:encoded>"
        "</item>")
last = format_datetime(day0 + timedelta(minutes=len(order)))
feed = ('<?xml version="1.0" encoding="UTF-8"?>\n'
        '<rss version="2.0" xmlns:content="http://purl.org/rss/1.0/modules/content/" '
        'xmlns:atom="http://www.w3.org/2005/Atom"><channel>'
        f"<title>{html.escape(FEED_TITLE)}</title><link>{base}</link>"
        f"<description>{html.escape(FEED_DESC)}</description><language>en-us</language>"
        f"<lastBuildDate>{last}</lastBuildDate>"
        f'<atom:link href="{base}feed.xml" rel="self" type="application/rss+xml"/>'
        + "\n".join(items) + "</channel></rss>\n")
open(os.path.join(out, "feed.xml"), "w", encoding="utf-8").write(feed)
print(f"built {len(arts)} articles for {TODAY} -> {out}; order: {[a['number'] for a in order]}")
