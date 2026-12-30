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
    # the lanyard lies flat and runs off the side of the page. Each ribbon is drawn in layers along one path: its shadow, its cut
    # edge, the weave, two rows of stitching, the ribs across it and the light along its middle. The two are sewn down with a bar
    # tack above a metal crimp; the lower one carries a breakaway buckle; a swivel ring and a clasp go through the badge's slot
    strap = ('<svg class="me-strap" viewBox="-40 -190 800 200" width="800" height="200" aria-hidden="true"><defs>'
             '<pattern id="ms-w" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="2.5" height="5" fill="rgba(0,0,0,.2)"/><rect y="2.5" width="5" height=".8" fill="rgba(255,255,255,.1)"/></pattern>'
             '<pattern id="ms-r" width="3" height="3" patternUnits="userSpaceOnUse"><rect width="1" height="3" fill="rgba(0,0,0,.28)"/></pattern>'
             '<linearGradient id="ms-m" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F6F2EC"/><stop offset=".45" stop-color="#A9A39A"/><stop offset=".6" stop-color="#E4DED5"/><stop offset="1" stop-color="#8D877E"/></linearGradient>'
             '<linearGradient id="ms-p" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4A4641"/><stop offset=".5" stop-color="#2B2926"/><stop offset="1" stop-color="#1B1A18"/></linearGradient></defs>'
             '<path d="M0 -34 C-8 -112 86 -150 205 -138 S 450 -96 760 -152" fill="none" stroke="rgba(0,0,0,.4)" stroke-width="23" transform="translate(1.5 3.5)"/><path d="M0 -34 C-8 -112 86 -150 205 -138 S 450 -96 760 -152" fill="none" stroke="#3E3A36" stroke-width="22"/><path d="M0 -34 C-8 -112 86 -150 205 -138 S 450 -96 760 -152" fill="none" stroke="#5B5650" stroke-width="20"/><path d="M0 -34 C-8 -112 86 -150 205 -138 S 450 -96 760 -152" fill="none" stroke="url(#ms-w)" stroke-width="20" opacity=".7"/><path d="M0 -34 C-8 -112 86 -150 205 -138 S 450 -96 760 -152" fill="none" stroke="rgba(255,255,255,.2)" stroke-width="16.4" stroke-dasharray="3.2 2.6"/><path d="M0 -34 C-8 -112 86 -150 205 -138 S 450 -96 760 -152" fill="none" stroke="#5B5650" stroke-width="14.4"/><path d="M0 -34 C-8 -112 86 -150 205 -138 S 450 -96 760 -152" fill="none" stroke="url(#ms-w)" stroke-width="14.4" opacity=".7"/><path d="M0 -34 C-8 -112 86 -150 205 -138 S 450 -96 760 -152" fill="none" stroke="url(#ms-r)" stroke-width="14.4" opacity=".55"/><path d="M0 -34 C-8 -112 86 -150 205 -138 S 450 -96 760 -152" fill="none" stroke="rgba(255,255,255,.1)" stroke-width="5"/>'
             '<g transform="translate(232 -136.5) rotate(4)"><rect x="-19" y="-14" width="38" height="28" rx="5" fill="rgba(0,0,0,.45)" transform="translate(1.5 3)"/><rect x="-19" y="-14" width="38" height="28" rx="5" fill="url(#ms-p)"/>'
             '<rect x="-18.5" y="-13.5" width="37" height="27" rx="4.5" fill="none" stroke="rgba(255,255,255,.22)" stroke-width="1"/><path d="M0 -14v28" stroke="rgba(0,0,0,.6)" stroke-width="1.4"/><path d="M1.2 -13v26" stroke="rgba(255,255,255,.14)" stroke-width="1"/>'
             '<rect x="-13" y="-6" width="8" height="12" rx="2" fill="rgba(0,0,0,.35)"/><rect x="5" y="-6" width="8" height="12" rx="2" fill="rgba(0,0,0,.35)"/></g>'
             '<path d="M0 -34 C0 -92 58 -118 170 -108 S 430 -40 760 -96" fill="none" stroke="rgba(0,0,0,.4)" stroke-width="23" transform="translate(1.5 3.5)"/><path d="M0 -34 C0 -92 58 -118 170 -108 S 430 -40 760 -96" fill="none" stroke="#524D47" stroke-width="22"/><path d="M0 -34 C0 -92 58 -118 170 -108 S 430 -40 760 -96" fill="none" stroke="#78726B" stroke-width="20"/><path d="M0 -34 C0 -92 58 -118 170 -108 S 430 -40 760 -96" fill="none" stroke="url(#ms-w)" stroke-width="20" opacity=".7"/><path d="M0 -34 C0 -92 58 -118 170 -108 S 430 -40 760 -96" fill="none" stroke="rgba(255,255,255,.3)" stroke-width="16.4" stroke-dasharray="3.2 2.6"/><path d="M0 -34 C0 -92 58 -118 170 -108 S 430 -40 760 -96" fill="none" stroke="#78726B" stroke-width="14.4"/><path d="M0 -34 C0 -92 58 -118 170 -108 S 430 -40 760 -96" fill="none" stroke="url(#ms-w)" stroke-width="14.4" opacity=".7"/><path d="M0 -34 C0 -92 58 -118 170 -108 S 430 -40 760 -96" fill="none" stroke="url(#ms-r)" stroke-width="14.4" opacity=".55"/><path d="M0 -34 C0 -92 58 -118 170 -108 S 430 -40 760 -96" fill="none" stroke="rgba(255,255,255,.1)" stroke-width="5"/>'
             '<path d="M-8 -60 l16 -7 M-8 -66 l16 -7 M-7 -72 l16 -7 M-8 -67 l16 7 M-7 -73 l16 7" stroke="rgba(255,255,255,.34)" stroke-width="1.1" stroke-linecap="round"/>'
             '<rect x="-14" y="-52" width="28" height="22" rx="3.5" fill="rgba(0,0,0,.4)" transform="translate(1 2.5)"/><rect x="-14" y="-52" width="28" height="22" rx="3.5" fill="url(#ms-m)"/><path d="M-14 -44.5h28M-14 -37.5h28" stroke="rgba(0,0,0,.28)" stroke-width="1"/><path d="M-12 -50.5h24" stroke="rgba(255,255,255,.7)" stroke-width="1"/><circle cx="0" cy="-41" r="1.8" fill="#6E6860"/><circle cx="-.5" cy="-41.5" r=".8" fill="#F6F2EC"/>'
             '<circle cx="0" cy="-22" r="6.5" fill="none" stroke="url(#ms-m)" stroke-width="3"/><path d="M-5.6 -25.5 a6.5 6.5 0 0 1 8 -2.6" fill="none" stroke="rgba(255,255,255,.8)" stroke-width="1" stroke-linecap="round"/>'
             '<path d="M-5 -13 h10 a3 3 0 0 1 3 3 v14 a8 8 0 0 1 -16 0 v-14 a3 3 0 0 1 3 -3 Z" fill="url(#ms-m)"/><path d="M-3.5 -7 h7 v11 a3.5 3.5 0 0 1 -7 0 Z" fill="#0D0D0E"/><path d="M-6.4 -9.5 v13.5 a6.4 6.4 0 0 0 3 5.4" fill="none" stroke="rgba(255,255,255,.75)" stroke-width="1" stroke-linecap="round"/><path d="M-5 -8.5 h10" stroke="rgba(0,0,0,.3)" stroke-width="1"/></svg>')
    return (f'<div class="me-badge see">{strap}<aside class="me-card g-night" data-glass aria-label="Profile" style="{glass}"><i class="me-slot" aria-hidden="true"></i><i class="me-glare" aria-hidden="true"></i>'
            '<div class="me-top"><img src="img/me.webp" alt="Denny Ryanto" width="116" height="116">'
            '<p><strong>Denny Ryanto</strong><span>Product design leader, Jakarta</span></p></div>'
            f'<dl>{rows}<div><dt>Certified</dt><dd><ul>{certs}</ul><p class="me-by">{MARK}<span>2026</span></p></dd></div></dl></aside></div>')


