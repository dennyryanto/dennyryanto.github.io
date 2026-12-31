"""The landing: what the moodboard generator draws, with the links and the list of work of a real site."""
import folds

DASH = ("Dash and Lumio", "dash", "night", "left", "58%", "The product company I founded. Restaurant ordering across 30+ chains, and signage screens across 150+ locations.",
        "Founder and director, VP of Design, 2016 to 2024", "The Dash table menu on a tablet, leaning on a concrete wall above a bench, in warm evening light")
CHRONA = ("Chrona", "chrona-hero", "day", "left", "62%", "A social calendar that finds when your friends are free, and drafts the plan.",
          "Co-founder, 2025 to now", "The Chrona day view on a phone, with a suggested birthday brunch at the top, leaning on a concrete wall above a block, in late sun")
REST = [("Decision desk", "A workflow that cleans siloed data and puts one clear call in front of the operator.", "Client work as an independent consultant, 2025 to now"),
        ("Appsindo", "A software house and agency. Apps for Genki Sushi, Foodhall, Summarecon Malls and MATA2.", "Lead UI/UX Designer, 2011 to 2016")]


PICS = {"Decision desk": ("img/desk.jpg", "45% 62%"),
        "Appsindo": ("img/ap-genki.jpg", "50% 50%")}


def apply(L):
    L.REST_PICS.update(PICS)
    bar = L.bar
    if getattr(bar, "site", False): return

    def site_bar(kind="home", links=None, signs=None):
        return bar(kind, links or [("Work", "#work"), ("Lab", "#lab"), ("About", "about.html"), ("Contact", "#contact")], signs)
    site_bar.site = True
    L.bar = site_bar
    # Dash and Lumio moves up from the list to a band of its own once its room is rendered
    if "band-dash" in L.PICS and not any(r[1] == "dash" for r in L.ROOMS):
        L.ROOMS.insert(2, DASH); L.ROOMS.insert(3, CHRONA)
        L.BAND["dash"], L.BAND["chrona-hero"], L.VEIL["chrona-hero"] = "34cqw", "40cqw", ".4"
        L.REST[:] = REST
    else:
        L.REST[:] = [r for r in L.REST if r[0] == "Dash and Lumio"] + REST


# the lab has a part of its own on the landing, between the work and the list: four builds with their pictures
LAB = [("Acme Deposit", "A banking concept that keeps track of time deposits, on a phone that folds.", "img/acme-hero.jpg", "74% 60%", "acme-deposit.html",
        "The deposit list and one deposit on a half folded phone, standing open like a book on a concrete step in warm lamp light"),
       ("Garmin daily brief", "A 7.5\u2033 e-ink athlete panel on my nightstand, fed by my live Garmin data.", "img/lab-brief.jpg", "46% 50%", "lab.html#daily-brief",
        "The daily brief on a white e-ink panel, standing on a concrete block in morning sun"),
       ("Shoe tracker", "One e-ink shelf label per running shoe: mileage, life used and last run.", "img/lab-shoe.jpg", "56% 50%", "lab.html#shoe-tracker",
        "A small white e-ink label standing on a concrete ledge, showing 342 km for one pair of shoes"),
       ("Cockpit", "A concept in four screens. What if Garmin Connect read like a cockpit?", "img/cockpit.jpg", "66% 55%", "lab.html#cockpit",
        "The cockpit concept's home screen on a phone, leaning on a concrete pier")]


# the same four as bands of the cascade: name, picture, its focus on a phone, what it is and its year, beside the name, how wide the words run, how far the wall under them is darkened
STACK = [("Acme Deposit", "acme-hero", "74%", "Mobile banking concept, 2026", "38cqw", ".3"), ("Garmin daily brief", "lab-brief", "46%", "Training and recovery at a glance, 2026", "40cqw", ".5"), ("Shoe tracker", "lab-shoe", "56%", "Running shoe mileage and wear, 2026", "38cqw", ".2"),
         ("Cockpit", "cockpit", "50%", "Garmin Connect redesign concept, 2026", "38cqw", "0")]


