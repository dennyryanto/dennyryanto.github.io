"""The landing: what the moodboard generator draws, with the links and the list of work of a real site."""

DASH = ("Dash and Lumio", "dash", "night", "left", "58%", "The product company I founded. Restaurant ordering across 30+ chains, and signage screens across 150+ locations.",
        "Founder and director, VP of Design, 2016 to 2024", "The Dash table menu on a tablet, leaning on a concrete wall above a bench, in warm evening light")
REST = [("Chrona", "A social calendar that drafts the plan for you, built with multi-agent Claude Code.", "My own product, 2025 to now"),
        ("Decision desk", "A workflow that cleans siloed data and puts one clear call in front of the operator.", "Client work as an independent consultant, 2025 to now"),
        ("Lab builds", "Personal builds made with Claude Code: an e-ink athlete panel, shoe labels and a Garmin cockpit concept.", "Personal, 2025 to now"),
        ("Appsindo", "A software house and agency. Apps for Genki Sushi, Foodhall, Summarecon Malls and MATA2.", "Lead UI/UX Designer, 2011 to 2016")]


def apply(L):
    bar = L.bar
    if getattr(bar, "site", False): return

    def site_bar(kind="home", links=None, signs=None):
        return bar(kind, links or [("Work", "#work"), ("More work", "#more"), ("About", "about.html"), ("Contact", "#contact")], signs)
    site_bar.site = True
    L.bar = site_bar
    # Dash and Lumio moves up from the list to a band of its own once its room is rendered
    if "band-dash" in L.PICS and not any(r[1] == "dash" for r in L.ROOMS):
        L.ROOMS.insert(2, DASH)
        L.BAND["dash"] = "34cqw"
        L.REST[:] = REST
    else:
        L.REST[:] = [r for r in L.REST if r[0] == "Dash and Lumio"] + REST


CAREER = [("2011-07", "2016-09", 0, "Appsindo", "Lead UI/UX Designer", "about.html#earlier-work"),
          ("2016-11", "2024-10", 0, "Dash and Lumio", "Founder and director, VP of Design", "dash-lumio.html"),
          ("2021-09", "2023-06", 1, "LinkAja", "Product Design Lead", "linkaja.html"),
          ("2024-06", "2025-11", 1, "Komunal", "Senior Manager, Product Design and PM oversight", "komunal.html"),
          ("2025-11", None, 1, "Independent", "Product and AI Design Consultant", "ai.html"),
          ("2021-01", None, 2, "Board of Dash and Lumio", "Commissioner", "dash-lumio.html#board")]


def career(K, body):
    """the fifteen years as one line, under the paragraph that sums them up; every bar opens its page"""
    strip = f'<div class="see home-years">{K.d_career(CAREER, 2011, 2027)}<p><a href="about.html">About me{K.icon("go")}</a></p></div>'
    a = body.index('<div id="about"'); z = body.index("</p>", a) + len("</p>")
    return body[:z] + "\n" + strip + body[z:]


CSS = ("@container (max-width: 720px){#dash-and-lumio{background:#121110}#dash-and-lumio > .band-tall{top:24%;height:76%}"
       "#dash-and-lumio > .band-veil{background:linear-gradient(180deg,#121110 0,#121110 24%,rgba(18,17,16,.78) 31%,rgba(18,17,16,0) 50%)}}"
       ".home-years{margin-top:clamp(40px,5cqw,72px)}"
       ".home-years p{margin:18px 0 0;font-size:17px;line-height:1.3}.home-years p a{display:inline-flex;gap:8px;align-items:center;color:#CFC7BB;text-decoration:none}"
       ".home-years p a:hover{color:#F4EEE4}")
