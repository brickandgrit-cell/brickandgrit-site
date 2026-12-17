#!/usr/bin/env python3
"""THE LINE — an interactive history of graffiti in ten stops.
Builds the-line/index.html. Run: python3 _src/the_line.py (also called by build.py).
Facts are taken from the sources listed under each stop; Brick & Grit facts come from our own articles."""
import html, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "the-line")
E = html.escape
WORLD = json.load(open(os.path.join(HERE, "world.json")))

THEMES = [("trains", "Trains"), ("letters", "Letters"), ("walls", "Walls"), ("screen", "Film & books"), ("galleries", "Galleries")]

# Each stop: when, city, map points (keys in world.json), title, body paragraphs, a big word for stops without a photo,
# optional photo from our own carousels, links to our stories, sources, themes.
STOPS = [
  dict(n="01", when="1967", city="Philadelphia", pts=["phl"], color="#F2C230", ink="#0b0b0b",
       title="A name on a wall", big="CORNBREAD", themes=["walls"],
       body=["Most histories of modern graffiti start in Philadelphia. In 1967 a teenager named Darryl McCray began writing his nickname, CORNBREAD, on walls across the city.",
             "He said he was the first to write his own name instead of a gang's. He is widely considered the first modern graffiti writer, and the idea he started never went away: a name, repeated until the whole city knows it."],
       sources=[("PBS NewsHour", "https://www.pbs.org/newshour/arts/the-history-of-american-graffiti-from-"),
                ("Haverford College, All Big Letters", "https://exhibits.haverford.edu/allbigletters/?p=89"),
                ("Wikipedia: Cornbread", "https://en.wikipedia.org/wiki/Cornbread_(graffiti_artist)")]),
  dict(n="02", when="1971", city="New York", pts=["nyc"], color="#FF5FA2", ink="#0b0b0b",
       title="A messenger makes the paper", big="TAKI 183", themes=["walls"],
       body=["TAKI 183 was a foot messenger from 183rd Street in Washington Heights, Manhattan. He wrote his name wherever his deliveries took him.",
             "On 21 July 1971 The New York Times ran a story about him under the headline “‘Taki 183’ Spawns Pen Pals”. A messenger's habit was suddenly news, and getting your name up across the city became something to compete for."],
       sources=[("Wikipedia: Taki 183", "https://en.wikipedia.org/wiki/Taki_183")]),
  dict(n="03", when="1972–73", city="New York", pts=["nyc"], color="#FFD400", ink="#0b0b0b",
       title="From tags to pieces", themes=["trains", "letters", "galleries"],
       img=("crash", "04.jpg", "From our interview with CRASH"),
       body=["Writers began to make their names bigger, with outlines, colour and patterns. The large “masterpiece”, or piece, appeared around 1972, and SUPER KOOL 223 is often credited as the first. By 1973 writers were painting whole subway cars.",
             "The city answered: Mayor John Lindsay declared the first war on graffiti in 1972. The art world took its first look too. United Graffiti Artists, a collective founded that year by City College student Hugo Martinez, showed at the Razor Gallery in SoHo in September 1973, the first gallery show of graffiti."],
       links=["crash", "lady-pink", "risk"],
       sources=[("Wikipedia: Graffiti in the United States", "https://en.wikipedia.org/wiki/Graffiti_in_the_United_States"),
                ("Wikipedia: United Graffiti Artists", "https://en.wikipedia.org/wiki/United_Graffiti_Artists"),
                ("Wikipedia: Graffiti in New York City", "https://en.wikipedia.org/wiki/Graffiti_in_New_York"),
                ("STRAAT museum timeline", "https://straatmuseum.com/en/blog/history-of-graffiti-and-street-art-1960s-1970s")]),
  dict(n="04", when="1983–84", city="New York", pts=["nyc"], color="#16267A", ink="#ffffff",
       title="Two films and a book", big="STYLE WARS · WILD STYLE · SUBWAY ART", themes=["screen", "trains"],
       body=["In 1983 two films carried subway writing far beyond New York. <em>Style Wars</em>, a documentary directed by Tony Silver and produced with photographer Henry Chalfant, aired on PBS. <em>Wild Style</em>, directed by Charlie Ahearn, built a story around real people from the scene, with Lee Quiñones as the writer Zoro.",
             "In 1984 Martha Cooper and Henry Chalfant published <em>Subway Art</em>, a book of photographs of the painted trains. Writers around the world still call it the bible."],
       links=["whole-train"],
       sources=[("Wikipedia: Style Wars", "https://en.wikipedia.org/wiki/Style_Wars"),
                ("Wikipedia: Wild Style", "https://en.wikipedia.org/wiki/Wild_Style"),
                ("Bloomberg: the book that spread subway graffiti", "https://www.bloomberg.com/news/articles/2016-01-13/the-book-that-spread-new-york-s-subway-graffiti-around-the-world")]),
  dict(n="05", when="1984–89", city="Copenhagen · Berlin", pts=["cph", "ber"], color="#E8231F", ink="#ffffff",
       title="Europe picks it up", themes=["trains", "walls", "screen"],
       img=("dejoe", "06.jpg", "DEJOE, Berlin. From our Brick Portrait"),
       body=["The films reached Europe quickly. In Copenhagen, writers such as FREEZ, BATES, SEK and RENS started in 1984, inspired by <em>Wild Style</em> and <em>Style Wars</em>.",
             "In West Berlin, young writers had been using the Wall for spray painting and style writing since the early 1980s, after the New York subway. DEJOE painted his first pieces in the city in 1988, a year before the Wall came down. In Munich, Florian Gaag was part of the scene too; in 2006 he made <em>Wholetrain</em> about it."],
       links=["dejoe", "whole-train"],
       sources=[("The Rise of Graffiti Writing: Copenhagen", "https://thetvdb.com/series/the-rise-of-graffiti-writing-from-new-york-to-europe/episodes/8583927"),
                ("Berlin Wall Foundation: East Side Gallery", "https://www.eastsidegalleryexhibition.com/topics/whats-on-the-back/")]),
  dict(n="06", when="1980s", city="São Paulo", pts=["sao"], color="#D9D4CB", ink="#0b0b0b",
       title="Pixação", themes=["walls", "letters"],
       img=("eneri", "07.jpg", "Pixação by ENERI. From our Brick Portrait"),
       body=["São Paulo built a writing of its own. Pixação emerged in the 1980s, shaped by punk, heavy metal, hip-hop and skate culture, while Brazil was moving from dictatorship to democracy.",
             "The letters are straight, sharp and black, often written high up between the windows of a façade. ENERI learned to climb and rappel from other women in the scene, and today she takes the style with her when she paints abroad."],
       links=["eneri"],
       sources=[("Revista Pesquisa FAPESP", "https://revistapesquisa.fapesp.br/en/between-transgression-and-art/"),
                ("Latin America Bureau: Pixação and the City of Walls", "https://lab.org.uk/?p=8765")]),
  dict(n="07", when="12 May 1989", city="New York", pts=["nyc"], color="#C9C3B6", ink="#0b0b0b",
       title="The trains go clean", big="6,245 cars", themes=["trains"],
       body=["In 1984 New York City Transit started its Clean Car Program under its new president, David Gunn. A car with graffiti was taken out of service.",
             "On 12 May 1989 the last graffiti-covered car was retired, and the whole fleet of 6,245 cars was declared clean. Train writing never fully stopped, but the era of painted subway cars running through New York was over."],
       sources=[("Hoover Institution", "https://www.hoover.org/node/39179"),
                ("Washington Examiner", "https://www.washingtonexaminer.com/?p=1515747"),
                ("WBEZ / 99% Invisible: Clean Trains", "https://www.wbez.org/stories/clean-trains/59f6b208-d942-40ff-a0e9-33ce996bfe13")]),
  dict(n="08", when="1990s →", city="Hamburg · Europe", pts=["ham"], color="#5BB8E8", ink="#0b0b0b",
       title="Letters become architecture", themes=["letters", "walls"],
       img=("daim", "06.jpg", "DAIM. From our Brick Portrait"),
       body=["Style writing kept moving. In Hamburg, DAIM, who started painting in 1989 and turned professional in 1991, built his letters in 3D with perspective, light and shadow. In his words: this is not 3D, this is graffiti.",
             "Others found their own way. BOOGIE picked up a can in Germany in 1994 and went towards colour and comic shapes. VILE in Portugal paints letters that seem to cut through concrete. SOFLES in Australia twists them until they almost move."],
       links=["daim", "boogie", "vile", "sofles", "scae"],
       sources=[("Brick & Grit portraits of DAIM, BOOGIE, VILE and SOFLES", "../index.html#artists")]),
  dict(n="09", when="2008", city="London", pts=["lon"], color="#00C2D1", ink="#0b0b0b",
       title="Into the museum", themes=["galleries", "walls"],
       img=("pantone", "10.jpg", "Felipe Pantone, studio work. From our Brick Portrait"),
       body=["Graffiti had been in galleries since 1973. In May 2008 a museum building became the canvas. Tate Modern asked six artists to paint its river façade for the exhibition <em>Street Art</em>: Blu, Faile, JR, Nunca, Os Gemeos and Sixeart.",
             "It was the first major public museum display of street art in London. The move from the street to the institution has gone on since, and so has the debate about what graffiti loses on the way."],
       links=["pantone", "vhils", "opake", "ivano-atzori", "v0y4g3"],
       sources=[("Tate: Street Art at Tate Modern", "https://www.tate.org.uk/press/press-releases/street-art-tate-modern")]),
  dict(n="10", when="Today", city="Everywhere", pts=["lv", "bog"], color="#FF2E88", ink="#0b0b0b",
       title="Still a name", themes=["walls", "letters", "galleries"],
       img=("isco", "07.jpg", "ISCO's winning billboard, Bogotá. From our interview"),
       body=["The scale has changed. Felipe Pantone has painted a 25-storey mural in Jersey City and shown his work on the Sphere in Las Vegas. Writers work with brands, museums and games.",
             "And the core is still the same. Above one of Bogotá's busiest avenues, ISCO and his partner Domie painted a billboard in 20 minutes with a police camera below them. REVOK chose it as the winner of the first Brick & Grit Writers League. A name, and the need to be seen, just like in 1967."],
       links=["isco", "writers-league", "ledania", "jelous", "revok"],
       sources=[("Brick & Grit interview with ISCO", "../interviews/isco/"), ("Brick & Grit portrait of Felipe Pantone", "../stories/pantone/")]),
]


