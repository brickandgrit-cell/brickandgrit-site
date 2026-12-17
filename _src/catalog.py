# Brick & Grit — every story on the site, newest first.
# Legacy texts come from the original brickandgrit.de pages (legacy.json), unchanged.
import json, os, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
LEG = json.load(open(os.path.join(HERE, "legacy.json")))
spec = importlib.util.spec_from_file_location("ns", os.path.join(HERE, "new_stories.py"))
NS = importlib.util.module_from_spec(spec); spec.loader.exec_module(NS)
NEW = {s["slug"]: s for s in NS.STORIES}

GROUPS = [("interviews","Interviews","Brick by Brick"),("magazine","Magazine","Stories & reportage"),("artists","Artists","Brick Portraits & features")]
FILTERS = [("interviews", "Interviews"), ("portraits", "Brick Portraits"), ("magazine", "Magazine"), ("league", "Writers League")]
MARQUEE = ["Dejoe", "Jet Leg", "RISK", "CRASH", "JELOUS", "ISCO", "REVOK", "Lady Pink", "Felipe Pantone", "Ivano Atzori", "HEIS", "Uptown Danny", "Propaganda", "Virgil Abloh", "ENERI", "DAIM", "v0y4g3", "Wholetrain", "BOOGIE", "VILE", "SCAE", "SOFLES", "VHILS", "OPAKE", "LEDANIA", "The Line"]

def slides(slug, n, start=1):
    return [f"{i:02d}.jpg" for i in range(start, n + 1)]

def legacy(key, **kw):
    L = LEG[key]
    d = dict(title=L["title"], dek=L["deck"], body=[tuple(b) for b in L["blocks"]], legacy=True)
    if "pull" in L: d["pull"] = L["pull"]
    if "credit" in L: d["credit"] = L["credit"]
    d.update(kw); d["slug"] = key
    return d

def new(slug, **kw):
    s = dict(NEW[slug]); s["body"] = [tuple(b) for b in s["body"]]; s.update(kw); return s