def career(K, body, glass=""):
    """the paragraph that sums up fifteen years with the profile card beside it, then the years as one line; every bar opens its page"""
    strip = f'<div class="see home-years">{K.d_career(CAREER, 2011, 2027)}<p><a href="about.html">About me{K.icon("go")}</a></p></div>'
    a = body.index('<div id="about"'); p = body.index("<p", a); z = body.index("</p>", a) + len("</p>")
    return body[:p] + '<div class="home-top">' + body[p:z] + card(glass) + "</div>\n" + strip + body[z:]


SEAL = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24'%3E%3Cmask id='m'%3E%3Cpath d='M3.85 8.62a4 4 0 0 1 4.78-4.77 4 4 0 0 1 6.74 0 "
        "4 4 0 0 1 4.78 4.78 4 4 0 0 1 0 6.74 4 4 0 0 1-4.77 4.78 4 4 0 0 1-6.75 0 4 4 0 0 1-4.78-4.77 4 4 0 0 1 0-6.76Z' fill='white' stroke='white' stroke-width='1.6' "
        "stroke-linejoin='round'/%3E%3Cpath d='m8.6 12.2 2.3 2.3 4.6-4.8' fill='none' stroke='black' stroke-width='2.4' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/mask%3E"
        "%3Crect width='24' height='24' fill='white' mask='url%28%23m%29'/%3E%3C/svg%3E")