def lab(K, body):
    """all six builds as one cascade under the Lab heading: the three with a page of their own, then the three told on the lab page"""
    import gen_landing as L
    a = body.index('<a class="band g-night" id="restaurant-os"'); z = body.index("</a>", body.index('id="space-station"')) + 4
    bands = body[a:z]; body = body[:a] + body[z:]
    n = body.count('<a class="band '); m = 2 + len(STACK)
    body = body.replace(f"--n: {n + 2};", f"--n: {n};").replace(f"--ft: --f{n}", "--ft: --none")
    for i in range(2): bands = bands.replace(f"--i: {n + i}; --n: {n + 2};", f"--i: {i}; --n: {m};")
    for who in ("AI that helps run a restaurant, 2026", "Crew status and health screens, 2026"):
        bands = bands.replace('<span class="band-who">Lab</span>', f'<span class="band-who">{who}</span>', 1)
    for name in K.WITH_AI:
        assert f"{name}</span> <span class=\"band-who\">" in bands, name
        bands = bands.replace(f'{name}</span> <span class="band-who">', f'{name}{K.ai_tag(name)}</span> <span class="band-who">', 1)
    for i, ((name, pic, px, who, tw, veil), row) in enumerate(zip(STACK, LAB), 2):
        L.BAND[pic], L.VEIL[pic] = tw, veil; slug = name.lower().replace(" ", "-")
        b = L.band(n + i, n + m, name, pic, "night", "left", px, row[1], who, row[5])
        bands += "\n" + b.replace(f"--i: {n + i}; --n: {n + m};", f"--i: {i}; --n: {m};").replace(f"#{slug}-case", row[4]).replace("Read the case study", "See the build")
    body = body.replace("--f6\"", ", ".join(["--f6"] + [f"--f{k}" for k in range(7, n + m + 1)] + ["--none"]) + '"', 1)
    sec = f'''<section id="lab" class="c1 home-lab" aria-labelledby="lab-h">
<div class="lab-head lab-in see"><h2 id="lab-h">Lab</h2>
<div><p>Where I experiment with AI. Concepts and R&amp;D, built with Claude Code, that can turn into real products.</p>
<p class="home-more"><a href="lab.html"><span>All lab builds</span>{K.icon("go")}</a></p></div></div>
<div class="cascade">
{bands}
</div>
</section>
'''
    a = body.index('<div id="more"')
    return body[:a] + sec + body[a:].replace('<div id="more" class="c1"', '<div id="more" class="c0"', 1)


CAREER = [("2011-07", "2016-09", 0, "Appsindo", "Lead UI/UX Designer", "about.html#earlier-work"),
          ("2016-11", "2024-10", 0, "Dash and Lumio", "Founder and director, VP of Design", "dash-lumio.html"),
          ("2021-09", "2023-06", 1, "LinkAja", "Product Design Lead", "linkaja.html"),
          ("2024-06", "2025-11", 1, "Komunal", "Senior Manager, Product Design and PM oversight", "komunal.html"),
          ("2025-11", None, 0, "Independent", "Product and AI Design Consultant", "ai.html"),
          ("2021-01", None, 2, "Board of Dash and Lumio", "Commissioner", "dash-lumio.html#board")]


