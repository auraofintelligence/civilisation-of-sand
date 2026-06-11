from pathlib import Path
from html import escape
from textwrap import dedent
import json


ROOT = Path(__file__).resolve().parents[1]


SITE_TITLE = "Civilisation of Sand"
SITE_URL = "https://auraofintelligence.github.io/civilisation-of-sand/"
SOCIAL_IMAGE = f"{SITE_URL}assets/img/link-preview.png"
TAGLINE = (
    "A playable public story about capability: a subterranean city simulation "
    "for asking how people could thrive through existential threats, grow from "
    "local resources, and use AI, robotics, making, repair, care and storytelling "
    "to create joyful responsible abundance."
)


PUBLIC_LINKS = {
    "Mineral Moonshots": "https://auraofintelligence.github.io/mineral-moonshots/",
    "Mineral Moonshots Materials": "https://auraofintelligence.github.io/mineral-moonshots/materials.html",
    "Mineral Moonshots Elements": "https://auraofintelligence.github.io/mineral-moonshots/elements.html",
    "Straddie Maker-Space Lab": "https://auraofintelligence.github.io/straddie-makerspace-lab/",
    "Straddie Maker-Space Sand": "https://auraofintelligence.github.io/straddie-makerspace-lab/sand.html",
    "Straddie Maker-Space Tools": "https://auraofintelligence.github.io/straddie-makerspace-lab/tools.html",
    "Straddie Maker-Space Geopolymers": "https://auraofintelligence.github.io/straddie-makerspace-lab/concrete.html",
    "Dunwich Gumpi Ferry Terminal Open Data Lab": "https://auraofintelligence.github.io/dunwich-gumpi-ferry-terminal-open-data-lab/",
    "Ready S.E.T. Co-op Trust Hub": "https://auraofintelligence.github.io/ready-set-co-op-trust-hub/",
    "Moreton Bay Community Wealth and Mutuals": "https://auraofintelligence.github.io/moreton-bay-community-wealth-and-mutuals/",
    "Straddie Digital Twin Builders": "https://auraofintelligence.github.io/straddie-digital-twin-builders/",
    "Straddie Digital Twin Builders Boundaries": "https://auraofintelligence.github.io/straddie-digital-twin-builders/boundaries.html",
    "Strange But True": "https://auraofintelligence.github.io/strange-but-true/",
    "Strange But True Community Ledger": "https://auraofintelligence.github.io/strange-but-true/community-ledger.html",
    "Cosmic Nexus": "https://auraofintelligence.github.io/strange-but-true-cosmic-nexus/",
    "Cosmic Nexus Governance": "https://auraofintelligence.github.io/strange-but-true-cosmic-nexus/governance.html",
    "Quandamooka Film Festival": "https://auraofintelligence.github.io/quandamooka-film-festival/",
    "Quandamooka Country Events Engine": "https://auraofintelligence.github.io/quandamooka-country-events-engine/",
    "Stradbroke Grants Lab": "https://auraofintelligence.github.io/stradbroke-grants-lab/",
    "P4A": "https://auraofintelligence.github.io/p4a_xyz/",
    "P4A Rabbit Hole": "https://auraofintelligence.github.io/p4a_xyz/pages/rabbit-hole.html",
    "Brisbane Peaceful Space and Civic AI Summit": "https://auraofintelligence.github.io/GAJRA_Earth-Space-AI_Summit/",
    "AUKUS Space Gambit": "https://auraofintelligence.github.io/aukus-space-gambit/",
    "Space Weather News": "https://auraofintelligence.github.io/space-weather-news/",
}


PRIMARY_PAGES = [
    ("index", "index.html", "Home"),
    ("start", "start.html", "Start"),
    ("simulation", "simulation.html", "City"),
    ("in-situ-resources", "in-situ-resources.html", "Materials"),
    ("great-filters", "great-filters.html", "Filters"),
    ("story-quests", "story-quests.html", "Quests"),
    ("ledger", "ledger.html", "Ledger"),
    ("builders", "builders/index.html", "Builders"),
    ("ecosystem-links", "ecosystem-links.html", "Map"),
    ("boundaries", "boundaries.html", "Boundaries"),
]


SEQUENCE = [
    ("index", "index.html", "Home"),
    ("start", "start.html", "Start"),
    ("simulation", "simulation.html", "Simulation"),
    ("in-situ-resources", "in-situ-resources.html", "In-Situ Resources"),
    ("material-stack", "material-stack.html", "Material Stack"),
    ("maker-loop", "maker-loop.html", "Maker Loop"),
    ("subterranean-city", "subterranean-city.html", "Subterranean City"),
    ("surface-interface", "surface-interface.html", "Surface Interface"),
    ("great-filters", "great-filters.html", "Great Filters"),
    ("energy-resilience", "energy-resilience.html", "Energy Resilience"),
    ("genesis-acceleration", "genesis-acceleration.html", "Genesis Acceleration"),
    ("ai-robotics", "ai-robotics.html", "AI And Robotics"),
    ("digital-twins", "digital-twins.html", "Digital Twins"),
    ("story-quests", "story-quests.html", "Story Quests"),
    ("ledger", "ledger.html", "Ledger"),
    ("gumpi-gateway", "gumpi-gateway.html", "Gumpi Gateway"),
    ("trust-work", "trust-work.html", "Trust And Work"),
    ("wealth-mutuals", "wealth-mutuals.html", "Wealth And Mutuals"),
    ("brisbane-space-summit", "brisbane-space-summit.html", "Brisbane Space Summit"),
    ("learning-university", "learning-university.html", "Learning University"),
    ("roadmap", "roadmap.html", "Roadmap"),
    ("ecosystem-links", "ecosystem-links.html", "Ecosystem Links"),
    ("boundaries", "boundaries.html", "Boundaries"),
    ("sources", "sources.html", "Sources"),
    ("site-map", "site-map.html", "Site Map"),
]


def card(title, body, link=None, link_text=None):
    return {"title": title, "body": body, "link": link, "link_text": link_text or "Open"}


