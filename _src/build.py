#!/usr/bin/env python3
"""Builds the Brick & Grit site into the repository root.  Run: python3 _src/build.py"""
import html, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import catalog as C
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = html.escape
SEARCH = "Brick &amp; Grit website: an independent editorial magazine about graffiti, street art and hip-hop culture. Readers browse illustrated stories and interviews, filter them by format and swipe through photo carousels. Bold black and white poster design with a colour per story."

def head(title, desc, pre, img=None):
    og = f'<meta property="og:image" content="{img}">' if img else ""
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
<meta name="claude:search" content="{SEARCH}">
<meta name="description" content="{E(desc)}">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:site_name" content="Brick &amp; Grit">{og}
<link rel="icon" href="{pre}favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{pre}assets/css/site.css">
</head>"""

def header(pre):
    return f"""<header class="site-head">
  <a class="logo" href="{pre}index.html" aria-label="Brick &amp; Grit home"><img src="{pre}assets/img/brand/wordmark.png" alt="Brick &amp; Grit"></a>
  <nav class="nav">
    <a href="{pre}index.html#interviews">Interviews</a>
    <a href="{pre}index.html#magazine">Magazine</a>
    <a href="{pre}index.html#artists">Artists</a>
    <a href="{pre}the-line/">The Line</a>
    <a href="{pre}index.html#about">About</a>
    <a href="{pre}index.html#work">Work with us</a>
  </nav>
  <button class="menu-btn" aria-label="Menu">MENU</button>
</header>"""

def footer(pre):
    return f"""<footer class="foot">
  <div class="huge">Brick<br>&amp;Grit</div>
  <div class="row">
    <span>Independent editorial platform · Hamburg, Germany</span>
    <span><a href="mailto:brickandgrit@gmail.com">brickandgrit@gmail.com</a> · <a href="https://www.instagram.com/brickandgrit/" target="_blank" rel="noopener">Instagram</a> · <a href="https://www.youtube.com/@brickandgritstudio" target="_blank" rel="noopener">YouTube</a></span>
    <span>© 2026 Brick &amp; Grit · Hido Hulaj &amp; Giovanni Bernardini</span>
  </div>
</footer>
<script src="{pre}assets/js/site.js"></script>"""

def body_html(s):
    out = []; bl = s["body"]; i = 0
    while i < len(bl):
        kind, txt = bl[i][0], bl[i][1]
        if kind == "q":
            ans = bl[i + 1][1] if i + 1 < len(bl) and bl[i + 1][0] == "p" else ""
            out.append(f'<div class="qa reveal"><span class="qn">Q{sum(1 for b in bl[:i+1] if b[0]=="q"):02d}</span><h2>{E(txt)}</h2><p>{ans}</p></div>')
            i += 2 if ans else 1; continue
        if kind == "p": out.append(f'<p class="reveal">{txt}</p>')
        elif kind == "h": out.append(f'<h2 class="reveal">{E(txt)}</h2>')
        elif kind == "pull": out.append(f'<blockquote class="pull reveal">{E(txt)}</blockquote>')
        elif kind == "note": out.append(f'<p class="note">{txt}</p>')
        i += 1
    return "\n".join(out)

def article(s, nxt):
    depth = C.url(s).count("/")
    pre = "../" * depth
    img = f'{pre}assets/img/{s["slug"]}/'
    style = f'--c:{s["color"]};--ci:{s["ink"]}'
    if s.get("slides"):
        figs = "\n".join(f'<figure><img src="{img}{f}" alt="{E(s.get("name", s["title"]))}, slide {k+1}" loading="lazy"></figure>' for k, f in enumerate(s["slides"]))
        car = f"""<section class="carousel">
  <div class="c-head"><div><div class="eyebrow">The original post</div><h2>Swipe the story</h2></div>
  <div class="ctrl"><span class="count">01</span><button class="prev" aria-label="Previous slide">←</button><button class="nxt" aria-label="Next slide">→</button></div></div>
  <div class="track-wrap"><div class="slides">{figs}</div></div>
  <div class="dots"></div>
  {f'<a class="ig-link" href="{s["ig"]}" target="_blank" rel="noopener">View the post on Instagram ↗</a>' if s.get("ig") else ''}
</section>"""
    elif s.get("ig"):
        car = f"""<section class="carousel">
  <div class="c-head"><div><div class="eyebrow">The original post</div><h2>Swipe the story</h2></div></div>
  <div class="ig-embed"><blockquote class="instagram-media" data-instgrm-permalink="{s['ig']}" data-instgrm-version="14" style="max-width:540px;width:100%;margin:0 auto;background:#fff;border-radius:6px"><a href="{s['ig']}" target="_blank" rel="noopener">View the post on Instagram ↗</a></blockquote></div>
</section><script async src="https://www.instagram.com/embed.js"></script>"""
    else:
        car = ""
    cover = f'<figure class="cover"><img src="{img}{s["cover"]}" alt="{E(s.get("name", s["title"]))}, cover"></figure>' if s.get("cover") else ""
    pull = f'<blockquote class="pull reveal">{E(s["pull"])}</blockquote>' if s.get("pull") else ""
    nx = ""
    if nxt:
        nx = f'<a class="next" href="{pre}{C.url(nxt)}" style="--nc:{nxt["color"]};--nci:{nxt["ink"]}"><small>Next story →</small><h3>{E(nxt["title"])}</h3></a>'
    meta = [f'By <b>Brick &amp; Grit</b>', E(s["date_h"])]
    if s.get("credit"): meta.append(E(s["credit"]))
    return head(f'{s["title"]} — Brick & Grit', s["dek"], pre) + f"""
