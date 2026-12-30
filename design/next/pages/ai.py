import kit as K

DESK = [
    K.demo("ai-decision-desk", "A weekly replenishment run. Four siloed sources go in, are cleaned and checked, and one high-confidence call comes out for the operator to approve.",
           "lead", K.COOL, "The run is illustrative. The client's data is not shown."),
    K.fig("From data to a decision",
          K.d_many([("db", "Legacy ERP orders"), ("db", "CRM accounts"), ("db", "Warehouse sheets"), ("db", "POS exports")],
                   [("layers", "Clean and validate", "Duplicates are removed and stock units are reconciled before anything is decided."),
                    ("chart", "Demand signals", "Cover is compared against lead time and the sales trend for each unit."),
                    ("split", "Confidence check", "A call at 0.80 or above goes to the operator. A lower one goes to a planner.")],
                   ("check", "One call to approve", "The operator reads one recommendation and approves it or sends it to review.")),
          "The AI proposes, and a person decides. Low-confidence calls wait for a planner and are skipped in the run."),
]

SPEC = {
    "slug": "ai", "name": "Independent consulting",
    "title": "Decision desk, and independent consulting on product and AI design. Denny Ryanto",
    "desc": "Since 2025 I consult on product and AI design. The Decision desk is a data-to-decision workflow for a client, built with AI in the loop.",
    "hero": ("desk-hero", K.CARDS["ai"][3], "84%"),
    "hero_w": "42cqw",
    "line": "Siloed data goes in, and one clear call comes out for a person to approve.",
    "facts": [("Role", "Product and AI design consultant"), ("When", "Nov 2025 to now"), ("Decision desk", "Client work"),
              ("Built with", "Multi-agent Claude Code")],
    "intro": "A data-to-decision workflow puts live, AI-driven decisions in front of the people running a business. I also advise businesses and coach designers on AI in their daily work.",
    "changed_h": "In short",
    "changed": [("Concept to software", "Products taken from an idea to working software with Claude Code."),
                ("Three certificates", "From Anthropic: AI-Native SDLC Playbook, Claude Code 101, and AI Fluency: Framework and Foundations."),
                ("Agentic workflows", "Multi-agent builds with specialist sub-agents, connected through MCP.")],
    "did": ["Enterprise AI: a data-to-decision workflow that validates and cleans siloed legacy data, then puts live decisions in front of the people running the business.",
            "Agentic orchestration: multi-agent Claude Code builds with specialist sub-agents for brand, exploration, prototyping and shipping.",
            "Advisory and mentorship: AI-augmented UX strategy and design systems for businesses, and coaching designers on AI tooling."],
    "nav": ["Decision desk"],
    "parts": [("decision-desk", "Decision desk", "Client work. Four data sources that never met are cleaned and compared, and the operator gets one call to approve.", DESK)],
}