STANDARD_PAGES = [
    {
        "slug": "start",
        "file": "start.html",
        "title": "Choose your doorway",
        "description": "Gentle entry paths into the Civilisation of Sand story, quest and builder ecosystem.",
        "lede": "No one has to buy the whole vision. Start with the doorway that matches your curiosity, then leave with one small useful next step.",
        "hero_image": "assets/img/heroes/start-hero.webp",
        "hero_alt": "A coastal and subterranean threshold with warm pathways into learning, making, mapping, care, storytelling and review rooms",
        "actions": [("Play a quest", "story-quests.html"), ("Open a builder", "builders/index.html")],
        "sections": [
            {
                "title": "Start where you already have a grip.",
                "body": "The simulation is easier to explore when each person can enter through a familiar role: learning, making, mapping, caring, testing, resting, repairing or telling the story in clearer language.",
                "cards": [
                    card("Learner", "Pick one useful question, then turn it into a short note, source trail or student project.", "learning-university.html"),
                    card("Maker", "Start with repair, reuse, tool sharing and safe small tests before any impressive moonshot.", "maker-loop.html"),
                    card("Mapper", "Capture a place, source, photo, data ask or assumption so later simulations know what they are standing on.", "digital-twins.html"),
                    card("Care helper", "Keep the human boundary visible: rest, consent, safety, culture, privacy and who gets to say no.", "boundaries.html"),
                ],
            },
            {
                "title": "Three gentle promises.",
                "body": "The site should make the idea easier to inspect, not harder to refuse. It treats sci-fi as a safe rehearsal room, keeps authority with the right people, and links out when another project already carries the detail.",
                "list": [
                    "Choice before commitment.",
                    "Source trails before strong claims.",
                    "Practical usefulness before spectacle.",
                ],
            },
        ],
        "bridge": {"title": "Useful first move", "body": "Try the Entry Point builder if you want a short Markdown note that says why this matters to you and what you want to explore next.", "link": "builders/entry-point.html", "label": "Open Entry Point builder"},
    },
    {
        "slug": "simulation",
        "file": "simulation.html",
        "title": "The city is a thinking tool",
        "description": "How the subterranean city simulation frames capability, resilience, materials, AI, care and public choice.",
        "lede": "The subterranean city is not a promise to dig. It is a story engine for asking what would need to be true before deep infrastructure could ever be safe, lawful, useful and consent-based.",
        "hero_image": "assets/img/heroes/simulation-hero.webp",
        "hero_alt": "A coastal island above a layered subterranean simulation chamber with public review tables, route lines and material shelves",
        "actions": [("Visit the city room", "subterranean-city.html"), ("Check boundaries", "boundaries.html")],
        "sections": [
            {
                "title": "What the simulation can safely hold.",
                "body": "A public simulation can hold big questions without forcing quick answers. It can ask what people would need during shocks, what can be learned from local material loops, and what should stay in community control.",
                "cards": [
                    card("Capability growth", "What skills, tools, data, workshops and learning loops would make ordinary life stronger?"),
                    card("Great-filter rehearsal", "What happens if heat, flood, logistics, energy, information or social trust systems fail at once?", "great-filters.html"),
                    card("Material literacy", "What can sand, glass, rubble, metals, organics, sunlight and open data teach before anyone touches risky materials?", "material-stack.html"),
                    card("Human agency", "Where must AI, robotics and simulation stay answerable to people, safety and consent?", "ai-robotics.html"),
                ],
            },
            {
                "title": "Reality gates stay in the middle.",
                "body": "Every deeper layer should pass through cultural, ecological, legal, engineering, safety, cost, maintenance and community-benefit questions. A simulation that cannot accept a no is not a useful simulation.",
                "list": [
                    "What can be simulated first?",
                    "What can be learned without disturbance?",
                    "What needs qualified review?",
                    "Who benefits, who carries risk, and who can say no?",
                ],
            },
            {
                "title": "Wonder has a clear lane.",
                "body": "Cosmic Nexus adds a useful boundary pattern for the strange-and-true edge of the story: keep myth, history, UAP questions, underwater scenarios, film worlds, travel quests and governance simulations clearly labelled instead of mixing them into one claim.",
                "cards": [
                    card("Story lane", "Let the mystery stay playable through scenes, quests, festivals and worldbuilding.", PUBLIC_LINKS["Cosmic Nexus"], "Open Cosmic Nexus"),
                    card("Evidence lane", "Dates, source trails, confidence labels and review status travel with any claim."),
                    card("Governance lane", "Extra Chair style review keeps affected voices, legal memory, public/private boundaries and cultural care in the room.", PUBLIC_LINKS["Cosmic Nexus Governance"], "Open governance"),
                ],
            },
        ],
    },
    {
        "slug": "story-quests",
        "file": "story-quests.html",
        "title": "Story quests without pressure",
        "description": "Humane quest paths for exploring the Civilisation of Sand as a learning game.",
        "lede": "Quests are not shame loops. They are friendly ways to turn a large idea into a small, chosen action with boundaries, receipts and a handoff.",
        "hero_image": "assets/img/heroes/story-quests-hero.webp",
        "hero_alt": "A quest-planning table with story cards, tools, mineral samples and a glowing path into a coastal subterranean city",
        "actions": [("Make a quest sheet", "builders/quest-sheet.html"), ("Map a capability", "builders/capability-level.html")],
        "sections": [
            {
                "title": "Quest lanes.",
                "body": "Each lane gives people more choice and clearer next steps. They can try one role, pause, switch roles, or bring the note to someone better placed to continue.",
                "cards": [
                    card("Sand sorter", "Learn material names, safety limits and source uncertainty without pretending a sample is permission."),
                    card("Maker helper", "Repair, reuse or prototype something small enough to check and improve.", "maker-loop.html"),
                    card("Ferry mapper", "Turn observations near the Gumpi gateway into evidence notes and respectful data asks.", "gumpi-gateway.html"),
                    card("Care steward", "Ask who needs rest, translation, access, consent and protection before the project gets bigger."),
                    card("AI helper", "Use AI for summaries, options and source trails while keeping human review central.", "ai-robotics.html"),
                    card("Story guide", "Make big systems understandable through scenes, rooms, handoffs and plain language."),
                ],
            },
            {
                "title": "Capability levels are learning stages.",
                "body": "A level should never say one person is worth more than another. It simply names what someone can try next, what support they need, and what boundary keeps the work safe.",
                "list": [
                    "Notice: observe and write a simple note.",
                    "Prepare: check permission, source and safety.",
                    "Try: do a small lawful action.",
                    "Handoff: leave clean Markdown for the next person.",
                ],
            },
            {
                "title": "Leaderboards need a ledger spine.",
                "body": "A leaderboard can be useful when it is really a public honour board: opt-in, receipt-backed, correction-friendly and careful about privacy. It should show support, contribution trails and useful handoffs, not pressure people into a score.",
                "cards": [
                    card("Receipts first", "Show what happened, what source or receipt supports it, and who agreed it can be public.", "ledger.html"),
                    card("Consent first", "Names, amounts, wallet details, youth details and sensitive context stay private unless explicitly released.", "boundaries.html"),
                    card("Corrections first", "Every public entry needs a way to amend, remove, challenge or add context.", "ledger.html"),
                ],
            },
        ],
    },
    {
        "slug": "ledger",
        "file": "ledger.html",
        "title": "Public ledger and honour boards",
        "description": "Ledger-style leaderboards for Civilisation of Sand: opt-in, receipt-backed, non-shaming and correction-friendly.",
        "lede": "Civilisation of Sand can have leaderboards, but they should behave like public honour boards: receipts, consent, correction paths and real-world usefulness before display.",
        "hero_image": "assets/img/heroes/ledger-hero.webp",
        "hero_alt": "A warm civic ledger bench with contribution tokens, repair notes, sample cards and light trails between community projects",
        "actions": [("Community benefit builder", "builders/community-benefit.html"), ("Open Strange But True ledger", PUBLIC_LINKS["Strange But True Community Ledger"])],
        "sections": [
            {
                "title": "What a good leaderboard can show.",
                "body": "The Strange But True ledger pattern is useful here: start after real support exists, connect public records to chosen profiles or projects, and keep the honour board as a contribution trail rather than an empty gimmick.",
                "cards": [
                    card("Support trail", "Who chose to support what, what service or contribution was involved, and what project moved forward."),
                    card("Contribution trail", "Volunteer time, mentoring, repair, care, ecological work, training, source-checking and handoffs."),
                    card("Project trail", "Which scenario room, builder note, material passport, place evidence note or review room benefited."),
                    card("Correction trail", "What changed, who corrected it, and what context should travel with the public record."),
                ],
            },
            {
                "title": "Rules before rankings.",
                "body": "A public ledger is only healthy when the boring controls are visible. Otherwise it turns into pressure, surveillance or reputation theatre.",
                "list": [
                    "Opt-in public display only.",
                    "Receipts or source notes before public recognition.",
                    "No shame boards, debt boards or coercive comparison.",
                    "Youth, private care, cultural material and sensitive details stay protected.",
                    "Wallets, amounts, names and exact locations need explicit consent.",
                    "Every entry needs correction, removal and context paths.",
                ],
            },
            {
                "title": "Digital twin boundary input.",
                "body": "The Straddie Digital Twin Builders boundary page adds a clean rule: say who controls the file, what stays local, which status label applies, when it was checked, and what cultural or place permission is needed before sharing.",
                "cards": [
                    card("Context control", "The person, organiser or community closest to the context helps decide what becomes public.", PUBLIC_LINKS["Straddie Digital Twin Builders Boundaries"], "Boundary guide"),
                    card("Status labels", "Draft, public-safe, permission needed, cultural review needed and professional review needed should stay visible."),
                    card("Freshness dates", "A ledger entry should say when it was prepared or last checked."),
                    card("Local-only detail", "Sensitive notes can support private work without being turned into a public scoreboard."),
                ],
            },
            {
                "title": "P4A input.",
                "body": "P4A and its Rabbit Hole lane are useful for the deeper civic architecture: public-good ledgers, legal memory, source trails, contribution records, promises, changes, conflicts and correction paths.",
                "cards": [
                    card("Public-good ledger", "Use P4A for the broader civic experiment, not as a demand that every visitor become political.", PUBLIC_LINKS["P4A"], "Open P4A"),
                    card("Rabbit Hole", "Use Rabbit Hole language for receipts, claim labels, source trails and deeper civic architecture.", PUBLIC_LINKS["P4A Rabbit Hole"], "Open Rabbit Hole"),
                    card("Legal memory", "Keep legal, governance and compliance questions marked as source-backed literacy, not advice.", PUBLIC_LINKS["P4A Rabbit Hole"], "Review civic lane"),
                ],
            },
            {
                "title": "Cosmic Nexus input.",
                "body": "Cosmic Nexus is useful when the leaderboard idea becomes more than money or points. It points toward films, festivals, mystery maps, travel routes and review rooms where people can be credited without pretending story, source and speculation are the same thing.",
                "cards": [
                    card("Careful wonder", "Keep odd artefacts, myths, underwater questions and UAP scenarios labelled by source state.", PUBLIC_LINKS["Cosmic Nexus"], "Open Cosmic Nexus"),
                    card("Festival credits", "Leaderboards can become credit trails for challenge episodes, maps, scenes, fieldwork, source checks and event support."),
                    card("Governance spine", "The honour board should inherit the same consent, public/private and affected-voice review habits.", PUBLIC_LINKS["Cosmic Nexus Governance"], "Open governance"),
                ],
            },
        ],
    },
    {
        "slug": "great-filters",
        "file": "great-filters.html",
        "title": "Great filters, from local to cosmic",
        "description": "Local, middle-way and deep sci-fi but plausible scenario rooms for Civilisation of Sand.",
        "lede": "The Great Filters are not just storms and supply chains. They are a ladder of test rooms: local resilience, civilisation stress, Kardashev transition risk, solar-system sensing, subterranean respawn, black-swan ocean diplomacy and story-world rehearsal.",
        "hero_image": "assets/img/heroes/great-filters-hero.webp",
        "hero_alt": "A civic scenario room with a coastal island model, ocean-depth glow, solar-swarm lights and layered risk maps",
        "actions": [("Build a scenario room", "builders/scenario-room.html"), ("Open Cosmic Nexus", PUBLIC_LINKS["Cosmic Nexus"])],
        "sections": [
            {
                "title": "Three depths, not one flat list.",
                "body": "A useful filter map lets visitors choose their depth. Local starters make today safer. Middle-way rooms test regional and planetary systems. Deep edge cases keep the sci-fi alive while staying labelled as hypothesis, film world, simulation or source trail.",
                "cards": [
                    card("Local starters", "Heat, fire, flood, ferry logistics, water, food, power, check-ins, repair, shelter and official warnings."),
                    card("Middle-way stress tests", "Grid and internet fracture, geomagnetic storms, food-system shocks, cyber failures, AI governance failure, health events and institutional trust loss."),
                    card("Deep edge cases", "Solar micro-nova hypotheses, Virtual Solar Swarm sensing, Kardashev transition misfires, subterranean respawn cities, Sub-Oceanic Technate scenarios and first-contact diplomacy."),
                    card("Film and festival rooms", "Use story, screenings, challenges and source trails to let people rehearse hard futures without pretending the fiction is evidence."),
                ],
            },
            {
                "title": "Middle-way rooms.",
                "body": "These are not apocalypse fantasies. They are sober system tests that can still produce practical local action.",
                "cards": [
                    card("Space-weather hardening", "Solar flares, geomagnetic storms, comms disruption, backup power, island-mode microgrids and readable public warnings.", "energy-resilience.html"),
                    card("Food and water stack", "Ferry interruption, fuel price shock, crop disruption, shared tables, storage, gardens, filtration, repair and fair distribution."),
                    card("AI and cyber failure", "Bad automated decisions, hacked services, fake evidence, privacy leaks, dependency collapse and human override rules.", "ai-robotics.html"),
                    card("Material bottlenecks", "Semiconductors, batteries, magnets, medical parts, pumps, water fittings and repairable appliances as local capability questions.", "material-stack.html"),
                    card("Social trust fracture", "Rumours, coercive scoring, weak ledgers, exclusion, burnout and the need for correction-friendly public records.", "ledger.html"),
                    card("Governance lag", "The system moves too slowly for the risk. Scenario rooms can rehearse public choices before panic chooses for everyone.", "builders/scenario-room.html"),
                ],
            },
            {
                "title": "Deep sci-fi but plausible edge cases.",
                "body": "This is where Civilisation of Sand should be brave and disciplined. The rule is simple: keep the idea exciting, label its evidence state, and turn it into a useful rehearsal question.",
                "cards": [
                    card("Subterranean respawn city", "Could underground refuges preserve food, culture, seed, tooling, data, stories and skills if surface systems were damaged?", "subterranean-city.html"),
                    card("Kardashev transition", "Could a local stack learn from Type I and Type II ideas without surrendering sovereignty, ecology or consent?", "genesis-acceleration.html"),
                    card("Virtual Solar Swarm", "Could a decentralised solar-system sensor network make space-weather and planetary-risk data more public, verifiable and useful?"),
                    card("Global Sensorium", "Could open digital twins compare known science, fringe hypotheses, uncertainty and model failures without collapsing them into one claim?", "digital-twins.html"),
                    card("Abyss Protocol", "If underwater civilisation or trans-medium UAP scenarios are treated as wargames, what ecological politeness, acoustic restraint and diplomacy habits improve anyway?", PUBLIC_LINKS["Cosmic Nexus"], "Open Cosmic Nexus"),
                    card("First-contact governance", "Who sits in the room, who can say no, what gets recorded, what stays private, and what is the verifiable no?", PUBLIC_LINKS["Cosmic Nexus Governance"], "Open governance"),
                ],
            },
            {
                "title": "Every room asks the same plain questions.",
                "body": "The repetition is useful. It helps a sceptical reader compare risks without needing technical jargon.",
                "list": [
                    "What could happen?",
                    "What would people need?",
                    "What can be learned now?",
                    "What belongs in local control?",
                    "What needs public institutions?",
                    "What source trails are needed?",
                    "What evidence label belongs on this: known, modelled, disputed, speculative or fictional?",
                ],
            },
            {
                "title": "Screening room and festival lane.",
                "body": "Cosmic Nexus and Quandamooka Film Festival make this material playable. Films, screenings and story-builder workshops can let people explore frightening or far-out futures with source notes, consent, credits and review boundaries intact.",
                "cards": [
                    card("Cosmic Nexus", "The wider adventure atlas for mystery, myth, UAP, travel, festival and governance lanes.", PUBLIC_LINKS["Cosmic Nexus"], "Open Cosmic Nexus"),
                    card("Quandamooka Film Festival", "A phone-first filmmaking and screening doorway for AI storyboarding, source trails, asset sharing and public/private story care.", PUBLIC_LINKS["Quandamooka Film Festival"], "Open festival"),
                    card("Scenario episodes", "Great-filter rooms can become challenge prompts: make a short film, source map, debate scene, repair plan, dashboard mockup or festival session."),
                ],
            },
        ],
    },
    {
        "slug": "surface-interface",
        "file": "surface-interface.html",
        "title": "The living surface stays real",
        "description": "How the surface, Country, water, culture, ordinary life and the right to say no keep the simulation accountable.",
        "lede": "The subterranean city simulation only stays useful if it remains accountable to living people, living places and the right to say no.",
        "actions": [("Check public boundaries", "boundaries.html"), ("Open place evidence builder", "builders/place-evidence.html")],
        "sections": [
            {
                "title": "The surface is not a decorative layer.",
                "body": "People still need shops, schools, clubs, rest, beauty, access, care, water, trees, dunes, wildlife and ordinary logistics. The surface is the interface where any public idea earns or loses trust.",
                "cards": [
                    card("People", "Residents, visitors, workers, young people, parents, elders, sceptics and collaborators need readable choices."),
                    card("Country and water", "Cultural authority, ecological limits and water systems are not game tokens."),
                    card("Ferry and movement", "Gumpi / Dunwich is a practical gateway for logistics, evidence and simulation.", "gumpi-gateway.html"),
                    card("Rest and refusal", "A useful system leaves room to pause, opt out, challenge, correct and say no."),
                ],
            },
            {
                "title": "Accountability questions.",
                "body": "The simulation should keep asking whether an idea improves real surface life or merely looks impressive underground.",
                "list": [
                    "Who is helped now?",
                    "Who might be burdened?",
                    "What should stay private?",
                    "What needs custodial, professional or community review?",
                ],
            },
        ],
    },
    {
        "slug": "in-situ-resources",
        "file": "in-situ-resources.html",
        "title": "Local materials and resources",
        "description": "A public guide to local mineral sands, lawful reuse, maker-space material tests, repair loops and material passports.",
        "lede": "The resource story starts with what is already here: mineral-sands literacy, quartz and silica, titanium minerals, zircon ceramics, rare-earth discipline, waste streams, repair skills, maker-space experiments and clean public records.",
        "hero_image": "assets/img/heroes/materials-lab-hero.webp",
        "hero_alt": "A coastal maker-space material lab with jars of sand, mineral samples, hand tools and a bright dune landscape outside",
        "actions": [("Map a resource loop", "builders/resource-loop.html"), ("Open Mineral Moonshots", PUBLIC_LINKS["Mineral Moonshots Materials"])],
        "sections": [
            {
                "title": "The local mineral-sands map.",
                "body": "Mineral Moonshots gives this site the missing atom-level spine. This page should not imply extraction permission; it should show why the sand story matters for education, repair, materials, energy, tools and deep civilisation design.",
                "cards": [
                    card("Quartz and silica", "Glass, optics, filtration, structural ceramics, solar silicon, sand batteries, transparent dashboards and safe vitrified samples.", PUBLIC_LINKS["Mineral Moonshots Materials"], "Mineral-sands map"),
                    card("Ilmenite and rutile", "Titanium dioxide, corrosion-resistant coastal hardware, photocatalytic surfaces, alloy research and future 3D-printing powder questions."),
                    card("Zircon and zirconia", "High-temperature ceramics, glaze opacifiers, thermal barriers, oxygen sensors, pump bearings, cutter-head ideas and durable underground components."),
                    card("Monazite discipline", "Lanthanum, cerium and neodymium sit in the narrow rare-earth lane, with thorium treated as a serious stewardship boundary."),
                    card("Iron, oxygen and phosphorus", "Useful companion elements for pigments, biology, ceramics, batteries, soil, food-loop education and the whole periodic-table context.", PUBLIC_LINKS["Mineral Moonshots Elements"], "Element atlas"),
                    card("Sand batteries", "Silica thermal storage gives a grounded bridge from tiny benchtop physics to process heat, microgrids and resilience.", "energy-resilience.html"),
                ],
            },
            {
                "title": "Maker-space first tests.",
                "body": "The new Straddie Maker-Space Lab turns the material map into a public learning bench: not a mine, not a factory, but a place to compare, label, repair, prototype and record.",
                "cards": [
                    card("Sand learning board", "Jars, lenses, grains, glass tests, ceramics, geopolymers and plain-language tags that make the material story touchable.", PUBLIC_LINKS["Straddie Maker-Space Sand"], "Open sand page"),
                    card("Material shelf", "Sieves, scales, moulds, sample jars, hand lenses, kiln partnerships, glass tests and mineral-sand education.", PUBLIC_LINKS["Straddie Maker-Space Tools"], "Tool shelf"),
                    card("Geopolymer bench", "Tiny labelled non-structural samples from clean lawful inputs: sand, recycled glass, clean rubble, crushed brick, ash and safe binders.", PUBLIC_LINKS["Straddie Maker-Space Geopolymers"], "Geopolymer page"),
                    card("Public material wall", "Show source, use, risk, recipe, result, failure and next experiment before anything scales."),
                    card("Home-scale products", "Kitchen tools, ceramic parts, glass filters, modular appliance pieces and water/food-loop fittings, only after safe lawful pathways exist."),
                    card("Material passports", "Every object or sample carries what it is, where it came from, what not to do with it, how to repair it and where it returns.", "builders/material-passport.html"),
                ],
            },
            {
                "title": "The first lawful ore body is often waste.",
                "body": "The safest starting point is not dramatic extraction. It is clean, reviewed, consent-based loops around materials that are already in circulation.",
                "cards": [
                    card("Repairable goods", "Tools, bikes, furniture, electronics and household items that can be fixed before replaced.", "maker-loop.html"),
                    card("Clean rubble and glass", "Non-structural learning samples only after safety, dust and permission checks."),
                    card("Scrap metals and aluminium", "Embodied energy made visible through sorting, safe storage and lawful reuse."),
                    card("Organic streams", "Compost, mulch, mycelium experiments and food-loop learning with hygiene review."),
                    card("Open data", "Maps, photos, dates, public records and source trails as reusable civic material.", "digital-twins.html"),
                    card("Local skills", "Knowledge is also a resource: repairing, caring, translating, testing and teaching."),
                ],
            },
            {
                "title": "Strong boundary.",
                "body": "This is not a mining proposal. Start with lawful, safe, low-risk, reviewed and consent-based resource loops.",
                "list": [
                    "Do not touch land, cultural material or sensitive sites without authority.",
                    "Do not treat hazardous materials as classroom props.",
                    "Do not make engineering or health claims without qualified review.",
                    "Treat mineral-sands pages as education and source trails unless proper authority, review and law say otherwise.",
                ],
            },
        ],
    },
    {
        "slug": "genesis-acceleration",
        "file": "genesis-acceleration.html",
        "title": "Genesis acceleration, translated safely",
        "description": "A public-safe translation of high-energy GenesisAI and Kardashev source ideas.",
        "lede": "This layer keeps the useful pattern: global science can inspire local learning, but local people should not have to surrender data, agency, culture or consent to participate.",
        "actions": [("Check AI boundaries", "ai-robotics.html"), ("Read sources", "sources.html")],
        "sections": [
            {
                "title": "Useful concepts, kept as questions.",
                "body": "The old source is energetic and technical. Public language needs to slow it down and ask what would need to be true before any claim became confident.",
                "cards": [
                    card("Local-first AI", "Could big models help without taking raw local data away from the people who carry the context?", "digital-twins.html"),
                    card("Scientific foundation models", "Could AI help test material, energy, biology, climate and robotics questions before physical risk?"),
                    card("Materials discovery", "Could tools like material databases inspire literacy and better questions, not instant local industry?", "material-stack.html"),
                    card("Sand battery simulation", "Could thermal storage ideas be modelled before anyone promises performance?", "energy-resilience.html"),
                    card("Global sensorium", "Could digital twins show assumptions and uncertainty instead of hiding them?", "digital-twins.html"),
                    card("Sand to silicon", "Could a hard technical pathway become a brilliant education story without pretending it is easy?", "material-stack.html"),
                ],
            },
            {
                "title": "Verification rule.",
                "body": "Anything tied to governments, agencies, executive orders, national labs, defence programs, nuclear, fusion, rare earths, biomining, Indigenous data governance or named AI tools needs fresh source checking before public wording becomes confident.",
                "list": [
                    "Label old brainstorm material as concept context.",
                    "Use current reliable sources before specific claims.",
                    "Prefer plain questions to technical certainty.",
                ],
            },
        ],
    },
    {
        "slug": "ai-robotics",
        "file": "ai-robotics.html",
        "title": "AI and robotics as helpers",
        "description": "How AI and robotics could support learning, repair, source trails, simulation and safety while keeping people in charge.",
        "lede": "AI and robotics can grow capability when they help people learn, test, maintain, translate and repair. They lose legitimacy when they erase choice, consent or human review.",
        "hero_image": "assets/img/heroes/ai-robotics-hero.webp",
        "hero_alt": "A warm coastal maker-space where small helper robots, repair benches, sensor kits and AI review panels support careful public work",
        "actions": [("Run AI robotics check", "builders/ai-robotics-check.html"), ("Open digital twins", "digital-twins.html")],
        "sections": [
            {
                "title": "Where helpers might fit.",
                "body": "The most useful first uses are boring in a good way: make things clearer, safer, more accessible and easier to hand off.",
                "cards": [
                    card("Learning support", "Translate complex notes into plain steps, source trails and micro lessons."),
                    card("Repair support", "Help identify parts, manuals, safety checks and next actions.", "maker-loop.html"),
                    card("Material sorting", "Assist with visual classification only when safety and review are clear.", "in-situ-resources.html"),
                    card("Digital twins", "Model places and assumptions before physical change.", "digital-twins.html"),
                    card("Maintenance", "Support checklists, reminders, inspections and record keeping."),
                    card("Storytelling", "Turn systems into rooms, scenes, diagrams and handoffs people can understand."),
                ],
            },
            {
                "title": "What must stay human.",
                "body": "People choose, people can opt out, people can ask why, and sensitive data needs stronger protection.",
                "list": [
                    "Raw cultural, personal and sensitive data is not training material by default.",
                    "Robots do not erase duties of care, safety or consent.",
                    "AI outputs need correction paths and human judgement.",
                ],
            },
        ],
    },
    {
        "slug": "material-stack",
        "file": "material-stack.html",
        "title": "The material stack",
        "description": "A careful public explanation of local mineral sands, silica, titanium, zircon, rare earths, recycled streams, thermal storage and material boundaries.",
        "lede": "Sand is not just a metaphor. It is a local material atlas: silica, titanium minerals, zircon, rare-earth questions, glass, ceramics, thermal storage, repair and deep infrastructure imagination, all held behind consent and review.",
        "actions": [("Open material passport", "builders/material-passport.html"), ("Visit Mineral Moonshots", PUBLIC_LINKS["Mineral Moonshots Materials"])],
        "sections": [
            {
                "title": "Learning layers from the sand.",
                "body": "The material stack should feel like a periodic table with public handrails: what the element could teach, what it might become in a moonshot, and what boundary keeps the claim honest.",
                "cards": [
                    card("Quartz and silica", "Glass, optics, filtration, ceramics, solar silicon, thermal storage, transparent dashboards and sand-to-compute education."),
                    card("Rutile and ilmenite", "Titanium dioxide, corrosion resistance, hard coastal machines, aerospace thinking and photocatalytic surface questions."),
                    card("Zircon", "Zirconia ceramics, thermal barriers, oxygen sensors, pump bearings, cutters, refractory parts and long-life underground components."),
                    card("Monazite", "Lanthanum, cerium, neodymium and thorium stewardship: magnets, phosphors, catalysts, ceramics and the hard question of safe separation."),
                    card("Recycled glass and rubble", "The safer first public learning loop for non-structural experiments, geopolymers, pavers, tiles and public sample walls.", PUBLIC_LINKS["Straddie Maker-Space Geopolymers"], "Geopolymer bench"),
                    card("Sand batteries", "Thermal storage as a grounded bridge from material literacy to energy resilience.", "energy-resilience.html"),
                ],
            },
            {
                "title": "From atom to workshop to city.",
                "body": "This page should connect Mineral Moonshots, the Maker-Space Lab and the subterranean city so a visitor can see the ladder: source note, safe sample, repair loop, prototype, public record, then deeper infrastructure question.",
                "cards": [
                    card("Element atlas", "Use the Mineral Moonshots periodic table to avoid hand-wavy rare-earth language.", PUBLIC_LINKS["Mineral Moonshots Elements"], "Open atlas"),
                    card("Maker-space sand page", "Use the practical maker-space doorway for sand learning boards, home products and public material walls.", PUBLIC_LINKS["Straddie Maker-Space Sand"], "Open sand page"),
                    card("Subterranean components", "Ask which materials matter for shelter, heat, water, pumps, sensors, ceramics, glazing, power, repair and closed-loop life.", "subterranean-city.html"),
                    card("Public material passport", "Every sample or object needs source, recipe, safety limit, repair path, steward and end-of-life note.", "builders/material-passport.html"),
                ],
            },
            {
                "title": "Boundaries that protect trust.",
                "body": "No mining claim. No processing claim. Silica dust is dangerous. High-purity silicon is difficult. Rare-earth and radioactive materials require qualified review.",
                "list": [
                    "Use Mineral Moonshots for wider material pages.",
                    "Use Straddie Maker-Space Lab for hands-on sand, tool and geopolymer learning.",
                    "Keep local claims tied to sources and review.",
                    "Start with safe education and lawful reuse.",
                ],
            },
        ],
    },
    {
        "slug": "subterranean-city",
        "file": "subterranean-city.html",
        "title": "The subterranean city thought experiment",
        "description": "The Sandworm, Silica Citadel and underground city simulation as plausible sci-fi and reviewable scenario planning.",
        "lede": "The underground city is the central story engine: a way to think through great filters, deep resilience and capability growth without pretending that tunnels are approved, safe or inevitable.",
        "hero_image": "assets/img/heroes/subterranean-city-hero.webp",
        "hero_alt": "A disciplined underground coastal civic city with layered gardens, warm workshops, clean water channels and a central lit shaft",
        "actions": [("Check reality gates", "boundaries.html"), ("Explore simulation", "simulation.html")],
        "sections": [
            {
                "title": "What it can imagine.",
                "body": "As plausible sci-fi, the city can ask how storage, utilities, safe refuge, logistics, manufacturing, robotics, thermal systems and research might work under strong review.",
                "cards": [
                    card("Sandworm", "A story object for asking what robotic excavation would require before any physical disturbance."),
                    card("Silica Citadel", "A learning image for material loops, thermal systems and closed-loop design."),
                    card("Underground commons", "A way to ask how people live well, not merely survive, during stress."),
                    card("Digital nervous system", "A simulation layer for showing assumptions, risks, resource flows and veto points.", "digital-twins.html"),
                ],
            },
            {
                "title": "Reality gates.",
                "body": "Before deep infrastructure could be more than a story, it would need cultural authority, land and environmental law, engineering feasibility, safety, groundwater review, cost clarity, maintenance, emergency access and community benefit.",
                "list": [
                    "Who decides?",
                    "Who can say no?",
                    "What can be simulated first?",
                    "What can be learned without physical disturbance?",
                ],
            },
        ],
    },
    {
        "slug": "maker-loop",
        "file": "maker-loop.html",
        "title": "The maker loop starts useful",
        "description": "Repair, right-to-repair, tool sharing, safe workshops, material passports and useful projects before impressive projects.",
        "lede": "The practical doorway is simple: fix something, learn something, document the boundary, and leave a handoff the next person can use.",
        "actions": [("Make project brief", "builders/maker-project.html"), ("Visit Maker-Space Lab", PUBLIC_LINKS["Straddie Maker-Space Lab"])],
        "sections": [
            {
                "title": "Useful before impressive.",
                "body": "A maker loop can connect right-to-repair, safe induction, tool sharing, upcycling, material passports and Try Everything roles without needing the whole city story first.",
                "cards": [
                    card("Repair cafe", "Small repairs build trust, confidence and shared tool literacy."),
                    card("Material passport", "Name what a thing is, where it came from, safe uses, unknowns and reuse paths.", "builders/material-passport.html"),
                    card("Small tests", "Non-structural, lawful, low-risk experiments with clear disposal and review."),
                    card("Handoff notes", "Markdown briefs let another helper continue without guessing."),
                ],
            },
            {
                "title": "Safety culture is part of the build.",
                "body": "The workshop layer should be welcoming and serious: induction, dust control, tool checks, child/youth safeguards, privacy and respectful permission.",
                "list": [
                    "Do not improvise with hazardous materials.",
                    "Do not turn learning into pressure.",
                    "Do not skip a boring safety note because the story is exciting.",
                ],
            },
        ],
    },
    {
        "slug": "gumpi-gateway",
        "file": "gumpi-gateway.html",
        "title": "Gumpi gateway as arrival point",
        "description": "The Dunwich / Gumpi ferry terminal as data doorway, logistics scenario room and digital-twin rehearsal space.",
        "lede": "Gumpi / Dunwich is the practical arrival point. It is also a useful place to learn how photos, maps, open data and public source trails can support better design.",
        "actions": [("Place evidence builder", "builders/place-evidence.html"), ("Visit Ferry Lab", PUBLIC_LINKS["Dunwich Gumpi Ferry Terminal Open Data Lab"])],
        "sections": [
            {
                "title": "What the gateway teaches.",
                "body": "The ferry gateway can connect ordinary movement to larger systems: logistics, resilience, accessibility, public records, visual evidence and simulation workflows.",
                "cards": [
                    card("Logistics room", "What happens when ferry, road, food, fuel, care or emergency movement is disrupted?"),
                    card("Evidence map", "Photos, observations and source links make assumptions visible."),
                    card("Open data ladder", "Ask for public data respectfully and keep official facts with the repo that maintains the source trail."),
                    card("Digital twin rehearsal", "Start with a photo, note, map pin, source link and question.", "digital-twins.html"),
                ],
            },
            {
                "title": "Do not duplicate official facts here.",
                "body": "The ferry lab keeps the detailed source trails and project context. Civilisation of Sand uses Gumpi as a bridge into simulation and capability questions.",
            },
        ],
    },
    {
        "slug": "trust-work",
        "file": "trust-work.html",
        "title": "Trust, work and contribution",
        "description": "Training, Try Everything roles, trust ladders, co-op pathways and fair chances to learn, help, rest, earn and choose.",
        "lede": "Nobody needs to be assigned a grand destiny. People need fair chances to learn, help, rest, earn and choose.",
        "actions": [("Community benefit builder", "builders/community-benefit.html"), ("Visit Ready S.E.T.", PUBLIC_LINKS["Ready S.E.T. Co-op Trust Hub"])],
        "sections": [
            {
                "title": "Possible role rotations.",
                "body": "Try Everything can help people sample useful roles without being trapped in them.",
                "cards": [
                    card("Maker", "Repair, tool care, simple fabrication and safe workshop habits."),
                    card("Steward", "Source trails, privacy boundaries, consent notes and review flags."),
                    card("Data helper", "Photos, maps, public records, spreadsheets and open-data asks."),
                    card("Ferry helper", "Arrival, logistics, wayfinding and scenario notes."),
                    card("Care helper", "Access, rest, translation, check-ins and safeguards."),
                    card("Robotics learner", "Safe support tasks, not human replacement."),
                ],
            },
            {
                "title": "Trust before assets.",
                "body": "Shared tools, data, jobs, spaces and funds need public trust before they scale.",
                "list": [
                    "Keep public and private boundaries visible.",
                    "Name what is draft.",
                    "Let people leave with a useful skill or note.",
                ],
            },
        ],
    },
    {
        "slug": "wealth-mutuals",
        "file": "wealth-mutuals.html",
        "title": "Community wealth without advice",
        "description": "A careful bridge to community wealth, mutual care, shared assets and local reinvestment without legal or financial advice.",
        "lede": "The wealth layer asks how capability growth could benefit people instead of extracting from them. It is not legal, financial, tax, investment, insurance or Native Title advice.",
        "actions": [("Community benefit builder", "builders/community-benefit.html"), ("Visit Mutuals site", PUBLIC_LINKS["Moreton Bay Community Wealth and Mutuals"])],
        "sections": [
            {
                "title": "Questions worth holding.",
                "body": "Community wealth language can become dangerous when it sounds like a promise. Keep it as a map of questions until qualified advice and proper authority exist.",
                "cards": [
                    card("Shared assets", "What could be held, maintained and reported in ways ordinary people can inspect?"),
                    card("Mutual care", "What work keeps people safe, connected and supported before crisis?"),
                    card("Local reinvestment", "What value can stay visible and useful close to home?"),
                    card("Data sovereignty", "What should people and communities control before data becomes value?"),
                ],
            },
            {
                "title": "Strong warning.",
                "body": "This page is not advice. Real funds, trusts, mutual structures, insurance, tax, land, cultural and Native Title matters need qualified and community-led review.",
            },
        ],
    },
    {
        "slug": "digital-twins",
        "file": "digital-twins.html",
        "title": "Digital twins that show assumptions",
        "description": "Plain-language digital twin and simulation layers for places, sources, self-sovereign data and local-first sharing.",
        "lede": "A digital twin can start with a photo, a note, a source link, a map pin and a question. The important part is showing assumptions before decisions harden.",
        "hero_image": "assets/img/heroes/digital-twins-hero.webp",
        "hero_alt": "A coastal workbench with a transparent island digital twin, ferry routes, source cards and translucent assumption layers",
        "actions": [("Place evidence builder", "builders/place-evidence.html"), ("Visit Digital Twin Builders", PUBLIC_LINKS["Straddie Digital Twin Builders"])],
        "sections": [
            {
                "title": "Start small and honest.",
                "body": "The best first twin is humble: what is seen, when it was seen, who can verify it, what is unknown, and what should stay private.",
                "cards": [
                    card("Place mesh", "Photos, map pins, notes and source links for places and routes."),
                    card("Before and after", "Use modelling to compare options before physical change."),
                    card("Local-first data", "Keep sensitive raw context local where possible and share only what is chosen."),
                    card("Assumption ledger", "Record what the model knows, guesses and refuses to guess."),
                ],
            },
            {
                "title": "Self-sovereign sharing.",
                "body": "People should know what is public, private, permissioned, draft or sensitive before AI, maps or simulations touch it.",
                "list": [
                    "Public facts can be linked.",
                    "Private notes stay private by default.",
                    "Cultural and sensitive data needs stronger authority and care.",
                ],
            },
        ],
    },
    {
        "slug": "energy-resilience",
        "file": "energy-resilience.html",
        "title": "Energy and resilience",
        "description": "Solar, wave, tidal, sand batteries, microgrids, disaster kiosks, water, food, repair and space-weather scenarios without overclaiming.",
        "lede": "Energy resilience is not a magic machine. It is a layered question about generation, storage, repair, prioritisation, public institutions and what happens when systems are stressed.",
        "hero_image": "assets/img/heroes/energy-resilience-hero.webp",
        "hero_alt": "A coastal resilience system with solar panels, small wind, wave research buoys, a sand-battery cutaway, gardens and microgrid lines",
        "actions": [("Scenario room builder", "builders/scenario-room.html"), ("Visit Space Weather News", PUBLIC_LINKS["Space Weather News"])],
        "sections": [
            {
                "title": "Possible layers to model.",
                "body": "Each layer needs source checking and technical review before strong claims. The site can still help people see how the pieces might relate.",
                "cards": [
                    card("Solar and microgrids", "Local generation, islanding, safe priorities and maintenance."),
                    card("Wave and tidal ideas", "Research questions and source trails, not instant infrastructure."),
                    card("Sand batteries", "Thermal storage as a testable simulation and education pathway."),
                    card("Disaster kiosks", "Offline information, charging, check-ins and local repair support."),
                    card("Water and food loops", "Practical resilience beyond electricity."),
                    card("Space weather", "A plausible scenario for hardening systems without fear marketing."),
                ],
            },
            {
                "title": "Do not overpromise.",
                "body": "Energy pages must keep performance, cost, safety and readiness claims under review.",
            },
        ],
    },
    {
        "slug": "brisbane-space-summit",
        "file": "brisbane-space-summit.html",
        "title": "A bridge to Brisbane and peaceful space",
        "description": "How Civilisation of Sand could feed a Brisbane Peaceful Space and Civic AI Summit conversation without announcing partners, dates or venues.",
        "lede": "Civilisation of Sand can feed a possible summit with scenario rooms, source trails, builders and a public simulation story. It is not announcing a summit.",
        "actions": [("Summit bridge builder", "builders/summit-bridge.html"), ("Visit summit concept", PUBLIC_LINKS["Brisbane Peaceful Space and Civic AI Summit"])],
        "sections": [
            {
                "title": "What this bridge can offer.",
                "body": "The bridge keeps sand-to-stars language public-safe: local resilience, civic AI, peaceful space, sky literacy and review rooms before big claims.",
                "cards": [
                    card("Scenario rooms", "Great-filter prompts that could become review-table materials."),
                    card("Civic AI", "Local-first, source-aware, human-reviewed tools for public understanding."),
                    card("Peaceful space commons", "A values lane, not a defence or partner claim."),
                    card("Eclipse and sky literacy", "Wonder, observation and preparedness without hype."),
                ],
            },
            {
                "title": "Clear limits.",
                "body": "This site does not claim partners, speakers, venues or dates. The summit repo carries the support invitation and event-convening pathway.",
            },
        ],
    },
    {
        "slug": "learning-university",
        "file": "learning-university.html",
        "title": "A learning and research node",
        "description": "A possible future learning, research or university node framed as public questions, student projects and reviewable briefs.",
        "lede": "This is not a university claim. It is a possible learning layer where plausible sci-fi becomes testable assignments, source trails and practical public projects.",
        "actions": [("University question builder", "builders/university-question.html"), ("Open Genesis layer", "genesis-acceleration.html")],
        "sections": [
            {
                "title": "What a learning node might do.",
                "body": "The useful public version turns big ideas into safe, reviewable learning tasks.",
                "cards": [
                    card("Citizen science", "Observation, source trails, small safe measurements and public data literacy."),
                    card("Materials education", "Sand, glass, ceramics, dust safety, thermal storage and recycling loops.", "material-stack.html"),
                    card("Responsible AI", "Prompting, source checking, local data care and human review.", "ai-robotics.html"),
                    card("Digital twins", "Place models that show assumptions and uncertainty.", "digital-twins.html"),
                    card("Cultural humility", "Knowing when a question is not yours to answer."),
                    card("Research briefs", "Clear Markdown handoffs for future reviewers, students or partners."),
                ],
            },
            {
                "title": "Turn wild into researchable.",
                "body": "A good student question names what is imagined, what is known, what is unknown, what source would help, what boundary applies, and what small step comes next.",
            },
        ],
    },
    {
        "slug": "roadmap",
        "file": "roadmap.html",
        "title": "A staged public path",
        "description": "A practical, playful and non-coercive roadmap from noticing and documenting through review rooms and deep-infrastructure questions.",
        "lede": "The roadmap keeps the first steps useful and the deep steps conditional. It does not ask anyone to leap from curiosity to a megaproject.",
        "actions": [("Choose a quest", "story-quests.html"), ("Prepare handoff", "builders/ecosystem-handoff.html")],
        "sections": [
            {
                "title": "Ten stages.",
                "body": "Each stage should leave behind something a person, organiser, reviewer or future agent can actually use.",
                "timeline": [
                    "Notice and document",
                    "Choose a quest",
                    "Repair and make",
                    "Build trust and roles",
                    "Simulate and source-check",
                    "Test small lawful prototypes",
                    "Fund useful public infrastructure",
                    "Build public learning loops",
                    "Convene review rooms",
                    "Explore deep infrastructure only after review",
                ],
            },
            {
                "title": "The spirit of the path.",
                "body": "Joyful responsible abundance means practical local usefulness, more choice, better care, better evidence and no pressure to join a belief system.",
            },
        ],
    },
    {
        "slug": "ecosystem-links",
        "file": "ecosystem-links.html",
        "title": "Connected projects, clear pathways",
        "description": "Where neighbouring repos fit and what Civilisation of Sand should link out to instead of duplicating.",
        "lede": "Civilisation of Sand is a readable gateway into the wider ecosystem: story, materials, filters, quests, ledgers and handoff points. Neighbouring repos carry the specialist detail.",
        "hero_image": "assets/img/heroes/ecosystem-map-hero.webp",
        "hero_alt": "A luminous ecosystem map on a sandstone table with connected project symbols, material samples and coastal island contours",
        "actions": [("Open builders", "builders/index.html"), ("Read sources", "sources.html")],
        "sections": [
            {
                "title": "Where to go next.",
                "body": "Use these bridges to send readers to the page that already has the deeper context, source trail or builder pattern.",
                "table": [
                    ("Civilisation of Sand", "Subterranean Kardashev-scale simulation, playable public story and connective ecosystem map.", "index.html"),
                    ("Mineral Moonshots", "Wider mineral and spacefaring atlas.", PUBLIC_LINKS["Mineral Moonshots"]),
                    ("Mineral Moonshots Materials", "Element-by-element mineral-sands map for silica, titanium, zircon and rare-earth discipline.", PUBLIC_LINKS["Mineral Moonshots Materials"]),
                    ("Straddie Maker-Space Lab", "Practical making, repair, tools, upcycling and maker forms.", PUBLIC_LINKS["Straddie Maker-Space Lab"]),
                    ("Straddie Maker-Space Sand", "Hands-on sand, material shelf, geopolymers, tool bench and product-passport bridge.", PUBLIC_LINKS["Straddie Maker-Space Sand"]),
                    ("Gumpi Ferry Lab", "Ferry data, source trail, photos, maps and simulation workflows.", PUBLIC_LINKS["Dunwich Gumpi Ferry Terminal Open Data Lab"]),
                    ("Ready S.E.T.", "Trust, jobs, training and co-op front door.", PUBLIC_LINKS["Ready S.E.T. Co-op Trust Hub"]),
                    ("Moreton Bay Community Wealth", "Wealth and mutual explainers without advice.", PUBLIC_LINKS["Moreton Bay Community Wealth and Mutuals"]),
                    ("Digital Twin Builders", "Prompt builders and place/world preparation.", PUBLIC_LINKS["Straddie Digital Twin Builders"]),
                    ("Digital Twin Builder Boundaries", "Context control, public/private labels, status labels and review gates for shared files.", PUBLIC_LINKS["Straddie Digital Twin Builders Boundaries"]),
                    ("Events Engine", "Source-backed event atlas and public event context.", PUBLIC_LINKS["Quandamooka Country Events Engine"]),
                    ("P4A", "Civic governance experiments and broader public-good architecture.", PUBLIC_LINKS["P4A"]),
                    ("P4A Rabbit Hole", "Deeper civic rooms for ledgers, law, sensorium ideas and public trust architecture.", PUBLIC_LINKS["P4A Rabbit Hole"]),
                    ("Brisbane Summit", "Possible civic AI and peaceful space convening/support pathway.", PUBLIC_LINKS["Brisbane Peaceful Space and Civic AI Summit"]),
                    ("AUKUS Space Gambit", "ISS / peaceful space / transition hypothesis lane.", PUBLIC_LINKS["AUKUS Space Gambit"]),
                    ("Grants Lab", "Grant readiness, profiles and opportunity matching.", PUBLIC_LINKS["Stradbroke Grants Lab"]),
                    ("Strange But True", "Local public support doorway and grounded service framing.", PUBLIC_LINKS["Strange But True"]),
                    ("Strange But True Community Ledger", "Opt-in public support records and honour-board pattern.", PUBLIC_LINKS["Strange But True Community Ledger"]),
                    ("Cosmic Nexus", "Mystery, myth, UAP, film, festival, travel and governance lanes kept separate from evidence claims.", PUBLIC_LINKS["Cosmic Nexus"]),
                    ("Quandamooka Film Festival", "Phone-first films, AI storyboarding, source trails, screenings and public/private story care.", PUBLIC_LINKS["Quandamooka Film Festival"]),
                ],
            }
        ],
    },
    {
        "slug": "boundaries",
        "file": "boundaries.html",
        "title": "The boundary is part of the design",
        "description": "Public boundaries for culture, consent, safety, sources, AI, robotics, children, environment, law and finance.",
        "lede": "This is a map of ideas, possible pathways, source trails and practical starting points. Real decisions belong with the right people, proper review and community consent.",
        "hero_image": "assets/img/heroes/boundaries-hero.webp",
        "hero_alt": "A calm coastal civic review room with a round table, source-card trays, privacy screens and light boundaries between public and private areas",
        "actions": [("Risk boundary builder", "builders/risk-boundary.html"), ("Sources", "sources.html")],
        "sections": [
            {
                "title": "What this site is not.",
                "body": "The public posture needs to be boringly clear so the imagination can stay useful.",
                "cards": [
                    card("Not an approval claim", "No QYAC, MMEICAC, Elders, Council, university, funder, school, business or community endorsement is implied."),
                    card("Not a mining proposal", "No claim that mineral extraction should restart, and no processing claim."),
                    card("Not an engineering plan", "Subterranean infrastructure is a simulation and story space unless properly reviewed."),
                    card("Not legal or financial advice", "Trust, fund, mutual, tax, insurance, Native Title and investment matters need qualified advice."),
                    card("Not health or safety advice", "Hazards, dust, radiation, biology, robotics and youth activities need proper controls."),
                    card("Not a defence claim", "Space-security and defence-adjacent ideas stay labelled as hypothesis or source trail."),
                ],
            },
            {
                "title": "Who gets to say no?",
                "body": "A useful simulation keeps refusal available. Cultural authority, landholder permission, environmental review, professional review, privacy and community consent are not obstacles to dodge. They are part of the design.",
                "list": [
                    "Proper cultural review.",
                    "Proper community consultation.",
                    "Landholder permission.",
                    "Environmental and engineering review.",
                    "Safety, legal, privacy and child/youth safeguards.",
                    "Source and copyright discipline.",
                ],
            },
        ],
    },
    {
        "slug": "sources",
        "file": "sources.html",
        "title": "Source trail and open questions",
        "description": "Local source documents, repo homes inspected, old brainstorm boundaries and claims needing future verification.",
        "lede": "This page records the source lanes behind the site. It does not turn old AI brainstorms into public truth.",
        "actions": [("Read boundaries", "boundaries.html"), ("Open ecosystem links", "ecosystem-links.html")],
        "sections": [
            {
                "title": "Local source documents used as draft context.",
                "body": "These labels describe local archive documents used to shape the public map. They are not presented as verified public authority.",
                "cards": [
                    card("Civilisation of Sand", "Mineral-sand and subterranean eco-civilisation brainstorm source."),
                    card("Straddie Sovereign Wealth Fund and Civilisation of Sand research briefs", "Community wealth, local resources, trust and governance context."),
                    card("The Amity Stratum and Subterranean City frameworks", "Legacy subterranean and Silica Citadel concept material."),
                    card("Silica Citadel Education", "Try Everything learning, roles and distributed classroom patterns."),
                    card("GenesisAI, Sands and Kardashev Civilisation", "High-energy technical acceleration source treated as concept until verified."),
                    card("Subterranean Crystal City Kardashev Ground Station", "Solar-event, underground city, respawn and Kardashev-adaptive scenario source."),
                    card("Solar Swarm Satellite Research Report", "Virtual Solar Swarm source for decentralised solar-system sensing and space-weather scenarios."),
                    card("Web3 Sensorium for Science Debate", "Source for comparing known science, fringe hypotheses, uncertainty and digital-twin evidence labels."),
                    card("Cosmic Nexus UAP, AI, AA, R&D", "Mystery, UAP, ancient-aeronautics, membership, research and ethics source, treated as scenario material."),
                    card("What if UAP are Underwater Civilizations", "Abyss Protocol source used as a deep wargame and ecological-politeness thought experiment, not as evidence."),
                    card("Quandamooka Film Festival", "Draft local sibling repo used for story-builder, AI storyboard, screening and source-trail patterns."),
                    card("Virtual Minjerribah and Digital Twin sources", "Place mesh, simulation and source-aware modelling context."),
                ],
            },
            {
                "title": "Repo homes inspected.",
                "body": "The sibling repos shape link boundaries and tone. Civilisation of Sand links out instead of copying their work.",
                "table": [(name, "Public bridge target", url) for name, url in PUBLIC_LINKS.items()],
            },
            {
                "title": "Claims needing future source checking.",
                "body": "Before any page becomes confident about specific agencies, programs, model capabilities, funding, rare-earths, nuclear, fusion, biomining, defence or Indigenous data governance, it needs a fresh source pass from reliable current sources.",
                "list": [
                    "Government, executive-order or agency-specific claims.",
                    "Named AI tools and scientific model capabilities.",
                    "Material processing, rare-earth, radioactive or biological claims.",
                    "Engineering, safety, health, legal and financial claims.",
                    "Any cultural, consent or data-governance claim involving real groups.",
                ],
            },
        ],
    },
]


