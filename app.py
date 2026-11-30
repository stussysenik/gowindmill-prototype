#!/usr/bin/env python3
"""Windmill - AI performance reviews landing mock.

One-file FastHTML prototype of https://gowindmill.com/ in the Scandinavian
monochrome system, with one live experiment: the AI review-draft tone picker.

Run: python app.py  ->  http://localhost:8000/
"""

from fasthtml.common import *

FONT = "https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&display=swap"
HTMX = "https://cdn.jsdelivr.net/npm/htmx.org@2.0.7/dist/htmx.js"

STYLE = """
:root {
  --canvas: #ffffff;
  --ink: #000000;
  --ink-2: rgb(0 0 0 / 64%);
  --ink-3: rgb(0 0 0 / 44%);
  --line: rgb(0 0 0 / 10%);
  --line-strong: rgb(0 0 0 / 18%);
  --hover: rgb(0 0 0 / 5%);
  --pressed: rgb(0 0 0 / 9%);
  --fill: rgb(0 0 0 / 4%);
  --radius: 6px;
  --font-sans: "Inter", "Inter Variable", ui-sans-serif, system-ui, sans-serif;
}
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; background: var(--canvas); color: var(--ink); font-family: var(--font-sans); font-size: 18px; line-height: 1.5; -webkit-font-smoothing: antialiased; }
h1, h2, h3, h4 { margin: 0; font-weight: 600; letter-spacing: -0.02em; line-height: 1.12; color: var(--ink); }
h1 { font-size: clamp(40px, 5.6vw, 60px); line-height: 1.08; }
h2 { font-size: clamp(28px, 3.4vw, 36px); line-height: 1.18; }
h3 { font-size: 18px; line-height: 1.3; }
p { margin: 0; }
a { color: inherit; text-decoration: none; }
ul { margin: 0; padding: 0; list-style: none; }
button { font: inherit; color: inherit; background: none; border: 0; padding: 0; cursor: pointer; }
:focus-visible { outline: 2px solid var(--ink); outline-offset: 3px; }
.wrap { max-width: 1120px; margin-inline: auto; padding-inline: clamp(24px, 5vw, 64px); }

.mast { padding: 24px 0 8px; }
.mast-row { display: flex; align-items: center; justify-content: space-between; gap: 24px; min-height: 48px; }
.mast-brand { font-size: 20px; font-weight: 600; letter-spacing: -0.02em; }
.mast-links { display: flex; gap: 28px; }
.mast-links a { font-size: 14px; font-weight: 500; color: var(--ink-2); }
.mast-links a:hover { color: var(--ink); }
.mast-actions { display: flex; align-items: center; gap: 24px; }
.mast-login { font-size: 14px; font-weight: 500; color: var(--ink-2); }

.btn-pill { display: inline-block; height: 40px; padding: 0 22px; border-radius: 999px; background: var(--ink); color: #ffffff; font-size: 14px; font-weight: 500; line-height: 40px; text-align: center; }
.btn-pill:hover { background: rgb(0 0 0 / 88%); }

.hero { padding: 88px 0 72px; }
.hero h1 .soft { color: var(--ink-2); font-weight: 500; }
.hero .lede { margin-top: 28px; font-size: 20px; line-height: 1.5; max-width: 640px; }
.hero-cta { display: flex; align-items: center; gap: 32px; margin-top: 40px; }
.stats { display: flex; margin-top: 56px; border-top: 1px solid var(--line); }
.stat { flex: 1; padding-top: 20px; }
.stat-num { font-size: 32px; font-weight: 600; letter-spacing: -0.02em; line-height: 1.1; }
.stat-label { margin-top: 6px; font-size: 14px; font-weight: 500; color: var(--ink-2); }

section { padding: 96px 0; }
.sec-head { max-width: 720px; margin-bottom: 56px; }
.sec-head h2 { font-size: clamp(28px, 3.4vw, 36px); }
.sec-head p { margin-top: 16px; font-size: 18px; line-height: 1.5; color: var(--ink-2); }

.feat-list { margin-top: 8px; }
.feat-row { display: block; padding: 30px 0; }
.feat-row:hover { background: var(--hover); }
.feat-name { font-size: 18px; font-weight: 600; letter-spacing: -0.01em; }
.feat-out { margin-top: 6px; font-size: 14px; color: var(--ink-2); line-height: 1.5; max-width: 560px; }

.slack { border: 1px solid var(--line); border-radius: var(--radius); }
.slack-head { padding: 12px 20px; border-bottom: 1px solid var(--line); font-size: 14px; font-weight: 600; }
.slack-body { padding: 20px; display: grid; gap: 12px; }
.msg { max-width: 78%; padding: 10px 14px; border-radius: var(--radius); background: var(--fill); font-size: 14px; line-height: 1.5; }
.msg .meta { display: flex; gap: 8px; font-size: 12px; color: var(--ink-3); margin-bottom: 4px; font-weight: 500; }
.agenda { border: 1px solid var(--line); border-radius: var(--radius); padding: 20px; background: var(--canvas); }
.agenda h3 { font-size: 16px; }
.agenda p { margin-top: 8px; font-size: 14px; color: var(--ink-2); line-height: 1.5; }

.draft { border: 1px solid var(--line); border-radius: var(--radius); padding: 24px; }
.draft-head { display: flex; justify-content: space-between; gap: 16px; flex-wrap: wrap; }
.draft-body { margin-top: 16px; font-size: 16px; line-height: 1.6; }
.draft-foot { margin-top: 16px; font-size: 12px; color: var(--ink-3); font-weight: 500; }
.tone-row { display: flex; gap: 8px; margin-top: 20px; }
.tone-pill { height: 32px; padding: 0 16px; border-radius: 999px; border: 1px solid var(--line-strong); font-size: 13px; font-weight: 500; color: var(--ink-2); }
.tone-pill[aria-pressed = "true"] { background: var(--ink); border-color: var(--ink); color: #ffffff; }

.quote-band { background: var(--fill); }
.quote { max-width: 720px; }
.quote blockquote { margin: 0; font-size: clamp(24px, 3vw, 32px); font-weight: 500; letter-spacing: -0.01em; line-height: 1.25; }
.quote cite { display: block; margin-top: 20px; font-style: normal; font-size: 14px; font-weight: 500; color: var(--ink-2); }

.cta { text-align: left; }
.cta h2 { font-size: clamp(28px, 3.4vw, 36px); }

footer { border-top: 1px solid var(--line); padding: 40px 0 48px; }
.foot-row { display: flex; justify-content: space-between; gap: 24px; flex-wrap: wrap; font-size: 14px; color: var(--ink-2); }
.foot-row a { color: var(--ink-2); font-weight: 500; }
.proof-head { max-width: 720px; margin-bottom: 40px; }
.proof-name { font-size: 16px; font-weight: 600; letter-spacing: -0.01em; }
"""