MARK = '<svg aria-label="Anthropic" fill="currentColor" height="9" class="me-mark" role="img" viewBox="2 2 178.6 20" width="80"><path d="M38.247 15.874L29.553 2.338H24.86v19.337h4.002V8.139l8.694 13.536h4.693V2.338h-4.003v13.536zm7.313-9.807h6.487v15.608h4.14V6.067h6.487v-3.73H45.56v3.73zm33.686 3.978h-9.109V2.338h-4.14v19.337h4.14v-7.9h9.109v7.9h4.14V2.338h-4.14v7.707zm13.39-3.978h5.108c2.043 0 3.12.746 3.12 2.155 0 1.408-1.077 2.154-3.12 2.154h-5.107v-4.31zm12.37 2.155c0-3.647-2.679-5.884-7.068-5.884h-9.443v19.337h4.142v-7.57h4.61l4.142 7.57h4.583l-4.586-8.146c2.302-.885 3.62-2.75 3.62-5.307zm12.686 9.91c-3.257 0-5.244-2.32-5.244-6.104 0-3.84 1.987-6.16 5.244-6.16 3.23 0 5.189 2.32 5.189 6.16 0 3.784-1.96 6.105-5.189 6.105zm0-16.132c-5.575 0-9.522 4.144-9.522 10.028 0 5.828 3.947 9.972 9.522 9.972 5.547 0 9.466-4.144 9.466-9.972C127.158 6.144 123.24 2 117.692 2zm22.59 8.929h-5.109V6.067h5.11c2.043 0 3.12.829 3.12 2.43 0 1.603-1.077 2.432-3.12 2.432zm.194-8.591h-9.445v19.337h4.142v-7.017h5.303c4.39 0 7.07-2.32 7.07-6.16 0-3.84-2.68-6.16-7.07-6.16zm35.108 12.839c-.718 1.878-2.153 2.956-4.113 2.956-3.257 0-5.244-2.32-5.244-6.105 0-3.84 1.987-6.16 5.244-6.16 1.96 0 3.395 1.077 4.113 2.955h4.388C178.896 4.68 175.667 2 171.472 2c-5.576 0-9.523 4.144-9.523 10.028 0 5.828 3.947 9.972 9.522 9.972 4.223 0 7.453-2.707 8.529-6.823h-4.416zm-26.39-12.84l7.705 19.338h4.225L153.42 2.338h-4.225zM9.277 14.024l2.636-6.796 2.637 6.796H9.276zm.428-11.685L2 21.675h4.307l1.576-4.06h8.06l1.575 4.06h4.307L14.121 2.338H9.704z"></path></svg>'     # the Anthropic wordmark, as the live site's card has it

CERTS = ["AI-Native SDLC Playbook", "Claude Code 101", "AI Fluency: Framework and Foundations"]


def seal(i):
    """the live site's gold seal (the owner asked for the gold back): a scalloped disc with a tick cut out of it, five layers thick, turning on its axis"""
    edge = "".join(f'<i class="gs-edge" style="--z: {z}px"></i>' for z in (-1, 0, 1))
    return f'<span class="gold-seal" aria-hidden="true" style="--spin-delay: {-.45 * i:.2f}s"><i class="gs-back"></i>{edge}<i class="gs-front"></i></span>'


def card(glass=""):
    """the profile card of the live site as a staff badge laid flat: a plate of this site's glass on a lanyard, with a slot, a clip and a soft glare"""
    certs = "".join(f"<li>{seal(i)}{c}</li>" for i, c in enumerate(CERTS))
    rows = [("Experience", "15+ years in digital product and transformation"), ("Now", "Product and AI design consultant"),
            ("Board", "Commissioner, Dash and Lumio")]
    rows = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in rows)
    # the lanyard: two woven ribbons meet in a crimp, a swivel ring hangs from it and a clasp goes through the badge's slot
    strap = ('<svg class="me-strap" viewBox="0 0 200 230" preserveAspectRatio="xMidYMax meet" aria-hidden="true"><defs>'
             '<pattern id="ms-w" width="4" height="4" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="4" height="4" fill="#77716A"/><rect width="2" height="4" fill="#6A655E"/></pattern>'
             '<linearGradient id="ms-s" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="rgba(255,255,255,.2)"/><stop offset=".3" stop-color="rgba(255,255,255,0)"/><stop offset="1" stop-color="rgba(0,0,0,.34)"/></linearGradient>'
             '<linearGradient id="ms-m" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F6F2EC"/><stop offset=".45" stop-color="#A9A39A"/><stop offset=".6" stop-color="#E4DED5"/><stop offset="1" stop-color="#8D877E"/></linearGradient></defs>'
             '<g><path id="ms-b" d="M150 0 L172 0 L111 172 L91 164 Z" fill="url(#ms-w)"/><path d="M150 0 L172 0 L111 172 L91 164 Z" fill="rgba(0,0,0,.3)"/>'
             '<path d="M28 0 L50 0 L109 164 L89 172 Z" fill="url(#ms-w)"/><path d="M28 0 L50 0 L109 164 L89 172 Z" fill="url(#ms-s)"/>'
             '<path d="M31 0 L92 170 M47 0 L107 165" stroke="rgba(255,255,255,.22)" stroke-width=".8" stroke-dasharray="2.5 2.5" fill="none"/></g>'
             '<rect x="86" y="158" width="28" height="22" rx="3.5" fill="url(#ms-m)"/><path d="M86 165.5h28M86 172.5h28" stroke="rgba(0,0,0,.28)" stroke-width="1"/>'
             '<circle cx="100" cy="188" r="6.5" fill="none" stroke="url(#ms-m)" stroke-width="3"/>'
             '<path d="M95 197 h10 a3 3 0 0 1 3 3 v14 a8 8 0 0 1 -16 0 v-14 a3 3 0 0 1 3 -3 Z" fill="url(#ms-m)"/><path d="M96.5 203 h7 v11 a3.5 3.5 0 0 1 -7 0 Z" fill="#0D0D0E"/></svg>')
    return (f'<div class="me-badge see"><aside class="me-card g-night" data-glass aria-label="Profile" style="{glass}"><i class="me-glare" aria-hidden="true"></i>'
            '<div class="me-top"><img src="img/me.webp" alt="Denny Ryanto" width="116" height="116">'
            '<p><strong>Denny Ryanto</strong><span>Product design leader, Jakarta</span></p></div>'
            f'<dl>{rows}<div><dt>Certified</dt><dd><ul>{certs}</ul><p class="me-by">{MARK}<span>2026</span></p></dd></div></dl></aside></div>')