BUILDERS = [
    {
        "id": "entry-point",
        "title": "Entry Point Builder",
        "purpose": "Choose a doorway into the Civilisation of Sand without needing to accept the whole vision.",
        "filename": "entry-point",
        "fields": [
            {"name": "doorway", "label": "Chosen doorway", "type": "select", "options": ["Learning", "Making", "Mapping", "Care", "Story", "Resilience", "Materials", "AI and robotics"]},
            {"name": "curiosity", "label": "What are you curious about?", "type": "textarea"},
            {"name": "first_step", "label": "Small first step", "type": "textarea"},
        ],
    },
    {
        "id": "scenario-room",
        "title": "Scenario Room Builder",
        "purpose": "Turn a great-filter threat into a calm design brief.",
        "filename": "scenario-room",
        "fields": [
            {"name": "scenario", "label": "Scenario or threat", "type": "text"},
            {"name": "needs", "label": "What people would need", "type": "textarea"},
            {"name": "dangerous_to_fake", "label": "What would be dangerous to fake?", "type": "textarea"},
        ],
    },
    {
        "id": "quest-sheet",
        "title": "Quest Sheet Builder",
        "purpose": "Prepare a small useful action with boundaries and next steps.",
        "filename": "quest-sheet",
        "fields": [
            {"name": "quest", "label": "Quest name", "type": "text"},
            {"name": "helpful_action", "label": "Helpful action", "type": "textarea"},
            {"name": "done_looks_like", "label": "Done looks like", "type": "textarea"},
        ],
    },
    {
        "id": "capability-level",
        "title": "Capability Level Builder",
        "purpose": "Map what someone can learn next without turning it into a rank.",
        "filename": "capability-level",
        "fields": [
            {"name": "current_stage", "label": "Current learning stage", "type": "select", "options": ["Notice", "Prepare", "Try", "Handoff", "Review"]},
            {"name": "support_needed", "label": "Support needed", "type": "textarea"},
            {"name": "next_learning", "label": "Next thing to learn", "type": "textarea"},
        ],
    },
    {
        "id": "material-passport",
        "title": "Material Passport Builder",
        "purpose": "Describe a material, source, safe use, reuse path and unknowns.",
        "filename": "material-passport",
        "fields": [
            {"name": "material", "label": "Material", "type": "text"},
            {"name": "known_uses", "label": "Known safe uses", "type": "textarea"},
            {"name": "unknowns", "label": "Unknowns and safety limits", "type": "textarea"},
        ],
    },
    {
        "id": "resource-loop",
        "title": "Resource Loop Builder",
        "purpose": "Map an in-situ resource pathway from waste or local material to useful output.",
        "filename": "resource-loop",
        "fields": [
            {"name": "input", "label": "Input material or resource", "type": "text"},
            {"name": "pathway", "label": "Possible pathway", "type": "textarea"},
            {"name": "review_needed", "label": "Review needed", "type": "textarea"},
        ],
    },
    {
        "id": "maker-project",
        "title": "Maker Project Builder",
        "purpose": "Turn a repair or build idea into a practical brief.",
        "filename": "maker-project",
        "fields": [
            {"name": "project", "label": "Project idea", "type": "text"},
            {"name": "tools", "label": "Tools and materials", "type": "textarea"},
            {"name": "safety", "label": "Safety checks", "type": "textarea"},
        ],
    },
    {
        "id": "place-evidence",
        "title": "Place Evidence Builder",
        "purpose": "Capture photos, observations and official sources for a place.",
        "filename": "place-evidence",
        "fields": [
            {"name": "place", "label": "Place", "type": "text"},
            {"name": "observations", "label": "Observations", "type": "textarea"},
            {"name": "evidence", "label": "Photos, maps or source links", "type": "textarea"},
        ],
    },
    {
        "id": "open-data-ask",
        "title": "Open Data Ask Builder",
        "purpose": "Write a respectful request for public data or records.",
        "filename": "open-data-ask",
        "fields": [
            {"name": "data_needed", "label": "Data or record needed", "type": "textarea"},
            {"name": "public_benefit", "label": "Public benefit", "type": "textarea"},
            {"name": "recipient", "label": "Possible recipient", "type": "text"},
        ],
    },
    {
        "id": "ai-robotics-check",
        "title": "AI Robotics Check Builder",
        "purpose": "Decide where AI or robotics could help and what must stay human-reviewed.",
        "filename": "ai-robotics-check",
        "fields": [
            {"name": "task", "label": "Task or workflow", "type": "text"},
            {"name": "ai_help", "label": "Where AI or robotics could help", "type": "textarea"},
            {"name": "human_review", "label": "What must stay human-reviewed", "type": "textarea"},
        ],
    },
    {
        "id": "locus-of-control",
        "title": "Locus Of Control Builder",
        "purpose": "Sort ideas into control, influence and collective decision.",
        "filename": "locus-of-control",
        "fields": [
            {"name": "control", "label": "In our control", "type": "textarea"},
            {"name": "influence", "label": "In our influence", "type": "textarea"},
            {"name": "collective", "label": "Needs collective decision", "type": "textarea"},
        ],
    },
    {
        "id": "community-benefit",
        "title": "Community Benefit Builder",
        "purpose": "Map who benefits, who might be burdened and who needs a say.",
        "filename": "community-benefit",
        "fields": [
            {"name": "benefits", "label": "Who may benefit?", "type": "textarea"},
            {"name": "burdens", "label": "Who may carry burden?", "type": "textarea"},
            {"name": "needs_say", "label": "Who needs a say?", "type": "textarea"},
        ],
    },
    {
        "id": "risk-boundary",
        "title": "Risk Boundary Builder",
        "purpose": "Identify cultural, legal, safety, privacy, ecological and engineering boundaries.",
        "filename": "risk-boundary",
        "fields": [
            {"name": "risk", "label": "Risk or boundary", "type": "textarea"},
            {"name": "reviewer", "label": "Who should review?", "type": "textarea"},
            {"name": "stop_rule", "label": "Stop rule", "type": "textarea"},
        ],
    },
    {
        "id": "summit-bridge",
        "title": "Summit Bridge Builder",
        "purpose": "Prepare a public-safe note for a possible Brisbane summit review room.",
        "filename": "summit-bridge",
        "fields": [
            {"name": "room", "label": "Possible review room", "type": "text"},
            {"name": "contribution", "label": "What this could contribute", "type": "textarea"},
            {"name": "no_claims", "label": "Claims not being made", "type": "textarea"},
        ],
    },
    {
        "id": "university-question",
        "title": "University Question Builder",
        "purpose": "Turn a wild idea into a researchable question.",
        "filename": "university-question",
        "fields": [
            {"name": "wild_idea", "label": "Wild idea", "type": "textarea"},
            {"name": "research_question", "label": "Researchable question", "type": "textarea"},
            {"name": "method", "label": "Possible method or source", "type": "textarea"},
        ],
    },
    {
        "id": "ecosystem-handoff",
        "title": "Ecosystem Handoff Builder",
        "purpose": "Prepare notes for another agent, human organiser or future repo.",
        "filename": "ecosystem-handoff",
        "fields": [
            {"name": "handoff_to", "label": "Who or what is this for?", "type": "text"},
            {"name": "context", "label": "Context they need", "type": "textarea"},
            {"name": "next_work", "label": "Next work", "type": "textarea"},
        ],
    },
]


