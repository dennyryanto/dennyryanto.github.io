import kit as K

import pages.home as H

# every build of the lab in one place: the three with pages of their own, then the three told on this page
INDEX = f'''<section id="builds" aria-labelledby="builds-h" style="{K.PAD}; padding-bottom: clamp(72px, 9cqw, 136px)">
<h2 id="builds-h" class="vh">All lab builds</h2>
{K.lab_cards([(K.CARDS[s][0], K.CARDS[s][1], f"img/{K.CARDS[s][2]}.jpg", pos, s + ".html", K.CARDS[s][3]) for s, pos in (("restaurant-os", "50% 60%"), ("space-station", "20% 90%"))]
             + [r[:4] + (r[4].replace("lab.html", ""),) + r[5:] for r in H.LAB], "six")}
</section>'''

NUMBERS = K.lead_grid("In numbers",
                      [("24/7", "Live on GCP, self-hosted, fetching fresh data every 30 minutes."),
                ("1-bit", "An 800×480 e-ink render, dithered to one bit."),
                ("$0", "Cloud subscriptions. Nothing to pay to keep it running.")],
                      "What I did",
                      ["Garmin Connect API: live biometrics, races, sleep and readiness, fetched on a schedule.",
            "A FastAPI fetcher with a SQLite cache, so a Garmin outage never blanks the display.",
            "A Pillow renderer: an 800×480 canvas converted to 1-bit with Floyd–Steinberg dithering.",
            "A TRMNL DIY kit (ESP32) on the nightstand. Designed and built with Claude Code, with images made in ChatGPT and Gemini."])

BRIEF = [
    K.text("<p>A self-hosted service pulls my live Garmin biometrics every 30 minutes and renders a 1-bit athlete brief for a 7.5″ e-ink panel on my nightstand.</p>"),
    K.shot("lab-brief", "The panel is e-ink, so it has no light of its own and reads like paper.",
           "The daily brief on a white e-ink panel, standing on a concrete block in morning sun, with training readiness, body battery, VO2 max, endurance and today's suggested run", "photo", "lead", K.WARM),
    K.strip([("lab-face1", "Face 1: readiness, vitals and today's suggestion", "Training readiness 61, body battery 61, VO2 max 50 and endurance score 5846, with an easy run suggested and recovery beside it"),
             ("lab-face2", "Face 2: weekly volume, the activity calendar and sleep", "Weekly kilometres as bars, a calendar of runs and strength sessions in May 2026, and sleep and endurance on the right")],
            "The screen only has black and white. Every grey is made of black dots.", K.WARM, "eink", "wide"),
    K.fig("The data pipeline",
          K.d_flow([("cloud", "Garmin Connect API", "Live biometrics, races, sleep and readiness, through an unofficial Python client.", False),
                    ("db", "FastAPI fetcher, SQLite cache", "Scheduled pulls. Snapshots are cached, so a Garmin outage never blanks the display.", False),
                    ("layers", "Pillow renderer", "Draws an 800×480 canvas, then converts it to 1-bit with Floyd–Steinberg dithering.", False),
                    ("screen", "ESP32 e-ink panel", "The device polls, downloads the rendered picture and draws it over the home network.", True)]),
          "Rendered on fetch, not on request."),
    K.fig("One day of the panel",
          K.d_ruler([("Refresh", "Every 30 minutes, 04:00 to 22:00 WIB", 4, 22, "ticks"),
                     ("Heartbeat", "Every 5 minutes, all day", 0, 24, "line")]),
          "Overnight the device sleeps and polls less often to save battery."),
    K.fig("Running on GCP",
          K.d_tiles([("cpu", "Compute Engine VM, in Docker", "Ubuntu 24.04 and Docker Compose. Rebuilds keep the SQLite and OAuth token volume intact."),
                     ("clock", "APScheduler cron", "Runs the refresh on the schedule above, every 30 minutes from 04:00 to 22:00 WIB."),
                     ("shield", "Heartbeat and alerts", "A 5-minute heartbeat watches the device. If it goes silent, an outage is logged and an email alert is sent.")], 3), ""),
    NUMBERS,
]