def career(K, body, glass=""):
    """the paragraph that sums up fifteen years with the profile card beside it, then the years as one line; every bar opens its page"""
    strip = f'<div class="see home-years">{K.d_career(CAREER, 2011, 2027)}</div>'
    a = body.index('<div id="about"'); p = body.index("<p", a); z = body.index("</p>", a) + len("</p>")
    return body[:p] + '<div class="home-top">' + folds.CANVAS + '<div>' + body[p:z] + f'<p class="home-more"><a href="about.html"><span>About me</span>{K.icon("go")}</a></p></div>' + card(glass) + "</div>\n" + strip + body[z:] + "\n" + folds.JS


SEAL = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24'%3E%3Cmask id='m'%3E%3Cpath d='M3.85 8.62a4 4 0 0 1 4.78-4.77 4 4 0 0 1 6.74 0 "
        "4 4 0 0 1 4.78 4.78 4 4 0 0 1 0 6.74 4 4 0 0 1-4.77 4.78 4 4 0 0 1-6.75 0 4 4 0 0 1-4.78-4.77 4 4 0 0 1 0-6.76Z' fill='white' stroke='white' stroke-width='1.6' "
        "stroke-linejoin='round'/%3E%3Cpath d='m8.6 12.2 2.3 2.3 4.6-4.8' fill='none' stroke='black' stroke-width='2.4' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/mask%3E"
        "%3Crect width='24' height='24' fill='white' mask='url%28%23m%29'/%3E%3C/svg%3E")