def write(path, content):
    target = ROOT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content.rstrip() + "\n", encoding="utf-8")


def rel_prefix(path):
    return "../" if "/" in path else ""


def page_url(path):
    return SITE_URL if path == "index.html" else SITE_URL + path


def html_head(title, description, path):
    prefix = rel_prefix(path)
    full_title = f"{title} | {SITE_TITLE}"
    url = page_url(path)
    return dedent(f"""\
        <!doctype html>
        <html lang="en-AU">
        <head>
          <meta charset="utf-8">
          <meta name="viewport" content="width=device-width, initial-scale=1">
          <meta name="description" content="{escape(description)}">
          <meta name="theme-color" content="#064b4f">
          <meta property="og:title" content="{escape(full_title)}">
          <meta property="og:description" content="{escape(description)}">
          <meta property="og:type" content="website">
          <meta property="og:url" content="{escape(url)}">
          <meta property="og:image" content="{escape(SOCIAL_IMAGE)}">
          <meta property="og:site_name" content="{SITE_TITLE}">
          <meta name="twitter:card" content="summary_large_image">
          <meta name="twitter:title" content="{escape(full_title)}">
          <meta name="twitter:description" content="{escape(description)}">
          <meta name="twitter:image" content="{escape(SOCIAL_IMAGE)}">
          <title>{escape(full_title)}</title>
          <link rel="canonical" href="{escape(url)}">
          <link rel="icon" href="{prefix}assets/img/favicon.svg" type="image/svg+xml">
          <link rel="apple-touch-icon" href="{prefix}assets/img/apple-touch-icon.png">
          <link rel="preconnect" href="https://fonts.googleapis.com">
          <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
          <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Merriweather:wght@700;900&display=swap" rel="stylesheet">
          <link rel="stylesheet" href="{prefix}assets/css/styles.css">
        </head>
    """)


