import kit as K

DESK = [
    K.demo("ai-decision-desk", "A weekly replenishment run. Four siloed sources go in, are cleaned and checked, and one high-confidence call comes out for the operator to approve.",
           "lead", K.COOL, "The run is illustrative. The client's data is not shown."),
    K.fig("From data to a decision",
          K.d_flow([("db", "Four sources", "Legacy ERP orders, CRM accounts, warehouse sheets and POS exports.", False),
                    ("layers", "Clean and validate", "Duplicates are removed and stock units are reconciled before anything is decided.", False),
                    ("chart", "Demand signals", "Cover is compared against lead time and the sales trend for each unit.", False),
                    ("split", "Confidence check", "A call at 0.80 or above goes to the operator. A lower one goes to a planner.", False),
                    ("check", "One call to approve", "The operator reads one recommendation and approves it or sends it to review.", True)]),
          "The AI proposes, and a person decides. Low-confidence calls wait for a planner and are skipped in the run."),
]

CHRONA = [
    K.demo("ai-chrona", "Chrona reads your week and your circle's availability, then drafts the plan in one tap. A second tap sends it.", "side", K.WARM),
    K.fig("How Chrona works",
          K.d_tiles([("people", "Circles", "Group the people who matter, such as an inner circle or a weekend crew. Each circle has its own colour across the app."),
                     ("spark", "AI-drafted plans", "When a circle is free at the same time, Chrona proposes a plan with a time and a place, ready to send."),
                     ("clock", "Drift nudges", "Chrona notices when you have not seen a circle in a while and prompts you to meet."),
                     ("cal", "Year in review", "A full-year view shows your social rhythm and which circles you saw each month.")], 4), ""),
    K.fig("The habit loop",
          K.d_loop([("spark", "Plan", "The AI drafts the plan.", False), ("person", "Show up", "The target is more than 60% of plans completed.", False),
                    ("loop", "Repeat", "The target is more than 40% retention.", False)], "Every week"),
          "The North Star is the share of invites sent through Chrona. The two figures are targets, not results."),
    K.fig("The engine",
          K.d_merge([("cal", "Your week"), ("people", "When the circle is free"), ("db", "Social memory")],
                    ("spark", "Chrona plans it", "The AI drafts a plan from the three."),
                    ("check", "Invite sent", "In under 120 seconds, and the plan lands on the calendar.")), ""),
]

SPEC = {
    "slug": "ai", "name": "Independent consulting",
    "title": "Decision desk and Chrona, products built with AI in the loop. Denny Ryanto",
    "desc": "Since 2025 I consult on product and AI design. Two builds: a data-to-decision workflow for a client, and Chrona, my own AI-first social planning app, built with multi-agent Claude Code.",
    "hero": ("desk-hero", K.CARDS["ai"][3], "84%"),
    "hero_w": "42cqw",
    "line": "Two products built with AI in the loop. One ends in a single call for a person to approve. The other drafts the plan for you.",
    "facts": [("Role", "Product and AI design consultant"), ("When", "Nov 2025 to now"), ("Decision desk", "Client work"), ("Chrona", "My own product"),
              ("Built with", "Multi-agent Claude Code")],
    "intro": "A data-to-decision workflow puts live, AI-driven decisions in front of the people running a business. Chrona is an AI-first social planning app, built with multi-agent Claude Code. I also advise businesses and coach designers on AI in their daily work.",
    "changed_h": "In short",
    "changed": [("Concept to software", "Products taken from an idea to working software with Claude Code."),
                ("Three certificates", "From Anthropic: AI-Native SDLC Playbook, Claude Code 101, and AI Fluency: Framework and Foundations."),
                ("Agentic workflows", "Multi-agent builds with specialist sub-agents, connected through MCP.")],
    "did": ["Enterprise AI: a data-to-decision workflow that validates and cleans siloed legacy data, then puts live decisions in front of the people running the business.",
            "Agentic orchestration: multi-agent Claude Code builds with specialist sub-agents for brand, exploration, prototyping and shipping.",
            "Chrona: I owned the design system, the AI interaction model and the Claude Code prototype.",
            "Advisory and mentorship: AI-augmented UX strategy and design systems for businesses, and coaching designers on AI tooling."],
    "nav": ["Decision desk", "Chrona"],
    "parts": [("decision-desk", "Decision desk", "Client work. Four data sources that never met are cleaned and compared, and the operator gets one call to approve.", DESK),
              ("chrona", "Chrona", "My own product. A social calendar for people who want to see their friends more often and spend less time planning it.", CHRONA)],
}