def story_index():
    import catalog as C
    return {s["slug"]: s for s in C.STORIES}, C


def page():
    idx, C = story_index()
    pre = "../"
    pts = WORLD["pts"]

    # left rail: stations
    rail = "".join(
        f'<li><a href="#s{s["n"]}" data-i="{i}" data-t="{" ".join(s["themes"])}" style="--c:{s["color"]}">'
        f'<i></i><b>{E(s["when"])}</b><span>{E(s["title"])}</span></a></li>'
        for i, s in enumerate(STOPS))

    # map: land, route through every stop's first point, a dot per city
    route = []
    for s in STOPS:
        for k in s["pts"]:
            p = pts[k]
            if not route or route[-1] != p: route.append(p)
    route_d = "M" + " L".join(f"{x},{y}" for x, y in route)
    city_names = {"phl": "Philadelphia", "nyc": "New York", "cph": "Copenhagen", "ber": "Berlin", "sao": "São Paulo",
                  "ham": "Hamburg", "lon": "London", "bog": "Bogotá", "lv": "Las Vegas"}
    dots = "".join(f'<g class="city" data-k="{k}"><circle cx="{x}" cy="{y}" r="4"/><text x="{x+8}" y="{y-6}">{E(city_names[k])}</text></g>'
                   for k, (x, y) in pts.items())
    svgmap = f'''<svg class="map" viewBox="120 40 520 320" role="img" aria-label="World map showing where each stop happened">
  <path class="land" d="{WORLD["d"]}"/>
  <path class="route" d="{route_d}"/>
  <path class="route-on" d="{route_d}"/>
  {dots}
</svg>'''

    stops_html = []
    for i, s in enumerate(STOPS):
        media = ""
        if s.get("img"):
            slug, f, cap = s["img"]
            media = f'<figure class="ph"><img src="{pre}assets/img/{slug}/{f}" alt="{E(cap)}" loading="lazy"><figcaption>{E(cap)}</figcaption></figure>'
        elif s.get("big"):
            media = f'<div class="bigword" aria-hidden="true">{E(s["big"])}</div>'
        links = ""
        if s.get("links"):
            cards = []
            for k in s["links"]:
                st = idx.get(k)
                if not st: continue
                cards.append(f'<a class="ride" href="{pre}{C.url(st)}" style="--rc:{st["color"]};--rci:{st["ink"]}">'
                             f'<small>{E(st["label"])}</small><strong>{E(st.get("name") or st["title"])}</strong><em>{E(st["title"])}</em></a>')
            links = f'<div class="rides"><div class="rides-h">Ride on with Brick &amp; Grit</div><div class="rides-g">{"".join(cards)}</div></div>'
        src = " · ".join(f'<a href="{E(u)}"{"" if u.startswith("..") else " target=\"_blank\" rel=\"noopener\""}>{E(t)}</a>' for t, u in s["sources"])
        tags = "".join(f'<span>{E(dict(THEMES)[t])}</span>' for t in s["themes"])
        stops_html.append(f'''<section class="stop" id="s{s["n"]}" data-i="{i}" data-t="{" ".join(s["themes"])}" data-pts="{",".join(s["pts"])}" style="--c:{s["color"]};--ci:{s["ink"]}">
  <header class="stop-h"><span class="no">Stop {s["n"]}</span><span class="where">{E(s["city"])}</span></header>
  <div class="when">{E(s["when"])}</div>
  <h2>{E(s["title"])}</h2>
  {media}
  <div class="txt">{"".join(f"<p>{p}</p>" for p in s["body"])}</div>
  <div class="tags">{tags}</div>
  {links}
  <p class="src">Sources: {src}</p>
</section>''')

    filters = '<button class="on" data-f="all">All stops</button>' + "".join(f'<button data-f="{k}">{E(v)}</button>' for k, v in THEMES)
    desc = "An interactive history of graffiti in ten stops, from Philadelphia in 1967 to today. By Brick & Grit."
    return B.head("The Line — a history of graffiti in ten stops — Brick & Grit", desc, pre) + f'''
<link rel="stylesheet" href="line.css">
<body class="line-page">
{B.header(pre)}
<main>
<section class="l-hero">
  <div class="l-kicker">Brick Atlas · The Line</div>
  <h1>The Line</h1>
  <div class="l-bar" aria-hidden="true"></div>
  <p class="l-dek">A history of graffiti in ten stops. From one name on a wall in Philadelphia to billboards, museums and the Sphere. Ride it from the start, or jump to any stop.</p>
  <a class="l-start" href="#s01">Board at 1967 ↓</a>
</section>
<div class="l-filters" role="group" aria-label="Show stops about">{filters}</div>
<div class="l-wrap">
  <aside class="l-side">
    <ol class="rail">{rail}</ol>
    <div class="map-box">{svgmap}<div class="map-cap"><span class="mc-when">1967</span> <span class="mc-city">Philadelphia</span></div></div>
    <div class="l-keys">Use ↑ ↓ or J / K to move between stops</div>
  </aside>
  <div class="l-stops">
    {"".join(stops_html)}
    <section class="l-end">
      <div class="when">End of the line</div>
      <h2>The next stop is not written yet.</h2>
      <p>Every story on Brick &amp; Grit adds to this line. Know a writer, a wall or a moment that belongs here? <a href="mailto:brickandgrit@gmail.com?subject=The%20Line">Tell us</a>.</p>
      <a class="l-start" href="#s01">Back to 1967 ↑</a>
    </section>
  </div>
</div>
</main>
{B.footer(pre)}
<script src="line.js"></script>
</body></html>'''


def main():
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, "index.html"), "w").write(page())
    print("built the-line")


if __name__ == "__main__":
    main()