CSS = (folds.CSS +
       # six bands deep, so the strips of the lab's stack are a little lower, more so in a short window
       "#garmin-daily-brief,#shoe-tracker{background:#6B6863}#shoe-tracker{background:#6C6155}.home-lab .cascade{--S:60px;margin-bottom:0}.home-lab .band-name{padding-top:19px}"
       "@media (max-height: 860px){.home-lab .cascade{--S:52px}.home-lab .band-name{padding-top:15px}}"
       "@container (max-width: 1100px){.home-lab .cascade{--S:60px}.home-lab .band-name{padding-top:8px}}@container (max-width: 720px){.home-lab .cascade{--S:56px}.home-lab .band-name{padding-top:7px}}"
       "@container (min-width: 721px){.home-lab .band-veil{display:block;position:absolute;inset:0;pointer-events:none;background:linear-gradient(90deg,rgba(22,21,20,var(--veil,0)) 0,rgba(22,21,20,var(--veil,0)) calc(var(--tw) - 8%),rgba(22,21,20,0) calc(var(--tw) + 14%))}}"
       "@container (max-width: 720px){:is(#garmin-daily-brief,#shoe-tracker) > .band-tall{top:20%;height:80%}#garmin-daily-brief{--g:109,108,106}#shoe-tracker{--g:113,102,89}"
       ":is(#garmin-daily-brief,#shoe-tracker){background:rgb(var(--g))}:is(#garmin-daily-brief,#shoe-tracker) > .band-veil{background:linear-gradient(180deg,rgba(18,17,16,.5) 0,rgba(18,17,16,.36) 22%,rgba(18,17,16,0) 46%),linear-gradient(180deg,rgb(var(--g)) 0,rgb(var(--g)) 20%,rgba(var(--g),.6) 27%,rgba(var(--g),0) 42%) !important}}"
       "@container (max-width: 720px){#dash-and-lumio{background:#121110}#dash-and-lumio > .band-tall{top:24%;height:76%}"
       "#dash-and-lumio > .band-veil{background:linear-gradient(180deg,#121110 0,#121110 24%,rgba(18,17,16,.78) 31%,rgba(18,17,16,0) 50%)}"
       # Komunal's phone stands taller in its render than the others: its picture starts lower and the wall is carried up behind the words
       "#komunal{background:rgb(165,159,149)}#komunal > .band-tall{top:11%;height:89%}"
       "#komunal > .band-veil{background:linear-gradient(180deg,rgb(165,159,149) 0,rgb(165,159,149) 11%,rgba(165,159,149,.8) 17%,rgba(165,159,149,0) 40%)}}"
       ".home-lab{padding-top:clamp(72px,9cqw,136px)}.lab-in{box-sizing:border-box;max-width:1440px;margin:0 auto;padding:0 clamp(24px,6.7%,96px)}.home-lab .cascade{margin:0 0 clamp(36px,4cqw,64px)}"
       ".lab-head{display:grid;grid-template-columns:minmax(0,3fr) minmax(0,9fr);column-gap:24px;align-items:start;margin-bottom:clamp(32px,4cqw,56px)}.home-lab .lab-head{margin:0 auto clamp(32px,4cqw,56px)}"
       ".lab-head h2{margin:0;font-family:'Mona Sans',sans-serif;font-stretch:125%;font-weight:400;font-size:clamp(30px,3.6cqw,52px);line-height:1.08;letter-spacing:-.012em}"
       ".lab-head p{margin:0;max-width:22em;font-weight:300;font-size:clamp(22px,2.5cqw,36px);line-height:1.22;letter-spacing:-.008em}.lab-head p.home-more{margin-top:clamp(20px,2.2cqw,30px);font-size:17px;line-height:1;font-weight:400;letter-spacing:0;max-width:none}"
       "@container (max-width: 860px){.lab-head{grid-template-columns:minmax(0,1fr);row-gap:16px}}"
       ".home-top{display:grid;grid-template-columns:minmax(0,1fr) minmax(320px,392px);gap:clamp(32px,6cqw,104px);align-items:start}"
       ".me-badge{position:relative}"
       ".me-strap{position:absolute;left:0;right:0;top:0;width:100%;height:230px;overflow:visible;-webkit-mask-image:linear-gradient(rgba(0,0,0,0),#000 38%);mask-image:linear-gradient(rgba(0,0,0,0),#000 38%);filter:drop-shadow(0 6px 8px rgba(0,0,0,.5));z-index:1;pointer-events:none}"
       ".me-card{position:relative;box-sizing:border-box;padding:22px 24px 18px;border-radius:18px !important;overflow:hidden}"
       ".me-slot{position:absolute;left:50%;top:13px;width:58px;height:13px;margin-left:-29px;border-radius:7px;background:#0D0D0E;box-shadow:inset 0 1px 2px rgba(0,0,0,.8),0 1px 0 rgba(255,255,255,.14)}"
       ".me-glare{position:absolute;inset:0;pointer-events:none;background:linear-gradient(112deg,rgba(255,255,255,0) 30%,rgba(255,255,255,.07) 43%,rgba(255,255,255,.015) 52%,rgba(255,255,255,0) 60%)}"
       ".me-top{display:grid;grid-template-columns:76px minmax(0,1fr);align-items:center;gap:18px;margin:0 0 18px}.me-top img{width:76px;height:76px;border-radius:50%;object-fit:cover;box-shadow:0 0 0 1px rgba(255,255,255,.28),0 0 0 5px rgba(255,255,255,.06)}"
       ".me-top p{margin:0;display:grid;gap:6px}.me-top strong{font-stretch:125%;font-weight:600;font-size:23px;line-height:1.1}"
       ".me-top span{font-size:15px;line-height:1.3;color:#E8E0D4}"
       ".me-card dl{margin:0}.me-card dl > div{display:grid;grid-template-columns:84px minmax(0,1fr);gap:12px;padding:10px 0;border-top:1px solid rgba(255,255,255,.14)}"
       ".me-card dl > div:last-child{padding-bottom:4px}"
       ".me-card dt{font-size:15px;line-height:1.45;color:#E8E0D4}.me-card dd{margin:0;font-size:15px;line-height:1.45;font-weight:600}"
       ".me-card ul{list-style:none;margin:0;padding:0;display:grid;gap:8px}.me-card li{display:flex;align-items:center;gap:9px;line-height:1.3}"
       ".me-by{display:flex;align-items:center;gap:8px;margin:12px 0 0;font-size:13px;line-height:1;color:#E8E0D4}.me-mark{display:block;flex:none}"
       ".gold-seal{display:inline-block;flex:none;position:relative;width:18px;height:18px;transform-style:preserve-3d}"
       f".gold-seal > i{{position:absolute;inset:0;-webkit-mask:url(\"{SEAL}\") center / contain no-repeat;mask:url(\"{SEAL}\") center / contain no-repeat;"
       "-webkit-backface-visibility:hidden;backface-visibility:hidden}"
       ".gold-seal > .gs-front,.gold-seal > .gs-back{background:linear-gradient(115deg,#D6A12B 0%,#E8B84A 38%,#F7DC8A 45%,#FFF6D4 50%,#F7DC8A 55%,#E8B84A 62%,#D6A12B 100%) 50% 0 / 320% 100%}"
       ".gold-seal > .gs-front{transform:translateZ(2px)}.gold-seal > .gs-back{transform:translateZ(-2px) rotateY(180deg)}"
       ".gold-seal > .gs-edge{background:#A9781C;transform:translateZ(var(--z));-webkit-backface-visibility:visible;backface-visibility:visible}"
       "@media (prefers-reduced-motion: no-preference){"
       ".gold-seal{animation:gold-spin 5.6s cubic-bezier(.45,0,.2,1) var(--spin-delay,0s) infinite}"
       ".gold-seal > .gs-front,.gold-seal > .gs-back{animation:gold-shimmer 3.2s ease-in-out infinite}}"
       "@keyframes gold-shimmer{0%{background-position:100% 0}55%,100%{background-position:0% 0}}"
       "@keyframes gold-spin{0%{transform:perspective(80px) rotateY(0deg)}34%,100%{transform:perspective(80px) rotateY(360deg)}}"
       "@container (max-width: 980px){.home-top{grid-template-columns:minmax(0,1fr)}.me-badge{max-width:392px;margin:0 auto}}"
       # the badge slides in from the side as the page is scrolled: its place follows the scroll, and it is home once a third of it shows
       "#about{overflow-x:clip}"
       "@media (prefers-reduced-motion: no-preference){@supports (animation-timeline: view()){"
       "html.js .me-badge{opacity:1;transform:none;animation:badge-slide linear both;animation-timeline:view();animation-range:entry 0% entry 70%}}}"
       "@keyframes badge-slide{0%{opacity:0;translate:min(46cqw,420px) 0;rotate:5deg}35%{opacity:1}100%{opacity:1;translate:0 0;rotate:0deg}}"
       # a teaser picture for each row of the list of more work. Where there is a pointer it slides in from the right as the row is
       # pointed at, across the whole width behind the row's words, coming out of a blur; the row keeps its height; on a touch screen or a narrow window it is a small picture beside the name
       ".rest-pic{flex:0 0 92px;order:-1;align-self:center;height:60px;border-radius:10px;overflow:hidden;background:#1B1A19;box-shadow:0 0 0 1px rgba(255,255,255,.12)}"
       ".rest-row > span:nth-of-type(2){color:#ABA499;transition:color .3s ease}"
       ".rest-pic img{display:block;width:100%;height:100%;object-fit:cover}.rest-row > span:first-of-type{flex-basis:150px !important}"
       "@media (hover: hover) and (pointer: fine){@container (min-width: 981px){#more{overflow-x:clip}"
       ".rest-row{isolation:isolate}.rest-row:hover,.rest-row:focus-visible{clip-path:inset(0 -100vmax) !important}"
       ".rest-pic{position:absolute;z-index:-1;top:0;bottom:0;left:50%;width:100cqw;height:auto;align-self:stretch;margin-left:-50cqw;-webkit-mask-image:linear-gradient(90deg,rgba(0,0,0,0) 30%,#000 62%);mask-image:linear-gradient(90deg,rgba(0,0,0,0) 30%,#000 62%);border-radius:0;box-shadow:none;background:none;overflow:hidden;opacity:0;pointer-events:none;transition:opacity .35s ease}"
       ".rest-pic img{position:absolute;inset:0 0 0 auto;width:62% !important;filter:blur(18px);scale:1.08;translate:7% 0;transition:filter .7s cubic-bezier(.2,.8,.2,1),scale .7s cubic-bezier(.2,.8,.2,1),translate .7s cubic-bezier(.2,.8,.2,1)}"
       ".rest-pic::after{content:\"\";position:absolute;inset:0;background:linear-gradient(90deg,rgba(13,13,13,.9) 38%,rgba(13,13,13,.7) 62%,rgba(13,13,13,.48) 84%,rgba(13,13,13,.55))}"
       ".rest-row:hover .rest-pic,.rest-row:focus-visible .rest-pic{opacity:1}"
       ".rest-row:hover .rest-pic img,.rest-row:focus-visible .rest-pic img{filter:blur(0);scale:1;translate:0 0}"
       ".rest-pic img[src*=ap-genki]{opacity:.5}.rest-row:hover > span:nth-of-type(2),.rest-row:focus-visible > span:nth-of-type(2){color:#F4EEE4}"
       ".rest-row > span:nth-of-type(3){transition:color .3s ease}.rest-row:hover > span:nth-of-type(3),.rest-row:focus-visible > span:nth-of-type(3){color:#F4EEE4 !important;text-shadow:0 1px 10px rgba(0,0,0,.8)}.rest-row:hover > .ic{color:#fff;filter:drop-shadow(0 1px 6px rgba(0,0,0,.8))}}}"
       "@media (prefers-reduced-motion: reduce){.rest-pic img{transition:none !important;filter:none !important;scale:1 !important;translate:0 0 !important}}"
       # on a phone the door picture, cut tall, showed only one edge of the doorway. There the picture is shown smaller, in the
       # upper half of the window with the whole doorway in view, it fades into the ground below, and the words stand under it
       "@container (max-width: 560px){.door:not(.plain){--H:max(740px,min(100vh,215cqw));--T:60px;--P:calc(var(--H)*.5);--f:.95;--gy:calc(var(--H)*-.52 + var(--T))}"
       ".door:not(.plain) .stage{background:#0D0D0D !important}"
       ".door:not(.plain) .stage .pic{inset:var(--T) auto auto 0 !important;height:var(--P) !important;object-position:95% 0 !important;"
       "-webkit-mask-image:linear-gradient(rgba(0,0,0,0),#000 7%,#000 80%,rgba(0,0,0,0));mask-image:linear-gradient(rgba(0,0,0,0),#000 7%,#000 80%,rgba(0,0,0,0))}"
       ".door:not(.plain) .glass-wall{top:calc(var(--H)*.52) !important}.glass-wall .door-say{max-width:none !important}.door:not(.plain) .stage .pic{translate:none !important}.glass-h{background-image:linear-gradient(104deg,rgba(255,238,208,0) 22%,rgba(255,238,208,.38) 42%,rgba(255,252,245,.8) 50%,rgba(255,238,208,.38) 58%,rgba(255,238,208,0) 78%),linear-gradient(180deg,rgba(255,250,240,.38),rgba(255,250,240,.22)) !important;background-size:90cqw 100%,auto !important;background-position:calc(-38cqw + 330cqw*var(--sc,0)) 0,0 0 !important}.gh{font-size:min(44px,10.6cqw) !important}}"
       "@media (prefers-reduced-motion: reduce){@container (max-width: 560px){.glass-h{background-position:-10cqw 0,0 0 !important}}}"
       ".home-years{margin-top:clamp(40px,5cqw,72px)}"
       ".home-more{margin:clamp(24px,2.6cqw,36px) 0 0;font-size:17px;line-height:1}.home-more a{box-sizing:border-box;height:48px;padding:0 20px 0 22px;border:1px solid rgba(255,255,255,.3);border-radius:24px;transition:background .2s ease,color .2s ease;display:inline-flex;gap:8px;align-items:center;color:#CFC7BB;text-decoration:none}"
       ".home-more a:hover{background:#F1E9DD;color:#141312 !important}")