def link_attrs(url):
    if url.startswith("http"):
        return ' target="_blank" rel="noopener noreferrer"'
    return ""


def render_actions(actions):
    if not actions:
        return ""
    items = []
    for index, (label, href) in enumerate(actions):
        klass = "button primary" if index == 0 else "button secondary"
        items.append(f'<a class="{klass}" href="{escape(href)}"{link_attrs(href)}>{escape(label)}</a>')
    return '<div class="hero-actions">' + "".join(items) + "</div>"


def render_cards(cards):
    return '<div class="card-grid">' + "\n".join(render_card(item) for item in cards) + "</div>"


def render_card(item):
    link = ""
    if item.get("link"):
        link = f'<a class="text-link" href="{escape(item["link"])}"{link_attrs(item["link"])}>{escape(item.get("link_text", "Open"))}</a>'
    return dedent(f"""\
        <article class="info-card">
          <h3>{escape(item["title"])}</h3>
          <p>{escape(item["body"])}</p>
          {link}
        </article>
    """)


def render_list(items):
    return '<ul class="plain-list">' + "".join(f"<li>{escape(item)}</li>" for item in items) + "</ul>"


def render_table(rows):
    body = []
    for first, second, third in rows:
        link = f'<a href="{escape(third)}"{link_attrs(third)}>Open</a>' if third else ""
        body.append(f"<tr><th>{escape(first)}</th><td>{escape(second)}</td><td>{link}</td></tr>")
    return '<div class="table-wrap"><table><thead><tr><th>Name</th><th>Role</th><th>Link</th></tr></thead><tbody>' + "".join(body) + "</tbody></table></div>"


def render_timeline(items):
    return '<ol class="timeline">' + "".join(f"<li><span>{index:02d}</span><p>{escape(item)}</p></li>" for index, item in enumerate(items, 1)) + "</ol>"


def render_section(section):
    parts = [
        '<section class="section">',
        '<div class="section-inner">',
        f'<div class="section-heading"><h2>{escape(section["title"])}</h2><p>{escape(section.get("body", ""))}</p></div>',
    ]
    if "cards" in section:
        parts.append(render_cards(section["cards"]))
    if "list" in section:
        parts.append(render_list(section["list"]))
    if "table" in section:
        parts.append(render_table(section["table"]))
    if "timeline" in section:
        parts.append(render_timeline(section["timeline"]))
    parts.extend(["</div>", "</section>"])
    return "\n".join(parts)


def render_page_hero_aside(page):
    if page.get("hero_image"):
        return (
            '<figure class="page-hero-art">'
            f'<img src="{escape(page["hero_image"])}" alt="{escape(page.get("hero_alt", ""))}">'
            "</figure>"
        )
    return dedent("""\
        <div class="hero-note">
          <strong>Public posture</strong>
          <p>Draft thinking map. Source-aware, choice-based and review-friendly. Real decisions belong with the right people.</p>
        </div>
    """).strip()


def render_standard_page(page):
    body = [html_head(page["title"], page["description"], page["file"])]
    body.append(f'<body data-page="{escape(page["slug"])}">')
    body.append('<a class="skip-link" href="#main">Skip to content</a>')
    body.append('<header class="site-header" data-site-header></header>')
    body.append('<main id="main">')
    hero_aside = render_page_hero_aside(page)
    hero_class = "page-hero page-hero-split" if page.get("hero_image") else "page-hero"
    body.append(dedent(f"""\
        <section class="{hero_class}">
          <div class="hero-copy">
            <h1>{escape(page["title"])}</h1>
            <p>{escape(page["lede"])}</p>
            {render_actions(page.get("actions", []))}
          </div>
          {hero_aside}
        </section>
    """))
    for section in page["sections"]:
        body.append(render_section(section))
    if page.get("bridge"):
        bridge = page["bridge"]
        body.append(dedent(f"""\
            <section class="section accent-band">
              <div class="section-inner split-panel">
                <div>
                  <h2>{escape(bridge["title"])}</h2>
                  <p>{escape(bridge["body"])}</p>
                </div>
                <a class="button primary" href="{escape(bridge["link"])}"{link_attrs(bridge["link"])}>{escape(bridge["label"])}</a>
              </div>
            </section>
        """))
    body.append('<nav class="sequence-nav" data-sequence-nav aria-label="Page sequence"></nav>')
    body.append('</main>')
    body.append('<footer class="site-footer" data-site-footer></footer>')
    body.append('<button class="back-to-top" type="button" data-back-to-top aria-label="Back to top">&uarr;</button>')
    body.append('<script src="assets/js/site-nav.js"></script>')
    body.append('</body></html>')
    return "\n".join(body)