CSS = ("@container (max-width: 720px){#dash-and-lumio{background:#121110}#dash-and-lumio > .band-tall{top:24%;height:76%}"
       "#dash-and-lumio > .band-veil{background:linear-gradient(180deg,#121110 0,#121110 24%,rgba(18,17,16,.78) 31%,rgba(18,17,16,0) 50%)}"
       # Komunal's phone stands taller in its render than the others: its picture starts lower and the wall is carried up behind the words
       "#komunal{background:rgb(165,159,149)}#komunal > .band-tall{top:11%;height:89%}"
       "#komunal > .band-veil{background:linear-gradient(180deg,rgb(165,159,149) 0,rgb(165,159,149) 11%,rgba(165,159,149,.8) 17%,rgba(165,159,149,0) 40%)}}"
       ".home-top{display:grid;grid-template-columns:minmax(0,1fr) minmax(300px,348px);gap:clamp(32px,6cqw,104px);align-items:start}"
       ".me-badge{--pt:120px;position:relative;padding-top:var(--pt);margin-top:-60px;rotate:-1.2deg;transform-origin:50% calc(var(--pt) - 20px)}.me-badge::before{content:\"\";position:absolute;left:-7px;right:-7px;top:calc(var(--pt) - 7px);bottom:-7px;border-radius:24px;border:1px solid rgba(255,255,255,.2);background:linear-gradient(160deg,rgba(255,255,255,.07),rgba(255,255,255,.02) 40%,rgba(255,255,255,.05));box-shadow:inset 0 1px 0 rgba(255,255,255,.3),inset 0 -1px 0 rgba(0,0,0,.4),1px 2px 0 rgba(255,255,255,.08),2px 4px 0 rgba(0,0,0,.35),0 8px 16px rgba(0,0,0,.45),0 34px 70px rgba(0,0,0,.6)}"
       ".me-strap{position:absolute;left:calc(50% - 40px);top:-56px;width:800px;height:200px;max-width:none;overflow:visible;z-index:1;pointer-events:none;filter:drop-shadow(0 6px 8px rgba(0,0,0,.5))}#about{overflow-x:clip}"
       ".me-card{position:relative;box-sizing:border-box;padding:50px 24px 20px;border-radius:18px !important;overflow:hidden}"
       ".me-slot{position:absolute;left:50%;top:13px;width:58px;height:13px;margin-left:-29px;border-radius:7px;background:#0D0D0E;box-shadow:inset 0 2px 3px rgba(0,0,0,.9),0 1px 0 rgba(255,255,255,.2),0 0 0 2.5px rgba(255,255,255,.07),0 0 0 3.5px rgba(0,0,0,.3)}"
       ".me-glare{position:absolute;inset:0;pointer-events:none;border-radius:inherit;box-shadow:inset 0 1px 0 rgba(255,255,255,.34),inset 1px 0 0 rgba(255,255,255,.1),inset 0 -1px 0 rgba(0,0,0,.5);background:linear-gradient(112deg,rgba(255,255,255,0) 24%,rgba(255,255,255,.09) 36%,rgba(255,255,255,.02) 45%,rgba(255,255,255,0) 52%,rgba(255,255,255,0) 66%,rgba(255,255,255,.045) 72%,rgba(255,255,255,0) 79%),repeating-linear-gradient(0deg,rgba(255,255,255,.022) 0 1px,rgba(255,255,255,0) 1px 3px)}"
       ".me-top{display:grid;justify-items:center;text-align:center;gap:16px;margin:0 0 20px}.me-top img{width:116px;height:116px;border-radius:50%;object-fit:cover;box-shadow:0 0 0 1px rgba(255,255,255,.34),0 0 0 6px rgba(255,255,255,.06),0 0 0 7px rgba(255,255,255,.1),0 6px 14px rgba(0,0,0,.45)}"
       ".me-top p{margin:0;display:grid;gap:6px}.me-top strong{font-stretch:125%;font-weight:600;font-size:25px;line-height:1.1}"
       ".me-top span{font-size:15px;line-height:1.3;color:#E8E0D4}"
       ".me-card dl{margin:0}.me-card dl > div{display:grid;grid-template-columns:84px minmax(0,1fr);gap:12px;padding:13px 0;border-top:1px solid rgba(255,255,255,.14)}"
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
       "@container (max-width: 980px){.home-top{grid-template-columns:minmax(0,1fr)}.me-badge{--pt:150px;max-width:334px;margin:0 auto}.me-strap{top:-26px}}"
       ".home-years{margin-top:clamp(40px,5cqw,72px)}"
       ".home-years p{margin:18px 0 0;font-size:17px;line-height:1.3}.home-years p a{display:inline-flex;gap:8px;align-items:center;color:#CFC7BB;text-decoration:none}"
       ".home-years p a:hover{color:#F4EEE4}")
