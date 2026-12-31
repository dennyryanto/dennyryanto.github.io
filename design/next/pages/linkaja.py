import kit as K

SUPPORT = [
    K.fig("The support model, before and after",
          K.d_split(("Before", "One queue of agents for everything",
                     [("chat", "Every support request went to the same queue."), ("clock", "Every issue, simple or complex, waited on a person."), ("chart", "Ticket volume grew with users, and so did the cost to serve.")], ""),
                    ("After", "Sorted by what people need",
                     [("layers", "Thousands of past tickets, grouped by what people asked for."), ("bot", "The chatbot solves the common cases."), ("agent", "Complex and sensitive cases reach the right agent, with the history attached.")],
                     "")),
          ""),
    K.fig("Where a support request ends up",
          K.d_share([(72, "Solved by the chatbot, at once", ["Activation", "Limits", "Bills", "General questions"], "bot", True),
                     (28, "Passed to an agent", ["Disputes", "Suspected fraud", "Special cases"], "agent", False)]),
          "The chatbot alone solves about 72% of cases. The other 28% are complex or sensitive, and they go to a person."),
    K.fig("Customer-service cost over twelve months, indexed",
          K.d_line([100, 97, 93, 88, 82, 74, 64, 52, 40, 30, 23, 20], ["Month 1", "Month 12"], "Month 1: index 100", "Month 12: about 20", [100, 50, 20]),
          "Customer-service operating cost, indexed to the first month. The first and last months are the figures. The line between them is drawn to show the direction, not the months in between."),
    K.demo("linkaja-routing", "One of the 28%: a case that needs a person. The customer taps what it is about, and it reaches the right agent with the chat history attached.",
           "lead", K.RED, "The chat is as in the app. On a wide screen, the agent queue beside it is drawn to show where the case lands."),
]

PAYLATER = [
    K.strip([("la-pay1", "Onboarding", "MyPaylater onboarding: an estimated limit of Rp 5.000.000 and a button to activate it"),
             ("la-pay2", "Active limit", "MyPaylater with a limit of Rp 3.750.000 available, three actions and the latest transactions"),
             ("la-pay3", "Application status", "The status of a MyPaylater application, with four steps and the second in progress"),
             ("la-pay4", "Self-service questions", "A help screen for MyPaylater with a search field and four common questions")],
            "Turning it on, checking the limit, following an application and finding an answer each have a screen of their own.", K.RED),
]

HOME = [
    K.strip([("la-before", "Before, redrawn from low-resolution screenshots", "The LinkAja home screen before the revamp: one balance on a red header and a grid of services in one colour"),
             ("la-home", "After, from the live app", "The LinkAja home screen today: three balance cards, four wallet actions and services coloured by family")],
            "The home screen before and after the revamp.", K.RED, "phone", "pairshot"),
    K.fig("What changed on the home screen",
          K.d_tiles([("coins", "Three balances, one glance", "One line of text became three cards you can tap: your balance, your bonus and Easycash loans."),
                     ("eye", "Actions you can see", "Thin type and faint gradients were hard to read on red. The actions are now solid red tiles on white."),
                     ("layers", "One icon system", "Each icon mixed several colours, so every new service took a lot of drawing. Now each group of services has one colour."),
                     ("x", "Nothing in the way", "The payment-method prompt between the balance and the services is gone."),
                     ("tag", "QRIS, front and centre", "The pay button now carries the mark of QRIS, Indonesia's national QR payment standard, instead of a generic code.")], 5), ""),
]

ICONS = [
    K.shot("la-icons", "The home screen icons before, each a gradient of several colours, and the set after, with one colour for each group: telecom, top-ups and bills, transport, finance, fun activities, donations and tax.",
           "A sheet of LinkAja service icons: eight in one colour at the top, then seven rows of tiles, each row in its own colour", "sheet", "lead", K.COOL),
]

SPEC = {
    "slug": "linkaja", "name": "LinkAja",
    "title": "LinkAja, self-service flows that cut customer-service cost. Denny Ryanto",
    "desc": "As Product Design Lead at LinkAja I moved security and account issues into self-service flows, which cut customer-service cost by up to 80%, and co-led the home screen redesign for 70M+ users.",
    "hero": ("linkaja", K.CARDS["linkaja"][3], "68%"),
    "line": "Self-service flows cut customer-service cost by up to 80%, for 70M+ users.",
    "hero_w": "44cqw",
    "facts": [("Role", "Product Design Lead"), ("When", "Sep 2021 to Jun 2023"), ("Product", "An Indonesian e-wallet and payments app used by 70M+ people"),
              ("Scope", "Support, home screen, MyPaylater, chatbot, loyalty"), ("Team", "6 product designers")],
    "intro": "Identity checks, phone number changes and other account issues could only be fixed by an agent, so support cost grew with every new user. Now people fix the common ones in the app, and only complex or sensitive cases go to an agent.",
    "changed": [("Up to 80% lower", "Customer-service cost, after self-service replaced agent tickets."),
                ("About 72%", "Of support cases are solved by the chatbot, without an agent."),
                ("70M+ people", "Reached by the redesigned home screen, which is still in the app today.")],
    "did": ["Led the customer support redesign. Identity checks (KYC), phone number changes and moving to a new phone became self-service.",
            "Co-led the home screen redesign, guided by dashboards and research.",
            "Shipped three things: MyPaylater, a revamp of the AI chatbot, and improvements to the loyalty programs.",
            "Served as UX writer, to keep the brand voice consistent.",
            "Led 6 product designers, and worked between product, business, engineering and research.",
            "Won the Customer Champion Award, for keeping new features from distracting people from what the app is for."],
    "parts": [("support", "Support", "Every issue waited on a person, so cost grew with every new user. I sorted the cases by what people needed, gave the common ones to a chatbot and turned account changes into self-service.", SUPPORT),
              ("paylater", "MyPaylater", "MyPaylater lets people buy now and pay in instalments, without a card. These screens answer the common questions, so people don't need an agent.", PAYLATER),
              ("home", "Home screen", "The old home screen had faint gradients, thin type and icons that took a lot of work to extend. I co-led its revamp for 70M+ users.", HOME),
              ("icons", "Icon set", "53 services in one system. The colour tells you the group.", ICONS)],
}