def page_description(slug, label):
    if slug == "index":
        return TAGLINE
    if slug == "builders":
        return "Directory of Markdown builders for quests, scenarios, material passports, risk boundaries and handoff notes."
    if slug == "site-map":
        return "A public index of every site page, builder page and outbound auraofintelligence project link."
    page = next((item for item in STANDARD_PAGES if item["slug"] == slug), None)
    if page:
        return page.get("description", label)
    return label


def aura_link_role(url):
    prefix = "https://auraofintelligence.github.io/"
    if not url.startswith(prefix):
        return "External link"
    target = url[len(prefix):].strip("/")
    if not target:
        return "auraofintelligence.github.io"
    parts = target.split("/", 1)
    repo = parts[0]
    path = f"/{parts[1]}" if len(parts) > 1 else "/"
    if path == "/":
        return f"{repo} repo home"
    return f"{repo}{path}"


def site_map_page_data():
    page_rows = [(label, page_description(slug, label), href) for slug, href, label in SEQUENCE]
    builder_rows = [("Builder directory", "All public Markdown builders in one place.", "builders/index.html")]
    builder_rows.extend((builder["title"], builder["purpose"], f"builders/{builder['id']}.html") for builder in BUILDERS)
    outbound_rows = [(name, aura_link_role(url), url) for name, url in PUBLIC_LINKS.items()]
    return {
        "slug": "site-map",
        "file": "site-map.html",
        "title": "Site map",
        "description": "A public index of Civilisation of Sand pages, builder pages and outbound auraofintelligence project links.",
        "lede": "One place to find every public page in this site, every builder page, and every outbound auraofintelligence project bridge used by the Civilisation of Sand.",
        "actions": [("Open builders", "builders/index.html"), ("Open ecosystem map", "ecosystem-links.html")],
        "sections": [
            {
                "title": "Public pages.",
                "body": "The main reading path, including the sitemap itself, in sequence order.",
                "table": page_rows,
            },
            {
                "title": "Builder pages.",
                "body": "Interactive pages that create public-safe Markdown handoffs in the browser.",
                "table": builder_rows,
            },
            {
                "title": "Outbound auraofintelligence links.",
                "body": "External project bridges this site points to instead of duplicating another repo's job.",
                "table": outbound_rows,
            },
        ],
    }


def render_site_map():
    return render_standard_page(site_map_page_data())


def render_home():
    actions = [("Choose your doorway", "start.html"), ("Open the builders", "builders/index.html")]
    body = [html_head("Home", TAGLINE, "index.html")]
    body.append('<body data-page="index">')
    body.append('<a class="skip-link" href="#main">Skip to content</a>')
    body.append('<header class="site-header" data-site-header></header>')
    body.append('<main id="main">')
    body.append(dedent(f"""\
        <section class="home-hero">
          <div class="home-hero-copy">
            <h1>{SITE_TITLE}</h1>
            <p>{escape(TAGLINE)}</p>
            {render_actions(actions)}
            <p class="micro-note">Free to explore. Source-aware. You choose what to believe.</p>
          </div>
          <figure class="hero-art">
            <img src="assets/img/civilisation-of-sand-hero.png" alt="Illustrated cutaway of a living coastal surface above a warm subterranean civic city simulation">
          </figure>
        </section>
        <section class="section first-steps">
          <div class="section-inner">
            <div class="section-heading centred">
              <h2>Begin your journey</h2>
              <p>Pick a doorway that matches your curiosity today.</p>
            </div>
            <div class="doorway-grid">
              <a class="doorway-card teal" href="start.html"><span>01</span><h3>Start here</h3><p>A gentle entry to the story, city and how to play.</p></a>
              <a class="doorway-card ochre" href="story-quests.html"><span>02</span><h3>Play a quest</h3><p>Guided missions that teach by doing, not telling.</p></a>
              <a class="doorway-card gold" href="simulation.html"><span>03</span><h3>Explore the city</h3><p>Walk the subterranean neighbourhoods and systems.</p></a>
              <a class="doorway-card blue" href="builders/index.html"><span>04</span><h3>Use a builder</h3><p>Turn a thought into a clean Markdown handoff.</p></a>
            </div>
          </div>
        </section>
    """))
    home_sections = [
        {
            "title": "What this site helps with.",
            "body": "Civilisation of Sand is the public orientation path: the story engine, quest map and connective tissue between local capability, material learning, AI, robotics, care, digital twins and deep-resilience imagination.",
            "cards": [
                card("Subterranean simulation", "A safe story space for asking how people could thrive through great filters.", "subterranean-city.html"),
                card("Quest pathways", "Role paths that help people sample useful work without manipulation.", "story-quests.html"),
                card("Ledger honour boards", "Opt-in, receipt-backed public recognition that works like a correction-friendly contribution trail.", "ledger.html"),
                card("Resource wisdom", "Repair, reuse, material passports and safe local loops.", "in-situ-resources.html"),
                card("Source and consent", "Boundaries that keep authority with the right people.", "boundaries.html"),
            ],
        },
        {
            "title": "The life-game rule.",
            "body": "Every game-like element must give people more choice, more clarity or a practical next step.",
            "list": [
                "Ledger leaderboards only when they are opt-in, receipt-backed and correction-friendly.",
                "No shame loops.",
                "No pretending real community consent can be gamified.",
                "No chosen-one framing.",
            ],
        },
    ]
    for section in home_sections:
        body.append(render_section(section))
    body.append(dedent("""\
        <section class="section accent-band">
          <div class="section-inner split-panel">
            <div>
              <h2>Leave with something useful.</h2>
              <p>The builders turn curiosity into Markdown notes: scenario rooms, material passports, open-data asks, risk boundaries, community benefit maps and ecosystem handoffs.</p>
            </div>
            <a class="button primary" href="builders/index.html">Open builders</a>
          </div>
        </section>
    """))
    body.append('<nav class="sequence-nav" data-sequence-nav aria-label="Page sequence"></nav>')
    body.append('</main>')
    body.append('<footer class="site-footer" data-site-footer></footer>')
    body.append('<button class="back-to-top" type="button" data-back-to-top aria-label="Back to top">&uarr;</button>')
    body.append('<script src="assets/js/site-nav.js"></script>')
    body.append('</body></html>')
    return "\n".join(body)


def render_builder_index():
    body = [html_head("Markdown builders", "Directory of Civilisation of Sand Markdown builders.", "builders/index.html")]
    body.append('<body data-page="builders">')
    body.append('<a class="skip-link" href="#main">Skip to content</a>')
    body.append('<header class="site-header" data-site-header></header>')
    body.append('<main id="main">')
    body.append(dedent("""\
        <section class="page-hero">
          <div class="hero-copy">
            <h1>Markdown builders</h1>
            <p>Friendly forms that autosave in your browser and turn messy thinking into clean Markdown handoffs.</p>
          </div>
          <div class="hero-note">
            <strong>Builder rule</strong>
            <p>Each builder should leave you with something useful, source-aware and easy to review.</p>
          </div>
        </section>
        <section class="section">
          <div class="section-inner">
            <div class="builder-directory">
    """))
    for builder in BUILDERS:
        body.append(dedent(f"""\
              <a class="builder-tile" href="{builder["id"]}.html">
                <h2>{escape(builder["title"])}</h2>
                <p>{escape(builder["purpose"])}</p>
              </a>
        """))
    body.append(dedent("""\
            </div>
          </div>
        </section>
      </main>
      <footer class="site-footer" data-site-footer></footer>
      <button class="back-to-top" type="button" data-back-to-top aria-label="Back to top">&uarr;</button>
      <script src="../assets/js/site-nav.js"></script>
    </body></html>
    """))
    return "\n".join(body)


def render_builder_page(builder):
    body = [html_head(builder["title"], builder["purpose"], f'builders/{builder["id"]}.html')]
    body.append(f'<body data-page="builders" data-builder-id="{builder["id"]}">')
    body.append('<a class="skip-link" href="#main">Skip to content</a>')
    body.append('<header class="site-header" data-site-header></header>')
    body.append('<main id="main" class="builder-main">')
    body.append(dedent(f"""\
        <section class="page-hero builder-hero">
          <div class="hero-copy">
            <h1>{escape(builder["title"])}</h1>
            <p>{escape(builder["purpose"])}</p>
            <div class="hero-actions"><a class="button secondary" href="index.html">All builders</a></div>
          </div>
          <div class="hero-note">
            <strong>Autosave</strong>
            <p>Your draft stays in this browser. Copy or download the Markdown when it is ready to leave your machine.</p>
          </div>
        </section>
        <section class="builder-workbench" data-builder-root>
          <form class="builder-form" data-builder-form>
            <div class="form-head">
              <h2>Write the handoff</h2>
              <p>Short answers are fine. Leave unknowns visible.</p>
            </div>
            <div data-builder-fields></div>
            <div class="builder-actions">
              <button class="button primary" type="button" data-copy-markdown>Copy Markdown</button>
              <button class="button secondary" type="button" data-download-markdown>Download .md</button>
              <button class="button subtle" type="button" data-reset-builder>Reset</button>
            </div>
            <p class="status-line" data-builder-status aria-live="polite"></p>
          </form>
          <aside class="markdown-preview">
            <div class="preview-head">
              <h2>Markdown preview</h2>
              <span data-autosave-state>Saved locally</span>
            </div>
            <pre data-markdown-preview></pre>
          </aside>
        </section>
      </main>
      <footer class="site-footer" data-site-footer></footer>
      <button class="back-to-top" type="button" data-back-to-top aria-label="Back to top">&uarr;</button>
      <script src="../assets/js/site-nav.js"></script>
      <script src="../assets/js/form-builder.js"></script>
    </body></html>
    """))
    return "\n".join(body)


