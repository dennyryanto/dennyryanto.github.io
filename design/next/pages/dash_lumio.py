import kit as K

DASH = [
    K.shot("dl-table", "The customer table app. Diners browse the menu, order and ask for the bill from the table.",
           "A restaurant menu on a tablet: Trattoria Fiorella, with pizzas as photographs and a column of categories on the left", "tab", "lead", K.WARM),
    K.shot("dl-captain", "The captain and manager app shows every table at once: vacant, occupied, calling or offline.",
           "A grid of twelve tables on a tablet. Some are vacant, some show the number of items ordered, one is calling and one is offline", "tab", "side", K.COOL),
    K.shot("dl-office", "The back office is where a restaurant edits its menu: the dish, its modifiers, its price and whether it is available.",
           "A back-office page for one dish, Bistecca alla Fiorentina, with its photograph, price, preparation time and two groups of modifiers", "browser", "side", K.COOL),
]

LUMIO = [
    K.strip([("dl-net1", "Highways, LED billboard", "A billboard over a highway at dusk, showing the Lumio name"),
             ("dl-net2", "City streets, LED billboard cluster", "A row of upright screens along a city street"),
             ("dl-net3", "Supermarkets, indoor display", "A screen above the fruit in a supermarket"),
             ("dl-net4", "Public transport, transit screen", "Screens inside a train carriage")],
            "Lumio runs on 150+ display locations, and the network is growing.", K.BLUE, "photo", "wide"),
    K.shot("dl-cms", "The Lumio CMS lists every screen in a network, with what each one is playing and how it has been running.",
           "A dashboard of signage screens for a Jakarta network: twelve screens as thumbnails, with counts of displays online, uptime, campaigns and impressions", "browser", "lead", K.BLUE),
]

BOARD = [
    K.fig("Eight years running it, then the board",
          K.d_years([("2016-11", "2024-10", "Dash Inovasi Abadi", "Founder and director", "B2B cloud ordering, POS terminals and loyalty for SME and enterprise brands. 30+ restaurant chains.", None),
                     ("2016-11", "2024-10", "Lumio Inovasi Technology", "VP of Design", "A cloud signage platform that turns screens into measurable revenue. 150+ locations.", None),
                     ("2021-01", None, "Both companies", "Commissioner (board)", "Strategy, governance, financial health and risk, and the primary representative to investors.", None)], 2016, 2027),
          "From 2021 I switched to advisory roles."),
    K.fig("What the board seat covers",
          K.d_tiles([("compass", "Strategy", ""), ("shield", "Risk", ""), ("coins", "Finance", ""), ("doc", "Governance", ""), ("tool", "Operations", ""), ("people", "Investor relations", "")], 6, "names"),
          ""),
]

SPEC = {
    "slug": "dash-lumio", "name": "Dash and Lumio",
    "title": "Dash and Lumio, the product company I founded. Denny Ryanto",
    "desc": "I founded and ran a B2B product company for eight years. Dash is a restaurant ordering platform live across 30+ chains, and Lumio is a signage platform across 150+ locations. I have sat on the board since 2021.",
    "hero": ("dash-hero", K.CARDS["dash-lumio"][3], "74%"),
    "hero_w": "34cqw",
    "line": "I founded and ran a product company for eight years, and have sat on its board since 2021.",
    "facts": [("Role", "Founder and director, VP of Design"), ("When", "Nov 2016 to Oct 2024"), ("Board", "Commissioner since Jan 2021"),
              ("Dash", "Restaurant ordering, live across 30+ chains"), ("Lumio", "Signage platform, 150+ locations")],
    "intro": "Dash is a restaurant ordering platform, with apps for the table, the kitchen, the captain and the back office. Lumio is a cloud platform that gives the owners of digital signage their business metrics and sells their screen time. From 2021 I switched to advisory roles, as commissioner on the board.",
    "changed_h": "In numbers",
    "changed": [("About 200,000", "Diners ordering through Dash every month."),
                ("30+ chains", "Restaurant chains running on the Dash platform."),
                ("150+ locations", "Signage locations on the Lumio network, and growing.")],
    "did": ["Founded Dash Inovasi Abadi and directed it from 2016 to 2024, a B2B product company serving SME and enterprise food, beverage and retail brands.",
            "Set the product vision for the Dash ordering platform: real-time table, kitchen, captain and back-office modules.",
            "As VP of Design at Lumio, designed a cloud platform that gives signage owners business metrics and gets the most revenue from their content slots.",
            "Commissioner at Dash and Lumio since 2021: strategy, governance, financial health and risk."],
    "nav": ["Dash", "Lumio", "Board"],
    "parts": [("dash", "Dash", "A restaurant ordering platform. Every role in the restaurant has its own app, and they share one live picture of the floor.", DASH),
              ("lumio", "Lumio", "A cloud platform for digital signage. It shows the owners of screens how their network performs and sells their screen time.", LUMIO),
              ("board", "Board", "Since 2021 I have sat on the board as commissioner.", BOARD)],
    "css": ".tl.names li{flex-direction:row;align-items:center;gap:12px;padding:14px 16px}.tl.names li .ic{margin:0}.tl.names strong{font-size:16.5px}"
           "@container (max-width: 1180px){.tl.names{grid-template-columns:repeat(3,minmax(0,1fr))}}@container (max-width: 600px){.tl.names{grid-template-columns:repeat(2,minmax(0,1fr))}.tl.names li{flex-direction:column;align-items:flex-start;gap:10px}}",
}