STORIES = [
  new("dejoe", section="stories", label="Brick Portraits", filter="portraits", group="artists", date_h="December 2026",
      color="#F2C230", ink="#0b0b0b", cover="01.jpg", slides=slides("dejoe", 11)),
  new("jet-leg", section="interviews", label="Interview 008", filter="interviews", group="interviews", date_h="December 2026",
      color="#16267A", ink="#ffffff", cover="01.jpg", slides=slides("jet-leg", 8)),
  new("isco", section="interviews", label="Interview 009", filter="interviews", group="interviews",
      color="#FCD015", ink="#0b0b0b", cover="01.jpg", slides=slides("isco", 12), ig="https://www.instagram.com/p/Dg3AjcciHi5/"),
  new("eneri", section="stories", label="Brick Portraits", filter="portraits", group="artists",
      color="#D9D4CB", ink="#0b0b0b", cover="01.jpg", slides=slides("eneri", 13), ig="https://www.instagram.com/p/DgyEn_MCF4z/"),
  new("risk", section="interviews", label="Interview 007", filter="interviews", group="interviews",
      color="#E8E2D0", ink="#0b0b0b", cover="01.jpg", slides=slides("risk", 15), ig="https://www.instagram.com/p/Dg0CXfBCFiJ/"),
  legacy("writers-league", section="", label="Writers League", filter="league", group="magazine", date_h="December 2026", place="Bogotá, Colombia",
      color="#E8231F", ink="#ffffff", cover="cover.jpg", slides=slides("writers-league", 4), ig="https://www.instagram.com/p/Dgd3Ei-iCq-/", name="ISCO"),
  legacy("flora-bunker", section="magazine", label="Graffiti reportage", filter="magazine", group="magazine", date_h="November 2026", place="Hamburg, Germany",
      color="#2F7D4F", ink="#ffffff", cover="cover.jpg", slides=slides("flora-bunker", 11), credit="Photos by Raw Vision (@raw.visionstudios_)",
      ig="https://www.instagram.com/p/DgFuknCCFpm/", name="HEIS & UPTOWN DANNY"),
  new("whole-train", section="magazine", label="Magazine 003", filter="magazine", group="magazine",
      color="#F2541B", ink="#0b0b0b", cover="01.jpg", slides=slides("whole-train", 11), ig="https://www.instagram.com/p/DfuiWpiiKBC/"),
  new("jelous", section="interviews", label="Interview 006", filter="interviews", group="interviews",
      color="#FF2E88", ink="#0b0b0b", cover="01.jpg", slides=slides("jelous", 11), ig="https://www.instagram.com/p/DffByDMiPvB/"),
  legacy("ivano-atzori", section="interviews", label="Interview 004", filter="interviews", group="interviews", date_h="November 2026", place="Milan, Italy",
      color="#C9C3B6", ink="#0b0b0b", cover="cover.jpg", slides=slides("ivano-atzori", 18), ig="https://www.instagram.com/p/DfPnFOaCHni/", name="Ivano Atzori"),
  legacy("virgil-abloh", section="magazine", label="Magazine 002", filter="magazine", group="magazine", date_h="November 2026", place="Fashion & culture",
      color="#F07D1A", ink="#0b0b0b", cover="01.jpg", slides=slides("virgil-abloh", 20), ig="https://www.instagram.com/p/DfiJEiKiAZN/", name="Virgil Abloh"),
  legacy("propaganda", section="magazine", label="Magazine 001", filter="magazine", group="magazine", date_h="November 2026", place="Rome, Italy",
      color="#7A1E2B", ink="#ffffff", cover="01.jpg", slides=slides("propaganda", 19), ig="https://www.instagram.com/p/DfUu5y7iFhX/", name="Propaganda"),
  legacy("felipe-pantone", section="interviews", label="Interview 003", filter="interviews", group="interviews", date_h="October 2026", place="Valencia, Spain",
      color="#00C2D1", ink="#0b0b0b", cover="cover.jpg", slides=slides("felipe-pantone", 15), ig="https://www.instagram.com/p/DeMwsFYiMfI/", name="Felipe Pantone"),
  new("boogie", section="stories", label="Brick Portraits", filter="portraits", group="artists",
      color="#FF3EA5", ink="#0b0b0b", cover="01.jpg", slides=slides("boogie", 11), ig="https://www.instagram.com/p/DfDHgI3kXUy/"),
  new("vile", section="stories", label="Brick Portraits", filter="portraits", group="artists",
      color="#D7462E", ink="#ffffff", cover="01.jpg", slides=slides("vile", 12), ig="https://www.instagram.com/p/De7Hxb1CIhL/"),
  new("scae", section="stories", label="Brick Portraits", filter="portraits", group="artists",
      color="#7FB241", ink="#0b0b0b", cover="01.jpg", slides=slides("scae", 12), ig="https://www.instagram.com/p/DekBM-sCGFI/"),
  new("daim", section="stories", label="Brick Portraits", filter="portraits", group="artists",
      color="#5BB8E8", ink="#0b0b0b", cover="01.jpg", slides=slides("daim", 15), ig="https://www.instagram.com/p/DepJ_b2iJZG/"),
  new("v0y4g3", section="stories", label="Brick Portraits", filter="portraits", group="artists",
      color="#3FA34D", ink="#0b0b0b", cover="01.jpg", slides=slides("v0y4g3", 12), ig="https://www.instagram.com/p/DeSFieJCNsW/"),
  new("sofles", section="stories", label="Brick Portraits", filter="portraits", group="artists",
      color="#FF7A1A", ink="#0b0b0b", cover="01.jpg", slides=slides("sofles", 15), ig="https://www.instagram.com/p/DePcfH0COyQ/"),
  new("crash", section="interviews", label="Interview 005", filter="interviews", group="interviews",
      color="#FFD400", ink="#0b0b0b", cover="01.jpg", slides=slides("crash", 10), ig="https://www.instagram.com/p/De95_u0iH1S/"),
  legacy("revok", section="interviews", label="Interview 001", filter="interviews", group="interviews", date_h="October 2026", place="Detroit / Los Angeles",
      color="#1F6FEB", ink="#ffffff", cover="01.jpg", slides=slides("revok", 10), ig="https://www.instagram.com/p/Dd9piKulpzi/", name="REVOK"),
  legacy("lady-pink", section="interviews", label="Interview 002", filter="interviews", group="interviews", date_h="September 2026", place="New York City",
      color="#FF5FA2", ink="#0b0b0b", cover="01.jpg", slides=slides("lady-pink", 10), ig="https://www.instagram.com/p/DdZWOzwiIIS/", name="Lady Pink"),
  new("vhils", section="stories", label="Brick Portraits", filter="portraits", group="artists",
      color="#B5A99A", ink="#0b0b0b", cover="01.jpg", slides=slides("vhils", 20), ig="https://www.instagram.com/p/DdRw3NCCBQ6/"),
  new("opake", section="stories", label="Brick Portraits", filter="portraits", group="artists",
      color="#3D8BFF", ink="#ffffff", cover="01.jpg", slides=slides("opake", 20), ig="https://www.instagram.com/p/DdHUvlZCMPW/"),
  new("ledania", section="stories", label="Brick Portraits", filter="portraits", group="artists",
      color="#9B2BD6", ink="#ffffff", cover="01.jpg", slides=slides("ledania", 18), ig="https://www.instagram.com/p/Dc_nTCNCB5s/"),
  new("pantone", section="stories", label="Brick Portraits", filter="portraits", group="artists",
      color="#0A3DFF", ink="#ffffff", cover="01.jpg", slides=slides("pantone", 20), ig="https://www.instagram.com/p/DcoG726CJEp/"),
]

def url(s):
    return f'{s["section"]}/{s["slug"]}/' if s["section"] else f'{s["slug"]}/'