CSS = r"""
:root {
  --deep-teal: #064b4f;
  --living-green: #2e7d73;
  --ocean-blue: #0c5a7a;
  --red-ochre: #b84a2f;
  --solar-gold: #dfa429;
  --sand: #f6f2ea;
  --sand-2: #efe4d2;
  --surface: #fffdf8;
  --graphite: #1f1f1f;
  --muted: #60706c;
  --border: #d9d3c3;
  --shadow: 0 18px 45px rgba(31, 31, 31, 0.12);
  --radius: 8px;
  --max: 1180px;
}

* {
  box-sizing: border-box;
}

html {
  scroll-behavior: smooth;
}

body {
  margin: 0;
  color: var(--graphite);
  background: var(--sand);
  font-family: "Inter", system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
  line-height: 1.6;
}

body.menu-open {
  overflow: hidden;
}

a {
  color: inherit;
}

img {
  display: block;
  max-width: 100%;
}

.skip-link {
  position: absolute;
  left: 1rem;
  top: -5rem;
  z-index: 20;
  background: var(--solar-gold);
  color: var(--graphite);
  padding: 0.75rem 1rem;
  border-radius: var(--radius);
}

.skip-link:focus {
  top: 1rem;
}

.site-header {
  position: sticky;
  top: 0;
  z-index: 10;
  background: rgba(6, 75, 79, 0.97);
  color: #fffdf8;
  box-shadow: 0 1px 0 rgba(255, 255, 255, 0.12);
}

.nav-shell {
  max-width: var(--max);
  margin: 0 auto;
  min-height: 62px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  padding: 0 1.25rem;
}

.brand {
  font-family: "Merriweather", Georgia, serif;
  font-weight: 900;
  font-size: 1.15rem;
  text-decoration: none;
  white-space: nowrap;
}

.site-nav {
  display: flex;
  align-items: center;
  gap: 0.15rem;
}

.site-nav a {
  text-decoration: none;
  font-size: 0.88rem;
  font-weight: 700;
  padding: 0.7rem 0.65rem;
  border-radius: 6px;
  color: rgba(255, 253, 248, 0.86);
}

.site-nav a:hover,
.site-nav a.active {
  color: #fff;
  background: rgba(255, 253, 248, 0.12);
}

.menu-toggle {
  display: none;
  border: 1px solid rgba(255, 255, 255, 0.35);
  background: transparent;
  color: #fff;
  border-radius: 6px;
  min-width: 42px;
  min-height: 42px;
  font-size: 1.25rem;
}

.home-hero {
  min-height: calc(100vh - 190px);
  display: grid;
  grid-template-columns: minmax(280px, 0.72fr) minmax(420px, 1.28fr);
  align-items: stretch;
  max-width: 1440px;
  margin: 0 auto;
  background: var(--surface);
  border-bottom: 1px solid var(--border);
}

.home-hero-copy,
.page-hero-split .hero-copy {
  display: flex;
  flex-direction: column;
  justify-content: center;
  padding: 2.25rem 1.85rem 1.75rem max(2rem, calc((100vw - var(--max)) / 2));
}

.home-hero h1,
.page-hero h1 {
  font-family: "Merriweather", Georgia, serif;
  margin: 0;
  line-height: 1.04;
  color: var(--deep-teal);
}

.home-hero h1 {
  font-size: 3.35rem;
  max-width: 9ch;
}

.home-hero p,
.page-hero p {
  font-size: 1rem;
  max-width: 60ch;
  color: #344541;
}

.hero-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 0.85rem;
  margin-top: 1.1rem;
}

.button {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: 44px;
  padding: 0.64rem 1rem;
  border-radius: 6px;
  border: 1px solid var(--deep-teal);
  font-weight: 800;
  font-size: 0.92rem;
  text-decoration: none;
  cursor: pointer;
  transition: transform 160ms ease, background 160ms ease, border-color 160ms ease;
}

.button:hover {
  transform: translateY(-1px);
}

.button.primary {
  background: var(--deep-teal);
  color: #fffdf8;
}

.button.secondary,
.button.subtle {
  background: transparent;
  color: var(--deep-teal);
}

.button.subtle {
  border-color: var(--border);
}

.micro-note {
  margin-top: 1.1rem;
  font-size: 0.9rem;
  color: var(--muted);
}

.hero-art {
  min-height: 100%;
  margin: 0;
  position: relative;
  overflow: hidden;
}

.hero-art::before {
  content: "";
  position: absolute;
  inset: 0;
  background: linear-gradient(90deg, var(--surface) 0%, rgba(255, 253, 248, 0.6) 8%, rgba(255, 253, 248, 0) 20%);
  pointer-events: none;
}

.hero-art img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.section {
  padding: 4.5rem 1.25rem;
}

.section-inner {
  max-width: var(--max);
  margin: 0 auto;
}

.section-heading {
  max-width: 760px;
  margin-bottom: 2rem;
}

.section-heading.centred {
  text-align: center;
  margin-left: auto;
  margin-right: auto;
}

h2 {
  font-family: "Merriweather", Georgia, serif;
  font-size: 2rem;
  line-height: 1.15;
  margin: 0 0 0.75rem;
  color: var(--deep-teal);
}

h3 {
  margin: 0 0 0.55rem;
  color: var(--deep-teal);
  font-size: 1.05rem;
}

p {
  margin: 0 0 1rem;
}

.doorway-grid,
.card-grid,
.builder-directory {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 1rem;
}

.doorway-card,
.info-card,
.builder-tile,
.hero-note {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: 1.25rem;
  box-shadow: 0 8px 28px rgba(31, 31, 31, 0.06);
}

.doorway-card {
  min-height: 220px;
  text-decoration: none;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}

.doorway-card span {
  width: 42px;
  height: 42px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  border: 1px solid currentColor;
  border-radius: 50%;
  font-weight: 900;
}

.doorway-card.teal {
  color: var(--deep-teal);
}

.doorway-card.ochre {
  color: var(--red-ochre);
}

.doorway-card.gold {
  color: #9b6a00;
}

.doorway-card.blue {
  color: var(--ocean-blue);
}

.page-hero {
  max-width: var(--max);
  margin: 0 auto;
  padding: 4rem 1.25rem 3rem;
  display: grid;
  grid-template-columns: minmax(0, 0.95fr) minmax(360px, 0.85fr);
  gap: 2rem;
  align-items: center;
}

.page-hero h1 {
  font-size: 3.2rem;
  max-width: 12ch;
}

.hero-note {
  background: linear-gradient(135deg, #fffdf8, #edf4ef);
}

.hero-note strong {
  color: var(--deep-teal);
}

.page-hero-art {
  margin: 0;
  position: relative;
  min-height: 260px;
  aspect-ratio: 16 / 9;
  overflow: hidden;
  border: 1px solid var(--border);
  border-radius: var(--radius);
  background: #d9c6a0;
  box-shadow: 0 18px 46px rgba(31, 31, 31, 0.13);
}

.page-hero-art img {
  display: block;
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.page-hero-art::after {
  content: "";
  position: absolute;
  inset: 0;
  background: linear-gradient(180deg, rgba(255, 253, 248, 0.08), rgba(8, 83, 87, 0.16));
  pointer-events: none;
}

.page-hero-split {
  min-height: calc(100vh - 190px);
  max-width: 1440px;
  padding: 0;
  grid-template-columns: minmax(280px, 0.72fr) minmax(420px, 1.28fr);
  gap: 0;
  align-items: stretch;
  background: var(--surface);
  border-bottom: 1px solid var(--border);
}

.page-hero-split .page-hero-art {
  min-height: 100%;
  aspect-ratio: auto;
  border: 0;
  border-radius: 0;
  box-shadow: none;
}

.page-hero-split .page-hero-art::before {
  content: "";
  position: absolute;
  inset: 0;
  z-index: 1;
  background: linear-gradient(90deg, var(--surface) 0%, rgba(255, 253, 248, 0.68) 8%, rgba(255, 253, 248, 0) 23%);
  pointer-events: none;
}

.page-hero-split .page-hero-art::after {
  z-index: 2;
  background: linear-gradient(180deg, rgba(255, 253, 248, 0.02), rgba(8, 83, 87, 0.08));
}

.plain-list {
  display: grid;
  gap: 0.7rem;
  padding-left: 1.2rem;
  max-width: 760px;
}

.plain-list li::marker {
  color: var(--red-ochre);
}

.text-link {
  color: var(--deep-teal);
  font-weight: 800;
  text-decoration-thickness: 2px;
  text-underline-offset: 4px;
}

.accent-band {
  background: linear-gradient(135deg, #e4f0eb, #f7edda);
  border-top: 1px solid var(--border);
  border-bottom: 1px solid var(--border);
}

.split-panel {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 2rem;
}

.table-wrap {
  overflow-x: auto;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius);
}

table {
  width: 100%;
  border-collapse: collapse;
  min-width: 720px;
}

th,
td {
  padding: 0.9rem;
  border-bottom: 1px solid var(--border);
  text-align: left;
  vertical-align: top;
}

th {
  color: var(--deep-teal);
  width: 30%;
}

.timeline {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 0.8rem;
  padding: 0;
  margin: 0;
  list-style: none;
}

.timeline li {
  display: flex;
  gap: 0.85rem;
  align-items: flex-start;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: 1rem;
}

.timeline span {
  color: var(--red-ochre);
  font-weight: 900;
}

.sequence-nav {
  max-width: var(--max);
  margin: 0 auto;
  padding: 0 1.25rem 4rem;
  display: flex;
  justify-content: space-between;
  gap: 1rem;
}

.sequence-nav a {
  flex: 1;
  text-decoration: none;
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: 1rem;
  background: var(--surface);
  color: var(--deep-teal);
  font-weight: 800;
}

.sequence-nav a:last-child {
  text-align: right;
}

.builder-directory {
  grid-template-columns: repeat(3, minmax(0, 1fr));
}

.builder-tile {
  display: block;
  text-decoration: none;
}

.builder-tile h2 {
  font-size: 1.28rem;
}

.builder-main {
  padding-bottom: 4rem;
}

.builder-workbench {
  max-width: var(--max);
  margin: 0 auto;
  padding: 0 1.25rem;
  display: grid;
  grid-template-columns: minmax(300px, 0.95fr) minmax(320px, 1.05fr);
  gap: 1rem;
  align-items: start;
}

.builder-form,
.markdown-preview {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: 1.25rem;
  box-shadow: 0 8px 28px rgba(31, 31, 31, 0.06);
}

.form-head h2,
.preview-head h2 {
  font-size: 1.45rem;
}

.field {
  display: grid;
  gap: 0.35rem;
  margin-bottom: 1rem;
}

label {
  font-weight: 800;
  color: var(--deep-teal);
  font-size: 0.92rem;
}

input,
textarea,
select {
  width: 100%;
  border: 1px solid #bfb8a8;
  border-radius: 6px;
  background: #fffefa;
  color: var(--graphite);
  padding: 0.75rem;
  font: inherit;
  min-height: 44px;
}

textarea {
  min-height: 104px;
  resize: vertical;
}

.field-help {
  color: var(--muted);
  font-size: 0.84rem;
}

.builder-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 0.6rem;
  margin-top: 1rem;
}

.status-line,
.preview-head span {
  color: var(--muted);
  font-size: 0.88rem;
}

.preview-head {
  display: flex;
  justify-content: space-between;
  gap: 1rem;
  align-items: center;
  margin-bottom: 1rem;
}

pre[data-markdown-preview] {
  min-height: 540px;
  margin: 0;
  white-space: pre-wrap;
  word-break: break-word;
  background: #f7f3eb;
  border: 1px solid var(--border);
  border-radius: 6px;
  padding: 1rem;
  font-size: 0.9rem;
  line-height: 1.55;
}

.site-footer {
  background: #063f43;
  color: #fffdf8;
  padding: 3rem 1.25rem;
}

.footer-inner {
  max-width: var(--max);
  margin: 0 auto;
  display: grid;
  grid-template-columns: minmax(280px, 1.1fr) minmax(280px, 0.9fr);
  gap: 2rem;
}

.footer-links {
  display: flex;
  flex-wrap: wrap;
  gap: 0.6rem 1rem;
}

.footer-links a {
  color: #fffdf8;
}

.back-to-top {
  position: fixed;
  right: 1rem;
  bottom: 1rem;
  width: 44px;
  height: 44px;
  border-radius: 50%;
  border: 1px solid var(--deep-teal);
  background: var(--surface);
  color: var(--deep-teal);
  font-weight: 900;
  box-shadow: var(--shadow);
  cursor: pointer;
  opacity: 0;
  transform: translateY(10px);
  pointer-events: none;
}

.back-to-top.visible {
  opacity: 1;
  transform: translateY(0);
  pointer-events: auto;
}

@media (max-width: 980px) {
  .home-hero,
  .page-hero,
  .builder-workbench {
    grid-template-columns: 1fr;
  }

  .home-hero-copy,
  .page-hero-split .hero-copy {
    padding: 3.5rem 1.25rem 2rem;
  }

  .hero-art,
  .page-hero-split .page-hero-art {
    min-height: 320px;
  }

  .page-hero-art {
    min-height: 300px;
  }

  .doorway-grid,
  .card-grid,
  .builder-directory,
  .timeline {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }

  .menu-toggle {
    display: inline-flex;
    align-items: center;
    justify-content: center;
  }

  .site-nav {
    position: fixed;
    left: 0;
    right: 0;
    top: 62px;
    display: none;
    flex-direction: column;
    align-items: stretch;
    background: var(--deep-teal);
    padding: 0.75rem 1.25rem 1.25rem;
  }

  .site-nav.open {
    display: flex;
  }

  .site-nav a {
    padding: 0.9rem;
  }
}

@media (max-width: 680px) {
  .home-hero h1,
  .page-hero h1 {
    font-size: 2.35rem;
  }

  .home-hero-copy,
  .page-hero-split .hero-copy {
    padding: 1.45rem 1rem 1rem;
  }

  .home-hero h1 {
    font-size: 2.15rem;
  }

  .home-hero p {
    font-size: 0.94rem;
    line-height: 1.48;
  }

  .home-hero .hero-actions {
    gap: 0.55rem;
    margin-top: 0.8rem;
  }

  .home-hero .button {
    min-height: 40px;
    padding: 0.55rem 0.78rem;
  }

  .home-hero .micro-note {
    font-size: 0.84rem;
    margin-top: 0.75rem;
  }

  .hero-art,
  .page-hero-split .page-hero-art {
    min-height: 220px;
  }

  .first-steps {
    padding-top: 2.2rem;
  }

  .section {
    padding: 3rem 1rem;
  }

  .page-hero {
    padding: 3rem 1rem 2rem;
    gap: 1.35rem;
  }

  .page-hero-split {
    padding: 0;
    gap: 0;
  }

  .page-hero-art {
    min-height: 210px;
  }

  .page-hero-split .page-hero-art {
    min-height: 220px;
  }

  .doorway-grid,
  .card-grid,
  .builder-directory,
  .timeline {
    grid-template-columns: 1fr;
  }

  .split-panel,
  .sequence-nav,
  .footer-inner {
    flex-direction: column;
    grid-template-columns: 1fr;
  }

  .sequence-nav {
    display: grid;
  }

  .sequence-nav a:last-child {
    text-align: left;
  }

  .preview-head {
    align-items: flex-start;
    flex-direction: column;
  }

  .brand {
    font-size: 1rem;
  }
}

@media (prefers-reduced-motion: reduce) {
  *,
  *::before,
  *::after {
    scroll-behavior: auto !important;
    transition: none !important;
  }
}
"""


def site_nav_js():
    data = {
        "primary": [{"slug": slug, "href": href, "label": label} for slug, href, label in PRIMARY_PAGES],
        "sequence": [{"slug": slug, "href": href, "label": label} for slug, href, label in SEQUENCE],
    }
    return f"""\
const SITE_MAP = {json.dumps(data, indent=2)};

function sitePrefix() {{
  return window.location.pathname.includes('/builders/') ? '../' : '';
}}

function withPrefix(href) {{
  if (href.startsWith('http')) return href;
  return sitePrefix() + href;
}}

function renderHeader() {{
  const header = document.querySelector('[data-site-header]');
  if (!header) return;
  const current = document.body.dataset.page;
  const links = SITE_MAP.primary.map((item) => {{
    const active = item.slug === current ? ' active' : '';
    return `<a class="${{active.trim()}}" href="${{withPrefix(item.href)}}">${{item.label}}</a>`;
  }}).join('');
  header.innerHTML = `
    <div class="nav-shell">
      <a class="brand" href="${{withPrefix('index.html')}}">Civilisation of Sand</a>
      <button class="menu-toggle" type="button" aria-label="Open menu" aria-expanded="false" data-menu-toggle>&#9776;</button>
      <nav class="site-nav" data-site-nav aria-label="Primary navigation">${{links}}</nav>
    </div>
  `;
  const toggle = header.querySelector('[data-menu-toggle]');
  const nav = header.querySelector('[data-site-nav]');
  toggle.addEventListener('click', () => {{
    const open = nav.classList.toggle('open');
    document.body.classList.toggle('menu-open', open);
    toggle.setAttribute('aria-expanded', String(open));
  }});
}}

function renderFooter() {{
  const footer = document.querySelector('[data-site-footer]');
  if (!footer) return;
  footer.innerHTML = `
    <div class="footer-inner">
      <div>
        <h2>Civilisation of Sand</h2>
        <p>A public thinking map, story engine and builder suite for capability, care, material literacy, digital twins and responsible abundance.</p>
      </div>
      <div class="footer-links">
        <a href="${{withPrefix('ecosystem-links.html')}}">Ecosystem links</a>
        <a href="${{withPrefix('site-map.html')}}">Site map</a>
        <a href="${{withPrefix('boundaries.html')}}">Boundaries</a>
        <a href="${{withPrefix('sources.html')}}">Sources</a>
        <a href="${{withPrefix('builders/index.html')}}">Builders</a>
      </div>
    </div>
  `;
}}

function renderSequence() {{
  const nav = document.querySelector('[data-sequence-nav]');
  if (!nav) return;
  const current = document.body.dataset.page;
  const index = SITE_MAP.sequence.findIndex((item) => item.slug === current);
  if (index < 0) {{
    nav.remove();
    return;
  }}
  const prev = SITE_MAP.sequence[index - 1];
  const next = SITE_MAP.sequence[index + 1];
  const parts = [];
  if (prev) parts.push(`<a href="${{withPrefix(prev.href)}}">&larr; ${{prev.label}}</a>`);
  if (next) parts.push(`<a href="${{withPrefix(next.href)}}">${{next.label}} &rarr;</a>`);
  nav.innerHTML = parts.join('');
}}

function wireBackToTop() {{
  const button = document.querySelector('[data-back-to-top]');
  if (!button) return;
  window.addEventListener('scroll', () => {{
    button.classList.toggle('visible', window.scrollY > 520);
  }}, {{ passive: true }});
  button.addEventListener('click', () => window.scrollTo({{ top: 0, behavior: 'smooth' }}));
}}

renderHeader();
renderFooter();
renderSequence();
wireBackToTop();
"""