<body class="article" style="{style}">
<div class="progress"></div>
{header(pre)}
<main>
<section class="a-hero">
  <div class="a-text"><div class="kicker"><span>{E(s['label'])}</span><span>{E(s.get('place',''))}</span></div>
  <h1>{E(s['title'])}</h1><p class="dek">{E(s['dek'])}</p></div>
  {cover}
</section>
<div class="byline">{''.join(f'<span>{m}</span>' for m in meta)}</div>
<article class="body">
{pull}
{body_html(s)}
</article>
{car}
{nx}
</main>
{footer(pre)}
</body></html>"""

def card(s):
    style = f'--c:{s["color"]};--ci:{s["ink"]}'
    if s.get("cover"):
        pic = f'<div class="pic"><img src="assets/img/{s["slug"]}/{s["cover"]}" alt="" loading="lazy"></div>'
    else:
        pull = next((t for k, t in [(b[0], b[1]) for b in s.get("body", [])] if k == "pull"), "")
        pic = f'<div class="pic type"><span class="t-k">Brick by Brick</span><span class="t-n">{E(s.get("name") or "")}</span><span class="t-q">“{E(pull)}”</span></div>'
    return f"""<a class="card" href="{C.url(s)}" data-f="{s['filter']}" style="{style}">
  {pic}
  <div class="meta"><span class="kicker">{E(s['label'])}</span><h3>{E(s.get('name') or s['title'])}</h3><p>{E(s['title'])}</p></div>
</a>"""

def index():
    st = C.STORIES
    names = "".join(f"<span>{E(n)}</span>" for n in C.MARQUEE * 2)
    cards = "\n".join(card(s) for s in st)
    filters = "".join(f'<button data-f="{k}">{E(v)}</button>' for k, v in C.FILTERS)
    groups = ""
    for key, name, sub in C.GROUPS:
        items = [x for x in st if x.get("group") == key]
        if key == "interviews": items.sort(key=lambda x: x["label"], reverse=True)
        groups += f'''<section class="section shelf" id="{key}">
  <div class="section-head"><div><div class="eyebrow">{E(sub)}</div><h2>{E(name)}</h2></div><span class="count-tag">{len(items):02d}</span></div>
  <div class="cards">{"".join(card(x) for x in items)}</div>
</section>'''
    return head("Brick & Grit — Culture, built from the street up", "Independent editorial platform on graffiti, street art and hip-hop culture. Interviews, portraits and stories from Hamburg to the world.", "") + f"""
<body class="home">
{header('')}
<main>
<section class="hero"><div class="blob"></div>
  <h1 class="wordmark"><img src="assets/img/brand/wordmark.png" alt="Brick &amp; Grit"></h1>
  <p class="tag">Culture, built from the street up. An independent editorial platform on graffiti, street art and hip-hop, from Hamburg to the world.</p>
  <span class="scroll">Scroll ↓</span>
</section>
<div class="marquee" aria-hidden="true"><div class="track">{names}</div></div>
{groups}
<section class="duo">
  <a class="tile" href="writers-league/" style="--c:#E8231F;--ci:#fff"><small>Writers League · First edition</small><h3>ISCO wins.<br>REVOK made the call.</h3><span>Read the verdict ↗</span></a>
  <a class="tile" href="the-line/" style="--c:#f4f1ea;--ci:#0b0b0b"><small>Brick Atlas · The Line</small><h3>A history of graffiti<br>in ten stops.</h3><span>Ride the line ↗</span></a>
</section>
<section class="section" id="about"><div class="split">
  <div class="big-quote reveal">Born with grit.<br><em>Building</em> with brick.</div>
  <div class="prose-sm reveal"><p>Walk around Hamburg long enough and you start recognising names on walls before you know anything about the people who write them. That curiosity is where Brick &amp; Grit started.</p>
  <p>We document graffiti and contemporary culture: the work, the process and the lives behind both. We talk to writers, artists and photographers and tell their stories in long-form interviews, carousels and film.</p>
  <p>Founded in Hamburg by Hido Hulaj (CEO &amp; Executive Director) and Giovanni Bernardini (Art Director).</p></div>
</div></section>
<section class="section" id="work"><div class="split">
  <div><div class="eyebrow">Work with us</div><div class="big-quote reveal" style="margin-top:14px">Tell your story <em>with us.</em></div>
  <a class="btn" href="mailto:brickandgrit@gmail.com?subject=Working%20with%20Brick%20%26%20Grit">Get in touch →</a>
  <p class="mail">brickandgrit@gmail.com</p></div>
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

def redirect(target):
    return f'<!DOCTYPE html><meta charset="utf-8"><title>Brick &amp; Grit</title><meta http-equiv="refresh" content="0; url={target}"><link rel="canonical" href="{target}"><a href="{target}">Continue</a>'

def main():
    st = C.STORIES
    for i, s in enumerate(st):
        d = os.path.join(OUT, C.url(s)); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w").write(article(s, st[(i + 1) % len(st)]))
    open(os.path.join(OUT, "index.html"), "w").write(index())
    for sec, anchor in (("interviews", "#interviews"), ("magazine", "#stories")):
        os.makedirs(os.path.join(OUT, sec), exist_ok=True)
        open(os.path.join(OUT, sec, "index.html"), "w").write(redirect("../index.html" + anchor))
    open(os.path.join(OUT, "404.html"), "w").write(redirect("/"))
    os.makedirs(os.path.join(OUT, "brick-atlas"), exist_ok=True)
    open(os.path.join(OUT, "brick-atlas", "index.html"), "w").write(redirect("../the-line/"))
    print("built", len(st), "stories")
    import the_line; the_line.main()

if __name__ == "__main__":
    main()
