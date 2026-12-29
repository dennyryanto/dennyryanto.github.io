import kit as K

RULE = [
    K.fig("One rule on every screen",
          K.d_flow([("spark", "The AI proposes", "A briefing, a start time, an answer about a dish.", False),
                    ("doc", "It says why", "Every suggestion stands beside the records that back it.", False),
                    ("person", "A person decides", "One action, and a way to say it is not useful.", True),
                    ("route", "It goes somewhere real", "A supplier, the kitchen or the menu.", False)]),
          "Nothing is ordered, posted or changed until someone approves."),
    K.fig("Each screen fits its place",
          K.d_tiles([("screen", "The owner", "Plans the week at a desk or on a phone."),
                     ("phone", "The guest", "Orders on their own phone, from a code at the table."),
                     ("eye", "The cook", "Reads from a step away, with busy hands.")], 3), ""),
]

OWNER = [
    K.shot("ro-plan", "Monday, 08:10. The week is already drafted, and four things wait for a yes.",
           "The owner's dashboard on Monday morning: an AI briefing with four things to approve before Christmas Eve, each with a time and a button", "browser", "lead", K.WARM),
    K.shot("ro-insight", "A suggestion beside the records that back it. It starts with what to do today, and the charts come after.",
           "An AI suggestion to order by Tuesday 10:00, beside the supplier amounts it rests on", "sheet", "side", K.WARM),
    K.shot("ro-live", "Christmas Eve, 19:40. The same page turns dark for the evening.",
           "The dashboard during Christmas Eve dinner, dark, with sales, guests seated and tables in use on plan", "browser", "side", K.COOL),
]

VOICE = [
    K.shot("ro-voice", "One week of public posts by source, with the rating for each day.",
           "The dashboard's public voice section: 17 Google Maps reviews, 44 Instagram posts and 5 TikTok videos this week, the rating by day, and the themes people mention", "sheet", "lead", K.COOL),
    K.shot("ro-voice-back", "Public posts back a finding from the restaurant's own records. Quotes carry no names, and no profile of a guest is kept.",
           "Two cards that link public posts to findings: 24 mentions of the Bistecca and 11 of panettone, each with one quote", "sheet", "lead", K.COOL),
]

MENU = [
    K.strip([("ro-dish", "Popular today", "The Margherita page of the menu, marked popular today, with an Ask button on the photo"),
             ("ro-ask", "Ask about a dish", "A guest asks whether the Quattro Formaggi has nuts. The menu answers from the recipe and offers to tell the staff about an allergy"),
             ("ro-order", "Where each course is", "Table 12's order, with drinks on their way and the starters and mains in the kitchen")],
            "Guests scan a code at the table, as they already do in Indonesia. This menu also answers their questions, from the recipe.", K.WARM,
            note="Photos: Joanie Simon and Alexey Demidov, Unsplash."),
]

KITCHEN = [
    K.shot("ro-pass", "Red is late or an allergy, amber is due soon, and green is ready.",
           "The kitchen screen: nine order tickets in fixed places, four outlined in red as late and one in amber as due soon, with the stations down the right side", "wall", "lead", K.RED),
    K.fig("Taps only",
          K.d_tiles([("check", "One tap", "One tap moves a ticket on. No swipe, drag, long press or pinch."),
                     ("grid", "No scrolling", "Pages turn with buttons, and tickets never move by themselves."),
                     ("back", "Undo last", "One button that is always there."),
                     ("eye", "Two metres", "Read from two metres, with nothing to type.")], 4), ""),
    K.shot("ro-times", "When to start each dish, so one table's plates are ready together. The ticket's own tap confirms it.",
           "Table 12's ticket with an AI suggestion beside each dish: start the Bistecca now, the Carbonara at 19:55, and the Margherita and Ortolana at 19:57", "wall", "side", K.COOL),
    K.shot("ro-allergy", "An allergy holds the order until the chef releases it.",
           "Table 12's ticket turned over, with a red band for tree nuts and egg, checked by staff at 19:41, and one button: allergy checked, release", "wall", "side", K.RED),
    K.fig("Table 12, minute by minute",
          K.d_log([("19:41", "Staff check the allergy", "Tree nuts and egg, checked at the table.", "past", 0),
                   ("19:44", "The order comes in", "Four mains. It waits for the chef to release it.", "past", 3),
                   ("19:46", "Start the Bistecca now", "The AI suggests it, with the reason: the grill is running behind.", "now", 2),
                   ("19:55", "Start the Carbonara", "Later, so it does not wait at the pass.", "next", 9),
                   ("19:57", "Start the Margherita and the Ortolana", "", "next", 2),
                   ("20:11", "All four plates are ready together", "", "next", 14)]),
          "The times are the ones on the screens above. Each start is confirmed by a tap on the ticket."),
    K.fig("Allergies always end with a person",
          K.d_flow([("chat", "The guest asks", "The menu answers from the recipe and sends the guest to the staff.", False),
                    ("person", "Staff check", "They check at the table.", False),
                    ("lock", "The kitchen holds", "The order waits on the kitchen screen.", False),
                    ("check", "The chef releases", "One button: allergy checked, release.", True)]), ""),
]

SPEC = {
    "slug": "restaurant-os", "name": "Restaurant OS",
    "title": "Restaurant OS, one restaurant on three screens. Denny Ryanto",
    "desc": "A restaurant OS that drafts the decisions and leaves them to people: a dashboard that briefs the owner, a menu guests can ask, and a kitchen screen.",
    "hero": ("kitchen-hero", K.CARDS["restaurant-os"][3], "88%"),
    "line": "A restaurant OS that drafts the decisions and leaves them to people.",
    "hero_w": "33cqw",
    "facts": [("Screens", "Owner dashboard, guest menu, kitchen screen"), ("When", "2026"), ("Made with", "Claude Code"), ("Data", "Illustrative")],
    "intro": "One restaurant on three screens: a dashboard that briefs the owner, a menu guests can ask, and a kitchen screen. The AI proposes and says why. Nothing is ordered, posted or changed until someone approves.",
    "did_h": "What holds on every screen",
    "did": ["The AI proposes, a person decides, and the result goes somewhere real, such as a supplier, the kitchen or the menu.",
            "Every suggestion stands beside the records that back it, with one action and a way to say it is not useful.",
            "Allergies always end with a person. The menu sends guests to the staff, and the kitchen holds the order until the chef releases it.",
            "Each screen fits its place: the owner plans the week at a desk or on a phone, the guest orders on their own phone, and the cook reads from a step away with busy hands."],
    "nav": ["Rule", "Dashboard", "Voice", "Menu", "Kitchen"],
    "parts": [("rule", "One rule", "The AI proposes, a person decides, and the result goes somewhere real.", RULE),
              ("dashboard", "Owner dashboard", "It starts with what to do today, and the charts come after.", OWNER),
              ("voice", "Public voice", "Part of the dashboard. The AI reads what people say in public on Google, Instagram and TikTok, groups it into themes, and keeps it apart from the restaurant's own records.", VOICE),
              ("menu", "Guest menu", "A menu on the guest's own phone that answers questions about a dish.", MENU),
              ("kitchen", "Kitchen screen", "Taps only, with nothing to type and nothing to scroll.", KITCHEN)],
}
