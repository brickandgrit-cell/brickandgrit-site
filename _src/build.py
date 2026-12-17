#!/usr/bin/env python3
"""Builds the Brick & Grit static site from stories.py into ./site"""
import html, json, os, importlib.util
ROOT = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("stories", os.path.join(ROOT, "stories.py"))
S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
OUT = os.path.join(ROOT, "site")
E = html.escape

def head(title, desc, prefix, extra=""):
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
<meta name="claude:search" content="Brick &amp; Grit website: an independent editorial magazine about graffiti, street art and hip-hop culture. Readers browse illustrated stories, filter them by format and swipe through photo carousels. Bold black and white poster design with a colour per story.">
<meta name="description" content="{E(desc)}">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:site_name" content="Brick &amp; Grit">
<link rel="stylesheet" href="{prefix}assets/css/site.css">{extra}
</head>"""

def header(prefix):
    return f"""<header class="site-head">
  <a class="logo" href="{prefix}index.html" aria-label="Brick &amp; Grit home"><span>Brick</span><span>&amp;Grit</span></a>
  <nav class="nav">
    <a href="{prefix}index.html#stories">Stories</a>
    <a href="{prefix}index.html#about">About</a>
    <a href="{prefix}index.html#work">Work with us</a>
    <a href="https://www.instagram.com/brickandgrit/" target="_blank" rel="noopener">Instagram</a>
  </nav>
  <button class="menu-btn" aria-label="Menu">MENU</button>
</header>"""

def footer(prefix):
    return f"""<footer class="foot">
  <div class="huge">Brick<br>&amp;Grit</div>
  <div class="row">
    <span>Independent editorial platform · Hamburg, Germany</span>
    <span><a href="mailto:brickandgrit@gmail.com">brickandgrit@gmail.com</a> · <a href="https://www.instagram.com/brickandgrit/" target="_blank" rel="noopener">Instagram</a> · <a href="https://www.youtube.com/@brickandgritstudio" target="_blank" rel="noopener">YouTube</a></span>
    <span>© 2026 Brick &amp; Grit</span>
  </div>
</footer>
<script src="{prefix}assets/js/site.js"></script>"""

def article(s, nxt):
    p = "../"
    style = f'--c:{s["color"]};--ci:{s["ink"]};--cd:{s.get("deep", s["color"])}'
    body = []
    for blk in s["body"]:
        kind, txt = blk
        if kind == "p": body.append(f'<p class="reveal">{txt}</p>')
        elif kind == "h": body.append(f'<h2 class="reveal">{E(txt)}</h2>')
        elif kind == "pull": body.append(f'<blockquote class="pull reveal">{E(txt)}</blockquote>')
        elif kind == "note": body.append(f'<p class="note">{txt}</p>')
    if s.get("slides"):
        figs = "\n".join(f'<figure><img src="{p}assets/img/{s["slug"]}/{f}" alt="{E(s["name"])} — slide {i+1}" loading="lazy"></figure>' for i, f in enumerate(s["slides"]))
        car = f"""<section class="carousel" style="{style}">
  <div class="c-head"><div><div class="eyebrow">The original post</div><h2>Swipe the story</h2></div>
  <div class="ctrl"><span class="count">01</span><button class="prev" aria-label="Previous">←</button><button class="nxt" aria-label="Next">→</button></div></div>
  <div class="track-wrap"><div class="slides">{figs}</div></div>
  <div class="dots"></div>
  <a class="ig-link" href="{s['ig']}" target="_blank" rel="noopener">View the post on Instagram ↗</a>
</section>"""
    else:
        car = f"""<section class="carousel" style="{style}">
  <div class="c-head"><div><div class="eyebrow">The original post</div><h2>Swipe the story</h2></div></div>
  <div class="ig-embed"><blockquote class="instagram-media" data-instgrm-permalink="{s['ig']}" data-instgrm-version="14" style="max-width:540px;width:100%;margin:0 auto;background:#fff;border-radius:6px"><a href="{s['ig']}">View on Instagram</a></blockquote></div>
</section><script async src="https://www.instagram.com/embed.js"></script>"""
    cover = f'<div class="cover"><img src="{p}assets/img/{s["slug"]}/{s["cover"]}" alt="{E(s["name"])} — cover"></div>' if s.get("cover") else ""
    nx = f"""<a class="next" href="{nxt['slug']}.html" style="--nc:{nxt['color']};--nci:{nxt['ink']}"><small>Next story →</small><h3>{E(nxt['title'])}</h3></a>""" if nxt else ""
    return head(f'{s["title"]} — Brick & Grit', s["dek"], p) + f"""