SHOE = [
    K.shot("lab-shoe", "One e-ink shelf label per running shoe. It shows each pair's total mileage, life used and last run, so I know when to retire them.",
           "A small white e-ink label standing on a concrete ledge, showing Nike Alphafly Next% 2 with 342 km in total and a bar for the shoe's life", "photo", "lead", K.WARM),
    K.fig("The same lean pipeline",
          K.d_flow([("doc", "JSON", "Each pair's runs and mileage.", False), ("layers", "Python render", "Run on a schedule.", False),
                    ("wifi", "OpenEPaperLink access point", "An ESP32-S3 that drives the labels over BLE.", False), ("tag", "Shelf label", "One per pair.", True)]), "Built with Claude Code, with images made in ChatGPT and Gemini."),
]

COCKPIT = [
    K.strip([("ck-home", "Home, at a glance", "The home screen, grouped by the question you are asking: recovery, training, today"),
             ("ck-dense", "The same screen, dense", "The same home screen with smaller rows, so more fits"),
             ("ck-hard", "On a hard day", "The home screen on a hard day: readiness 31, with colour only on the readings that depart from normal"),
             ("ck-plan", "Training, plan first", "The training screen: this week's sessions first, then the load behind them")],
            "Dark display glass, fine graduated scales and one blue pointer that always means you, now.", K.BLUE),
    K.text("<p>Endurance training keeps me inside the Garmin ecosystem. Every morning the watch hands me a wall of instruments: readiness, Body Battery, HRV, sleep, training load. Reading it all feels like sitting in a cockpit.</p>"
           "<p>So the question became: what if the app read like a well-set instrument panel? I used AI to widen the exploration. The direction and every call stayed mine.</p>"),
    K.strip([("ck-ready", "Readiness, read off one strip", "Training readiness 86 on a graduated strip from poor to prime, with Body Battery and sleep below"),
             ("ck-status", "Training status, on one map", "A map of training status, with load from low to high across and the VO2 trend down the side. Productive is outlined"),
             ("ck-load", "Training load, week by week", "This week's training load of 720, inside the optimal range across nine weekly values")],
            "Personal concept, not affiliated with Garmin.", K.BLUE),
]

SPEC = {
    "slug": "lab", "name": "Lab",
    "title": "Lab, concepts and R&D made with AI tools. Denny Ryanto",
    "desc": "Concepts and R&D made with AI tools: a restaurant OS, screens for a space station, a time deposit for a folding phone, a self-hosted e-ink athlete panel, a shelf label for each pair of running shoes, and a cockpit concept for Garmin Connect.",
    "hero": ("cockpit-hero", K.CARDS["lab"][3], "75%"),
    "line": "Where I experiment with AI. Concepts and R&D that can turn into real products.",
    "hero_w": "42cqw",
    "facts": [("What", "Concepts and R&D"), ("Builds", "Six"), ("When", "2026"), ("Made with", "Claude Code, ChatGPT, Gemini")],
    "intro": "Six builds so far. Restaurant OS, Space station and Acme Deposit have pages of their own. The daily brief, the shoe tracker and the cockpit are on this page.",
    "index": INDEX,
    "nav": ["Daily brief", "Shoe tracker", "Cockpit"],
    "parts": [("daily-brief", "Garmin daily brief", "A 7.5″ e-ink athlete panel. Python, FastAPI, Pillow, Docker and GCP.", BRIEF),
              ("shoe-tracker", "Shoe tracker", "A companion build on the shoe rack.", SHOE),
              ("cockpit", "Garmin Connect as a cockpit", "A concept in four screens. What if Garmin Connect read like a cockpit?", COCKPIT)],
}
