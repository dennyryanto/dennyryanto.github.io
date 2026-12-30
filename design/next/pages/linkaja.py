import kit as K

SUPPORT = [
    K.fig("Customer-service cost over twelve months, indexed",
          K.d_line([100, 97, 93, 88, 82, 74, 64, 52, 40, 30, 23, 20], ["Month 1", "Month 12"], "Month 1: index 100", "Month 12: about 20", [100, 50, 20]),
          "Customer-service operating cost, indexed to the first month. The first and last months are the figures. The line between them is drawn to show the direction, not the months in between."),
    K.fig("The support model, before and after",
          K.d_split(("Before", "One queue of agents for everything",
                     [("chat", "Every support request went to the same queue."), ("clock", "Every issue, simple or complex, waited on a person."), ("chart", "Ticket volume grew with users, and so did the cost to serve.")], ""),
                    ("After", "Cases mapped by intent, then routed",
                     [("layers", "Thousands of past tickets clustered by intent."), ("bot", "Mapped, high-frequency cases are solved in the app."), ("agent", "Complex and sensitive cases reach the right agent, with the history attached.")],
                     "Routed by intent, not a blanket bot.")),
          ""),
    K.fig("Where a support request ends up",
          K.d_share([(72, "Solved by the chatbot, at once", ["Aktivasi", "Limit", "Tagihan", "FAQ umum"], "bot", True),
                     (28, "Escalated to an agent", ["Sengketa", "Indikasi fraud", "Kasus khusus"], "agent", False)]),
          "About 72% of cases are mapped and frequent, and the app solves them. About 28% are complex or sensitive, and they go to a person."),
    K.demo("linkaja-routing", "The support chat offers its options as an inline card. One tap is classified, and the case reaches the right agent with the history attached.",
           "lead", K.RED, "The chat is as in the app. The agent queue beside it is drawn to show where the case lands."),
]

PAYLATER = [
    K.strip([("la-pay1", "Onboarding", "MyPaylater onboarding: an estimated limit of Rp 5.000.000 and a button to activate it"),
             ("la-pay2", "Active limit", "MyPaylater with a limit of Rp 3.750.000 available, three actions and the latest transactions"),
             ("la-pay3", "Application status", "The status of a MyPaylater application, with four steps and the second in progress"),
             ("la-pay4", "Self-service questions", "A help screen for MyPaylater with a search field and four common questions")],
            "Activating, checking a limit, following an application and finding an answer each have a screen of their own, so none of them needs a ticket.", K.RED),
]

HOME = [
    K.strip([("la-before", "Before, redrawn from low-resolution screenshots", "The LinkAja home screen before the revamp: one balance on a red header and a grid of services in one colour"),
             ("la-home", "After, from the live app", "The LinkAja home screen today: three balance cards, four wallet actions and services coloured by family")],
            "The home screen before and after the revamp. The one on the right is still the design in the app today.", K.RED, "phone", "pairshot"),
    K.fig("What changed on the home screen",
          K.d_tiles([("coins", "Three balances, one glance", "One balance line on red became three equal cards you can tap: Saldo, bonus and Easycash."),
                     ("eye", "Actions you can see", "Thin white outlines on red became solid red tiles on white."),
                     ("layers", "One icon system", "Glyphs in a single gradient became tiles coloured by family."),
                     ("x", "Nothing in the way", "The payment-method prompt between the balance and the services is gone."),
                     ("tag", "QRIS, front and centre", "A generic QR glyph on the pay button became the national QRIS mark.")], 5), ""),
]

ICONS = [
    K.shot("la-icons", "The home screen icons before, in one gradient, and the set after, coloured by family: Telekomunikasi, Beli/Bayar Tagihan, Transportasi, Keuangan, Aktivitas Seru, Dana Sosial and Pajak.",
           "A sheet of LinkAja service icons: eight in one colour at the top, then seven rows of tiles, each row in its own colour", "sheet", "lead", K.COOL),
]

SPEC = {
    "slug": "linkaja", "name": "LinkAja",
    "title": "LinkAja, self-service flows that cut customer-service cost. Denny Ryanto",
    "desc": "As Product Design Lead at LinkAja I moved security and account issues into self-service flows, which cut customer-service cost by up to 80%, and co-led the home screen redesign for 70M+ users.",
    "hero": ("linkaja", K.CARDS["linkaja"][3], "68%"),
    "line": "Self-service flows cut customer-service cost by up to 80%, for 70M+ users.",
    "hero_w": "44cqw",
    "facts": [("Role", "Product Design Lead"), ("When", "Sep 2021 to Jun 2023"), ("Product", "An e-wallet and payments app used by 70M+ people"),
              ("Scope", "Support, home screen, MyPaylater, chatbot, loyalty"), ("Recognition", "Customer Champion Award")],
    "intro": "Security and account issues could only be fixed by an agent, so support cost grew with every new user. Self-service flows and intent routing broke that link.",
    "changed": [("Up to 80% lower", "Customer-service cost, after self-service replaced agent tickets."),
                ("About 72%", "Of support cases are now solved in the app, without an agent."),
                ("70M+ people", "Reached by the redesigned home screen.")],
    "did": ["Led the Customer Touch Point revamp. Self-service security and account flows replaced agent tickets.",
            "Co-led the home screen redesign, driven by dashboards and research.",
            "Shipped MyPaylater, a revamp of the conversational AI chatbot and the loyalty programs.",
            "Served as UX writer, to keep the brand voice consistent.",
            "Led designers across features, and bridged PMs, business, engineering and research."],
    "parts": [("support", "Support", "Every issue waited on a person, so cost grew with every new user. I mapped the cases by intent and moved the common ones into the app.", SUPPORT),
              ("paylater", "MyPaylater", "Self-service screens that absorb the volume.", PAYLATER),
              ("home", "Home screen", "The home screen revamp I co-led for 70M+ users. It is still the design in the app today.", HOME),
              ("icons", "Icon set", "53 services in one system.", ICONS)],
}