app, rt = fast_app(
    default_hdrs=False,
    hdrs=[Link(rel="stylesheet", href=FONT), Script(src=HTMX)],
)

PROOF = [
    "Apollo", "Huntress", "Kalshi", "Profound", "TickPick", "Underdog",
    "The Farmer's Dog", "Rho", "Tapback",
]

FEATURES = [
    ("Performance Reviews", "AI drafts from real evidence; managers shape the final word."),
    ("1:1s", "Weekly agendas that prep themselves from the week's actual work."),
    ("Onboarding", "Day-one walkthroughs the team can trust before the first check-in."),
    ("Continuous feedback", "Feedback while the work is still warm, not six months later."),
    ("Calibrations", "Pre-reads that flag bias before the meeting, with receipts attached."),
    ("Pulse surveys", "Check-ins that do not wait for the annual cycle."),
]

TONES = {
    "balanced": {
        "label": "Balanced",
        "body": "Sarah exceeded expectations this cycle. Her work on the onboarding redesign led two downstream teams, and peer feedback praised her code quality and communication. She met the bar and cleared it.",
        "foot": "Draft keeps human control. Manager reviews evidence instead of reconstructing the quarter from memory.",
    },
    "glowing": {
        "label": "Glowing",
        "body": "Sarah absolutely delivered. The onboarding redesign she led unblocked two teams, and the peer feedback on her code quality and communication reads like it describes a senior engineer already. Exceeds expectations.",
        "foot": "Draft keeps human control. Manager reviews evidence instead of reconstructing the quarter from memory.",
    },
    "corrective": {
        "label": "Corrective",
        "body": "Sarah met expectations overall, with impact concentrated in the onboarding redesign that unblocked two teams. Growth area: stretch into broader ownership beyond the immediate unblock. No developmental concerns surfaced.",
        "foot": "Draft keeps human control. Manager reviews evidence instead of reconstructing the quarter from memory.",
    },
}


@rt("/draft")
def draft(tone: str = "balanced"):
    t = TONES.get(tone, TONES["balanced"])
    return Div(
        Div(
            Div(Div(Strong("Performance Review - Q1 2026")), P("Sarah Kim - IC3 - Exceeds"), cls="draft-head"),
            Div(t["body"], cls="draft-body"),
            Div(t["foot"], cls="draft-foot"),
            Div(
                Button("Balanced", hx_get="/draft?tone=balanced", hx_target="#draft-region", hx_swap="innerHTML", **{"aria-pressed": "true"}),
                Button("Glowing", hx_get="/draft?tone=glowing", hx_target="#draft-region", hx_swap="innerHTML"),
                Button("Corrective", hx_get="/draft?tone=corrective", hx_target="#draft-region", hx_swap="innerHTML"),
                cls="tone-row",
            ),
            cls="draft",
        ),
        id="draft-region",
    )