<body class="article" style="{style}">
<div class="progress"></div>
{header(p)}
<main>
<section class="a-hero">
  <div><div class="kicker"><span>{E(s['format'])}</span><span>{E(s['place'])}</span></div>
  <h1>{E(s['title'])}</h1><p class="dek">{E(s['dek'])}</p></div>
  {cover}
</section>
<div class="byline"><span>By <b>Brick &amp; Grit</b></span><span>{E(s['date_h'])}</span><span>{E(s['read'])} min read</span>{('<span>'+E(s['credit'])+'</span>') if s.get('credit') else ''}</div>
<article class="body">
{chr(10).join(body)}
</article>
{car}
{nx}
</main>
{footer(p)}
</body></html>"""

def card(s, i):
    wide = " wide" if s.get("wide") else ""
    style = f'--c:{s["color"]};--ci:{s["ink"]}'
    if s.get("cover"):
        inner = f'<img src="assets/img/{s["slug"]}/{s["cover"]}" alt="" loading="lazy"><div class="shade"></div><div class="meta"><span class="kicker">{E(s["format"])}</span><h3>{E(s["title"])}</h3><p>{E(s["dek"])}</p></div>'
        cls = ""
    else:
        inner = f'<div class="meta"><span class="kicker" style="background:var(--ci);color:var(--c)">{E(s["format"])}</span><h3>{E(s["title"])}</h3><p style="color:inherit;opacity:.85">{E(s["dek"])}</p></div>'
        cls = " solid"
    return f'<a class="card{wide}{cls}" href="stories/{s["slug"]}.html" data-f="{s["filter"]}" style="{style}">{inner}</a>'

def index(stories):
    names = " ".join(f"<span>{E(n)}</span>" for n in S.MARQUEE * 2)
    cards = "\n".join(card(s, i) for i, s in enumerate(stories))
    filters = "".join(f'<button data-f="{k}">{E(v)}</button>' for k, v in S.FILTERS)
    return head("Brick & Grit — Culture, built from the street up", "Independent editorial platform on graffiti, street art and hip-hop culture. Interviews, portraits and stories from Hamburg to the world.", "") + f"""
<body>
{header('')}
<main>
<section class="hero"><div class="blob"></div>
  <h1><span class="row"><span>Brick</span></span><span class="row"><span>&amp;Grit</span></span></h1>
  <p class="tag">Culture, built from the street up. An independent editorial platform on graffiti, street art and hip-hop, from Hamburg to the world.</p>
  <span class="scroll">Scroll ↓</span>
</section>
<div class="marquee" aria-hidden="true"><div class="track">{names}</div></div>
<section class="section" id="stories">
  <div class="section-head"><div><div class="eyebrow">Latest</div><h2>Stories</h2></div>
  <div class="filters"><button class="on" data-f="all">All</button>{filters}</div></div>
  <div class="grid">{cards}</div>
</section>
<section class="section" id="about"><div class="split">
  <div class="big-quote reveal">Born with grit.<br><em>Building</em> with brick.</div>
  <div class="prose-sm reveal"><p>Walk around Hamburg long enough and you start recognising names on walls before you know anything about the people who write them. That curiosity is where Brick &amp; Grit started.</p>
  <p>We talk to writers, artists and photographers about the pieces, places and people that shaped them, and we tell those stories in long-form articles, carousels and film.</p>
  <p>Founded in Hamburg by Hido Hulaj and Giovanni Bernardini.</p></div>
</div></section>
<section class="section" id="work"><div class="split">
  <div><div class="eyebrow">Work with us</div><div class="big-quote reveal" style="margin-top:14px">Tell your story <em>with us.</em></div>
  <a class="btn" href="mailto:brickandgrit@gmail.com?subject=Working%20with%20Brick%20%26%20Grit">Get in touch →</a></div>
  <ul class="services reveal">
    <li>Artist features &amp; interviews <small>Editorial</small></li>
    <li>Brand &amp; gallery collaborations <small>Partnerships</small></li>
    <li>Photo &amp; video production <small>Studio</small></li>
    <li>Exhibitions &amp; events coverage <small>Culture</small></li>
  </ul>
</div></section>
</main>
{footer('')}
</body></html>"""

def main():
    st = S.STORIES
    os.makedirs(os.path.join(OUT, "stories"), exist_ok=True)
    for i, s in enumerate(st):
        nxt = st[(i + 1) % len(st)] if len(st) > 1 else None
        open(os.path.join(OUT, "stories", s["slug"] + ".html"), "w").write(article(s, nxt))
    open(os.path.join(OUT, "index.html"), "w").write(index(st))
    print("built", len(st), "stories")

if __name__ == "__main__":
    main()