def form_builder_js():
    return f"""\
const BUILDER_DEFINITIONS = {json.dumps(BUILDERS, indent=2)};

const BASE_FIELDS = [
  {{ name: 'title', label: 'Title', type: 'text', help: 'A clear title helps others find the note later.' }},
  {{ name: 'creator', label: 'Creator or group', type: 'text', help: 'Use a public-safe name.' }},
  {{ name: 'date', label: 'Date', type: 'date', help: 'When this note was prepared.' }},
  {{ name: 'stage', label: 'Project stage', type: 'select', options: ['Idea', 'Draft', 'Needs review', 'Small test', 'Ready for handoff'], help: 'Keep the confidence level visible.' }},
  {{ name: 'location', label: 'Location or context', type: 'text', help: 'Place, route, room, workshop or online context.' }},
  {{ name: 'boundary', label: 'Public/private boundary', type: 'select', options: ['Public-safe', 'Private working note', 'Permission needed', 'Cultural review needed', 'Professional review needed'], help: 'Choose the safest current boundary.' }},
  {{ name: 'permissions', label: 'Permissions needed', type: 'textarea', help: 'Who needs to review, consent or say no?' }},
  {{ name: 'sources', label: 'Sources and evidence', type: 'textarea', help: 'Links, photos, notes, documents or people to check.' }},
  {{ name: 'next_action', label: 'Next action', type: 'textarea', help: 'One useful next step.' }}
];

function escapeHtml(value) {{
  return String(value || '').replace(/[&<>"']/g, (char) => ({{
    '&': '&amp;',
    '<': '&lt;',
    '>': '&gt;',
    '"': '&quot;',
    "'": '&#39;'
  }}[char]));
}}

function slugify(value) {{
  return String(value || 'civilisation-of-sand-note')
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-+|-+$/g, '')
    .slice(0, 80) || 'civilisation-of-sand-note';
}}

function fieldMarkup(field, value = '') {{
  const id = `field-${{field.name}}`;
  const help = field.help ? `<span class="field-help">${{escapeHtml(field.help)}}</span>` : '';
  if (field.type === 'textarea') {{
    return `<div class="field"><label for="${{id}}">${{escapeHtml(field.label)}}</label><textarea id="${{id}}" name="${{field.name}}">${{escapeHtml(value)}}</textarea>${{help}}</div>`;
  }}
  if (field.type === 'select') {{
    const options = (field.options || []).map((option) => `<option value="${{escapeHtml(option)}}" ${{option === value ? 'selected' : ''}}>${{escapeHtml(option)}}</option>`).join('');
    return `<div class="field"><label for="${{id}}">${{escapeHtml(field.label)}}</label><select id="${{id}}" name="${{field.name}}"><option value="">Choose...</option>${{options}}</select>${{help}}</div>`;
  }}
  return `<div class="field"><label for="${{id}}">${{escapeHtml(field.label)}}</label><input id="${{id}}" name="${{field.name}}" type="${{field.type || 'text'}}" value="${{escapeHtml(value)}}">${{help}}</div>`;
}}

function collect(form) {{
  return Object.fromEntries(new FormData(form).entries());
}}

function line(label, value) {{
  return `- **${{label}}:** ${{value && value.trim() ? value.trim() : 'TBC'}}`;
}}

function markdownFor(definition, data) {{
  const title = data.title && data.title.trim() ? data.title.trim() : definition.title;
  const custom = definition.fields.map((field) => `### ${{field.label}}\\n${{(data[field.name] || 'TBC').trim() || 'TBC'}}`).join('\\n\\n');
  return `# ${{title}}

Builder: ${{definition.title}}
Purpose: ${{definition.purpose}}

## Basic Details
${{line('Creator or group', data.creator)}}
${{line('Date', data.date)}}
${{line('Project stage', data.stage)}}
${{line('Location or context', data.location)}}
${{line('Public/private boundary', data.boundary)}}

## Builder Notes
${{custom}}

## Permissions Needed
${{(data.permissions || 'TBC').trim() || 'TBC'}}

## Sources And Evidence
${{(data.sources || 'TBC').trim() || 'TBC'}}

## Next Action
${{(data.next_action || 'TBC').trim() || 'TBC'}}

## Review Boundary
This is a draft Civilisation of Sand handoff. It does not claim approval, endorsement, legal advice, engineering advice, cultural authority, financial advice or safety clearance. Real decisions need the right people, proper review and community consent.
`;
}}

function downloadFile(filename, content) {{
  const blob = new Blob([content], {{ type: 'text/markdown;charset=utf-8' }});
  const url = URL.createObjectURL(blob);
  const link = document.createElement('a');
  link.href = url;
  link.download = filename;
  document.body.appendChild(link);
  link.click();
  link.remove();
  URL.revokeObjectURL(url);
}}

async function copyText(text) {{
  if (navigator.clipboard && window.isSecureContext) {{
    await navigator.clipboard.writeText(text);
    return;
  }}
  const area = document.createElement('textarea');
  area.value = text;
  document.body.appendChild(area);
  area.select();
  document.execCommand('copy');
  area.remove();
}}

function initBuilder() {{
  const root = document.querySelector('[data-builder-root]');
  if (!root) return;
  const id = document.body.dataset.builderId;
  const definition = BUILDER_DEFINITIONS.find((item) => item.id === id);
  if (!definition) return;
  const form = root.querySelector('[data-builder-form]');
  const fields = [...BASE_FIELDS, ...definition.fields];
  const key = `cos-builder:${{id}}`;
  const saved = JSON.parse(localStorage.getItem(key) || '{{}}');
  const today = new Date().toISOString().slice(0, 10);
  if (!saved.date) saved.date = today;
  root.querySelector('[data-builder-fields]').innerHTML = fields.map((field) => fieldMarkup(field, saved[field.name] || '')).join('');
  const preview = root.querySelector('[data-markdown-preview]');
  const status = root.querySelector('[data-builder-status]');

  function update() {{
    const data = collect(form);
    localStorage.setItem(key, JSON.stringify(data));
    preview.textContent = markdownFor(definition, data);
    status.textContent = 'Saved locally in this browser.';
  }}

  form.addEventListener('input', update);
  form.addEventListener('change', update);
  root.querySelector('[data-copy-markdown]').addEventListener('click', async () => {{
    await copyText(preview.textContent);
    status.textContent = 'Markdown copied.';
  }});
  root.querySelector('[data-download-markdown]').addEventListener('click', () => {{
    const data = collect(form);
    const name = `${{definition.filename}}-${{slugify(data.title)}}.md`;
    downloadFile(name, preview.textContent);
    status.textContent = 'Markdown downloaded.';
  }});
  root.querySelector('[data-reset-builder]').addEventListener('click', () => {{
    localStorage.removeItem(key);
    form.reset();
    const date = form.querySelector('[name="date"]');
    if (date) date.value = today;
    update();
  }});
  update();
}}

initBuilder();
"""


def readme():
    pages = "\n".join(f"- `{href}` - {label}" for _, href, label in SEQUENCE)
    builders = "\n".join(f"- `builders/{b['id']}.html` - {b['title']}" for b in BUILDERS)
    return f"""\
# Civilisation of Sand

A public, GitHub Pages-ready static site for the Civilisation of Sand: a subterranean Kardashev-scale city simulation, quest map and builder suite for capability growth, material literacy, AI and robotics, digital twins, care, consent and joyful responsible abundance.

## Local Preview

From this folder:

```powershell
python -m http.server 4173
```

Then open:

```text
http://localhost:4173/
```

There is no build step. The files are plain HTML, CSS and JavaScript.

## Page Map

{pages}

## Builders

{builders}

Each builder autosaves in the visitor's browser, creates Markdown in a preview panel, and offers copy or `.md` download.

## Source Posture

This site treats older AI brainstorms as draft context, not public authority. It keeps the underground city as a plausible sci-fi simulation and source-aware learning map. Real decisions need cultural review, community consent, landholder permission, environmental review, engineering review, safety review, legal advice where relevant, funding and governance checks, and qualified professional input.

## Licence

This repository uses the [Civilisation of Sand Public Planning Licence](./LICENCE.md).

The short version: public non-commercial learning, remixing and community use are welcome with attribution. Commercial rights in the Civilisation of Sand world, images, builder structures, planning material, templates, merch, media, courses and derivative products are reserved. Commercial use requires written permission by contacting Luke via GitHub or the [Strange But True contact form](https://auraofintelligence.github.io/strange-but-true/contact.html).

## GitHub

Do not push this repo to GitHub unless explicitly asked. If this folder is not yet a Git repo, ask before running `git init`.
"""


def source_notes():
    return """\
# Source Notes

These notes summarise what shaped the site. They avoid local absolute paths so the public site does not expose a local machine layout.

## Local Archive Source Labels

- Civilisation of Sand
- Straddie Sovereign Wealth Fund and Civilisation of Sand research briefs
- Wave Energy Design Research and Validation
- Designing a Sovereign Island Civilization
- The Amity Stratum
- Subterranean City Multigenerational Resilience Framework
- Silica Citadel Education
- GenesisAI, Sands and Kardashev Civilization
- Subterranean Crystal City Kardashev Ground Station
- Solar Swarm Satellite Research Report
- Web3 Sensorium for Science Debate
- Cosmic Nexus UAP, AI, AA, R&D
- What if UAP are Underwater Civilizations
- Quandamooka Film Festival
- Mineral Moonshots materials and element pages
- Straddie Maker-Space Lab sand, tool and geopolymer pages
- A Strategic Straddie Dossier
- Virtual Minjerribah Design Document
- PLFC Digital Twins for Moreton Bay Ecosystem
- New Scientific Renaissance
- AI-Discovered Materials and Bio-Integration
- Subterranean Eco-City Quandamooka Development

## Treatment

- Old AI brainstorms were used for idea architecture, not public certainty.
- GenesisAI / Kardashev material was translated into public-safe questions and marked as needing verification.
- Sibling repos were inspected for clear boundaries and link-out targets.
- Civilisation of Sand provides the orientation path, story engine, quest suite and builder handoffs.
- Strange But True Community Ledger shaped the opt-in honour board pattern.
- Straddie Digital Twin Builders Boundaries shaped the public/private, owner-control and status-label rules.
- P4A and its Rabbit Hole shaped public-good ledger, legal memory and civic trust language.
- Cosmic Nexus shaped the story/evidence/governance lane separation for mystery, myth, UAP, film, festival and travel-world material.
- Mineral Moonshots shaped the local mineral-sands map: silica, titanium pathways, zircon ceramics and narrow rare-earth discipline.
- Straddie Maker-Space Lab shaped the practical material bench: sand learning board, tool shelf, geopolymers, tip loop, public material wall and material passports.
- Quandamooka Film Festival shaped the story-room pathway for phone-first films, AI storyboarding, screenings, source trails and public/private story care.
- Solar Swarm, Web3 Sensorium and Abyss Protocol material shaped the deeper Great Filters as labelled scenario rooms, not public evidence claims.
"""


def site_map_doc():
    pages = "\n".join(f"- {label}: `{href}`" for _, href, label in SEQUENCE)
    builders = "\n".join(f"- {b['title']}: `builders/{b['id']}.html`" for b in BUILDERS)
    outbound = "\n".join(f"- {name}: {url}" for name, url in PUBLIC_LINKS.items())
    return f"""\
# Site Map

## Pages

{pages}

## Builder Pages

{builders}

## Outbound Auraofintelligence Links

{outbound}

## Shared Assets

- `assets/css/styles.css`
- `assets/js/site-nav.js`
- `assets/js/form-builder.js`
- `assets/img/civilisation-of-sand-hero.png`
- `assets/img/favicon.svg`
- `assets/img/apple-touch-icon.png`
- `assets/img/link-preview.png`
- `assets/img/concepts/civilisation-of-sand-concept.png`
"""


def favicon_svg():
    return """\
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" aria-label="Civilisation of Sand mark">
  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#063f43"/>
      <stop offset="1" stop-color="#0c6a63"/>
    </linearGradient>
    <linearGradient id="sand" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#e7b84a"/>
      <stop offset="1" stop-color="#b84a2f"/>
    </linearGradient>
  </defs>
  <rect width="64" height="64" rx="14" fill="url(#sky)"/>
  <path d="M9 38c8-6 15-7 23-4s15 2 23-4v11c-8 6-15 7-23 4S17 43 9 49Z" fill="url(#sand)"/>
  <path d="M18 24c7-8 21-8 28 0" fill="none" stroke="#fffdf8" stroke-width="4" stroke-linecap="round"/>
  <path d="M24 32c5-5 11-5 16 0" fill="none" stroke="#fffdf8" stroke-width="4" stroke-linecap="round" opacity=".9"/>
  <path d="M32 13v36" stroke="#f6f2ea" stroke-width="3" stroke-linecap="round" opacity=".72"/>
  <circle cx="32" cy="32" r="5" fill="#fffdf8"/>
</svg>
"""


def template_for(builder):
    return f"""\
# {{{{title}}}}

Builder: {builder['title']}
Purpose: {builder['purpose']}

## Basic Details
- **Creator or group:** {{{{creator}}}}
- **Date:** {{{{date}}}}
- **Project stage:** {{{{stage}}}}
- **Location or context:** {{{{location}}}}
- **Public/private boundary:** {{{{boundary}}}}

## Builder Notes
{chr(10).join('### ' + field['label'] + chr(10) + '{{' + field['name'] + '}}' + chr(10) for field in builder['fields'])}
## Permissions Needed
{{{{permissions}}}}

## Sources And Evidence
{{{{sources}}}}

## Next Action
{{{{next_action}}}}

## Review Boundary
Draft Civilisation of Sand handoff. Not an approval claim, endorsement, legal advice, engineering advice, cultural authority, financial advice or safety clearance.
"""


def main():
    write("index.html", render_home())
    for page in STANDARD_PAGES:
        write(page["file"], render_standard_page(page))
    write("site-map.html", render_site_map())
    write("builders/index.html", render_builder_index())
    for builder in BUILDERS:
        write(f"builders/{builder['id']}.html", render_builder_page(builder))
        write(f"templates/{builder['id']}.md", template_for(builder))
    write("assets/css/styles.css", CSS)
    write("assets/js/site-nav.js", site_nav_js())
    write("assets/js/form-builder.js", form_builder_js())
    write("assets/img/favicon.svg", favicon_svg())
    write("docs/source-notes.md", source_notes())
    write("docs/site-map.md", site_map_doc())
    write("README.md", readme())
    write(".nojekyll", "")


if __name__ == "__main__":
    main()