@rt("/")
def home():
    mast_actions = Div(A("Log in", href="#"), A("Book a demo", href="#cta", cls="btn-pill"), cls="mast-actions")
    mast_links = Ul(Li(A("Product", href="#product")), Li(A("How it works", href="#how")), Li(A("Pricing", href="#pricing")), Li(A("Company", href="#company")), cls="mast-links")
    mast_brand = A("Windmill", href="/", cls="mast-brand")
    mast_row = Div(mast_brand, mast_links, mast_actions, cls="mast-row")
    mast = Div(Div(mast_row, cls="wrap"), cls="mast")

    hero_cta = Div(A("Book a demo", href="#cta", cls="btn-pill"), A("Watch the AI demo", href="#how", cls="link-plain"), cls="hero-cta")
    stats = Div(
        Div(P("90%", cls="stat-num"), P("Faster reviews", cls="stat-label"), cls="stat"),
        Div(P("93%", cls="stat-num"), P("Employee satisfaction", cls="stat-label"), cls="stat"),
        Div(P("6h", cls="stat-num"), P("Saved per person, per cycle", cls="stat-label"), cls="stat"),
        cls="stats",
    )
    hero = Section(
        Div(
            H1(Span("Performance reviews that people"), Span(" actually like.", cls="soft")),
            P("Finally, performance management that runs itself. 90% faster reviews. 93% employee satisfaction. Zero nagging required.", cls="lede"),
            hero_cta,
            stats,
            cls="wrap",
        ),
        cls="hero",
        id="top",
    )

    feat_list = Div(
        *[Div(H3(name, cls="feat-name"), P(outcome, cls="feat-out"), cls="feat-row") for name, outcome in FEATURES],
        cls="feat-list",
    )
    features_section = Section(
        Div(Div(H2("Where work gets remembered."), P("The full performance stack."), cls="sec-head"), feat_list, cls="wrap"),
        id="product",
    )

    slack = Div(
        Div("#windmill", cls="slack-head"),
        Div(
            Div(Div("Windy - APP - Mon 9:02 AM", cls="meta"), "Hey @Sarah, welcome to the team! Quick check-in - how's your first week going?", cls="msg"),
            Div(Div("Sarah - Mon 9:04 AM", cls="meta"), "Loving it so far! Would be great to get a walkthrough of the design system though.", cls="msg"),
            cls="slack-body",
        ),
        cls="slack",
    )

    draft_region = Div(
        Div(
            Div(Div(Strong("Performance Review - Q1 2026")), P("Sarah Kim - IC3 - Exceeds"), cls="draft-head"),
            Div(TONES["balanced"]["body"], cls="draft-body"),
            Div(TONES["balanced"]["foot"], cls="draft-foot"),
            Div(
                Button("Balanced", hx_get="/draft?tone=balanced", hx_target="#draft-region", hx_swap="innerHTML", **{"aria-pressed": "true"}),
                Button("Glowing", hx_get="/draft?tone=glowing", hx_target="#draft-region", hx_swap="innerHTML"),
                Button("Corrective", hx_get="/draft?tone=corrective", hx_target="#draft-region", hx_swap="innerHTML"),
                cls="tone-row",
            ),
            cls="draft",
        ),
        id="draft-region",
    )

    how = Section(
        Div(Div(H2("Meet Sarah. Here's her journey with Windmill."), P("From day one to her first performance review, Windmill is working behind the scenes."), cls="sec-head"), slack, draft_region, cls="wrap"),
        id="how",
    )

    proof = Section(
        Div(
            Div(P("Trusted by AI-forward companies."), Div(*[P(name, cls="proof-name") for name in PROOF], cls="proof-list"), cls="proof-head"),
            cls="wrap",
        ),
    )

    quote = Section(
        Div(Div(Blockquote("We are very driven by performance and the idea that people are the business."), Cite("Devonaire Ortiz - Head of Talent and People, Rho"), cls="quote"), cls="quote-band"),
        id="quote",
    )

    feedback = Section(
        Div(
            Div(
                H2("Real feedback from real users."),
                P("Anonymous notes from people who used Windmill for their performance reviews."),
                Div(Blockquote("I finished my review in minutes instead of hours."), Cite("Anonymous"), cls="quote"),
                cls="sec-head",
            ),
            cls="wrap",
        ),
        id="feedback",
    )

    cta = Section(
        Div(
            Div(H2("Ready to transform your performance reviews?"), P("Join top teams who have saved hundreds of hours on their review cycles.", cls="sec-sub"), Div(A("Book a demo", href="#top", cls="btn-pill"), cls="hero-cta"), cls="cta"),
            cls="wrap",
        ),
        id="cta",
    )

    footer = Footer(
        Div(
            Div(A("Windmill", href="/"), P("AI Performance Reviews"), cls="foot-brand"),
            Div(A("Terms of Service", href="#"), A("Privacy Policy", href="#"), cls="foot-links"),
            cls="foot-row",
        ),
    )

    return Html(
        Head(
            Meta(charset="utf-8"),
            Meta(name="viewport", content="width=device-width, initial-scale=1"),
            Title("Windmill | AI Performance Reviews"),
            Link(rel="stylesheet", href=FONT),
            Script(src=HTMX),
            Style(STYLE),
        ),
        Body(Main(mast, hero, proof, features_section, how, quote, feedback, cta, footer)),
    )


if __name__ == "__main__":
    serve(port=8000)
