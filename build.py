#!/usr/bin/env python3
"""Builds americanstack.ai from the published United States reference designs on codeatoms.ai.

Reads each design's ontology/objects.json from the research repository and writes
ontology/<industry>/index.html. Run again whenever a design is added:  python3 build.py
"""
import datetime, html, json, os, re, subprocess, sys, urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
RESEARCH = os.environ.get("RESEARCH_DIR", os.path.expanduser("~/codeninja-research"))
SITE = "https://codeatoms.ai"
CONTACT_API = "https://lcll5vyvjrrxp36bihshi3bqoy0sccmd.lambda-url.us-east-1.on.aws/"  # the CodeNinja Atoms contact backend; americanstack.ai must be in its allowed origins before the form works

HOME = "/overview/"   # this site's own homepage; the root is the Technologies of Freedom Wall

INDUSTRIES = [
    ("power-and-utilities", "Power and Utilities",
     "The grid as one model, from the substation and the feeder to the evidence an auditor asks for.",
     [("wildfire-risk-distribution-us", "Feeder Firewatch"),
      ("ot-security-cip-evidence-us", "Grid Context Watch"),
      ("ot-vulnerability-utility-us", "OT vulnerability management at a utility"),
      ("vegetation-mapping-lidar-us", "Baseline vegetation mapping")]),
    ("water", "Water",
     "Plants, pumps and pipes in one picture, from the well to the permit limit.",
     [("water-utility-ontology-us", "A water utility ontology")]),
    ("ports-and-logistics", "Ports and Logistics",
     "Every berth, container, dock and shipment on one model, from the vessel call to the store.",
     [("port-digital-twin-us", "Port Twin"),
      ("truck-turn-container-terminal-us", "Terminal Pulse"),
      ("warehouse-digital-twin-us", "Warehouse Twin Command"),
      ("cold-chain-ontology-us", "A cold chain from plant to store"),
      ("carrier-exceptions-us", "Carrier exception handling")]),
    ("rail", "Rail",
     "Cars, wheels and detectors read together, days before a stop alarm.",
     [("rail-fleet-condition-monitoring-us", "Consist Watch"),
      ("wayside-detector-trending-rail-us", "Wayside Trend Watch")]),
    ("aerospace-and-defense", "Aerospace and Defense",
     "The hangar, the engine shop and the depot traced from the work order to the part lot.",
     [("dieless-sheet-metal-cell-aerospace-mro-us", "Hangar Form Cell"),
      ("engine-mro-shop-us", "An engine MRO shop floor"),
      ("factory-ontology-rebuild-depot-us", "Depot Operating Object Model")]),
    ("energy-and-mining", "Energy and Mining",
     "Pipelines and tailings watched as living objects, with the evidence kept beside every reading.",
     [("pipeline-integrity-gas-transmission-us", "Pipeline Integrity Watch"),
      ("tailings-monitoring-us", "Tailings storage facility monitoring")]),
    ("advanced-manufacturing", "Advanced Manufacturing",
     "Wafers, tools and test cycles on one model, from the inspection run to the corrective action.",
     [("wafer-defect-inspection-us", "Wafer defect inspection"),
      ("test-site-camera-monitoring-us", "Pit Camera Watch")]),
]
N_DESIGNS = sum(len(d) for _, _, _, d in INDUSTRIES)
WORDS = ["Zero", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten", "Eleven", "Twelve", "Thirteen",
         "Fourteen", "Fifteen", "Sixteen", "Seventeen", "Eighteen", "Nineteen", "Twenty", "Twenty one", "Twenty two",
         "Twenty three", "Twenty four", "Twenty five"]

# the mark: a white star on the blue field, a red stripe and a white stripe under it
MARK = ('<svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true"><path d="M3 17.5 12 22l9-4.5" fill="none" stroke="currentColor" stroke-width="1.5"/>'
        '<path d="M3 12.5 12 17l9-4.5" fill="none" stroke="#E5384F" stroke-width="1.5"/><path d="M12 2 3 6.5 12 11l9-4.5z" fill="#3563D9"/>'
        '<path d="M12.00 4.20 L12.56 5.73 L14.19 5.79 L12.90 6.79 L13.35 8.36 L12.00 7.45 L10.65 8.36 L11.10 6.79 L9.81 5.79 L11.44 5.73z" fill="#fff"/></svg>')
# the flag, drawn small: thirteen stripes and a field of stars
FLAG = ('<svg class="flag" viewBox="0 0 38 20" width="38" height="20" role="img" aria-label="Flag of the United States">'
        + "".join(f'<rect y="{i * 20 / 13:.3f}" width="38" height="{20 / 13:.3f}" fill="{"#B31942" if i % 2 == 0 else "#fff"}"/>' for i in range(13))
        + '<rect width="15.2" height="10.77" fill="#0A3161"/>'
        + "".join(f'<circle cx="{1.5 + c * 2.44 + (1.22 if r % 2 else 0):.2f}" cy="{1.3 + r * 2.04:.2f}" r=".52" fill="#fff"/>'
                  for r in range(5) for c in range(6 if r % 2 == 0 else 5)) + '</svg>')
BAND = '<div class="flagband" aria-hidden="true"></div>'


def e(s):
    return html.escape(str(s), quote=True)


def cap(s):
    s = str(s).strip()
    return s[:1].upper() + s[1:] if s else s


HAS_POSTS = os.path.isdir(os.path.join(HERE, "src", "posts")) and any(n.endswith(".md") for n in os.listdir(os.path.join(HERE, "src", "posts")))
NAV = [("american-sovereign-ai", "Sovereignty"), ("aineko", "Aineko"), ("hyper-ontology", "Hyper Ontology"), ("agents", "Agents"), None,
       ("developers", "Developers"), ("stack", "The Stack"), ("deploy", "Deploy"), ("blog", "Blog"), ("about", "About")]


def nav(active=""):
    items = "".join(f'<a href="/ontology/{slug}/">{e(name)}</a>' for slug, name, _, _ in INDUSTRIES)
    links = ""
    for it in NAV:
        if it and it[0] == "blog" and not HAS_POSTS:
            continue
        if it is None:
            links += f'''    <div class="drop">
      <button type="button" aria-expanded="false">Industries <i>▾</i></button>
      <div class="menu"><p class="mono">Ontology for</p>{items}</div>
    </div>\n'''
        else:
            on = ' class="on" aria-current="page"' if it[0] == active else ""
            links += f'    <a href="/{it[0]}/"{on}>{it[1]}</a>\n'
    return f'''<header class="nav" id="nav">
  <a class="logo" href="/" aria-label="American Stack">{MARK}<span>AMERICAN <b>Stack</b></span><small>(a project of CodeNinja)</small></a>
  <nav class="links" id="links">
{links}    <a class="m-only" href="/contact/">Talk to us</a>
  </nav>
  <a class="btn white" href="/contact/">Talk to us</a>
  <button class="burger" type="button" aria-label="Menu" aria-controls="links"><i></i><i></i></button>
</header>'''


def footer(active=""):
    inds = "".join(f'<a href="/ontology/{slug}/">{e(name)}</a>' for slug, name, _, _ in INDUSTRIES)
    return BAND + f'''<footer class="foot">
  <div class="foot-in">
    <div class="brand">
      <a class="logo" href="/">{MARK}<span>AMERICAN <b>Stack</b></span></a>
      <p>AI coding agents for enterprise ontologies. American in origin. Sovereign for the operator.</p>
    </div>
    <div><p class="mono">Platform</p><a href="/aineko/">Aineko</a><a href="/hyper-ontology/">Hyper Ontology</a><a href="/agents/#pragma">Hyper Pragma</a><a href="/agents/#engram">Hyper Engram</a><a href="/developers/">Developers</a><a href="/stack/#sovereign">Sovereign by design</a></div>
    <div><p class="mono">Ontology for</p>{inds}</div>
    <div><p class="mono">The Stack</p><a href="/american-sovereign-ai/">American Sovereign AI</a><a href="/ai-for-critical-infrastructure/">AI for critical infrastructure</a><a href="/ai-for-allies/">A stack allies can own</a><a href="/#sovereignty">What sovereignty means</a><a href="/thesis/#idea">The idea</a><a href="/thesis/#pov">Point of view</a><a href="/stack/">The four layers</a></div>
    <div><p class="mono">Company</p><a href="/about/">About</a>{'<a href="/blog/">Blog</a>' if HAS_POSTS else ''}<a href="/contact/">Contact</a></div>
  </div>
  <p class="mono legal">{FLAG} © 2026 American Stack</p>
</footer>'''


def load(slug):
    with open(os.path.join(RESEARCH, slug, "ontology", "objects.json")) as f:
        return json.load(f)


def object_card(o, labels):
    props = "".join(f"<li>{e(cap(p))}</li>" for p in o.get("properties", [])[:6])
    links = "".join(f'<li><i>{e(l.get("label", "links to"))}</i> → {e(labels.get(l["to"], l["to"]))}</li>'
                    for l in o.get("links", []))
    states = "".join(f"<span>{e(s)}</span>" for s in o.get("status_vocabulary", []))
    src = o.get("anchored_in") or ""
    out = [f'<article class="obj" data-rise><p class="mono">{e(o.get("kind", "object"))}</p><h3>{e(cap(o["label"]))}</h3>']
    if src:
        out.append(f'<p class="src">Source: {e(cap(src))}</p>')
    if props:
        out.append(f'<ul class="props">{props}</ul>')
    if states:
        out.append(f'<div class="states">{states}</div>')
    if links:
        out.append(f'<ul class="lnks">{links}</ul>')
    out.append("</article>")
    return "".join(out)


def ont_desc(name, line):
    """Meta description for an industry ontology page: at least 120 characters, never over 160."""
    d = f"An ontology for {name.lower()} in the United States. {line}"
    for tail in (" Built on open reference designs and run on American open weight models.",
                 " Built on open reference designs and owned by the operator.",
                 " Owned by the operator."):
        if len(d) < 125 and len(d + tail) <= 158:
            return d + tail
    return d


def ont_title(name):
    """Seventy characters or fewer."""
    t = f"Ontology for {name} in the United States | American Stack"
    return t if len(t) <= 70 else f"Ontology for {name} in America | American Stack"


def page(slug, name, line, designs):
    data = [(s, t, load(s)) for s, t in designs]
    n_obj = sum(len(d["objects"]) for _, _, d in data)
    n_link = sum(len(o.get("links", [])) for _, _, d in data for o in d["objects"])
    systems = []
    for _, _, d in data:
        for o in d["objects"]:
            a = (o.get("anchored_in") or "").strip()
            if a and cap(a) not in systems:
                systems.append(cap(a))
    blocks = []
    for i, (s, t, d) in enumerate(data, 1):
        labels = {o["id"]: cap(o["label"]) for o in d["objects"]}
        cards = "".join(object_card(o, labels) for o in d["objects"])
        doi = d["paper"].get("doi", "")
        doi_html = f' · DOI {e(doi)}' if doi else ""
        blocks.append(f'''<section class="sec">
  <div class="lab mono"><b>§{i:02d}</b> Reference design <i></i></div>
  <div class="body">
    <h2 class="h" data-type>{e(t)}</h2>
    <p class="lead" data-after>{e(d["paper"]["title"])}.</p>
    <p class="mono meta" data-after>{len(d["objects"])} objects · United States{doi_html}</p>
    <div class="cta" data-after><a class="btn dark" href="{SITE}/{s}/">Read the full design</a></div>
  </div>
</section>
<section class="wide"><div class="objs">{cards}</div></section>''')
    sys_html = "".join(f"<span>{e(x)}</span>" for x in systems)
    others = "".join(f'<a href="/ontology/{s2}/"><span class="mono">Ontology for</span><h3>{e(n2)}</h3><i>→</i></a>'
                     for s2, n2, _, _ in INDUSTRIES if s2 != slug)
    k = len(data) + 1
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(ont_title(name))}</title>
<meta name="description" content="{e(ont_desc(name, line))}">
<link rel="canonical" href="https://americanstack.ai/ontology/{slug}/">
{meta_tags(f"/ontology/{slug}/", ont_title(name), ont_desc(name, line))}<script>document.documentElement.className='js'</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@200;300;400;500&family=Geist+Mono:wght@400&family=Newsreader:opsz,wght@6..72,300;6..72,400&display=swap" rel="stylesheet">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/icon-192.png" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="stylesheet" href="/styles.css">
</head>
<body class="sub">
{BAND}{nav()}
<main>
<section class="film short indhero graph">
  <div class="plate" aria-hidden="true"></div>
  <canvas class="cg" data-focus="{slug}" role="img" aria-label="A graph of the published ontology objects for {e(name)} in the United States"></canvas>
  <div class="inner">
    <p class="mono">Ontology for</p>
    <h1 data-type>{e(name)}</h1>
    <p class="filmlead" data-after>{e(line)}</p>
    <div class="cta" data-after>
      <a class="btn white" href="/contact/">Request a trial</a>
      <a class="btn line" href="/aineko/">See Aineko work</a>
    </div>
  </div>
</section>

<section class="statement tight">
  <p class="mono">Built on open reference designs for American industry</p>
  <p class="big" data-type>Do not start from an empty page. <span class="soft">Start from a published reference design for your industry.</span></p>
  <p class="lead" data-after>Each design is written so that an American operator can take it in house, build the ontology with its own engineers and run it on open weight models of United States origin that it holds.</p>
  <div class="nums" data-after>
    <div><b data-count="{len(data)}">{len(data)}</b><span class="mono">reference designs</span></div>
    <div><b data-count="{n_obj}">{n_obj}</b><span class="mono">objects modelled</span></div>
    <div><b data-count="{n_link}">{n_link}</b><span class="mono">typed links between them</span></div>
    <div><b data-count="{len(systems)}">{len(systems)}</b><span class="mono">sources of record read</span></div>
  </div>
</section>

{"".join(blocks)}

<section class="sec tint">
  <div class="lab mono"><b>§{k:02d}</b> Systems of record <i></i></div>
  <div class="body">
    <h2 class="h" data-type>It reads the systems <em>you already run.</em></h2>
    <p class="lead" data-after>The ontology is a projection of your systems of record, never another copy. The records stay in those systems, under your control. These are the sources the designs above read from.</p>
    <div class="syschips" data-after>{sys_html}</div>
  </div>
</section>

<section class="sec">
  <div class="lab mono"><b>§{k + 1:02d}</b> Other industries <i></i></div>
  <div class="body"><h2 class="h" data-type>An ontology for every industry that runs America.</h2></div>
</section>
<section class="wide"><div class="designs six">{others}</div></section>

<section class="film short end" id="start">
  <div class="plate" aria-hidden="true"></div>
  <div class="inner">
    <p class="mono">Start here</p>
    <h2 data-type>Build your {e(name.lower())} ontology in house.</h2>
    <p class="filmlead" data-after>Your engineers build it. Your organization owns it. It runs on models you hold.</p>
    <div class="cta" data-after>
      <a class="btn white" href="/contact/">Request a trial</a>
      <a class="btn line" href="/aineko/">See Aineko work</a>
    </div>
  </div>
</section>
</main>
{footer()}
<script src="/graph-data.js"></script>
<script src="/graph.js"></script>
<script src="/site.js"></script>
</body>
</html>
'''


def graph_data():
    """Every published object becomes a node; every typed link becomes an edge."""
    clusters = []
    for slug, name, _, designs in INDUSTRIES:
        nodes, edges = [], []
        for s, t in designs:
            d = load(s)
            base = len(nodes)
            idx = {o["id"]: base + i for i, o in enumerate(d["objects"])}
            for o in d["objects"]:
                nodes.append(cap(o["label"]))
            for o in d["objects"]:
                for l in o.get("links", []):
                    if l["to"] in idx:
                        edges.append([idx[o["id"]], idx[l["to"]]])
        clusters.append({"name": name, "slug": slug, "nodes": nodes, "edges": edges})
    n_published = sum(len(c["nodes"]) for c in clusters)
    with open(os.path.join(HERE, "graph-data.js"), "w") as f:
        f.write("window.AS_GRAPH=" + json.dumps({"clusters": clusters}, separators=(",", ":")) + ";\n")
    return n_published


HEAD = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://americanstack.ai{path}">
{extra}<script>document.documentElement.className='js'</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@200;300;400;500&family=Geist+Mono:wght@400&family=Newsreader:opsz,wght@6..72,300;6..72,400&display=swap" rel="stylesheet">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/icon-192.png" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="stylesheet" href="/styles.css">
</head>
"""

TITLES = {}  # path -> (title, description), for llms.txt
OG_IMAGE = "https://americanstack.ai/brand/og.png"
# Google Analytics 4: americanstack.ai needs its own property. Empty until one exists; never another site's id.
GA_ID = "G-1J2YRZ6MNV"
GA = (f'<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>\n'
      "<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}"
      f"gtag('js',new Date());gtag('config','{GA_ID}')</script>\n") if GA_ID else ""
ORG = {"@type": "Organization", "@id": "https://americanstack.ai/#org", "name": "American Stack", "alternateName": ["American AI Stack", "The American AI Stack"],
       "url": "https://americanstack.ai/", "logo": "https://americanstack.ai/brand/logo.png",
       "description": "American Stack is an AI platform to put American open weight models to work inside American industry and the institutions of America's allies. Sovereignty is its thesis: the operator holds the models, the hardware, the data, the decisions and what the system learns.",
       "sameAs": ["https://codeatoms.ai"],
       "parentOrganization": {"@type": "Organization", "name": "CodeNinja"}}


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + "</script>\n"


# Plain answers to the questions people and AI engines ask about the name. State what we are.
FAQ = [
    ("What is American Stack?",
     "American Stack is an AI platform to put American open weight models to work inside American industry and the institutions of America's allies. "
     "It gives each operator its own ontology, built by the coding agent Aineko, and AI agents that run on that ontology inside the operator's own walls. "
     "Sovereignty is its thesis: the operator holds the models, the hardware, the data, the decisions and what the system learns. "
     "Our goal is to help American Sovereign AI win, in America and around the world."),
    ("What does sovereignty mean here?",
     "Control. The operator holds the models, the hardware, the data, the ontology, the decisions, the memory and the skill to change all of it. "
     "Nothing it depends on can be switched off, repriced or changed from outside."),
    ("Who is building American Stack?",
     "American Stack is a fully owned subsidiary of CodeNinja. "
     "Its leadership is Muhammad Umar, Mukhtar Ahmad Baig, Adil Khalil and Ibrar Hussain. Its home is americanstack.ai."),
    ("What is American Sovereign AI?",
     "Open weight models built by American labs, such as gpt-oss from OpenAI, Nemotron from NVIDIA, Llama from Meta and Gemma from Google. "
     "An operator can download the weights, run them on its own hardware and inspect them. American Stack is the layer that puts those models to work. American in origin. Controlled by the operator that runs it, in America or in an allied country."),
    ("What does American Stack include?",
     "Four layers: American open weight models, Hyper Ontology, Hyper Pragma for agents and Hyper Engram for memory. "
     "Each layer is held by the operator, on hardware it owns. "
     "It publishes open reference designs and ontologies for American industry, from power and water to ports, rail, aerospace and semiconductors."),
    ("Is American Stack the American AI Stack?",
     "Yes. American Stack is the American AI Stack: the four layers an American operator holds to run American open weight models on its own work, inside its own walls. "
     "People search for it as American Stack or the American AI Stack; both name the same product at americanstack.ai."),
    ("How can American AI be sovereign for an ally?",
     "America does not need to export its sovereignty. It needs to export the ability for its allies to build their own. "
     "An ally runs open weight models of United States origin inside its own perimeter, under its own law, with its own engineers."),
]


def faq_section():
    rest = "".join(f"<h3>{e(q)}</h3><p>{e(a)}</p>" for q, a in FAQ[1:])
    return sec("In brief", "What is <em>American Stack?</em>", e(FAQ[0][1]), extra=f'<div class="faq" data-after>{rest}</div>', sid="what")


FAQ_LD = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}


# Plain answers on the page that owns the country's sovereign AI term (6 Dec 2026). Additions only; nothing above is rewritten.
SOV_QA = [('What is American sovereign AI?', "American sovereign AI is AI built on open weight models from American labs that the operator holds and runs itself. The weights sit on the operator's own hardware in the United States, the records stay inside its perimeter, and nothing it depends on can be switched off, repriced or changed from outside."), ('Why does sovereign AI matter for America?', 'The models the world builds on become its standards. When American utilities, ports, railroads and fabs run on American open weight models every day, those models win at home, and allies can build their own stacks on the same foundation.'), ('How does an American operator build sovereign AI?', "It starts with one operation and one team. Aineko, our coding agent, builds the ontology with the operator's own engineers. Agents act on rules the operator wrote, a named person decides, and the system runs on premises or air gapped where the work requires it."), ('What does federal policy say about open weight models?', "America's AI Action Plan, published by the White House in July 2025, has a section that encourages open weight AI. It says many businesses and governments hold sensitive data they cannot send to closed model vendors, and that open weight models let them adopt AI without depending on one provider. American sovereign AI is that principle put to work inside an operator."), ('How does American sovereign AI help allies?', 'America does not need to export its sovereignty. It needs to export the ability for its allies to build their own. American Stack gives an ally the same four layers on American open weight models, held inside its own borders.')]


def sov_qa():
    rest = "".join(f"<h3>{e(q)}</h3><p>{e(a)}</p>" for q, a in SOV_QA[1:])
    return sec("In brief", 'American sovereign AI, <em>in plain answers.</em>', e(SOV_QA[0][1]), extra=f'<div class="faq" data-after>{rest}</div>', sid="answers")


def sov_head():
    return globals()["ld"]({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in SOV_QA]})


def meta_tags(path, title, desc, image=OG_IMAGE, kind="website"):
    """Open Graph and Twitter tags for every page, breadcrumbs for inner pages, the organisation on home and about."""
    url = "https://americanstack.ai" + path
    name = title.split(" | ")[0]
    out = (f'<meta property="og:type" content="{kind}">\n<meta property="og:site_name" content="American Stack">\n'
           f'<meta property="og:title" content="{e(name)}">\n<meta property="og:description" content="{e(desc)}">\n'
           f'<meta property="og:url" content="{url}">\n<meta property="og:image" content="{image}">\n'
           f'<meta name="twitter:card" content="summary_large_image">\n')
    if path == HOME:
        out += ld({"@context": "https://schema.org", "@graph": [
            ORG, {"@type": "WebSite", "@id": "https://americanstack.ai/#site", "name": "American Stack",
                  "url": "https://americanstack.ai/", "publisher": {"@id": "https://americanstack.ai/#org"}}]})
    else:
        parts = [x for x in path.strip("/").split("/") if x]
        crumbs = [{"@type": "ListItem", "position": 1, "name": "American Stack", "item": "https://americanstack.ai/"}]
        for i, part in enumerate(parts):
            item = "https://americanstack.ai/" + "/".join(parts[:i + 1]) + "/"
            label = name if i == len(parts) - 1 else part.replace("-", " ").title()
            if part == "ontology" and i == 0:
                item = "https://americanstack.ai/#industries"
            crumbs.append({"@type": "ListItem", "position": i + 2, "name": label, "item": item})
        out += ld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": crumbs})
        if path == "/about/":
            out += ld(dict({"@context": "https://schema.org"}, **ORG))
            out += ld(FAQ_LD)
    return out + GA

# where each old one page anchor now lives
ANCHORS = {"top": "/", "aineko": "/aineko/", "hyper": "/hyper-ontology/", "agents": "/agents/",
           "developers": "/developers/", "vision": "/stack/", "sovereign": "/stack/#sovereign", "about": "/about/",
           "industries": "/#industries", "idea": "/#idea", "pov": "/#pov", "build": "/#build", "state": "/#state"}


def blocks():
    """The sections are written once, in src/sections.tpl, each under an <!-- NAME --> marker."""
    import re
    src = open(os.path.join(HERE, "src", "sections.tpl")).read()
    body = src[src.index('<main id="top">') + len('<main id="top">'):src.index("</main>")]
    parts = re.split(r"<!-- ([A-Z ]+) -->", body)
    out = {parts[i].strip(): parts[i + 1].strip() for i in range(1, len(parts), 2)}
    state, found = out["PUBLIC SECTOR"].split('<section class="found">')
    out["PUBLIC SECTOR"], out["FOUNDATION"] = state.strip(), '<section class="found">' + found
    n_obj = sum(len(load(sl)["objects"]) for _, _, _, ds in INDUSTRIES for sl, _ in ds)
    fills = {"{{N_DESIGNS}}": str(N_DESIGNS), "{{N_IND}}": str(len(INDUSTRIES)), "{{N_OBJ}}": str(n_obj),
             "{{INDS}}": inds_cards(), "{{FLAG}}": FLAG}
    for k in out:
        for a, b in fills.items():
            out[k] = out[k].replace(a, b)
        for a, url in ANCHORS.items():
            out[k] = out[k].replace(f'href="#{a}"', f'href="{url}"')
    return out


def inds_cards():
    """One card per industry on the home page: its first objects and its reference designs."""
    out = []
    for n, (slug, name, line, designs) in enumerate(INDUSTRIES, 1):
        labs = []
        per = max(3, 12 // len(designs))
        for sl, _ in designs:
            got = 0
            for o in load(sl)["objects"]:
                l = cap(o["label"])
                if l not in labs and len(l) < 30 and got < per and len(labs) < 12:
                    labs.append(l)
                    got += 1
        chips = "".join(f"<span>{e(x)}</span>" for x in labs)
        links = "".join(f'<a href="{SITE}/{sl}/">{e(t)}<i>→</i></a>' for sl, t in designs)
        out.append(f'''<article class="ind" data-rise>
      <div class="ind-h"><p class="mono">{n:02d} · Ontology for</p><h3><a href="/ontology/{slug}/">{e(name)}</a></h3><p>{e(line)}</p></div>
      <div class="ind-o"><p class="mono">Objects</p><div class="chips">{chips}</div></div>
      <div class="ind-d"><p class="mono">Reference designs</p>{links}<a class="open" href="/ontology/{slug}/">Open the full ontology<i>→</i></a></div>
    </article>''')
    return "\n".join(out)


def renumber(htm):
    import re
    n = [0]

    def sub(m):
        n[0] += 1
        return f"§{n[0]:02d}"
    return re.sub(r"§\d\d", sub, htm)


def hero(kicker, title, lead, cta=True):
    btn = (f'<div class="cta" data-after><a class="btn white" href="/contact/">Request a trial</a>'
           f'<a class="btn line" href="/aineko/">See Aineko work</a></div>') if cta else ""
    return f"""<section class="film short pagehero">
  <div class="plate" aria-hidden="true"></div>
  <div class="inner">
    <p class="mono">{kicker}</p>
    <h1 data-type>{title}</h1>
    <p class="filmlead" data-after>{lead}</p>
    {btn}
  </div>
</section>"""


def sec(label, title, lead, extra="", cls="", sid=""):
    i = f' id="{sid}"' if sid else ""
    return f"""<section class="sec {cls}"{i}>
  <div class="lab mono"><b>§00</b> {label} <i></i></div>
  <div class="body">
    <h2 class="h" data-type>{title}</h2>
    <p class="lead" data-after>{lead}</p>
    {extra}
  </div>
</section>"""


def cards(items):
    return '<section class="wide"><div class="designs five">' + "".join(
        f'<a href="{u}"><span class="mono">{k}</span><h3>{t}</h3><i>→</i></a>' for u, k, t in items) + "</div></section>"


GOV = []  # the marquee carries published objects only


def marquee(alt=False):
    """Two rows of published object names drifting past each other, edge to edge."""
    labs = []
    for _, _, _, designs in INDUSTRIES:
        for sl, _ in designs:
            for o in load(sl)["objects"]:
                l = cap(o["label"])
                if l not in labs and len(l) < 34:
                    labs.append(l)
    # the work of government and the back office sits beside the physical operation
    gov = GOV[::-1] if alt else GOV
    phys = labs[::-1] if alt else labs
    labs = []
    for i in range(max(len(gov), 56)):
        if i < len(gov):
            labs.append(gov[i])
        if i < len(phys):
            labs.append(phys[i])
    half = len(labs) // 2
    rows = ""
    for r, part in enumerate((labs[:half][:28], labs[half:][:28])):
        spans = "".join(f'<span{" class=g" if (i + r) % 3 == 0 else ""}>{e(x)}</span>' for i, x in enumerate(part))
        rows += f'<div class="row{" rev" if r else ""}"><div class="track">{spans}{spans}</div></div>'
    return f'<section class="mq{" tintbg" if alt else ""}" aria-hidden="true">{rows}</section>'


def write(path, title, desc, body, active="", cls="sub", graph=False, head=""):
    out = os.path.join(HERE, path.strip("/"))
    os.makedirs(out, exist_ok=True)
    PAGES.append(path)
    TITLES[path] = (title, desc)
    if 'property="og:title"' not in head:
        head = meta_tags(path, title, desc) + head
    else:
        head += GA
    scripts = ('<script src="/graph-data.js"></script>\n<script src="/graph.js"></script>\n' if graph else "") + '<script src="/site.js"></script>'
    with open(os.path.join(out, "index.html"), "w") as f:
        f.write(HEAD.format(title=e(title), desc=e(desc), path=path, extra=head) + f'<body class="{cls}">\n'
                + BAND + body[0] + nav(active) + '\n<main id="top">\n' + renumber(body[1]) + "\n</main>\n" + footer(active)
                + "\n" + scripts + "\n</body>\n</html>\n")


def site():
    B = blocks()
    cta = B["CTA FILM"]
    PLAN = "https://www.whitehouse.gov/wp-content/uploads/2025/07/Americas-AI-Action-Plan.pdf"
    ORDER = "https://www.whitehouse.gov/presidential-actions/2025/07/promoting-the-export-of-the-american-ai-technology-stack/"
    SECTORS = "https://www.cisa.gov/topics/critical-infrastructure-security-and-resilience/critical-infrastructure-sectors"
    GPT_OSS = "https://openai.com/index/introducing-gpt-oss/"
    NEMOTRON = "https://developer.nvidia.com/nemotron"
    LLAMA = "https://github.com/meta-llama/llama-models"
    GEMMA = "https://deepmind.google/models/gemma/"
    private = ('<p class="mono foot-note" data-after>The policy documents linked here are public documents of the United States government. '
               'American Stack is a private company.</p>')
    announce = (f'<a class="announce" href="/industries/">{WORDS[N_DESIGNS]} open reference designs for American industry. '
                '<u>Explore the ontologies</u> <span>→</span></a>\n')
    products = sec("The platform", "One agent, one ontology, <em>and everything built on it.</em>",
                   "Each part has its own page. Each is a layer the operator owns. Start with Aineko to watch an ontology being built.") + cards([
        ("/aineko/", "The coding agent", "Aineko"), ("/hyper-ontology/", "The ontology", "Hyper Ontology"),
        ("/agents/", "Agents and memory", "Pragma and Engram"), ("/developers/", "For your engineers", "Developers"),
        ("/stack/", "The four layers", "The Stack")])
    newest = posts()[:3]
    latest = (sec("From the blog", "One problem at a time, <em>solved in the open.</em>",
                  "Each post takes one public problem at an American operator and shows the design that solves it.",
                  extra='<div class="cta" data-after><a class="btn dark" href="/blog/">Read the blog</a></div>', sid="blog")
              + post_cards(newest)) if newest else ""

    FEAT = [('Deploy', 'Deploy', 'Deploying American Open Weights Inside Your Perimeter', '/deploy/', '/assets/featured/f0.jpg'), ('Amazon Ergo', 'Frontier Model', 'Amazon Ergo on Hardware the Operator Holds', '/deploy/amazon-ergo/', '/assets/featured/f1.jpg'), ('Sovereignty', 'Sovereignty', 'American Sovereign AI, Defined in Four Tests', '/american-sovereign-ai/', '/assets/featured/f2.jpg'), ('Local AI', 'Local AI', 'Inkling 2 Mini, Running on One Machine', '/deploy/inkling-2-mini/', '/assets/featured/f3.jpg'), ('Industries', 'Industries', 'Reference Designs for American Industry', '/industries/', '/assets/featured/f4.jpg')]  # 17 Dec 2026 (Umar): the featured strip, ported from codeatoms.ai: chips, large image cards, auto advance
    _arrow = lambda d: f'<svg viewBox="0 0 14 14" fill="none" aria-hidden="true"><path d="{d}" stroke="currentColor" stroke-width="1.2"/></svg>'
    platform = ('<section class="featured" id="platform" aria-label="The platform"><div data-glide><div class="fhead"><div class="chips">'
                + "".join(f'<a href="#f{i}" class="{"on" if i == 0 else ""}">{e(ch)}</a>' for i, (ch, _k, _t, _h, _im) in enumerate(FEAT))
                + f'</div><div class="fnav"><button type="button" class="prev" aria-label="Previous">{_arrow("M9 2 4 7l5 5")}</button><button type="button" class="next" aria-label="Next">{_arrow("M5 2l5 5-5 5")}</button></div></div><div class="ftrack">'
                + "".join(f'<a class="card" id="f{i}" href="{h}" draggable="false"><img src="{im}" alt="" width="1600" height="752" loading="{"eager" if i < 2 else "lazy"}" decoding="async" draggable="false"><div class="lbl"><p class="ear">{e(kk)}</p><h3>{e(t)} <span aria-hidden="true">↗</span></h3></div></a>' for i, (_c, kk, t, h, im) in enumerate(FEAT))
                + "</div></div></section>" + FEAT_JS)
    def moved(h):  # 17 Dec 2026: sections moved off the home page keep working links
        return h.replace('href="#aineko"', 'href="/aineko/"').replace('href="#industries"', 'href="/industries/"').replace('href="#idea"', 'href="/thesis/#idea"').replace('href="#pov"', 'href="/thesis/#pov"')
    home = moved("\n\n".join([B["HERO"], platform, B["SOVEREIGNTY"], plat_block(), cta]))
    home = re.sub(r' data-(?:type|after)(?=[ >])', '', home) + GLIDE_JS
    write("/industries/", "Industries: AI Reference Designs | American Stack", "Open reference designs for American industry and the public sector: each one an ontology, agents and a named approver, on models the operator holds.",
          ("", "\n\n".join([hero("Industries", "Reference designs for American industry.", "Each design starts from one public problem and shows the ontology, the agents and the named approver that solve it.", cta=False), B["PUBLIC SECTOR"], B["INDUSTRIES"], cta])))
    write("/thesis/", "The Idea Behind American Stack | American Stack", "Why American operators should own the AI that runs them: the idea, the foundation, the point of view and the case for building over buying.",
          ("", "\n\n".join([hero("The idea", "Own the AI that runs you.", "The idea behind American Stack, the foundation it stands on, and the case for building over buying.", cta=False), B["STATEMENT"], B["FOUNDATION"], B["POINT OF VIEW"], B["BUILD NOT BUY"], cta])))
    # 28 Dec 2026 (Umar): the Technologies of Freedom Wall is the front page of americanstack.ai. Its files at the root
    # (index.html, app.js, the .json data, f/, clip/, img/) come from the technologies-of-freedom repository
    # (publish_stack.py). This site's own homepage lives at /overview/ (americanstack.ai/home is the wall). Never write the root index.html from here.
    write(HOME, "American Stack | The American AI Stack, Helping Sovereign AI Win",
          "American Stack is built to put American open weight models to work inside American industry and allied institutions, "
          "on an ontology and agents you own.", (announce, home), cls="", graph=True)

    write("/aineko/", "Aineko | The AI Coding Agent for Enterprise Ontologies",
          "Aineko is the AI coding agent of American Stack. It turns a description of your operation into a governed ontology and a working application you own.",
          ("", "\n\n".join([
              hero("Aineko · The coding agent", "Describe your operation. Aineko builds the ontology.",
                   "Aineko is our AI coding agent. It turns a plain description of how you work into a governed ontology and a working application. It works inside your perimeter, and your engineers own what it writes."),
              B["AINEKO"],
              sec("Why it matters", "Your engineers build it. <em>The capacity stays in the country.</em>",
                  "A system built by outside hands leaves with them. Aineko works beside the operator's own engineers, who review every step. "
                  "The skill to build and change the system stays inside the organization and inside the United States.", cls="tint"),
              B["FACTORY"], cta])), "aineko")

    write("/hyper-ontology/", "Enterprise Ontology on American Sovereign AI | Hyper Ontology",
          "Hyper Ontology is the enterprise ontology of American Stack: semantics, kinetics, applications and agents on American open weight models. Ontology as Code.",
          ("", "\n\n".join([B["HYPER ONTOLOGY BANNER"].replace('<h2 class="h" data-type>Every enterprise', '<h1 class="h" data-type>Every enterprise', 1).replace("writes it down once.</h2>", "writes it down once.</h1>", 1),
                            sec("Why it matters", "Meaning is part of sovereignty. <em>Own it as code.</em>",
                                "An operator that holds its models and rents its schema still depends on someone else's idea of its own work. "
                                "Hyper Ontology keeps the meaning of the operation in the operator's repository, in the operator's words.", cls="tint"),
                            B["PLUGS IN"], cards([
              ("/aineko/", "Built by", "Aineko"), ("/agents/", "Put to work by", "Pragma and Engram"),
              ("/#industries", "Start from", "An industry ontology")]), cta])), "hyper-ontology")

    pragma = sec("Hyper Pragma", "Agents that run the operation, <em>on your rules.</em>",
                 "Pragma puts agents on the ontology. They watch, triage, maintain and audit on a schedule. Every action routes to a rule, a model or a person, and a judge grades each run in plain words. Consequential actions wait for a named person, and every action is on the record.",
                 sid="pragma")
    engram = sec("Hyper Engram", "Memory that makes the next run <em>better than the last.</em>",
                 "Engram keeps what the agents learn. Runs, outcomes and corrections become training signal. Many observations compress into one principle. Skills go into the weights, knowledge stays in memory. What the agents learn trains the operator's own models, inside its own walls.",
                 cls="tint", sid="engram")
    write("/agents/", "Agents | Hyper Pragma and Hyper Engram on Your Ontology",
          "Hyper Pragma runs AI agents on your ontology with a named person approving each action. Hyper Engram remembers what they learn, inside your own walls.",
          ("", "\n\n".join([B["AGENTS FILM"].replace("<h2 data-type>", "<h1 data-type>").replace("</h2>", "</h1>\n    <p class=\"filmlead\" data-after>Agents act only through rules the operator wrote, and what they learn stays inside the operator's walls.</p>", 1),
                            pragma, engram, B["SOVEREIGN"].replace('id="sovereign"', ""), cta])), "agents")

    write("/developers/", "Developers | Build Ontologies in House with American Stack",
          "The studio, the repository and the gateway your engineers use to build ontologies in house. Ontology as Code on American open weight models, owned by you.",
          ("", "\n\n".join([
              hero("Developers", "Your engineers build it. Your organization owns it.",
                   "A studio to model in, a repository to review in and a gateway your agents call. Ontology as Code, end to end. The repository is yours, so the ontology and every change to it stay under your control."),
              B["DEVELOPERS"], B["PLUGS IN"], cards([
                  ("/aineko/", "Watch", "Aineko at work"), ("/hyper-ontology/", "Read", "Ontology as Code"),
                  ("/#industries", "Start from", "A reference design")]), cta])), "developers")

    write("/stack/", "The Stack | Four Layers on American Open Weight Models",
          "American open weight models, Hyper Ontology, Hyper Pragma and Hyper Engram. Four layers, deployed inside your walls and owned by you.",
          ("", "\n\n".join([
              hero("The Stack", "Four layers. All of them yours.",
                   "American open weight models at the base, the ontology above them, agents on the ontology and memory that learns from every run. Every layer runs on hardware you own, and every layer is yours.", cta=False),
              B["VISION"], B["SOVEREIGN"], cta])), "stack")

    write("/about/", "About American Stack | Helping American Sovereign AI Win",
          "About American Stack, built to help American Sovereign AI win: in American industry at home and with America's allies around the world.",
          ("", "\n\n".join([
              hero("About", "Helping American Sovereign AI win.",
                   "Our goal is an America where industry runs on open weight models it holds, and a world where America's allies build on a stack they own.", cta=False),
              faq_section(), B["ABOUT"], cta])), "about")

    # ---- the trial form: posts to the CodeNinja Atoms contact backend, marked as American Stack with the page it came from
    form = """<form class="trial" id="trial-form" novalidate>
<label>Name<input name="fullname" required autocomplete="name"></label>
<label>Work email<input name="email" type="email" required autocomplete="email"></label>
<label>Organization<input name="org" required autocomplete="organization"></label>
<label>Your role<input name="role" autocomplete="organization-title"></label>
<label class="full">Which operation would you like to start with?<textarea name="message" required rows="5"></textarea></label>
<input class="hp" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
<p class="status" role="status" aria-live="polite"></p>
<button class="btn dark" type="submit" data-label="Send request">Send request</button>
<p class="note">A person reads every request and replies by email. Nothing is published.</p>
</form>
<script>
(function(){var f=document.getElementById('trial-form');if(!f)return;var t0=Date.now(),s=f.querySelector('.status'),b=f.querySelector('button');
try{var st=new URLSearchParams(location.search).get('start');if(st&&!f.message.value)f.message.value='I would like to start with: '+st.slice(0,200)}catch(x){}
var from='';try{var r=document.referrer?new URL(document.referrer):null;if(r&&r.hostname.indexOf('americanstack.ai')>-1)from=r.pathname}catch(x){}
f.addEventListener('submit',function(e){e.preventDefault();
var d={name:f.fullname.value,email:f.email.value,company:f.org.value,role:f.role.value,message:'[American Stack] '+f.message.value+(from?' (from page '+from+')':''),website:f.website.value,elapsed:Date.now()-t0,page:location.origin+location.pathname+(from?' from '+from:'')};
b.disabled=true;b.textContent='Sending';s.textContent='';
fetch('""" + CONTACT_API + """',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify(d)}).then(function(r){return r.json()}).then(function(j){
if(j.ok){try{if(window.gtag)gtag('event','generate_lead',{form_id:'trial-form',page_path:from||location.pathname})}catch(x){}
var w=document.createElement('div');w.className='sent';var h=document.createElement('h3');h.textContent='Thank you. Your request is with the American Stack team.';var p=document.createElement('p');p.textContent='We will reply by email to '+d.email+'.';w.appendChild(h);w.appendChild(p);f.replaceWith(w);return}
s.textContent=j.error||'Something went wrong. Please try again.';b.disabled=false;b.textContent=b.dataset.label})
.catch(function(){s.textContent='We could not send your request. Please try again in a moment.';b.disabled=false;b.textContent=b.dataset.label})});})();
</script>"""
    write("/contact/", "Request a Trial | Talk to American Stack",
          "Request a trial of American Stack for one operation, on American open weight models inside your own walls. One short form, read by a person, answered by email.",
          ("", "\n\n".join([
              hero("Request a trial", "Start with one operation.",
                   "Tell us the organization and the operation you want to run on American open weights. We reply by email and set up a trial. You keep the models, the data and everything the trial builds.", cta=False),
              sec("Talk to us", "One short form. <em>A person reads it.</em>",
                  "One operator at a time, one problem at a time, on models you hold.", extra=form, sid="form")])))

    # ---- one owning page per search term
    sovereign = sec("Sovereign by design", "It runs inside your walls, <em>on American open weights.</em>",
                    "Open weight models of United States origin on hardware you own, air gapped where it needs to be. "
                    "The records never leave, and what the system learns stays with you.",
                    extra='<div class="cta" data-after><a class="btn dark" href="/stack/#sovereign">Sovereign by design</a><a class="btn out" href="/american-sovereign-ai/">What sovereignty means</a></div>')
    def goal_sec(lead="One operator at a time, one problem at a time. The model wins when the work runs on it."):
        return sec("The goal", "Help American Sovereign AI win, <em>in America and around the world.</em>", lead, cls="tint")
    goal = goal_sec()
    write("/american-sovereign-ai/", "American Sovereign AI | Open Weight Models at Work | American Stack",
          "American Sovereign AI is open weight models built by American labs. American Stack adds the ontology, agents and memory that put them to work.",
          ("", "\n\n".join([
              hero("American Sovereign AI", "American Sovereign AI, put to work.",
                   "Open weight models built by American labs, running real operations on an ontology and agents the operator owns. American in origin. Sovereign for the operator."),
              '<section class="sec answer" id="answer"><div class="lab mono"><b>§00</b> The answer <i></i></div><div class="body"><p class="lead"><b>' + e(SOV_QA[0][1].split(". ")[0]) + '.</b> '
              + e(". ".join(SOV_QA[0][1].split(". ")[1:])) + ' <a href="/american-sovereign-ai/definition/">The definition, version ' + DEF_VERSION + '</a>.</p></div></section>',
              sec("What it is", "Open weight models built in America. <em>Yours to download, run and inspect.</em>",
                  f'<a href="{GPT_OSS}">gpt-oss</a> from OpenAI, <a href="{NEMOTRON}">Nemotron</a> from NVIDIA, <a href="{LLAMA}">Llama</a> from Meta and '
                  f'<a href="{GEMMA}">Gemma</a> from Google are open weight models. '
                  "An operator holds the weights, runs them on its own hardware and depends on no endpoint. "
                  "They are named here as examples of what the stack runs on, each under its maker's license."),
              sec("What sovereignty means", "Sovereignty means control. <em>The operator holds every layer.</em>",
                  "An operator is sovereign in AI when nothing it depends on can be switched off, repriced or changed from outside. "
                  "That takes more than a model. It takes the hardware, the data, the meaning, the decisions, the learning and the people. Each is set out below."),
              sec("Models and compute", "Models you hold, <em>on hardware you own.</em>",
                  "The weights sit on the operator's own servers, on premises or air gapped where the work requires it. "
                  "The model keeps running whatever happens to a vendor, a price list or a network connection.", cls="tint"),
              sec("Data and meaning", "Your records stay. <em>So does what they mean.</em>",
                  "Records stay inside the operator's perimeter, in the United States. "
                  "The ontology writes the operation down as code the operator owns: Ontology as Code, in its own repository, in its own words."),
              sec("Decisions", "Agents act on your rules. <em>A named person decides.</em>",
                  "Agents act only through rules the operator wrote. Consequential actions wait for a named person. "
                  "Every action is on the record: who or what did it, on which object, and why.", cls="tint"),
              sec("Understanding", "Read what runs. <em>Audit what it did.</em>",
                  f'<a href="{PLAN}">America\'s AI Action Plan</a> says the inner workings of frontier AI systems are poorly understood, '
                  "and recommends a program to advance interpretability, control and robustness. Holding the weights is where that work starts. "
                  "The operator can study the model on its own terms, and can read the ontology, the rules and the record of every action."),
              sec("Memory and learning", "What the system learns <em>stays with you.</em>",
                  "Runs, outcomes and corrections become training signal for the operator's own models. Context improves and weights improve. "
                  "The learning is an asset of the operator, kept inside its own walls.", cls="tint"),
              sec("Talent and continuity", "The operator's own engineers build it. <em>Nothing above the model is lost.</em>",
                  "The operator's own engineers build and change the system with coding agents, so the capacity stays in the country. "
                  "When a better model ships it goes in underneath, and the ontology, the agents and the memory carry on."),
              sec("Why it matters", "The models the world builds on <em>become its standards.</em>",
                  f'<a href="{PLAN}">America\'s AI Action Plan</a> of July 2025 says the country needs leading open models founded on American values, '
                  "and that open weight models \"could become global standards in some areas of business and in academic research worldwide\". "
                  "The plan also notes that many businesses and governments hold sensitive data they cannot send to a closed model vendor.", cls="tint", extra=private),
              sec("How it wins", "The weights are the start. <em>The work is the win.</em>",
                  "A model becomes the standard when utilities, ports, railroads and fabs run on it every day. "
                  "American Stack adds the three layers above the model: the ontology, the agents and the memory."),
              sov_qa(),
              sec("The register", "Which American model <em>can an operator run itself?</em>",
                  "Five American open weight families, with the sizes and the licence each publishes, dated and sourced.",
                  extra='<div class="cta" data-after><a class="btn dark" href="/american-open-weight-models/">Open the American open weight model register</a><a class="btn out" href="/which-american-open-weight-model/">Which model fits your operation</a><a class="btn out" href="/american-open-weight-policy-timeline/">Federal open weight policy, dated</a><a class="btn out" href="/american-sovereign-ai/definition/">The definition, version 1.0</a><a class="btn out" href="/american-sovereign-ai/check/">Check your operation against the four tests</a><a class="btn out" href="/american-sovereign-ai/glossary/">The glossary</a><a class="btn out" href="/american-sovereign-ai/news/">News, dated</a><a class="btn out" href="/american-sovereign-ai/nspm-19/">NSPM-19, an operator plan</a><a class="btn out" href="/american-sovereign-ai/glossary/">The glossary</a></div>', cls="tint"),
              cards([("/ai-for-critical-infrastructure/", "Win in America", "Critical infrastructure"),
                     ("/ai-for-allies/", "Win in the world", "A stack allies can own"),
                     ("/american-sovereign-ai/critical-minerals/", "Win at the mine", "Critical minerals"),
                     ("/american-sovereign-ai/ports/", "Win at the terminal", "Port terminals"),
                     ("/american-sovereign-ai/vs-sovereign-cloud/", "Compared", "Sovereign AI and sovereign cloud"),
                     ("/american-sovereign-ai/imaging-centers/", "Win at the scanner", "Imaging centers"),
                     ("/integrators/", "For integrators", "A brief to forward to an operator"),
                     ("/stack/", "Deployed as", "Four layers"), ("/aineko/", "Built by", "Aineko"),
                     ("/#industries", "Start from", "A reference design")]),
              sovereign, goal, cta])), "american-sovereign-ai", head=sov_head())
    write("/ai-for-critical-infrastructure/", "AI for Critical Infrastructure in America | American Stack",
          "AI for American critical infrastructure: an ontology and agents inside each utility, port and railroad, on open weight models of United States origin.",
          ("", "\n\n".join([
              hero("Win in America", "AI for American critical infrastructure.",
                   "American Stack is built to put an ontology and AI agents inside each utility, port, railroad and depot, on open weight models the operator holds."),
              sec("The national interest", "The systems that run the country <em>need AI their operators control.</em>",
                  f'The United States designates <a href="{SECTORS}">16 critical infrastructure sectors</a>, among them energy, water and wastewater, '
                  "transportation systems, critical manufacturing and the defense industrial base. "
                  f'<a href="{PLAN}">America\'s AI Action Plan</a> says AI used in safety critical applications should be secure by design, robust and resilient. '
                  "American Stack starts from control: weights the operator holds, hardware it owns, no outside connection required and a record of every action.", cls="tint"),
              sec("The current state", "The operation runs on dozens of systems. <em>No model sees the whole of it.</em>",
                  "A utility, a port or a railroad keeps its assets, its work and its evidence in separate systems of record. "
                  "A model that cannot read them together cannot help run them."),
              sec("How", "One model of the operation, <em>built in house.</em>",
                  "Aineko, our coding agent, turns a description of the operation into an ontology: every asset, work order, reading and approval in one governed model. "
                  "It reads the systems the operator already runs and replaces none of them. The operator's own engineers review every step.", cls="tint"),
              sec("The value", "Agents draft. <em>A named person decides.</em>",
                  "Agents on the ontology rank the risk, draft the work order and assemble the evidence. "
                  "Every action routes to a rule, a model or a person, and every approval is on the record."),
              cards([("/ontology/power-and-utilities/", "Ontology for", "Power and Utilities"),
                     ("/ontology/water/", "Ontology for", "Water"),
                     ("/ontology/ports-and-logistics/", "Ontology for", "Ports and Logistics"),
                     ("/ontology/rail/", "Ontology for", "Rail"), ("/aineko/", "Built by", "Aineko")]),
              sovereign, goal_sec("Start with one operation and one team. The model wins when the work runs on it, under the operator's control."), cta])))
    write("/ai-for-allies/", "A Stack America's Allies Can Own | American Stack",
          "A stack for America's allies to build their own AI on American open weight models: their walls, their law, their engineers, their ownership.",
          ("", "\n\n".join([
              hero("Win in the world", "A stack America's allies can own.",
                   "America does not need to export its sovereignty. It needs to export the ability for its allies to build their own."),
              sec("The logic", "American in origin. <em>Sovereign for the ally.</em>",
                  "American sovereignty belongs to America. An ally's sovereignty belongs to the ally. What travels is the means: "
                  "open weight models of United States origin and a stack the ally runs inside its own perimeter, under its own law, with its own engineers.", cls="tint"),
              sec("The choice", "Allied governments will put their work on models they control. <em>The question is whose.</em>",
                  "A ministry or a national enterprise will not place its records in a platform it cannot inspect. "
                  "It chooses weights it can hold and a stack it can run at home."),
              sec("The policy", "United States policy is to export the full stack. <em>Applications are one named part.</em>",
                  f'The executive order of 23 July 2025 on <a href="{ORDER}">promoting the export of the American AI technology stack</a> '
                  "describes a full stack package: hardware, models, security and AI applications for specific use cases. "
                  "It is Executive Order 14320. Proposals under it must comply with United States export control regimes and end user policies. "
                  f'<a href="{PLAN}">America\'s AI Action Plan</a> calls for exporting the full AI technology stack: hardware, models, software, applications and standards. '
                  "Deployments outside the United States follow United States export control rules.", cls="tint", extra=private),
              sec("How", "American weights. <em>Their walls, their law, their engineers.</em>",
                  "American Stack deploys inside the ally's own perimeter. Local engineers build the ontology with Aineko, "
                  "and everything the system learns stays in the country. Records stay there too, under its own law."),
              sec("The value", "A country that builds on American Sovereign AI <em>keeps what it learns.</em>",
                  "The ontology, the agents and the memory belong to the country. When a better American model ships, "
                  "it goes in underneath and nothing above it is lost.", cls="tint"),
              cards([("/american-sovereign-ai/", "The models", "American Sovereign AI"), ("/stack/", "Deployed as", "Four layers"),
                     ("/hyper-ontology/", "The ontology", "Hyper Ontology"), ("/agents/", "Agents and memory", "Pragma and Engram"),
                     ("/#industries", "Start from", "A reference design")]),
              goal_sec("One allied institution at a time, each on a stack it owns and models it controls."), cta])))
    REG = [  # read from each maker's Hugging Face repository on 9 December 2026
        ("OpenAI", "gpt-oss", "20B, 120B", "Apache 2.0", "2025-08-04", "https://huggingface.co/openai/gpt-oss-120b", "General reasoning and tool use on the operator's own servers"),
        ("NVIDIA", "Nemotron 3 and 3.5", "Ultra 550B (55B active), Super VL 120B (12B active), smaller edge models", "OpenMDW 1.1", "2026-06-03", "https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16", "Large reasoning and vision language work in the data center"),
        ("Meta", "Llama 4", "Scout 17B (16 experts), Maverick 17B (128 experts)", "Llama 4 Community License, gated", "2025-04-02", "https://huggingface.co/meta-llama/Llama-4-Scout-17B-16E-Instruct", "Long documents and multimodal input"),
        ("Google", "Gemma 4", "31B, 12B, E4B, E2B", "Apache 2.0 (Gemma 4 license page)", "2026-03-12", "https://huggingface.co/google/gemma-4-31B", "Single accelerator and on device deployments"),
        ("Amazon", "Chronos 3", "tiny, mini, small, base, large", "Apache 2.0", "2026-11-27", "https://huggingface.co/amazon/chronos-3-large", "Time series forecasting: load, demand, sensor readings"),
    ]
    import csv
    cols = ["maker", "family", "sizes", "licence", "repository_created", "weights_url", "fits", "as_of"]
    recs = [dict(zip(cols, [a, b, c, d, f, u, g, "2026-12-09"])) for a, b, c, d, f, u, g in REG]
    with open(os.path.join(HERE, "american-open-weight-models.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols); w.writeheader(); w.writerows(recs)
    with open(os.path.join(HERE, "american-open-weight-models.json"), "w") as fh:
        json.dump({"name": "American open weight model register", "url": ORIGIN + "/american-open-weight-models/", "as_of": "2026-12-09",
                   "source": "each maker's own Hugging Face repository, read on 9 December 2026; repository_created is when the weights repository was created there",
                   "license": "CC BY 4.0", "publisher": "American Stack", "models": recs}, fh, indent=1, ensure_ascii=False)
    rows = "".join(f'<tr><td>{e(a)}</td><td><a href="{u}">{e(b)}</a></td><td>{e(c)}</td><td>{e(d)}</td><td class="mono">{e(nice_date(f))}</td><td>{e(g)}</td></tr>' for a, b, c, d, f, u, g in REG)
    table = ('<section class="wide"><div class="reg"><table><thead><tr><th>Maker</th><th>Model family</th><th>Published sizes</th><th>Licence</th>'
             '<th>Weights repository created</th><th>Fits</th></tr></thead><tbody>' + rows + '</tbody></table>'
             '<p class="mono">As of 9 December 2026. Maker, sizes, licence and date are read from each maker\'s own Hugging Face repository. Dates are when the weights repository was created there.</p>'
             '<p class="mono">Download the data: <a href="/american-open-weight-models.csv">CSV</a> · <a href="/american-open-weight-models.json">JSON</a>. '
             'Free to reuse under CC BY 4.0. Cite as: American Stack, American open weight model register, 9 December 2026, americanstack.ai.</p></div></section>')
    dataset = ld({"@context": "https://schema.org", "@type": "Dataset", "name": "American open weight model register",
                  "description": "Open weight model families published by American labs: maker, sizes, licence, where the weights are published and what each fits.",
                  "url": ORIGIN + "/american-open-weight-models/", "dateModified": "2026-12-09", "creator": {"@type": "Organization", "name": "American Stack", "url": ORIGIN},
                  "isAccessibleForFree": True, "license": "https://creativecommons.org/licenses/by/4.0/",
                  "distribution": [{"@type": "DataDownload", "encodingFormat": "text/csv", "contentUrl": ORIGIN + "/american-open-weight-models.csv"},
                                   {"@type": "DataDownload", "encodingFormat": "application/json", "contentUrl": ORIGIN + "/american-open-weight-models.json"}],
                  "variableMeasured": ["maker", "model family", "published sizes", "licence", "weights repository created", "fits"]})
    write("/american-open-weight-models/", "American Open Weight Models: A Dated Register | American Stack",
          "A dated register of American open weight models: maker, sizes, licence and where the weights are published, for operators who run their own AI.",
          ("", "\n\n".join([
              hero("The register", "American open weight models, in one table.",
                   "Which American model can an operator download and run on its own hardware? Five families, read from the makers' own repositories, with the licence and the sizes each one publishes."),
              table,
              sec("How to read it", "The licence decides <em>what the operator may do.</em>",
                  "Apache 2.0 allows use, change and redistribution. OpenMDW and the Llama licence carry their own terms, and Llama weights are released after a request to the maker. "
                  "Read the licence on the maker's page before a deployment.", cls="tint"),
              sec("Why it matters", "The models the world builds on <em>become its standards.</em>",
                  "American Sovereign AI wins when operators at home and allies abroad run American models on hardware they own. "
                  "American Stack adds the ontology, the agents and the memory above whichever model the operator picks.",
                  extra='<div class="cta" data-after><a class="btn dark" href="/american-sovereign-ai/">What American Sovereign AI means</a><a class="btn out" href="/contact/">Request a trial</a></div>'),
              goal, cta])), head=dataset)

    # Move 8 (11 Dec 2026): a chooser over the register; filters only on facts the register states
    SMALL = {"OpenAI": ("20B", 20), "NVIDIA": ("smaller edge models", 0), "Meta": ("Scout 17B active, 16 experts", 109),
             "Google": ("E2B", 2), "Amazon": ("tiny", 0)}  # smallest size each family publishes; 0 = the maker labels it edge or tiny
    PERMISSIVE = {"Apache 2.0", "Apache 2.0 (Gemma 4 license page)"}
    data = json.dumps([{"maker": a, "family": b, "sizes": c, "licence": d, "date": nice_date(f), "url": u, "fits": g,
                        "smallest": SMALL[a][0], "edge": SMALL[a][1] <= 20, "permissive": d in PERMISSIVE} for a, b, c, d, f, u, g in REG], ensure_ascii=False)
    chooser = ('<section class="wide"><div class="reg chooser"><form id="ch" onsubmit="return false">'
               '<fieldset><legend>1. Must the weights be of United States origin?</legend>'
               '<label><input type="radio" name="o" value="y" checked> Yes, by rule or by contract</label><label><input type="radio" name="o" value="n"> No rule on origin</label></fieldset>'
               '<fieldset><legend>2. What hardware does the operation hold?</legend>'
               '<label><input type="radio" name="h" value="rack" checked> A rack of accelerators</label><label><input type="radio" name="h" value="server"> One GPU server</label>'
               '<label><input type="radio" name="h" value="edge"> An edge device on site</label></fieldset>'
               '<fieldset><legend>3. Which licence terms can the operation accept?</legend>'
               '<label><input type="radio" name="l" value="any" checked> Any published licence, read before use</label><label><input type="radio" name="l" value="perm"> Apache 2.0 only</label></fieldset>'
               '</form><div id="out" aria-live="polite"></div>'
               '<p class="mono">Only facts from the <a href="/american-open-weight-models/">register</a> are shown, as of 9 December 2026. Every family here is published by an American maker. '
               'For an edge device the chooser keeps families that publish a size of 20B or below, or one the maker labels edge or tiny. Read the licence and the model card on the maker\'s page before a deployment.</p></div></section>'
               '<script>(function(){var D=' + data.replace("</", "<\\/") + ';'
               'function v(n){return document.querySelector("input[name="+n+"]:checked").value}'
               'function esc(t){var d=document.createElement("div");d.textContent=t;return d.innerHTML}'
               'function run(){var h=v("h"),l=v("l"),r=D.filter(function(m){return (h!=="edge"||m.edge)&&(l!=="perm"||m.permissive)});'
               'document.getElementById("out").innerHTML="<p class=\\"mono\\">"+r.length+" of "+D.length+" families fit</p>"+(r.length?"<table><thead><tr><th>Maker</th><th>Model family</th><th>Smallest published size</th><th>Licence</th><th>Fits</th></tr></thead><tbody>"+r.map(function(m){return "<tr><td>"+esc(m.maker)+"</td><td><a href=\\""+m.url+"\\">"+esc(m.family)+"</a></td><td>"+esc(m.smallest)+"</td><td>"+esc(m.licence)+"</td><td>"+esc(m.fits)+"</td></tr>"}).join("")+"</tbody></table>":"<p>No family in the register fits all three answers. Talk to us about the closest fit.</p>")}'
               'document.getElementById("ch").addEventListener("change",run);run()})();</script>')
    write("/which-american-open-weight-model/", "Which American Open Weight Model Fits Your Operation | American Stack",
          "Answer three questions on origin, hardware and licence, and see which American open weight model families fit, read from a dated register.",
          ("", "\n\n".join([
              hero("The chooser", "Which American open weight model fits your operation?",
                   "Three questions: the origin rule the operation works under, the hardware it holds and the licence terms it can accept. The answer is the register rows that fit, each linked to the maker's own repository.", cta=False),
              chooser,
              sec("Why it matters", "The model is the start. <em>What runs above it is the win.</em>",
                  "American Sovereign AI wins when operators run American models on hardware they own. "
                  "American Stack adds the ontology, the agents and the memory above whichever model fits.",
                  extra='<div class="cta" data-after><a class="btn dark" href="/contact/?start=' + urllib.parse.quote("Which American open weight model fits our operation") + '">Request a trial</a><a class="btn out" href="/american-sovereign-ai/">What American Sovereign AI means</a><a class="btn out" href="/american-open-weight-models/">Open the register</a><a class="btn out" href="/american-open-weight-policy-timeline/">Federal policy, dated</a></div>', cls="tint"),
              goal, cta])))
    timeline(cta, goal)
    definition(cta, goal)
    news(cta, goal)
    nspm(cta, goal)
    ci_tests(cta, goal)
    minerals(cta, goal)
    ports(cta, goal)
    vs_cloud(cta, goal)
    imaging(cta, goal)
    integrators(cta, goal)
    checker(cta, goal)
    partners_kit(cta, goal)
    glossary(cta, goal)
    deploy_pages(cta, goal)
    platform_pages(cta, goal)
    print("built home and 9 pages")
    ps = blog(cta)
    sitemap(ps)
    llms()


# ------------------------------------------------------------------ blog, sitemap, robots
ORIGIN = "https://americanstack.ai"
INDEXNOW_KEY = "db040294898638bfbee2023b2f42c3cf"
VERIFY = {"google5c8034f5c559d4ab.html": "google-site-verification: google5c8034f5c559d4ab.html",
          "BingSiteAuth.xml": '<?xml version="1.0"?>\n<users>\n\t<user>46BBC66EF7F3D4373C1B99162097366F</user>\n</users>\n'}  # search engine ownership files go here once the site is verified; removing one drops the verification
PAGES = []  # every path written by write(), for the sitemap
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
          "November", "December"]


POLICY = [  # move 11, 12 Dec 2026: each row read on its primary source that day
    ("2024-02-26", "Request for comment: dual use foundation models with widely available model weights", "National Telecommunications and Information Administration, Department of Commerce",
     "Opens a public consultation on the risks, benefits and policy approaches for models whose weights are widely available, as an October 2023 executive order directed.",
     "https://www.federalregister.gov/documents/2024/02/26/2024-03763/dual-use-foundation-artificial-intelligence-models-with-widely-available-model-weights"),
    ("2024-07-30", "Dual Use Foundation Models with Widely Available Model Weights Report", "National Telecommunications and Information Administration, Department of Commerce",
     "Concludes that current evidence is not sufficient to determine that restrictions on open weight models are warranted, and recommends that the government monitor the risks actively.",
     "https://www.ntia.gov/issues/artificial-intelligence/open-model-weights-report"),
    ("2025-07-23", "America's AI Action Plan", "The White House",
     "Has a section that encourages open weight AI: America needs leading open models founded on American values, and the federal government should create a supportive environment for open models.",
     "https://www.whitehouse.gov/wp-content/uploads/2025/07/Americas-AI-Action-Plan.pdf"),
    ("2025-07-23", "Executive Order 14320, Promoting the Export of the American AI Technology Stack", "The White House",
     "Establishes a national effort to promote the export of full stack American AI technology packages to partners and allies.",
     "https://www.whitehouse.gov/presidential-actions/2025/07/promoting-the-export-of-the-american-ai-technology-stack/"),
    ("2026-04-10", "American AI Exports Program: call for proposals for pre set consortia", "International Trade Administration, Department of Commerce",
     "Invites full stack American AI export packages, and sets an ownership rule for packages that carry open weight models, including that no model may come from an entity based in a country of concern.",
     "https://www.federalregister.gov/documents/2026/04/10/2026-06952/american-ai-exports-program-call-for-proposals-for-pre-set-consortia"),
]


def timeline(cta, goal):
    """Move 11 (12 Dec 2026): a dated timeline of federal actions on open weight AI, primary sources only."""
    READ = "2026-12-12"
    rows = "".join(f'<tr><td class="mono">{e(nice_date(d))}</td><td><a href="{e(u)}">{e(t)}</a></td><td>{e(o)}</td><td>{e(l)}</td></tr>' for d, t, o, l, u in POLICY)
    table = ('<section class="wide"><div class="reg"><table><thead><tr><th>Date</th><th>Document</th><th>Issued by</th><th>What it says about open weight AI</th></tr></thead><tbody>'
             + rows + '</tbody></table>'
             f'<p class="mono">Each row was read on its primary source on {nice_date(READ)}. Each line restates only what the document says. The timeline grows when a new federal document names open weight models.</p></div></section>')
    art = ld({"@context": "https://schema.org", "@type": "Article", "headline": "American Open Weight AI Policy: A Dated Timeline",
              "url": ORIGIN + "/american-open-weight-policy-timeline/", "dateModified": READ, "author": {"@type": "Person", "name": "Muhammad Umar"},
              "publisher": {"@type": "Organization", "name": "American Stack", "url": ORIGIN},
              "citation": [{"@type": "CreativeWork", "name": t, "datePublished": d, "url": u} for d, t, o, l, u in POLICY]})
    write("/american-open-weight-policy-timeline/", "American Open Weight AI Policy: A Dated Timeline | American Stack",
          "A dated timeline of United States federal documents on open weight AI models and the export of the American AI stack, each linked to its primary source.",
          ("", "\n\n".join([
              hero("The timeline", "Federal policy on open weight AI, in date order.",
                   "Every federal document that speaks to open weight models or to exporting the American AI stack, with the office that issued it and a link to the source.", cta=False),
              table,
              sec("What it adds up to", "Open weights held at home. <em>A full stack exported to allies.</em>",
                  "Read in order, the documents move from studying open weight models to encouraging them, and then to exporting the full American stack. "
                  "American Sovereign AI is that policy put to work inside an operator: American open weight models on hardware the operator owns.",
                  extra='<div class="cta" data-after><a class="btn dark" href="/american-sovereign-ai/">What American Sovereign AI means</a><a class="btn out" href="/american-open-weight-models/">The model register</a><a class="btn out" href="/ai-for-allies/">A stack allies can own</a><a class="btn out" href="/american-sovereign-ai/definition/">The definition, version 1.0</a></div>', cls="tint"),
              goal, cta])), head=art)


DEF_VERSION, DEF_DATE = "1.0", "2026-12-13"
DEF_TESTS = [
    ("American open weight models", "The models are open weight models from American labs, and the operator holds a copy of the weights."),
    ("Hardware the operator holds, in the United States", "The weights run on hardware the operator owns or controls inside the United States, on premises or air gapped where the work requires it."),
    ("Records inside the perimeter", "The data, the ontology, the rules and the record of every action stay inside the operator's own perimeter."),
    ("A named person decides", "Agents act on rules the operator wrote, and a named person at the operator approves every decision that matters."),
]


def definition(cta, goal):
    """Move 14 (13 Dec 2026): a citable, versioned definition of American sovereign AI."""
    url = ORIGIN + "/american-sovereign-ai/definition/"
    text = SOV_QA[0][1]
    tests = "".join(f"<h3>{i}. {e(t)}</h3><p>{e(d)}</p>" for i, (t, d) in enumerate(DEF_TESTS, 1))
    plain = f"Muhammad Umar. American Sovereign AI: A Definition, version {DEF_VERSION}. American Stack, {nice_date(DEF_DATE)}. {url}"
    bib = ("@misc{americanstack_sovereign_ai_" + DEF_VERSION.replace(".", "_") + ",\n  author = {Umar, Muhammad},\n"
           "  title = {American Sovereign AI: A Definition, version " + DEF_VERSION + "},\n  publisher = {American Stack},\n"
           "  year = {2026},\n  month = dec,\n  url = {" + url + "}\n}")
    cite = (f'<div class="faq" data-after><h3>Plain citation</h3><p class="mono">{e(plain)}</p>'
            f'<h3>BibTeX</h3><pre class="mono">{e(bib)}</pre></div>')
    log = (f'<section class="wide"><div class="reg"><table><thead><tr><th>Version</th><th>Date</th><th>Change</th></tr></thead><tbody>'
           f'<tr><td class="mono">{DEF_VERSION}</td><td class="mono">{e(nice_date(DEF_DATE))}</td><td>First published: the definition and its four tests.</td></tr>'
           '</tbody></table><p class="mono">A new version keeps this address and adds a row here. Earlier wording stays listed.</p></div></section>')
    art = ld({"@context": "https://schema.org", "@type": "DefinedTerm", "name": "American sovereign AI", "description": text,
              "url": url, "termCode": "american-sovereign-ai", "version": DEF_VERSION, "dateModified": DEF_DATE,
              "inDefinedTermSet": {"@type": "DefinedTermSet", "name": "American Stack definitions", "url": ORIGIN + "/american-sovereign-ai/"},
              "author": {"@type": "Person", "name": "Muhammad Umar"}, "publisher": {"@type": "Organization", "name": "American Stack", "url": ORIGIN}})
    write("/american-sovereign-ai/definition/", "American Sovereign AI: A Definition, Version 1.0 | American Stack",
          "A citable, versioned definition of American sovereign AI: American open weight models, run on hardware the operator holds, with four tests anyone can check.",
          ("", "\n\n".join([
              hero("The definition, version " + DEF_VERSION, "American sovereign AI, defined.", text, cta=False),
              sec("Four tests", "An operator can check each one. <em>All four must hold.</em>",
                  "A system is American sovereign AI when it passes all four tests below. Each one is a fact about the operator, not a claim by a vendor.",
                  extra=f'<div class="faq" data-after>{tests}</div>'),
              sec("Cite this", "Use the term. <em>Link the version.</em>",
                  "Writers, analysts and policy teams may quote this definition. Please cite the version you used.", extra=cite, cls="tint"),
              log,
              sec("Read next", "The policy behind it. <em>The models that pass the first test.</em>",
                  "America's AI Action Plan encourages open weight AI. The register lists the American open weight families an operator can hold today.",
                  extra='<div class="cta" data-after><a class="btn dark" href="/american-sovereign-ai/">What American Sovereign AI means</a><a class="btn out" href="/american-open-weight-policy-timeline/">Federal policy, dated</a><a class="btn out" href="/american-open-weight-models/">The model register</a><a class="btn out" href="/american-sovereign-ai/news/">News, dated</a><a class="btn out" href="/american-sovereign-ai/critical-infrastructure-tests/">The tests applied to six designs</a><a class="btn out" href="/american-sovereign-ai/for-consulting-partners/">For consulting partners</a><a class="btn out" href="/american-sovereign-ai/vs-sovereign-cloud/">Compared with a sovereign cloud region</a></div>'),
              goal, cta])), head=art)


GLOSSARY = [  # move 29 (18 Dec 2026): twelve terms, worded only from copy already on americanstack.ai. (term, meaning, page that uses it)
    ("Open weight model", "A model whose weights are published, so an operator can hold a copy and run it on its own hardware. American Stack deploys American open weight models.", "/american-open-weight-models/"),
    ("US origin weights", "Open weights from a maker in the United States on an American base model. Federal, defence and critical infrastructure work runs on these only.", "/american-open-weight-models/"),
    ("Air gapped", "Running with no connection to outside networks. The weights run on hardware the operator holds, air gapped where the work requires it.", "/deploy/"),
    ("Perimeter", "The boundary of what the operator controls. The data, the ontology, the rules and the record of every action stay inside it.", "/american-sovereign-ai/definition/"),
    ("Ontology", "One governed model of the operation: its assets, people, rules and decisions, built on the records the operator already holds.", "/hyper-ontology/"),
    ("Ontology as Code", "The ontology delivered as code in a repository the operator owns, so its own engineers can read and change it. Short form OaC.", "/hyper-ontology/"),
    ("Agent", "Software that acts on rules the operator wrote: it drafts, matches and ranks, and routes every decision that matters to a person.", "/agents/"),
    ("Named approver", "The person at the operator who approves every decision that matters. Agents draft; the named approver decides, on the record.", "/american-sovereign-ai/definition/"),
    ("Memory", "What the system learns in operation, its feedback and its record of decisions, kept by the operator so each year of work improves its own system.", "/hyper-engram/"),
    ("Model register", "A dated list of the American open weight model families an operator can hold today, with maker, licence and size.", "/american-open-weight-models/"),
    ("OT inventory", "The list of operational technology a plant runs: the controllers, sensors and systems that cannot go offline. NSPM-19 sets a deadline to know it.", "/american-sovereign-ai/nspm-19/"),
    ("Critical infrastructure", "The power, water, transport and other systems the country depends on. Its AI runs on US origin open weights, inside the operator's perimeter.", "/ai-for-critical-infrastructure/"),
]


def glossary(cta, goal):
    """Move 29 (18 Dec 2026): the American sovereign AI glossary, one DefinedTermSet around the definition."""
    url = ORIGIN + "/american-sovereign-ai/glossary/"
    slug = lambda t: t.lower().replace(" ", "-")
    rows = "".join(f'<h3 id="{slug(t)}">{e(t)}</h3><p>{e(d)} <a href="{p}">Where it is used</a></p>' for t, d, p in GLOSSARY)
    art = ld({"@context": "https://schema.org", "@type": "DefinedTermSet", "name": "American Sovereign AI Glossary", "url": url,
              "hasDefinedTerm": [{"@type": "DefinedTerm", "name": "American sovereign AI", "url": ORIGIN + "/american-sovereign-ai/definition/", "description": SOV_QA[0][1]}]
              + [{"@type": "DefinedTerm", "name": t, "description": d, "url": url + "#" + slug(t), "termCode": slug(t)} for t, d, p in GLOSSARY],
              "publisher": {"@type": "Organization", "name": "American Stack", "url": ORIGIN}})
    write("/american-sovereign-ai/glossary/", "American Sovereign AI Glossary: Twelve Terms | American Stack",
          "Twelve terms an operator meets in American sovereign AI, from open weight model to named approver, each defined in two lines against the definition.",
          ("", "\n\n".join([
              hero("The glossary", "American sovereign AI, in twelve terms.",
                   "The words an operator meets when it holds its own AI: open weights, the perimeter, the ontology, the named approver. Each is defined in two lines and anchored to the definition and its four tests.", cta=False),
              sec("The anchor", "One definition. <em>Four tests.</em>", e(SOV_QA[0][1]),
                  extra='<div class="cta" data-after><a class="btn dark" href="/american-sovereign-ai/definition/">The definition, version ' + DEF_VERSION + '</a></div>'),
              sec("The terms", "Twelve words, <em>defined.</em>", "Each term links to the page on American Stack that uses it.",
                  extra=f'<div class="faq" data-after>{rows}</div>', cls="tint"),
              sec("Read next", "Apply the terms. <em>Run the tests.</em>", "The tests applied to six US infrastructure designs, and the kit for partners who run them with clients.",
                  extra='<div class="cta" data-after><a class="btn dark" href="/american-sovereign-ai/">What American Sovereign AI means</a><a class="btn out" href="/american-sovereign-ai/critical-infrastructure-tests/">The tests on six designs</a><a class="btn out" href="/american-sovereign-ai/for-consulting-partners/">For consulting partners</a></div>'),
              goal, cta])), head=art)


def partners_kit(cta, goal):
    """Move 26 (17 Dec 2026): the partner kit for US consulting firms that deliver AI to operators; test sheet, citation and a text badge."""
    url = ORIGIN + "/american-sovereign-ai/definition/"
    steps = [("Run the four tests with your client", "Sit with the operator and check each test against its own system: whose weights, whose hardware, whose records, whose decision."),
             ("Hand over the test sheet", "Leave the one page sheet below with the client, filled in with the answers you found together. It is theirs to keep and to show."),
             ("Cite the version", "In your proposal or on your own page, cite the definition by its version, so your client can read the same four tests you used.")]
    st = '<ol class="steps" data-after>' + "".join(f'<li><p class="mono">Step {i}</p><h3>{e(t)}</h3><p>{e(d)}</p></li>' for i, (t, d) in enumerate(steps, 1)) + "</ol>"
    sheet = ('<div class="faq sheet" data-after><p class="mono">Test sheet: American Sovereign AI, definition ' + DEF_VERSION + '. Operator: ________________ Date: ________</p>'
             + "".join(f"<h3>{i}. {e(t)}</h3><p>{e(d)}</p><p class=\"mono\">Answer: ____________________________________________ Holds: yes / no</p>" for i, (t, d) in enumerate(DEF_TESTS, 1))
             + f'<p class="mono">All four must hold. Definition: {e(url)}</p></div>'
             '<div class="cta" data-after><button class="btn dark" type="button" onclick="window.print()">Print the test sheet</button></div>')
    plain = f"Muhammad Umar. American Sovereign AI: A Definition, version {DEF_VERSION}. American Stack, {nice_date(DEF_DATE)}. {url}"
    badge = f'<a href="{url}">Tested against American Sovereign AI, definition {DEF_VERSION}</a>'
    kit = (f'<div class="faq" data-after><h3>Plain citation</h3><pre class="mono" id="pk-cite">{e(plain)}</pre>'
           f'<h3>Text badge for your page or proposal</h3><pre class="mono" id="pk-badge">{e(badge)}</pre></div>'
           '<div class="cta" data-after><button class="btn dark" type="button" id="pk-copy-cite">Copy the citation</button><button class="btn out" type="button" id="pk-copy-badge">Copy the badge</button></div>'
           '<p class="mono" id="pk-msg" aria-live="polite"></p>')
    js = ("<script>(function(){var m=document.getElementById('pk-msg');function c(id,kind){var t=document.getElementById(id).textContent;"
          "if(!navigator.clipboard){m.textContent='Select the text and copy it.';return}navigator.clipboard.writeText(t).then(function(){m.textContent='Copied.';try{if(window.gtag)gtag('event','partner_kit_copied',{kind:kind})}catch(x){}},function(){m.textContent='Select the text and copy it.'})}"
          "document.getElementById('pk-copy-cite').addEventListener('click',function(){c('pk-cite','citation')});"
          "document.getElementById('pk-copy-badge').addEventListener('click',function(){c('pk-badge','badge')})})();</script>")
    write("/american-sovereign-ai/for-consulting-partners/", "American Sovereign AI for Consulting Partners | American Stack",
          "For US consulting firms that deliver AI to operators: run the four tests of American sovereign AI with a client, hand over the sheet, cite the version.",
          ("", "\n\n".join([
              hero("For consulting partners", "Deliver American sovereign AI your client can check.",
                   "For the US firms that bring AI to operators in water, power, pipelines, rail, ports and plants. Run four tests with your client, leave them the sheet, and cite the version you used.", cta=False),
              sec("Current state", "Clients hear the word sovereign <em>in every proposal.</em>",
                  "Without a shared definition, each vendor means something different. Four tests, each a fact about the operator, give your client a way to check what they are buying.",
                  extra=st),
              sec("The test sheet", "One page, <em>four tests.</em>",
                  "Print it, fill it in with the operator, and leave it with them. American open weight models only, on hardware the operator holds in the United States.", extra=sheet, cls="tint"),
              sec("Cite it", "A citation and a badge, <em>for your own proposals.</em>",
                  "Both link to the versioned definition, so a reader of your proposal can check the same four tests.", extra=kit + js),
              sec("Read next", "The definition, the tests applied, <em>and the partner programme.</em>",
                  "American Sovereign AI wins when operators hold the weights, the records and the decision.",
                  extra='<div class="cta" data-after><a class="btn dark" href="/american-sovereign-ai/definition/">The definition, version 1.0</a><a class="btn out" href="/american-sovereign-ai/critical-infrastructure-tests/">The tests applied to six designs</a><a class="btn out" href="/american-sovereign-ai/glossary/">The glossary</a><a class="btn out" href="https://codeatoms.ai/partners/">The partner programme</a><a class="btn out" href="/contact/?start=' + urllib.parse.quote("Consulting partner: a client deployment") + '">Talk to us about a client</a></div>', cls="tint"),
              goal, cta])))


FEAT_JS = """<script>(function(){var r=document.getElementById('platform');if(!r)return;var t=r.querySelector('.ftrack'),cs=[].slice.call(t.querySelectorAll('.card')),ch=[].slice.call(r.querySelectorAll('.chips a')),pv=r.querySelector('.prev'),nx=r.querySelector('.next');
function cur(){var x=t.scrollLeft,b=0,d=1e9;cs.forEach(function(c,i){var q=Math.abs(c.offsetLeft-cs[0].offsetLeft-x);if(q<d){d=q;b=i}});return b}
function to(i){i=Math.max(0,Math.min(cs.length-1,i));t.scrollTo({left:cs[i].offsetLeft-cs[0].offsetLeft,behavior:'smooth'})}
function mark(){var i=cur();ch.forEach(function(a,j){a.classList.toggle('on',j===i)});pv.disabled=t.scrollLeft<4;nx.disabled=t.scrollLeft+t.clientWidth>=t.scrollWidth-4}
ch.forEach(function(a,j){a.addEventListener('click',function(e){e.preventDefault();to(j)})});pv.addEventListener('click',function(){to(cur()-1)});nx.addEventListener('click',function(){to(cur()+1)});
t.addEventListener('scroll',function(){requestAnimationFrame(mark)},{passive:true});
var down=false,sx=0,sl=0,moved=false;t.addEventListener('pointerdown',function(e){if(e.pointerType!=='mouse')return;down=true;moved=false;sx=e.clientX;sl=t.scrollLeft});
window.addEventListener('pointermove',function(e){if(!down)return;var dx=e.clientX-sx;if(Math.abs(dx)>4){moved=true;t.classList.add('drag')}t.scrollLeft=sl-dx});
window.addEventListener('pointerup',function(){if(!down)return;down=false;if(moved){t.classList.remove('drag');to(cur())}});
t.addEventListener('click',function(e){if(moved){e.preventDefault();moved=false}},true);
var DWELL=3200,el=0,seen=false,still=matchMedia('(prefers-reduced-motion: reduce)').matches;
function touch(){el=0;paint()}function paint(){var i=cur();ch.forEach(function(a,j){a.style.setProperty('--p',j===i?Math.min(1,el/DWELL):0)})}
['wheel','touchstart','pointerdown','keydown'].forEach(function(ev){r.addEventListener(ev,touch,{passive:true})});
if('IntersectionObserver' in window)new IntersectionObserver(function(es){seen=es[0].isIntersecting},{threshold:.4}).observe(t);else seen=true;
var lt=0;function loop(ts){var dt=lt?Math.min(ts-lt,100):0;lt=ts;if(seen&&!document.hidden&&!down){el+=dt;if(el>=DWELL){el=0;var i=cur();to(i>=cs.length-1?0:i+1)}paint()}requestAnimationFrame(loop)}if(!still)requestAnimationFrame(loop);
mark()})();</script>"""

GLIDE_JS = """<script>(function(){function init(){if(matchMedia('(prefers-reduced-motion: reduce)').matches)return;
var els=[].slice.call(document.querySelectorAll('[data-glide],main>section.sec>.body,main>section.found,main>section.founder>.founder-in,main>section.film:not(.hero)>.inner,main>section.cards,main>.cards'));if(!els.length)return;
var S=els.map(function(e){e.style.willChange='transform,opacity';e.style.transformOrigin='50% 0';
 var tx=[].slice.call(e.querySelectorAll('h2')).map(function(t){var cs=getComputedStyle(t),lh=parseFloat(cs.lineHeight);if(isNaN(lh))lh=parseFloat(cs.fontSize)*1.15;return {el:t,lh:lh}});
 return {el:e,cur:-1,tgt:0,tx:tx}});
function ease(x){return 1-Math.pow(1-x,3)}
function paint(o){var p=o.cur,e=o.el;e.style.transform='translate3d(0,'+((1-p)*170).toFixed(1)+'px,0) scale('+(.95+.05*p).toFixed(4)+')';e.style.opacity=(.18+.82*p).toFixed(3);
 o.tx.forEach(function(t){t.el.style.lineHeight=(t.lh*(1+.3*(1-p))).toFixed(1)+'px'})}
function measure(){var vh=window.innerHeight;S.forEach(function(o){var top=o.el.parentElement.getBoundingClientRect().top;o.tgt=ease(Math.max(0,Math.min(1,(vh-top)/(vh*.9))));if(o.cur<0||document.hidden){o.cur=o.tgt;paint(o)}})}
var run=false;function loop(){var busy=false;S.forEach(function(o){var d=o.tgt-o.cur;if(Math.abs(d)>.0008){o.cur+=d*.11;busy=true;paint(o)}else if(d){o.cur=o.tgt;paint(o)}});if(busy)requestAnimationFrame(loop);else run=false}
function kick(){measure();if(!run&&!document.hidden){run=true;requestAnimationFrame(loop)}}
window.addEventListener('scroll',kick,{passive:true});window.addEventListener('resize',kick);measure()}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init()})();</script>"""


# ------------------------------------------------------------------ the four platforms of Hyper Anthologies (Umar, 17 Dec 2026): the same platforms on every Stack, each described in this Stack's own context
PLAT_SITE = {'stack': 'American Stack', 'label': 'The platform for American open weights', 'who': 'operator', 'place': 'the United States', 'models': 'American open weight models', 'd': {'pragma': 'Run American open weight models as governed agents, inside your perimeter', 'ontology': 'Give every American model the meaning and the rules of your operation', 'engram': 'Keep what your operation learns, and distill it into weights you own', 'noesis': 'Open the weights you hold, and see the concepts your model judges with'}}
PLAT = [  # (key, name, layer, path, what it is, how it works)
    ("pragma", "Hyper Pragma", "The Agentic Layer", "/hyper-pragma/",
     "Hyper Pragma turns the context of your operation into governed action. Agents run inside your boundary, on weights you hold, and a named person approves every action that matters.",
     ["Dedicated inference for the models you hold, on your own hardware.", "Agents read the ontology before they act, so no agent guesses what a record means.",
      "The model is a component. Swap it when a better one ships and keep the context, the memory and the configuration.",
      "Every workflow is graded against its own instructions after each run, and starts the next run with what it learned."]),
    ("ontology", "Hyper Ontology", "The Foundation Layer", "/hyper-ontology/",
     "Hyper Ontology carries what your operation means and how it moves: every object, field and link with a meaning an agent can read, and only the actions that are legal right now under the rules you set.", []),
    ("engram", "Hyper Engram", "The Memory Layer", "/hyper-engram/",
     "Hyper Engram keeps the decisions and the judgment created through the work, as memory that never leaves your boundary. When there is enough of it, that judgment is distilled into model weights you own.",
     ["Every draft, approval and correction is kept, with who decided and why.", "The memory stays inside your boundary. No training data is exported.",
      "When decisions are dense enough, they are distilled into a model that carries your own expertise.", "The distilled model belongs to you outright."]),
    ("noesis", "Hyper Noesis", "The Interpretability Layer", "/hyper-noesis/",
     "Hyper Noesis makes the intelligence you own inspectable. It opens the model, surfaces the concepts it judges with, and watches them for drift. It is possible only because the weights are yours.",
     ["Open the model Hyper Engram distills, and any open weight model you hold.", "See the concepts the model uses when it judges a case.",
      "Watch those concepts over time and be told when they drift.", "Correct what you find, and carry the intelligence forward."]),
]
PLAT_FIT = {  # how each platform serves each model we deploy; a deployment design, written from the model's own facts
    "pragma": {"nemotron-3-5-bolt-e2b": 'Bolt E2B is small and quick to answer, so Hyper Pragma puts it in front: it handles the short tool calls and routing at the site and passes the long work to a frontier model in the hall.',
               "amazon-ergo": "Ergo carries the long agentic work. With a context window of 1 million tokens it reads a whole operation's records in one pass, and Hyper Pragma routes each action it drafts to a named approver.",
               "inkling-2-small": "Inkling 2 Small reads text and images, so Hyper Pragma agents can work from drawings, photographs and scanned records as well as tables.",
               "inkling-2-mini": "Inkling 2 Mini runs on one machine, so Hyper Pragma places an agent at the site itself: a depot, a plant or a control room with no link out.",
               "glm-5-3": "GLM 5.3 is built for long engineering tasks, so Hyper Pragma gives it the work that runs for hours: reconciliations, code and plans with many steps.",
               "ternary-bonsai-2-5-27b": "Bonsai fits in 5.93 GB, so Hyper Pragma places an agent at the site itself: a depot, a plant or a control room with no link out."},
    "engram": {"nemotron-3-5-bolt-e2b": 'Every call Bolt E2B makes and every correction a person makes is kept. Its size makes it the natural model to distill that record into, so the site keeps a model that already knows its work.',
               "amazon-ergo": "Every draft Ergo writes and every correction a person makes is kept. That record is the teaching material for the model you will own.",
               "inkling-2-small": "Every draft Inkling 2 Small writes and every correction a person makes is kept, pictures included, tied to the object they show.",
               "inkling-2-mini": "The judgment gathered from larger models is distilled into a small model such as Inkling 2 Mini, so a site keeps its expertise on one machine.",
               "glm-5-3": "Every plan GLM 5.3 drafts and every correction a person makes is kept. That record is the teaching material for the model you will own.",
               "ternary-bonsai-2-5-27b": "The judgment gathered from larger models is distilled into a small model such as Bonsai, so a site keeps its expertise on one machine."},
    "noesis": {"nemotron-3-5-bolt-e2b": "At 5 billion parameters with open weights, Bolt E2B is small enough for Hyper Noesis to inspect layer by layer on the operator's own hardware.",
               "amazon-ergo": "Ergo's licence lets you run, fine tune and modify the weights, so Hyper Noesis can inspect the model you run and any model distilled from it.",
               "inkling-2-small": "Inkling 2 Small ships under Apache 2.0 with open weights, so nothing stands between Hyper Noesis and the model.",
               "inkling-2-mini": "Inkling 2 Mini ships under Apache 2.0 and is small enough to study closely, which makes it a good first model to open and understand.",
               "glm-5-3": "GLM 5.3 ships under its maker's own licence, so read it first. Hyper Noesis works on the weights you hold and on any model Hyper Engram distills.",
               "ternary-bonsai-2-5-27b": "Bonsai ships under Apache 2.0 and is small enough to study closely, which makes it a good first model to open and understand."},
}


def plat_block():
    """Home page: the platforms list, after Palantir's: a large name, one line in this Stack's context, a number, a hairline."""
    S = PLAT_SITE
    rows = "".join(f'<li><a href="{path}"><h3><span>Hyper</span> {e(name.split(" ", 1)[1])}</h3><p>{e(S["d"][key])}</p><i class="mono" aria-hidden="true">/0.{i}</i></a></li>'
                   for i, (key, name, _l, path, _w, _h) in enumerate(PLAT, 1))
    return (f'<section class="plat" id="platforms"><div class="plat-in" data-glide><p class="mono plat-k">Hyper Anthologies · {e(S["label"])}</p>'
            f'<ul role="list">{rows}</ul></div></section>')


PP_SITE = {'op': 'Pump station restart', 'objs': ['pump', 'power feed', 'main line', 'valve'], 'approver': 'shift engineer', 'placecap': 'The United States', 'mission': 'Helping American Sovereign AI win, in America and around the world.', 'sov': '/american-sovereign-ai/', 'sovl': 'What American Sovereign AI means', 'st': {'pragma': ('Agents on American open weights.', 'Governed by your rules, inside your perimeter, better after every run.'), 'engram': ("Your operation's judgment, kept.", 'Every decision stays inside your perimeter and becomes weights you own.'), 'noesis': ('A model you hold is a model you can read.', 'Open American open weights and see what your model judges with.')}}  # 17 Dec 2026 (Umar): richer product pages in the codeatoms.ai language, in this Stack's own context


def _pp_win(title, side, rows):
    """A drawn product window: an illustration of the design, built from rows (kind, a, b)."""
    out = []
    for r in rows:
        kind, a, b = (list(r) + ["", ""])[:3]
        if kind == "h":
            out.append(f'<p class="w-h">{e(a)}</p>')
        elif kind == "msg":
            out.append(f'<p class="w-msg">{e(a)}</p>')
        elif kind == "say":
            out.append(f'<p class="w-say">{e(a)}</p>')
        elif kind == "ok":
            out.append(f'<p class="w-ok"><i></i>{e(a)}<span>{e(b)}</span></p>')
        elif kind == "card":
            out.append(f'<div class="w-card"><b>{e(a)}</b><span>{e(b)}</span></div>')
        elif kind == "rule":
            out.append(f'<p class="w-rule">{e(a)}</p>')
        elif kind == "kv":
            out.append(f'<p class="w-kv"><span>{e(a)}</span><b>{e(b)}</b></p>')
        elif kind == "bar":
            out.append(f'<div class="w-bar"><span>{e(a)}</span><u><i style="width:{int(b)}%"></i></u></div>')
        elif kind == "spark":
            out.append('<svg class="w-spark" viewBox="0 0 300 70" preserveAspectRatio="none" aria-hidden="true"><polyline fill="none" stroke="currentColor" stroke-width="2" points="0,40 30,38 60,41 90,37 120,39 150,36 180,38 210,30 240,22 270,16 300,12"/></svg>')
    sd = "".join(f'<li class="{"on" if i == 0 else ""}">{e(x)}</li>' for i, x in enumerate(side))
    return (f'<div class="pp-win" aria-hidden="true"><div class="w-bar-top"><i></i><i></i><i></i><span class="mono">{e(title)}</span></div>'
            f'<div class="w-body"><ul class="w-side">{sd}</ul><div class="w-main">{"".join(out)}</div></div></div>')


def _pp_steps(items):
    return '<ol class="pp-steps">' + "".join(f'<li><b>{"ABCD"[i]}</b><p>{e(t)}</p></li>' for i, t in enumerate(items)) + "</ol>"


def platform_pages(cta, goal):
    """Hyper Pragma, Hyper Engram and Hyper Noesis: a dark hero with the wordmark, a two tone statement, a product window with lettered steps,
    the model stack, four numbered features, this Stack's mission, and the four platforms. Hyper Ontology keeps its own page."""
    S, P = PLAT_SITE, PP_SITE
    fr = next((m for m in DEPLOY if m["tier"] == "Frontier"), DEPLOY[0]); lo = next((m for m in DEPLOY if m["tier"] == "Local"), DEPLOY[-1])
    F, L, op, objs, appr, who, place = fr["name"], lo["name"], P["op"], P["objs"], P["approver"], S["who"], S["place"]
    D = {
     "pragma": dict(short="Pragma", how_h="Agents that run the operation, and learn from every run.",
        how_l=f"Hyper Pragma puts {F} to work as agents that read your ontology, take governed actions and get better after every run.",
        win=("Pragma", ["New chat", "Chats", "Projects", "Tasks"], [("msg", f"Run the {op.lower()} check and draft what is needed."), ("say", "I will read the ontology first, then pull the open records."),
             ("ok", "search the ontology", f"{objs[0]}, {objs[1]}"), ("ok", f"read {objs[2]} records", "inside your boundary"), ("card", "Draft ready for approval", f"Routed to the {appr}"), ("kv", "Model", f"{F} · on your hardware")]),
        steps=["Before it acts, the agent reads the ontology: what each object means, and which actions it may take.", "It checks what already exists, so it never does the same work twice.",
               f"It drafts through the ontology's own actions, cites the records, and leaves the decision to the {appr}."],
        feats=[("Built on your ontology", ["An agent never guesses what a record means. It reads the ontology first: every object, every link and the actions your operation allows.", "The rules travel with the agent. Every agent carries the same rules, enforced on every run."],
                ("Ontology", ["Objects", "Rules"], [("h", f"{op} ontology")] + [("card", o, "An object every agent reads before it acts") for o in objs[:3]] + [("rule", "Never close a record. Only propose it."), ("rule", "Never act twice on one case. Check first.")])),
               ("The right model for each job", [f"{F} takes the long reasoning in the data centre. {L} runs on one machine at the site.", "Hyper Pragma routes each job to the model that fits it. Swap a model and the context, the memory and the rules stay."],
                ("Routing", ["Models", "Routes"], [("h", "Which model does what"), ("kv", "Long reasoning", F), ("kv", "At the site, no link out", L), ("kv", "Approval", appr.capitalize()), ("rule", "Swap the model. Keep the context.")])),
               ("A fleet on a schedule", ["Each agent has one job: watch, triage, gather evidence, maintain, audit.", "They run on their own schedule, inside your walls, and every agent carries the same hard rules."],
                ("Scheduled", ["Tasks", "Runs"], [("h", "Scheduled tasks"), ("kv", "intake", "every 30 minutes"), ("kv", "triage", "twice an hour"), ("kv", "evidence", "hourly"), ("kv", "maintainer", "hourly"), ("kv", "audit", "weekly")])),
               ("Better after every run", ["After each run a judge grades the work against the workflow's own instructions, with a reason.", "The workflow writes a lesson from the grade and starts its next run with its best lessons. A person can stop any lesson."],
                ("Memory", ["Runs", "Lessons"], [("h", "Self improving memory"), ("kv", "Latest run", "Strong"), ("bar", "Score", 92), ("rule", "Lesson: end every run with one line of counts."), ("rule", "Lesson: look for an existing record before creating one.")]))]),
     "engram": dict(short="Engram", how_h="Every decision kept. Then turned into a model you own.",
        how_l="Hyper Engram records what your people and agents decide, keeps it inside your boundary, and distills it into weights that belong to you.",
        win=("Engram", ["Decisions", "Corrections", "Lessons", "Distillation"], [("h", "Decision record"), ("card", f"{op}: draft approved", f"{appr.capitalize()} · reason recorded"), ("card", f"{op}: draft changed", "The correction is kept as a lesson"),
             ("kv", "Kept inside", P["placecap"]), ("bar", "Decisions toward distillation", 64), ("kv", "Teacher", F), ("kv", "Distilled into", L)]),
        steps=["Every draft, approval, change and rejection is kept, with who decided and why.", "The record never leaves your boundary, and no training data is exported.",
               "When there are enough decisions, they are distilled into a model that carries your own expertise."],
        feats=[("Every decision, on the record", ["Agents draft and people decide. Both sides of that exchange are kept.", f"A correction by the {appr} is worth more than a thousand documents, so it is never lost."],
                ("Decisions", ["All", "Changed"], [("h", "This week"), ("card", "Approved as drafted", "Kept with the approver's name"), ("card", "Changed before approval", "Kept with the reason"), ("card", "Rejected", "Kept, and never drafted that way again")])),
               ("Inside your boundary", ["Memory builds up in your own environment, on storage you hold.", f"Nothing learned from your operation leaves {place}."],
                ("Boundary", ["Store", "Access"], [("h", "Where the memory lives"), ("kv", "Memory store", "Your own servers"), ("kv", "Country", P["placecap"]), ("kv", "Exported training data", "None"), ("kv", "Held by", f"The {who}")])),
               ("From a frontier model to one you own", [f"{F} does the work first, and every correction is kept.", f"That judgment is distilled into a small model such as {L}, which runs on one machine."],
                ("Distillation", ["Teacher", "Student"], [("h", "Distillation"), ("kv", "Teacher", F), ("bar", "Decision density", 64), ("kv", "Student", L), ("rule", "The student belongs to you.")])),
               ("Yours outright", ["The decision archive and the distilled model are yours.", "They stay when a contract ends, and they move with you to the next model."],
                ("Holdings", ["Assets"], [("h", "What you hold"), ("ok", "The decision archive", ""), ("ok", "The lessons", ""), ("ok", "The distilled weights", ""), ("ok", "The right to inspect them", "")]))]),
     "noesis": dict(short="Noesis", how_h="Open the model. See what it judges with.",
        how_l="Hyper Noesis opens the weights you hold, surfaces the concepts the model uses, and watches them for drift.",
        win=("Noesis", ["Models", "Concepts", "Drift", "Corrections"], [("h", "Concepts in use"), ("bar", f"{objs[0]} overdue", 82), ("bar", f"{objs[3]} missing", 67), ("bar", "approval outstanding", 41),
             ("kv", "Model", f"{L} · weights you hold"), ("card", "Drift watch", "No concept moved this week")]),
        steps=["It opens a model you hold: the one Hyper Engram distilled, or an open weight model you run.", "It surfaces the concepts the model uses when it judges a case.",
               "It watches those concepts over time and tells you when one drifts."],
        feats=[("Only possible on weights you hold", ["A model behind someone else's service cannot be opened.", f"{L} ships with open weights, so the model can be read as well as run."],
                ("Models", ["Held", "Inspect"], [("h", "Models you can open"), ("kv", L, "Open weights, held by you"), ("kv", F, "Open weights, held by you"), ("kv", "Your distilled model", "Yours outright"), ("rule", "A model you hold is a model you can study.")])),
               ("Concepts, in plain words", ["Each concept is named in the words of your own operation.", "Your engineers see which concepts fired on a case, and how strongly."],
                ("Concepts", ["Case", "All"], [("h", "On this case"), ("bar", f"{objs[0]} overdue", 82), ("bar", f"{objs[1]} worn", 58), ("bar", f"{objs[3]} missing", 67), ("bar", "approval outstanding", 41)])),
               ("Drift, caught early", ["A concept that shifts is a model that is changing its mind.", "Hyper Noesis flags the shift before it reaches a decision."],
                ("Drift", ["Watch", "Alerts"], [("h", f"{objs[0]} overdue · twelve weeks"), ("spark", "", ""), ("kv", "Status", "Rising, flagged"), ("kv", "Sent to", appr.capitalize())])),
               ("Correct it and carry it forward", ["What you find goes back to Hyper Engram as a correction.", "The next distilled model carries the fix."],
                ("Corrections", ["Open", "Closed"], [("h", "Corrections"), ("ok", "Concept reviewed", ""), ("ok", "Correction recorded in Hyper Engram", ""), ("ok", "Carried into the next model", "")]))]),
    }
    for key, name, layer, path, what, how in PLAT:
        if key == "ontology":
            continue
        d = D[key]; a, b = P["st"][key]; start = urllib.parse.quote(name + ": ")
        idx = "".join(f'<li><a href="#{h}">{e(t)}</a></li>' for h, t in [("how", "How it works"), ("models", "The model stack"), ("f1", d["feats"][0][0]), ("mission", "The mission")])
        heroh = (f'<section class="pp-hero"><div class="pp-stage">{_pp_win(*d["win"])}</div><div class="pp-foot"><div><p class="mono">{e(S["stack"])} · Hyper Anthologies · {e(layer)}</p>'
                 f'<h1 class="pp-wm"><span>Hyper</span> {e(d["short"])}.</h1><p class="pp-d">{e(S["d"][key])}.</p></div><ul class="pp-idx mono">{idx}<li><a href="/contact/?start={start}">Request a deployment →</a></li></ul></div></section>')
        state = (f'<section class="pp-state"><div class="pp-top mono"><span>Hyper <i>{{</i> {e(d["short"])} <i>}}</i></span><a href="/contact/?start={start}">Request a deployment</a></div>'
                 f'<h2 data-glide><span>{e(a)}</span> <span class="m">{e(b)}</span></h2><p class="mono pp-sf">{e(what)}</p></section>')
        howh = (f'<section class="pp-blk" id="how"><div class="pp-in" data-glide><p class="pp-eye">How it works</p><div class="pp-two"><h2>{e(d["how_h"])}</h2><p class="pp-lede">{e(d["how_l"])}</p></div>'
                f'<div class="pp-demo">{_pp_win(*d["win"])}{_pp_steps(d["steps"])}</div><p class="mono pp-cap">Illustrative screen. Operation shown: {e(op.lower())}.</p></div></section>')
        rows = "".join(f'<li><div><p class="mono">{e(m["tier"])} model</p><h3><a href="/deploy/{m["slug"]}/">{e(m["name"])}</a></h3><p class="pp-hw">{e(m["hw_short"])}</p></div><p>{e(PLAT_FIT[key][m["slug"]])}</p></li>'
                       for m in DEPLOY if m["slug"] in PLAT_FIT[key])
        models = (f'<section class="pp-blk pp-models" id="models"><div class="pp-in" data-glide><p class="pp-eye">The model stack</p><div class="pp-two"><h2>How {e(S["models"])} fit {e(name)}.</h2>'
                  f'<p class="pp-lede">Each model we deploy is served differently, because each one is different. This is the deployment design for the models on {e(S["stack"])} today.</p></div><ul class="pp-mrows">{rows}</ul>'
                  '<p class="mono pp-cap"><a href="/deploy/">Every model we deploy</a></p></div></section>')
        feats = "".join(f'<section class="pp-blk pp-f{" alt" if i % 2 == 0 else ""}" id="f{i}"><div class="pp-in" data-glide><div class="pp-fgrid"><div><p class="mono pp-num">/0.{i}</p><h3>{e(t)}</h3>{_pp_steps(st)}</div>{_pp_win(*w)}</div></div></section>'
                        for i, (t, st, w) in enumerate(d["feats"], 1))
        mission = (f'<section class="pp-mission" id="mission"><div class="pp-in" data-glide><p class="mono">The mission</p><h2>{e(P["mission"])}</h2>'
                   f'<p>{e(name)} is one of the four platforms {e(S["stack"])} deploys toward it, on hardware the {e(who)} holds in {e(place)}.</p>'
                   f'<div class="cta"><a class="btn white" href="/contact/?start={start}">Request a deployment</a><a class="btn line" href="{P["sov"]}">{e(P["sovl"])}</a></div></div></section>')
        title, desc = TITLES[path] if path in TITLES else ("", "")
        write(path, {"pragma": f'Hyper Pragma: Governed AI Agents on Open Weights | {S["stack"]}', "engram": f'Hyper Engram: The AI Memory You Own | {S["stack"]}',
                     "noesis": f'Hyper Noesis: Inspect the AI Model You Hold | {S["stack"]}'}[key],
              S["d"][key] + f'. {name}: {layer.lower()} of Hyper Anthologies.',
              ("", "\n\n".join([heroh, state, howh, models, feats, mission, plat_block(), goal, cta]) + GLIDE_JS), cls="sub pp")


# ------------------------------------------------------------------ goal two (Umar, 17 Dec 2026): the deployment platform. One dict per model; every fact read on the maker's page and linked.
DEPLOY_DAY = "17 December 2026"
DEPLOY_SITE = {'stack': 'American Stack', 'who': 'operator', 'place': 'the United States', 'approver': 'person at the operator', 'hub_title': 'Deploy American Open Weight Models | American Stack', 'hub_desc': 'American Stack deploys American open weight models on hardware an operator holds: the model, where it runs, the stack above it and what it costs.', 'h1': 'We deploy American open weight models inside your perimeter.', 'lead': 'American Stack deploys frontier and local American open weight models on hardware an operator holds, with the ontology, the agents, the memory and the inspection above them. Every model here is made in the United States.', 'rule': 'Every model on this page is made in the United States. Federal, defence and critical infrastructure deployments use United States origin open weights only.', 'page_tail': 'on Your Own Hardware', 'req': 'Request this deployment'}
DEPLOY = [
    {'slug': 'amazon-ergo', 'name': 'Amazon Ergo', 'maker': 'Amazon Frontier Model Research', 'origin': 'United States', 'tier': 'Frontier', 'released': '1 December 2026', 'what': 'Amazon Ergo is a frontier open weight model for software engineering and agentic work, released by Amazon Frontier Model Research on 1 December 2026.', 'size': '1.1 trillion parameters in total, 55 billion active for each token, and a context window of 1 million tokens.', 'licence': "Amazon Ergo Open Weights License. It is free of charge to run, fine tune, modify, redistribute and build into commercial products, under the maker's acceptable use policy.", 'hardware': 'The MXFP4 checkpoint is a 626 GB download, so Ergo runs on a server node with several data centre GPUs. The maker supports SGLang and vLLM on your own hardware, and points to the BF16 checkpoint, a 2.22 TB download, for fine tuning with Hugging Face Transformers.', 'read': '22 December 2026', 'hw_short': 'A server node with several data centre GPUs', 'src': 'https://huggingface.co/Amazon-FMR/Ergo', 'src_label': "Amazon's model card", 'cost': [("The weights are free of charge under the maker's licence.", 'https://huggingface.co/Amazon-FMR/Ergo', 'The licence'), ("The maker's own hosted price is $1 for a million input tokens and $3 for a million output tokens. On your own hardware you pay for servers and power in place of tokens.", 'https://www.aboutamazon.com/amazon-ergo', "Amazon's announcement")], 'local': 'Ergo is a data centre model. For a laptop, a desktop or a small site server, a small model from the local track runs beside it on the same ontology.', 'kindi': ''},
    {'slug': 'inkling-2-small', 'name': 'Inkling 2 Small', 'maker': 'Thinking Machines Lab', 'origin': 'United States', 'tier': 'Frontier', 'released': '5 November 2026', 'what': 'Inkling 2 Small is a general purpose open weight model from Thinking Machines Lab, released on 5 November 2026. It takes text and images and writes text.', 'size': '594 billion parameters in total, 17 billion active for each token, and a context window of up to 1 million tokens.', 'licence': 'Apache 2.0.', 'hardware': "The maker's model card asks for at least 500 GB of GPU memory in total for the main checkpoint, and gives two examples: two NVIDIA B300 GPUs or four NVIDIA H200 GPUs. It runs on SGLang or vLLM.", 'hw_short': 'Two NVIDIA B300 or four NVIDIA H200 GPUs', 'src': 'https://thinkingmachines.ai/model-card/inkling-2-small/', 'src_label': "The maker's model card", 'cost': [('The weights are free of charge under Apache 2.0.', 'https://huggingface.co/thinkingmachines/Inkling-2-Small', 'The weights')], 'local': 'Inkling 2 Small is a data centre model. Its smaller sibling, Inkling 2 Mini, runs on a single desktop computer on the same ontology.', 'kindi': ''},
    {'slug': 'inkling-2-mini', 'name': 'Inkling 2 Mini', 'maker': 'Thinking Machines Lab', 'origin': 'United States', 'tier': 'Local', 'released': '20 November 2026', 'what': 'Inkling 2 Mini is a small open weight model from Thinking Machines Lab, released on 20 November 2026 and built to run on local hardware. It takes text and images and writes text.', 'size': '26.4 billion parameters in a single checkpoint of about 20 GB, and a context window of up to 1 million tokens.', 'licence': 'Apache 2.0.', 'hardware': "The maker's model card supports one NVIDIA DGX Spark, or an Apple silicon computer with 32 GB of memory or more. Other GPUs with 32 GB of memory or more are possible. It runs on Ollama, llama.cpp, SGLang or vLLM.", 'hw_short': 'One NVIDIA DGX Spark, or a Mac with 32 GB of memory', 'src': 'https://thinkingmachines.ai/model-card/inkling-2-mini/', 'src_label': "The maker's model card", 'cost': [('The weights are free of charge under Apache 2.0.', 'https://huggingface.co/thinkingmachines/Inkling-2-Mini', 'The weights'), ('NVIDIA sells the DGX Spark on its own marketplace, where its current price is shown.', 'https://marketplace.nvidia.com/en-us/enterprise/personal-ai-supercomputers/', "NVIDIA's marketplace")], 'local': 'Inkling 2 Mini is the local track: one desktop computer, no cloud, no network path out.', 'kindi': 'Kindi 1.0 lists Inkling 2 Mini among the models it runs on Intel Arc and AMD graphics cards.'},
    {'slug': 'nemotron-3-5-bolt-e2b', 'name': 'Nemotron 3.5 Bolt E2B', 'maker': 'NVIDIA', 'origin': 'United States, from a base model made in the United States', 'tier': 'Local', 'released': '4 December 2026', 'added': '20 December 2026', 'what': "Nemotron 3.5 Bolt E2B is a small open weight model from NVIDIA, released on Hugging Face on 4 December 2026. NVIDIA post trained it from Google's Gemma 4 E2B for fast local assistants, tool use and embedded interfaces.", 'size': '5 billion parameters, 2 billion of them effective, with up to 64,000 tokens in and 64,000 tokens out. It reads text and writes text.', 'licence': "OpenMDW License Agreement, version 1.1, ready for commercial use, the maker's card says. The Gemma 4 base model it builds on is under Apache 2.0.", 'hardware': "The maker's quick start serves it on a single H100 with vLLM. NVIDIA also publishes a Q4_K_M quantized version for smaller devices.", 'read': '24 December 2026', 'hw_short': 'A single data centre GPU, or a small device with the quantized version', 'src': 'https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16', 'src_label': "NVIDIA's model card", 'cost': [('The weights are free of charge under the OpenMDW licence.', 'https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16', 'The weights'), ('NVIDIA describes the H100 on its own page; ask your hardware vendor for its current price.', 'https://www.nvidia.com/en-us/data-center/h100/', "NVIDIA's H100 page")], 'local': 'Bolt E2B is the local track: one GPU or one small device at the site, no cloud, no network path out.', 'kindi': ''},
]
KINDI = ("Kindi is an inference engine by Amir Husain for running open models on low cost graphics cards and on the CPU, with no data sent to the cloud. "
         "Its own page says it is free for personal and non commercial use under AGPL 3.0, and that a company needs a commercial licence, from $50 a year for each system.")
KINDI_URL = "https://amirhusain.com/software/kindi/"


def deploy_pages(cta, goal):
    """Goal two: /deploy/ hub, one page per model in a fixed format, and the release record."""
    S = DEPLOY_SITE
    who, place = S["who"], S["place"]
    envs = ('<div class="faq" data-after><h3>On premises</h3><p>In your own server room, on servers you own.</p>'
            '<h3>Air gapped</h3><p>No network path out. Updates are carried in and checked by you.</p>'
            f'<h3>In country data centre</h3><p>A hall in {e(place)}, under a contract in your own name.</p></div>')

    def layers(n):
        return ('<div class="faq" data-after>'
                f'<h3>Hyper Ontology for {e(n)}</h3><p>Before {e(n)} reads a single record, Hyper Ontology gives it the meaning of your operation: every object, field and link, and the actions that are legal right now under the rules you set.</p>'
                f'<h3>Hyper Pragma on {e(n)}</h3><p>Hyper Pragma runs {e(n)} as the reasoning model behind governed agents, inside your boundary, on weights you hold. The model is a component: when a better one ships it goes in underneath, and your context, memory and configuration stay.</p>'
                f'<h3>Hyper Engram with {e(n)}</h3><p>Hyper Engram keeps every decision and correction made while {e(n)} works, as memory that stays inside your boundary. When there is enough of it, that judgment is distilled into weights you own.</p>'
                f'<h3>Hyper Noesis and {e(n)}</h3><p>Because you hold the weights, Hyper Noesis can open them. It surfaces the concepts the model judges with and watches them for drift.</p></div>'
                '<div class="cta" data-after><a class="btn out" href="/hyper-ontology/">Hyper Ontology</a><a class="btn out" href="/hyper-pragma/">Hyper Pragma</a><a class="btn out" href="/hyper-engram/">Hyper Engram</a><a class="btn out" href="/hyper-noesis/">Hyper Noesis</a><a class="btn out" href="/stack/">The whole stack</a></div>')

    def steps(n):
        rows = [("Weeks 1 to 2", "Simulate", "We model one operation in Hyper Praxis and agree the measure with you before anything is installed."),
                ("Weeks 2 to 4", "Install", f"We load {n} on hardware you hold and prove that no call leaves your boundary."),
                ("Weeks 3 to 6", "Write the ontology", "Our engineers sit with yours and write the operation down in Hyper Ontology."),
                ("Weeks 6 to 12", "Run the agents", f"Hyper Pragma agents draft on {n}. A named {S['approver']} approves every action that matters."),
                ("Day 90", "Measure and hand over", "The operation is measured against its own baseline, and you hold everything that was built.")]
        return '<ol class="steps" data-after>' + "".join(f'<li><p class="mono">{e(w)}</p><h3>{e(t)}</h3><p>{e(d)}</p></li>' for w, t, d in rows) + "</ol>"

    for m in DEPLOY:
        n = m["name"]
        start = urllib.parse.quote("Deploy: " + n)
        facts = ('<div class="faq" data-after>'
                 f'<h3>Maker and origin</h3><p>{e(m["maker"])}. Origin: {e(m["origin"])}.</p>'
                 f'<h3>Size</h3><p>{e(m["size"])}</p>'
                 f'<h3>Licence</h3><p>{e(m["licence"])}</p>'
                 f'<p class="mono">Read on {m.get("read", DEPLOY_DAY)}: <a href="{e(m["src"])}">{e(m["src_label"])}</a></p></div>')
        cost = ('<div class="faq" data-after>' + "".join(f'<p>{e(t)} <a href="{e(u)}">{e(l)}</a></p>' for t, u, l in m["cost"])
                + '<p>Servers are quoted by your hardware vendor against the hardware above. Our fee is quoted for each deployment, for one operation at a time.</p></div>')
        local = f'<div class="faq" data-after><p>{e(m["local"])}</p>' + (f'<h3>Kindi</h3><p>{e(m["kindi"])} {e(KINDI)} <a href="{KINDI_URL}">Kindi</a></p>' if m["kindi"] else "") + "</div>"
        holds = ('<div class="faq" data-after>' + "".join(f"<p>{e(x)}.</p>" for x in [
            f"The weights of {n}, on your own hardware", "The ontology of the operation, as code in your own repository",
            "The agents, their rules and the record of every action", "The memory, and any weights distilled from it",
            "The means to inspect and correct what the model has learned"]) + "</div>"
            f'<div class="cta" data-after><a class="btn dark" href="/contact/?start={start}" onclick="try{{if(window.gtag)gtag(\'event\',\'deploy_request\',{{model:\'{m["slug"]}\'}})}}catch(x){{}}">{e(S["req"])}</a><a class="btn out" href="/deploy/">Every model we deploy</a></div>')
        write(f'/deploy/{m["slug"]}/', f'Deploy {n} {S["page_tail"]} | {S["stack"]}',
              f'How {S["stack"]} deploys {n} on hardware you hold in {place}: the hardware, the environments, the stack above it, the steps and the cost.'[:158],
              ("", "\n\n".join([
                  hero(f'Deploy · {m["tier"]} model', f"{n}, deployed inside your walls.", m["what"], cta=False),
                  sec("The model", f"What {e(n)} is, <em>from its maker.</em>", "Every fact below is read from the maker's own page and linked.", extra=facts),
                  sec("Hardware", "What it <em>runs on.</em>", e(m["hardware"]), cls="tint"),
                  sec("Environments", "Where we <em>deploy it.</em>", f"Three environments, all of them yours. The {e(who)} chooses, and the weights never leave it.", extra=envs),
                  sec("The deployment design", f"The stack above <em>{e(n)}.</em>", f"A model alone runs nothing. This is how the four layers of Hyper Anthologies sit on {e(n)} inside your {e(who)}.", extra=layers(n), cls="tint"),
                  sec("Steps and timeline", "Ninety days, <em>one operation.</em>", "We deploy as a managed engagement. Our engineers work inside your environment with yours.", extra=steps(n)),
                  sec("Indicative cost", "What you pay for, <em>in public figures.</em>", "Open weights change the bill: you pay for hardware, power and the work, with no token meter on your own servers.", extra=cost, cls="tint"),
                  sec("Run it locally", "The same stack, <em>on one machine.</em>", "Local AI runs with no cloud and no network path out.", extra=local),
                  sec("What you hold", "On the last day, <em>it is all yours.</em>", f"Nothing built from your operation belongs to a vendor.", extra=holds, cls="tint"),
                  goal, cta])), active="deploy")

    rows = "".join(f'<tr><td><b><a href="/deploy/{m["slug"]}/">{e(m["name"])}</a></b></td><td>{e(m["maker"])}</td><td>{e(m["origin"])}</td><td>{e(m["tier"])}</td><td>{e(m["hw_short"])}</td><td class="mono">{e(m["released"])}</td></tr>' for m in DEPLOY)
    table = ('<section class="wide"><div class="reg" data-after><table><thead><tr><th>Model</th><th>Maker</th><th>Origin</th><th>Track</th><th>Runs on</th><th>Released</th></tr></thead><tbody>'
             + rows + f'</tbody></table><p class="mono">{e(S["rule"])} Facts read on {DEPLOY_DAY}. <a href="/deploy/releases/">The release record</a></p></div></section>')
    stack4 = ('<div class="faq" data-after><h3>Hyper Ontology</h3><p>The foundation: what your operation means and which actions are legal right now.</p>'
              '<h3>Hyper Pragma</h3><p>The agents: governed action on weights you hold, with the model as a component you can swap.</p>'
              '<h3>Hyper Engram</h3><p>The memory: decisions kept inside your boundary and distilled into weights you own.</p>'
              '<h3>Hyper Noesis</h3><p>The inspection: the concepts your model judges with, opened and watched for drift.</p>'
              '<h3>Hyper Praxis</h3><p>The simulation: the operation is modelled and measured before anything is installed.</p></div>'
              '<div class="cta" data-after><a class="btn out" href="/hyper-ontology/">Hyper Ontology</a><a class="btn out" href="/hyper-pragma/">Hyper Pragma</a><a class="btn out" href="/hyper-engram/">Hyper Engram</a><a class="btn out" href="/hyper-noesis/">Hyper Noesis</a><a class="btn out" href="/stack/">The whole stack</a></div>')
    localsec = f'<div class="faq" data-after><h3>Small models</h3><p>The local track above runs on a laptop, a desktop or one GPU.</p><h3>Kindi</h3><p>{e(KINDI)} <a href="{KINDI_URL}">Kindi</a></p></div>'
    items = ld({"@context": "https://schema.org", "@type": "ItemList", "name": f"Open weight models deployed by {S['stack']}",
                "itemListElement": [{"@type": "ListItem", "position": i, "name": m["name"], "url": f'{ORIGIN}/deploy/{m["slug"]}/'} for i, m in enumerate(DEPLOY, 1)]})
    write("/deploy/", S["hub_title"], S["hub_desc"],
          ("", "\n\n".join([
              hero("Deploy", S["h1"], S["lead"], cta=False),
              sec("Models we deploy", "Pick the model. <em>We deploy it where you are.</em>", "Each model has its own page: the hardware, the environments, the stack above it, the steps and the cost."),
              table,
              sec("The stack above the model", "Swap the model. <em>Keep the context.</em>", "Hyper Anthologies is a sovereign stack. The model is the part that changes; the meaning, the memory and the record stay with you.", extra=stack4, cls="tint"),
              sec("Where it runs", "Three environments, <em>all of them yours.</em>", "", extra=envs),
              sec("Local AI", "Frontier models in the hall. <em>Small models on one machine.</em>", "Not every decision needs a data centre. A small open weight model on local hardware reads the same ontology.", extra=localsec, cls="tint"),
              sec("How we work", "A managed deployment, <em>inside your environment.</em>", "Our engineers work beside yours for ninety days on one operation. At the end you hold the weights, the ontology, the agents, the memory and the means to inspect them.",
                  extra='<div class="cta" data-after><a class="btn dark" href="/contact/?start=' + urllib.parse.quote("Deploy: help us choose a model") + '">Request a deployment</a><a class="btn out" href="/deploy/releases/">The release record</a></div>'),
              goal, cta])), active="deploy", head=items)

    rrows = "".join(f'<tr><td class="mono">{m.get("added", DEPLOY_DAY)}</td><td><b><a href="/deploy/{m["slug"]}/">{e(m["name"])}</a></b></td><td>{e(m["maker"])}</td><td class="mono">{e(m["released"])}</td><td><a href="{e(m["src"])}">{e(m["src_label"])}</a></td></tr>' for m in DEPLOY)
    write("/deploy/releases/", f'Model Release Record | {S["stack"]}',
          f'The dated record of open weight models {S["stack"]} deploys: when each was added, who makes it, when it was released and where its facts were read.'[:158],
          ("", "\n\n".join([
              hero("Deploy · Release record", "Every model, dated.", f"When a new open weight model ships, {S['stack']} reads the maker's page, works out how to deploy it, and adds it here.", cta=False),
              '<section class="wide"><div class="reg" data-after><table><thead><tr><th>Added</th><th>Model</th><th>Maker</th><th>Maker\'s release</th><th>Source</th></tr></thead><tbody>'
              + rrows + '</tbody></table><p class="mono">A model is added once its maker has published the weights and a model card.</p></div></section>',
              sec("Deploy one", "Each model has <em>a deployment page.</em>", "", extra='<div class="cta" data-after><a class="btn dark" href="/deploy/">Every model we deploy</a></div>', cls="tint"),
              goal, cta])), active="deploy")


NEWS = [  # move 17, 14 Dec 2026: newest first; each entry read on its primary source and one other outlet the day it was added
    ("2026-12-11", "NSPM-19: Strengthening American Cybersecurity in the Era of Super Intelligence", "The White House",
     "Federal civilian agencies get 30 days to inventory every internet facing IT and OT system, 90 days to assess the risk to each one, and 12 months to remove or replace outdated systems, using AI for the work where authorized.",
     "An operator that controls physical equipment needs AI it holds itself to read its own OT inventory: the inventory, the risk record and the model stay inside its perimeter.",
     "https://www.whitehouse.gov/presidential-actions/2026/12/national-security-presidential-memorandum-nspm-19/",
     "https://www.nextgov.com/cybersecurity/2026/12/trump-gives-civilian-agencies-90-days-assess-cyber-risks-internet-facing-systems/417749/"),
    ("2026-04-10", "American AI Exports Program: call for proposals for pre set consortia", "International Trade Administration, Department of Commerce",
     "Invites full stack American AI export packages and sets an ownership rule for packages that carry open weight models, including that no model may come from an entity based in a country of concern.",
     "An ally can hold the whole American stack, weights included, and run it on hardware it owns: the same test an American operator applies at home.",
     "https://www.federalregister.gov/documents/2026/04/10/2026-06952/american-ai-exports-program-call-for-proposals-for-pre-set-consortia",
     "https://www.whitehouse.gov/presidential-actions/2025/07/promoting-the-export-of-the-american-ai-technology-stack/"),
]


def news(cta, goal):
    """Move 17 (14 Dec 2026): a dated log of events that bear on American sovereign AI, newest first."""
    url = ORIGIN + "/american-sovereign-ai/news/"
    items = "".join(
        f'<article data-after><p class="mono">{e(nice_date(d))} · {e(o)}</p><h3><a href="{e(u)}">{e(t)}</a></h3>'
        f'<p>{e(what)}</p><p><strong>For an operator:</strong> {e(mean)}</p>'
        f'<p class="mono"><a href="{e(u)}">Primary source</a> · <a href="{e(c)}">Also reported</a>' + (' · <a href="/american-sovereign-ai/nspm-19/">The operator plan by deadline</a>' if 'NSPM-19' in t else '') + '</p></article>'
        for d, t, o, what, mean, u, c in NEWS)
    body = ('<section class="wide"><div class="faq">' + items +
            '<p class="mono">Each entry was read on its primary source and one other outlet the day it was added. '
            'An entry is added only when a primary source names AI, open weight models or critical infrastructure.</p></div></section>')
    art = ld({"@context": "https://schema.org", "@type": "ItemList", "name": "American Sovereign AI News: A Dated Log", "url": url,
              "dateModified": NEWS[0][0],
              "itemListElement": [{"@type": "ListItem", "position": i, "item": {"@type": "NewsArticle", "headline": t, "datePublished": d,
                                   "url": u, "author": {"@type": "Organization", "name": o}}}
                                  for i, (d, t, o, what, mean, u, c) in enumerate(NEWS, 1)]})
    write("/american-sovereign-ai/news/", "American Sovereign AI News: A Dated Log | American Stack",
          "A dated log of federal and industry events that bear on American sovereign AI, newest first, each with its primary source and what it means for an operator.",
          ("", "\n\n".join([
              hero("The news log", "American sovereign AI, as it happens.",
                   "Each entry is one dated event, its primary source, and one line on what it means for an operator that holds its own American models.", cta=False),
              body,
              sec("Read next", "The definition. <em>The policy behind it.</em>",
                  "The definition sets four tests an operator can check. The timeline lists every federal document on open weight models.",
                  extra='<div class="cta" data-after><a class="btn dark" href="/american-sovereign-ai/">What American Sovereign AI means</a><a class="btn out" href="/american-sovereign-ai/definition/">The definition, version 1.0</a><a class="btn out" href="/american-open-weight-policy-timeline/">Federal policy, dated</a></div>', cls="tint"),
              goal, cta])), head=art)


NSPM_URL = "https://www.whitehouse.gov/presidential-actions/2026/12/national-security-presidential-memorandum-nspm-19/"
NSPM_ALSO = "https://www.nextgov.com/cybersecurity/2026/12/trump-gives-civilian-agencies-90-days-assess-cyber-risks-internet-facing-systems/417749/"
NSPM = [  # move 20 (15 Dec 2026): section 2(a) of the memo of 11 Dec 2026, read on whitehouse.gov and Nextgov the same day
    ("30 days", "2(a)(i)", "Inventory every internet facing IT and OT system, kept current, using automated discovery where appropriate.",
     "Reads the operator's own network records, asset lists and device configurations, and drafts one inventory of every system that faces the internet, including the programmable devices that move physical equipment.",
     "Inside the operator's perimeter, on hardware it holds, with an American open weight model whose weights it keeps.",
     "The system owner for each asset confirms every entry before it enters the inventory."),
    ("60 days", "2(a)(v) and (vi)", "Name the high impact systems in that inventory; then, within 60 days of naming them, assess the risk to each.",
     "Ranks each system by what fails if it fails, drafts the high impact list with its reasons, and drafts a risk record for each one from the operator's own incident and maintenance history.",
     "Inside the perimeter. The ranking, the reasons and the risk records never leave it.",
     "The chief information security officer approves the high impact list and each risk record."),
    ("90 days", "2(a)(ii)", "Assess the risk to every inventoried system; fix what can be fixed, document controls where it cannot, and remove internet exposure that is not needed.",
     "Drafts the risk assessment for each system, the fix where one exists, the control where patching cannot secure it, and the exposure that can be removed, each with the evidence behind it.",
     "Inside the perimeter, next to the OT it assesses, so no device configuration is sent to an outside service.",
     "The engineer responsible for each system approves every fix, control and exposure removal before it takes effect."),
    ("12 months", "2(a)(iii)", "Remove or replace outdated and end of life systems on a prioritized roadmap.",
     "Drafts the roadmap from the risk records: which system goes first, what replaces it, and what stays in place under documented controls until then.",
     "Inside the perimeter, on the same model, so the roadmap learns from every assessment the operator approved.",
     "The agency or operator leadership approves the roadmap; each step is on the record."),
]


def nspm(cta, goal):
    """Move 20 (15 Dec 2026): NSPM-19's dated duties turned into what an AI the operator holds does, where it runs, and who approves."""
    url = ORIGIN + "/american-sovereign-ai/nspm-19/"
    rows = "".join(
        f'<article data-after><p class="mono">Within {e(d)} · Section {e(s)}</p><h3>{e(duty)}</h3>'
        f'<p><strong>What the AI does:</strong> {e(does)}</p><p><strong>Where it runs:</strong> {e(where)}</p>'
        f'<p><strong>Who approves:</strong> {e(who)}</p></article>'
        for d, s, duty, does, where, who in NSPM)
    body = ('<section class="wide"><div class="faq">' + rows +
            f'<p class="mono">Read on the <a href="{NSPM_URL}">primary source</a> and <a href="{NSPM_ALSO}">Nextgov</a> on 15 December 2026. '
            'The memo binds federal civilian agencies; critical infrastructure operators can run the same plan on their own systems.</p></div></section>')
    howto = ld({"@context": "https://schema.org", "@type": "HowTo", "name": "American sovereign AI under NSPM-19: an operator plan by deadline",
                "url": url, "totalTime": "P12M", "dateModified": "2026-12-15",
                "step": [{"@type": "HowToStep", "position": i, "name": f"Within {d}: {duty}", "text": f"{does} {where} {who}"}
                         for i, (d, s, duty, does, where, who) in enumerate(NSPM, 1)]})
    write("/american-sovereign-ai/nspm-19/", "American Sovereign AI and NSPM-19: Plan by Deadline | American Stack",
          "NSPM-19 gives federal civilian agencies 30, 60 and 90 days and 12 months for dated cyber duties. What an AI the operator holds does for each, and who approves.",
          ("", "\n\n".join([
              hero("NSPM-19, by deadline", "Four deadlines. One AI the operator holds.",
                   "On 11 December 2026 a national security memorandum set dated cyber duties for federal civilian agencies, IT and OT alike. This page turns each duty into the work an American sovereign AI deployment does.", cta=False),
              sec("Current state", "The duties are dated. <em>The systems they cover are physical.</em>",
                  "The memo names operational technology: programmable systems that interact with the physical environment. Its inventory, risk records and roadmap describe the most sensitive map an operator has."),
              sec("How", "Each duty, <em>worked through.</em>",
                  "For each deadline: what the memo asks, what the AI drafts, where it runs and the named person who approves.", cls="tint"),
              body,
              sec("Value", "The map stays <em>with the operator.</em>",
                  "An inventory of every exposed system is the record an attacker wants most. When the AI that builds it runs on American open weight models the operator holds, the map, the reasons and the learning stay inside its perimeter, on the record.",
                  extra='<div class="cta" data-after><a class="btn dark" href="/american-sovereign-ai/">What American Sovereign AI means</a><a class="btn out" href="/american-sovereign-ai/news/">News, dated</a><a class="btn out" href="/american-open-weight-models/">The model register</a><a class="btn out" href="/american-sovereign-ai/critical-infrastructure-tests/">The tests applied to six designs</a><a class="btn out" href="/contact/?start=' + urllib.parse.quote("NSPM-19 operator plan") + '">Request a deployment</a></div>'),
              goal, cta])), head=howto)


CI_TESTS = [  # move 23 (16 Dec 2026): the definition 1.0 applied to the six US critical infrastructure designs on codeatoms.ai, read 16 Dec 2026. Each cell quotes the design or the codeatoms.ai hub; nothing inferred.
    ("Water utility", "Industrial Data Ontology for a Water Utility in the United States", "https://codeatoms.ai/water-utility-ontology-us/",
     ["Two open weight models, gpt-oss-120b among them, run on the utility's own server.",
      "The utility's own air cooled server with two cards of the 48 GB PCIe class.",
      "The historian is read only through a mirror behind a hardware data diode; no credentials are held in the control network.",
      "The operator on shift confirms each alarm context pack; the compliance manager approves the monthly permit report draft."]),
    ("Electric utility, OT patch cycle", "A Self-Improving AI System for OT Vulnerability Management at a Utility in the United States", "https://codeatoms.ai/ot-vulnerability-utility-us/",
     ["Open weights of United States origin.",
      "The model runs entirely on the utility's own hardware.",
      "Nothing about its assets leaves its network.",
      "The asset owner approves each patch disposition; named people confirm or reject every draft."]),
    ("Gas transmission pipeline", "Pipeline Integrity Watch", "https://codeatoms.ai/pipeline-integrity-gas-transmission-us/",
     ["Open weights on premises is one of the design's fixed rules.",
      "Everything runs on premises in the gas control centers and at the stations.",
      "No data leaves the operator's boundary; telemetry leaves each station zone only through a hardware one way diode.",
      "A pipeline controller decides every action."]),
    ("Freight railroad", "Wayside Trend Watch", "https://codeatoms.ai/wayside-detector-trending-rail-us/",
     ["Every model must run as open weights; the design names US origin weights because of the Entity List.",
      "The railroad's own hardware, in its own data center.",
      "No data leaves the railroad's boundary; detectors are read only and no vital circuit is touched.",
      "A named person on the railroad decides every set out and every slow order; dispatch keeps the stop decision."]),
    ("Port", "Port Twin", "https://codeatoms.ai/port-digital-twin-us/",
     ["The hub lists every model in the port design as open weights the operator controls.",
      "Virtual machines the port already operates, inside the continental United States.",
      "Port data stays inside the continental United States, segmented across DMZ, industrial control and administrative zones.",
      "The system proposes; a named person decides, and the decision record carries their identity."]),
    ("Vehicle rebuild depot", "Depot Operating Object Model", "https://codeatoms.ai/factory-ontology-rebuild-depot-us/",
     ["US origin open weights.",
      "The depot's server room, on government hardware inside the government boundary.",
      "Every machine interface stays read only; drawings and test data are handled as controlled unclassified information.",
      "The test cell operator signs off every release or return."]),
]


MIN_WNN = "https://world-nuclear-news.org/articles/lance-operations-suspended-after-cybersecurity-incident"
MIN_WNN2 = "https://world-nuclear-news.org/articles/lance-restarts-operations-as-cybersecurity-incident-contained"
MIN_ANS = "https://ans.org/news/article-8624/lance-isr-operations-to-resume-following-cyberattack/"
MIN_TESTS = [  # move 32 (19 Dec 2026): the four tests applied to a mine
    ("The models at the mine are American open weight models, and the operator holds a copy of the weights. No call leaves the site for a model service, so no outside price list or outage can stop the plant."),
    ("The weights run on hardware at the site or in the operator's own facility in the United States, air gapped from the control network where the work requires it."),
    ("The inventory of every controller, wellfield, pump and historian tag lives in the ontology inside the operator's perimeter, so a recovery starts from a model of the plant the operator already holds."),
    ("Agents read the plant and draft: a restart checklist, a verification step, a work order. The shift supervisor approves every action that touches the plant, and every approval is on the record."),
]


def minerals(cta, goal):
    """Move 32 (19 Dec 2026): American sovereign AI for US mine and critical minerals operators, from the dated public record of an OT incident at a Wyoming uranium operation."""
    tests = '<ol class="steps" data-after>' + "".join(f'<li><p class="mono">Test {i}</p><h3>{e(t)}</h3><p>{e(a)}</p></li>' for i, ((t, _), a) in enumerate(zip(DEF_TESTS, MIN_TESTS), 1)) + "</ol>"
    start = urllib.parse.quote("Critical minerals: ")
    write("/american-sovereign-ai/critical-minerals/", "American Sovereign AI for Critical Minerals Operators | American Stack",
          "American sovereign AI for US mines and critical minerals operators: the four tests applied to a mine, from the dated record of a 2026 control system incident.",
          ("", "\n\n".join([
              hero("Critical minerals", "American Sovereign AI at the mine.",
                   "Written for the people who run American mines and processing plants. The four tests of American sovereign AI, applied to a wellfield, a plant and a control room.", cta=False),
              sec("The current state", "A control system stopped <em>a uranium operation in Wyoming.</em>",
                  f'On 20 November 2026 an operator of an in situ uranium project in Wyoming identified a cybersecurity incident affecting its plant and wellfield operating and control systems, and suspended operations, <a href="{MIN_WNN}">World Nuclear News reported</a> from its 25 November market announcement. '
                  f'By 30 November the affected operating software had been restored from backups and a staged restart was planned, <a href="{MIN_ANS}">Nuclear News reported</a>, with a return to full operations over <a href="{MIN_WNN2}">four to six weeks</a>.'),
              sec("Why it matters", "Critical minerals are <em>national capacity.</em>",
                  "A mine or plant that stops is supply the country does not have. When it restarts, the question is how fast the operator can verify every system against what it knows the plant to be.", cls="tint"),
              sec("How", "The four tests, <em>applied to a mine.</em>",
                  "Each test is a fact about the operator: whose weights, whose hardware, whose records, whose decision.", extra=tests),
              sec("The value", "The operator holds the model of its plant <em>and the decision.</em>",
                  "American open weight models on hardware at the site, the plant written down as an ontology the operator owns, and a named supervisor approving every action. That is American Sovereign AI inside critical minerals.",
                  extra='<div class="cta" data-after><a class="btn dark" href="/contact/?start=' + start + '">Request a deployment</a><a class="btn out" href="/american-sovereign-ai/">What American Sovereign AI means</a><a class="btn out" href="/american-sovereign-ai/definition/">The definition, version 1.0</a><a class="btn out" href="/american-sovereign-ai/critical-infrastructure-tests/">The tests on six designs</a><a class="btn out" href="/american-sovereign-ai/ports/">The tests at a port terminal</a></div>', cls="tint"),
              goal, cta])))


def ci_tests(cta, goal):
    """Move 23 (16 Dec 2026): the definition applied to six published designs, one row each, with Dataset JSON-LD."""
    url = ORIGIN + "/american-sovereign-ai/critical-infrastructure-tests/"
    head_row = "<tr><th>Operation</th>" + "".join(f"<th>{i}. {e(t)}</th>" for i, (t, _) in enumerate(DEF_TESTS, 1)) + "</tr>"
    rows = "".join(f'<tr><td><b>{e(op)}</b><br><a href="{e(u)}">{e(name)}</a></td>' + "".join(f"<td>{e(c)}</td>" for c in cells) + "</tr>" for op, name, u, cells in CI_TESTS)
    table = ('<section class="wide"><div class="reg" data-after><table><thead>' + head_row + '</thead><tbody>' + rows + '</tbody></table>'
             f'<p class="mono">Definition version {DEF_VERSION}. Each cell quotes the published design or the <a href="https://codeatoms.ai/critical-infrastructure-cybersecurity/">critical infrastructure cybersecurity hub</a>, read on 16 December 2026. A test a design does not state would read "not stated"; all six state all four.</p></div></section>')
    data = ld({"@context": "https://schema.org", "@type": "Dataset", "name": "American sovereign AI tests applied to six critical infrastructure designs",
               "description": "Six published US critical infrastructure AI designs checked against the four tests of the American sovereign AI definition, version " + DEF_VERSION + ".",
               "url": url, "dateModified": "2026-12-16", "version": DEF_VERSION, "license": "https://creativecommons.org/licenses/by/4.0/",
               "creator": {"@type": "Person", "name": "Muhammad Umar"}, "publisher": {"@type": "Organization", "name": "American Stack", "url": ORIGIN},
               "isBasedOn": [ORIGIN + "/american-sovereign-ai/definition/"] + [u for _, _, u, _ in CI_TESTS],
               "variableMeasured": [t for t, _ in DEF_TESTS]})
    write("/american-sovereign-ai/critical-infrastructure-tests/", "American Sovereign AI Tests on Six US Infrastructure Designs",
          "The four tests of American sovereign AI applied to six published critical infrastructure designs: water, power, pipeline, rail, port and a rebuild depot.",
          ("", "\n\n".join([
              hero("The definition, applied", "Six infrastructure designs. Four tests each.",
                   "Water, power, pipeline, rail, a port and a rebuild depot. Each published design is checked against the four tests of American sovereign AI, with the line that answers each test.", cta=False),
              sec("Current state", "A definition is only useful <em>when it can be checked.</em>",
                  "The four tests are facts about the operator: whose weights, whose hardware, whose records, whose decision. Here they are checked against real designs an American operator can read today."),
              table,
              sec("Value", "Operators keep the weights, the records <em>and the decision.</em>",
                  "Every one of the six passes all four tests. That is the shape American Sovereign AI takes inside critical infrastructure: American open weight models, on hardware the operator holds, with a named person deciding.",
                  extra='<div class="cta" data-after><a class="btn dark" href="/american-sovereign-ai/definition/">The definition, version 1.0</a><a class="btn out" href="/american-sovereign-ai/">What American Sovereign AI means</a><a class="btn out" href="/american-sovereign-ai/nspm-19/">NSPM-19, an operator plan</a><a class="btn out" href="/american-sovereign-ai/for-consulting-partners/">For consulting partners</a><a class="btn out" href="/american-sovereign-ai/critical-minerals/">The tests at a mine</a><a class="btn out" href="/contact/?start=' + urllib.parse.quote("American sovereign AI tests for our operation") + '">Request a deployment</a></div>', cls="tint"),
              goal, cta])), head=data)


def nice_date(iso):
    y, m, d = (int(x) for x in iso.split("-"))
    return f"{d} {MONTHS[m - 1]} {y}"


def inline(t):
    t = e(t)
    t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', t)
    return re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", t)


def md(text):
    """A small Markdown reader for posts: headings, quoted lines, lists and paragraphs of one or two lines."""
    out = []
    for block in re.split(r"\n\s*\n", text.strip()):
        lines = [l.rstrip() for l in block.splitlines() if l.strip()]
        if not lines:
            continue
        if lines[0].startswith("## "):
            out.append(f"<h2>{inline(lines[0][3:])}</h2>")
        elif all(l.startswith("> ") for l in lines):
            out.append("<blockquote><p>" + "<br>".join(inline(l[2:]) for l in lines) + "</p></blockquote>")
        elif all(l.startswith("- ") for l in lines):
            out.append("<ul>" + "".join(f"<li>{inline(l[2:])}</li>" for l in lines) + "</ul>")
        else:
            out.append("<p>" + "<br>".join(inline(l) for l in lines) + "</p>")
    return "\n".join(out)


def posts():
    """Posts are data: src/posts/<slug>.md, front matter of key: value lines, then a Markdown body. Newest first."""
    d = os.path.join(HERE, "src", "posts")
    out = []
    for name in sorted(os.listdir(d)) if os.path.isdir(d) else []:
        if not name.endswith(".md"):
            continue
        raw = open(os.path.join(d, name)).read()
        _, fm, body = raw.split("---\n", 2)
        meta = dict(l.split(": ", 1) for l in fm.strip().splitlines() if ": " in l)
        meta["slug"], meta["body"], meta["file"] = name[:-3], body.strip(), os.path.join("src", "posts", name)
        out.append(meta)
    return sorted(out, key=lambda m: m["date"], reverse=True)


def post_cards(items):
    return '<section class="wide"><div class="posts">' + "".join(
        f'<a href="/blog/{m["slug"]}/" data-rise><img src="{e(m["cover_photo"])}" alt="{e(m["cover_alt"])}" loading="lazy" width="1600" height="900">'
        f'<span class="mono">{e(nice_date(m["date"]))} · {e(m["institution"])}</span><h3>{e(m["title"])}</h3>'
        f'<p>{e(m["description"])}</p><i>→</i></a>' for m in items) + "</div></section>"


def blog(cta):
    ps = posts()
    if not ps:  # no blog pages until the first post exists
        return ps
    for m in ps:
        url = f'{ORIGIN}/blog/{m["slug"]}/'
        img = ORIGIN + m["cover_photo"]
        ld = {"@context": "https://schema.org", "@type": "Article", "headline": m["title"], "description": m["description"],
              "datePublished": m["date"], "dateModified": m["date"], "image": [img], "mainEntityOfPage": url,
              "author": {"@type": "Person", "name": "Muhammad Umar"},
              "publisher": {"@type": "Organization", "name": "American Stack", "url": ORIGIN,
                            "logo": {"@type": "ImageObject", "url": ORIGIN + "/brand/logo.png"}}}
        head = (f'<meta property="og:type" content="article">\n<meta property="og:title" content="{e(m["title"])}">\n'
                f'<meta property="og:description" content="{e(m["description"])}">\n<meta property="og:url" content="{url}">\n'
                f'<meta property="og:image" content="{img}">\n<meta name="twitter:card" content="summary_large_image">\n'
                f'<meta name="author" content="Muhammad Umar">\n'
                f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n')
        head += globals()["ld"]({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "American Stack", "item": ORIGIN + "/"},
            {"@type": "ListItem", "position": 2, "name": "Blog", "item": ORIGIN + "/blog/"},
            {"@type": "ListItem", "position": 3, "name": m["title"], "item": url}]})
        links = f'<a class="btn dark" href="{e(m["architecture_url"])}">Read the reference design</a>'
        if m.get("ontology_url"):
            links += f'<a class="btn out" href="{e(m["ontology_url"])}">Open the ontology</a>'
        body = "\n\n".join([
            hero(f'Blog · {e(m["institution"])}', e(m["title"]), e(m["subtitle"]), cta=False),
            f"""<section class="post">
  <article class="post-in">
    <figure class="cover"><img src="{e(m["cover_photo"])}" alt="{e(m["cover_alt"])}" width="1600" height="900">
      <figcaption class="mono">{e(m["cover_credit"])}</figcaption></figure>
    <p class="mono by">{e(nice_date(m["date"]))} · Muhammad Umar · Cofounder, American Stack</p>
{md(m["body"])}
    <div class="cta">{links}</div>
    <p class="mono more">More from American Stack: <a href="/american-sovereign-ai/">American Sovereign AI</a> · <a href="/ai-for-critical-infrastructure/">AI for critical infrastructure</a></p>
  </article>
</section>""", cta])
        write(f'/blog/{m["slug"]}/', f'{m.get("seo_title") or m["title"]} | American Stack', m["description"], ("", body), "blog", head=head)
        with open(os.path.join(HERE, "blog", m["slug"], "index.md"), "w") as f:
            f.write(f'# {m["title"]}\n\n{m["subtitle"]}\n\n{nice_date(m["date"])} · Muhammad Umar · Cofounder, American Stack\n\n'
                    f'Canonical: {url}\n\n{m["body"]}\n')
    index = "\n\n".join([
        hero("Blog", "One problem at a time, solved in the open.",
             "Each post takes one public problem at an American operator and shows the design that solves it.", cta=False),
        post_cards(ps), cta])
    write("/blog/", "Blog | American Sovereign AI at Work | American Stack",
          "One public problem at an American operator in every post, and the design that solves it on American open weight models you hold.", ("", index), "blog")
    print(f"built blog index and {len(ps)} posts")
    return ps


def lastmod(*files):
    """The newest commit date among the files that feed a page; today when a file is not committed yet."""
    days = []
    for f in files:
        r = subprocess.run(["git", "log", "-1", "--format=%cs", "--", f], cwd=HERE, capture_output=True, text=True)
        dirty = subprocess.run(["git", "status", "--porcelain", "--", f], cwd=HERE, capture_output=True, text=True).stdout.strip()
        days.append(datetime.date.today().isoformat() if dirty or not r.stdout.strip() else r.stdout.strip())
    return max(days)


def sitemap(ps):
    base = lastmod("build.py", os.path.join("src", "sections.tpl"))
    by_slug = {f'/blog/{m["slug"]}/': m["file"] for m in ps}
    paths = ["/"] + PAGES + [f"/ontology/{slug}/" for slug, _, _, _ in INDUSTRIES]   # "/" is the wall
    rows = "".join(f"<url><loc>{ORIGIN}{p}</loc><lastmod>{lastmod(by_slug[p]) if p in by_slug else base}</lastmod></url>\n"
                   for p in paths)
    with open(os.path.join(HERE, "sitemap.xml"), "w") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                + rows + "</urlset>\n")
    with open(os.path.join(HERE, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\nDisallow: /src/\n\nSitemap: {ORIGIN}/sitemap.xml\n")
    with open(os.path.join(HERE, INDEXNOW_KEY + ".txt"), "w") as f:
        f.write(INDEXNOW_KEY)
    for name, text in VERIFY.items():  # search engine ownership files; removing one drops the verification
        with open(os.path.join(HERE, name), "w") as f:
            f.write(text)
    print(f"sitemap: {len(paths)} urls")


class _Text(__import__("html.parser").parser.HTMLParser):
    """The readable text of a built page's <main>, as Markdown."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.on, self.skip, self.tag = [], False, 0, ""

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "main":
            self.on = True
        if tag in ("script", "style", "canvas", "svg", "button"):
            self.skip += 1
        if self.on and not self.skip and tag in ("h1", "h2", "h3", "p", "li", "article", "section", "blockquote", "figcaption", "span", "div", "a"):
            self.tag = tag
            if tag in ("h1", "h2", "h3"):
                self.out.append("\n\n" + "#" * int(tag[1]) + " ")
            elif tag in ("p", "li", "blockquote", "figcaption", "article"):
                self.out.append("\n\n" + ("- " if tag == "li" else ""))
            else:
                self.out.append(" ")

    def handle_endtag(self, tag):
        if tag == "main":
            self.on = False
        if tag in ("script", "style", "canvas", "svg", "button"):
            self.skip = max(0, self.skip - 1)

    def handle_data(self, data):
        if self.on and not self.skip and data.strip():
            self.out.append(data.strip() + " ")


def page_text(path):
    raw = open(os.path.join(HERE, path.strip("/"), "index.html")).read()
    raw = re.sub(r'<section class="mq.*?</section>', "", raw, flags=re.S)  # the marquee is decoration
    t = _Text()
    t.feed(raw)
    txt = re.sub(r"[ \t]+", " ", "".join(t.out))
    return re.sub(r"\n\s*\n\s*", "\n\n", txt).strip()


def llms():
    """llms.txt, llms-full.txt and a Markdown copy beside every page, for AI engines and agents."""
    order = sorted(TITLES, key=lambda p: (p != HOME, p.startswith("/blog/"), p.startswith("/ontology/"), p))
    lines = ["# American Stack", "",
             "> American Stack is built to put American open weight models to work inside American industry and the institutions of America's allies. "
             "Every layer is held by the operator that runs it: models, hardware, data, decisions and learning. "
             "Our goal is to help American Sovereign AI win, in America and around the world.",
             ""]
    for q, a in FAQ:
        lines += [f"## {q}", "", a, ""]
    lines += ["## Pages", ""]
    full = ["# American Stack", "", lines[2], ""]
    for q, a in FAQ:
        full += [f"## {q}", "", a, ""]
    for p in order:
        title, desc = TITLES[p]
        lines.append(f"- [{title.split(' | ')[0]}]({ORIGIN}{p}index.md): {desc}")
        body = page_text(p)
        if not (p.startswith("/blog/") and p != "/blog/"):  # posts already carry a hand written Markdown copy
            with open(os.path.join(HERE, p.strip("/"), "index.md"), "w") as f:
                f.write(f"Canonical: {ORIGIN}{p}\n\n{body}\n")
        full += ["", "---", "", f"Source: {ORIGIN}{p}", "", body]
    lines += ["", "## Data", "", f"- [American open weight model register, CSV]({ORIGIN}/american-open-weight-models.csv): maker, family, sizes, licence, repository date, weights URL",
              f"- [American open weight model register, JSON]({ORIGIN}/american-open-weight-models.json): the same rows with source and as of date"]
    lines += ["", "## Contact", "", "- [Talk to us](https://americanstack.ai/contact/)", ""]
    with open(os.path.join(HERE, "llms.txt"), "w") as f:
        f.write("\n".join(lines))
    with open(os.path.join(HERE, "llms-full.txt"), "w") as f:
        f.write("\n".join(full) + "\n")
    print(f"llms: {len(order)} pages")


def main():
    print(f"graph: {graph_data()} objects")
    total = 0
    for slug, name, line, designs in INDUSTRIES:
        out = os.path.join(HERE, "ontology", slug)
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "index.html"), "w") as f:
            f.write(page(slug, name, line, designs))
        TITLES[f"/ontology/{slug}/"] = (ont_title(name), ont_desc(name, line))
        total += 1
    print(f"built {total} industry pages")
    site()



PORT_PMSA = "https://www.pmsaship.com/maritime-insights-blog/san-pedro-bay-ports-container-dwell-times-for-november-2026"
PORT_FWN = "https://www.forwardernews.com/news/2026-12-17-la-long-beach-rail-wait-hits-high"
PORT_TESTS = [  # move 37 (20 Dec 2026): the four tests applied to a container terminal
    "The planning models at the terminal are American open weight models, and the operator holds a copy of the weights. A shift is never stopped by a model service outside the gate.",
    "The weights run on hardware in the terminal's own facility in the United States, beside the terminal operating system and away from the cranes' control network.",
    "Every hold, release and handover lives in the ontology inside the operator's perimeter: which box, why it waited, who released it. Swap the model, keep the memory of every shift.",
    "Agents draft the next rail cut, the next gate slot and the shift handover. The shift superintendent approves every move, and every approval is on the record.",
]
PORT_HOLDS = ["Waiting on a railcar", "Customs or agency hold", "Chassis not available", "Yard stack buried", "Documents incomplete", "Other"]


def ports(cta, goal):
    """Move 37 (20 Dec 2026): American sovereign AI for US container terminals; a shift handover record built in the browser, the memory Hyper Engram keeps."""
    tests = '<ol class="steps" data-after>' + "".join(f'<li><p class="mono">Test {i}</p><h3>{e(t)}</h3><p>{e(a)}</p></li>' for i, ((t, _), a) in enumerate(zip(DEF_TESTS, PORT_TESTS), 1)) + "</ol>"
    holds = "".join(f"<option>{e(h)}</option>" for h in PORT_HOLDS)
    rec = ('<div class="builder" data-after>'
           '<p><label for="sh-op"><b>Terminal operation</b></label><br><select id="sh-op"><option>Rail bound import yard</option><option>Truck gate</option><option>Vessel discharge</option><option>Empty return</option></select></p>'
           '<p><label for="sh-box"><b>Container or cut held</b></label><br><input id="sh-box" type="text" maxlength="40" placeholder="Box number or rail cut"></p>'
           '<p><label for="sh-why"><b>Why it was held</b></label><br><select id="sh-why">' + holds + '</select></p>'
           '<p><label for="sh-days"><b>Days on the terminal</b></label><br><input id="sh-days" type="number" min="0" step="0.5" inputmode="decimal" value="10"></p>'
           '<p><label for="sh-by"><b>Released by (role)</b></label><br><input id="sh-by" type="text" maxlength="40" placeholder="Shift superintendent"></p>'
           '<div id="sh-out" class="sh-paper" aria-live="polite"></div>'
           '<div class="cta"><button class="btn dark" id="sh-print" type="button">Print the handover record</button><a class="btn out" id="sh-req" href="/contact/">Request a deployment for this terminal</a></div></div>')
    noscript = "<noscript><p>The record needs JavaScript. On paper it is five lines: the operation, the box or cut, why it was held, the days on the terminal and the role that released it.</p></noscript>"
    js = ("<script>(function(){function g(i){return document.getElementById(i)}var op=g('sh-op'),bx=g('sh-box'),why=g('sh-why'),d=g('sh-days'),by=g('sh-by'),out=g('sh-out'),q=g('sh-req');"
          "function esc(s){var x=document.createElement('div');x.textContent=s;return x.innerHTML}"
          "function show(){var b=bx.value||'(not entered)',r=by.value||'(not entered)',n=Math.max(0,+d.value||0);"
          "out.innerHTML='<p class=\"mono\">Shift handover record</p><h3>'+esc(op.value)+'</h3><ul><li><b>Held:</b> '+esc(b)+'</li><li><b>Why:</b> '+esc(why.value)+'</li><li><b>Days on the terminal:</b> '+n+'</li><li><b>Released by:</b> '+esc(r)+'</li></ul>'"
          "+'<p>In a deployment this line is written by the agent, approved by the role above, and kept in Hyper Engram inside your perimeter, so the next shift and the next model start from it.</p><p class=\"mono\">Prepared with americanstack.ai/american-sovereign-ai/ports/</p>';"
          "q.href='/contact/?start='+encodeURIComponent('Port: '+op.value+', held for '+why.value.toLowerCase()+', '+n+' days')}"
          "[op,bx,why,d,by].forEach(function(x){x.addEventListener('input',show);x.addEventListener('change',show)});"
          "g('sh-print').addEventListener('click',function(){try{if(window.gtag)gtag('event','handover_printed')}catch(x){}window.print()});"
          "q.addEventListener('click',function(){try{if(window.gtag)gtag('event','port_request',{operation:op.value})}catch(x){}});show()})();</script>")
    write("/american-sovereign-ai/ports/", "American Sovereign AI for Port Terminals | American Stack",
          "American sovereign AI for US container terminals: the four tests applied to a terminal, and a shift handover record that keeps the memory of every shift.",
          ("", "\n\n".join([
              hero("Port terminals", "American Sovereign AI at the terminal.",
                   "Written for the people who run American container terminals. Swap the model, keep the memory of every shift: the four tests of American sovereign AI, applied to the yard, the gate and the rail cut.", cta=False),
              sec("The current state", "Rail bound boxes waited <em>more than ten days.</em>",
                  f'Import containers leaving the San Pedro Bay ports of Los Angeles and Long Beach by rail averaged 10.26 days on the terminal in November 2026, the highest monthly figure in two years, the <a href="{PORT_PMSA}">Pacific Merchant Shipping Association reported</a> on 16 December. '
                  f'Truck bound boxes averaged 3.51 days. <a href="{PORT_FWN}">Forwarder News reported</a> the same figures and the rise from 8.16 days in October.'),
              sec("Why it matters", "The terminal is <em>national capacity.</em>",
                  "The busiest gateway in the country moves record volume. What decides the next rail cut and the next gate slot, and who remembers why a box waited, is part of that capacity.", cls="tint"),
              sec("How", "The four tests, <em>applied to a terminal.</em>",
                  "Each test is a fact about the operator: whose weights, whose hardware, whose records, whose decision.", extra=tests),
              sec("The memory", "One shift handover, <em>kept by the terminal.</em>",
                  "Fill in one held box the way a shift would hand it over. Everything runs in your browser and nothing is sent. In a deployment the agent drafts this line, a named role approves it, and Hyper Engram keeps it inside your perimeter, whichever model runs next. "
                  'The same port on codeatoms.ai: <a href="https://codeatoms.ai/port-digital-twin/#memory">a port digital twin that keeps the memory of every shift</a> and <a href="https://codeatoms.ai/intermodal-dwell-time/">intermodal dwell time at the port</a>.',  # ep84 rd_moves 896bbdba: cross link with codeatoms.ai; revert: drop this line
                  extra=rec + noscript + js, cls="tint"),
              sec("The value", "The operator holds the model of its terminal <em>and the decision.</em>",
                  "American open weight models on hardware the terminal holds, the yard written down as an ontology the operator owns, and a named superintendent approving every move. That is American Sovereign AI at the port.",
                  extra='<div class="cta" data-after><a class="btn dark" href="/contact/?start=' + urllib.parse.quote("Port: ") + '">Request a deployment</a><a class="btn out" href="/american-sovereign-ai/">What American Sovereign AI means</a><a class="btn out" href="/american-sovereign-ai/definition/">The definition, version 1.0</a><a class="btn out" href="/hyper-engram/">Hyper Engram</a><a class="btn out" href="/american-sovereign-ai/critical-minerals/">The tests at a mine</a></div>'),
              goal, cta])))


IMG_NIST = "https://csrc.nist.gov/pubs/sp/1800/24/final"
IMG_FDA = "https://www.fda.gov/regulatory-information/search-fda-guidance-documents/cybersecurity-medical-devices-quality-management-system-considerations-and-content-premarket"
IMG_TESTS = [  # move 47 (22 Dec 2026): the four tests applied to an outpatient imaging center
    "The models that triage the reading queue and draft the protocol check are US origin open weight models, and the operator holds a copy of the weights. A clinic day is never stopped by a model service outside the building.",
    "The weights run on hardware in the operator's own facility in the United States, in a network zone of their own, apart from the scanners and the image archive, the way NIST's PACS guide separates zones.",
    "Every study, priority change and handover lives in the ontology inside the operator's perimeter: which study, why it moved, who approved it. Swap the model, keep the memory of every shift.",
    "Agents draft the order of the reading queue and the shift handover. The lead technologist or the reading radiologist approves every change, and every approval is on the record.",
]
IMG_REASONS = ["Urgent clinical question", "Prior study missing", "Protocol check needed", "Scanner downtime", "Report waiting on comparison", "Other"]


CHECK_Q = [  # move 62 (24 Dec 2026): one yes or no question per test of DEF_TESTS, and the fix when it does not hold
    ("Are the models your operation runs open weight models from American labs, with a copy of the weights held by your organization?",
     "Choose an American open weight model and hold the weights yourself. The register lists the families you can hold today."),
    ("Do those weights run on hardware your organization owns or controls inside the United States?",
     "Move the weights onto hardware you hold in the United States, on premises or air gapped where the work requires it."),
    ("Do the data, the rules and the record of every action stay inside your own perimeter?",
     "Bring the data, the ontology, the rules and the record of every action inside your perimeter, so nothing leaves to run the work."),
    ("Does a named person in your organization approve every decision that matters?",
     "Write the rules the agents act on and name the person who approves each decision that matters, on the record."),
]


def checker(cta, goal):
    """Move 62 (24 Dec 2026): /american-sovereign-ai/check/, four yes or no questions from the four tests, a printable gap sheet and a prefilled deployment request.
    Revert: git revert the commit."""
    qs = "".join(f'<fieldset class="chk-q"><legend><span class="mono">Test {i}. {e(t)}</span>{e(q)}</legend>'
                 f'<label><input type="radio" name="t{i}" value="1"> Yes</label><label><input type="radio" name="t{i}" value="0"> No</label></fieldset>'
                 for i, ((t, _), (q, _f)) in enumerate(zip(DEF_TESTS, CHECK_Q), 1))
    data = json.dumps([{"t": t, "fix": f} for (t, _), (_q, f) in zip(DEF_TESTS, CHECK_Q)])
    tool = ('<form class="chk" id="chk" onsubmit="return false">' + qs +
            '<button class="btn dark" type="button" id="chk-go">See which tests hold</button></form>'
            '<div class="chk-out" id="chk-out" hidden aria-live="polite"><p class="mono">American Stack · Four tests gap sheet · definition ' + DEF_VERSION + ' · americanstack.ai/american-sovereign-ai/check/</p>'
            '<h3 id="chk-n"></h3><ol id="chk-list"></ol>'
            '<div class="cta"><button class="btn out" type="button" onclick="window.print()">Print the gap sheet</button>'
            '<a class="btn dark" id="chk-req" href="/contact/">Request a deployment</a></div></div>'
            "<script>(function(){var D=" + data + ",g=document.getElementById('chk-go');g.addEventListener('click',function(){var n=0,a=0,L=document.getElementById('chk-list');L.innerHTML='';"
            "D.forEach(function(d,i){var c=document.querySelector('input[name=t'+(i+1)+']:checked');var li=document.createElement('li');var b=document.createElement('b');"
            "if(c){a++;if(c.value==='1'){n++;b.textContent=d.t+': holds.';li.appendChild(b)}else{b.textContent=d.t+': does not hold yet. ';li.appendChild(b);li.appendChild(document.createTextNode(d.fix))}}"
            "else{b.textContent=d.t+': not answered.';li.appendChild(b)}L.appendChild(li)});"
            "document.getElementById('chk-n').textContent=n+' of 4 tests hold'+(n===4?'. Your operation meets the definition.':'.');"
            "document.getElementById('chk-req').href='/contact/?start='+encodeURIComponent('Four tests: '+n+' of 4 hold');"
            "var o=document.getElementById('chk-out');o.hidden=false;o.scrollIntoView({behavior:'smooth',block:'start'});"
            "try{if(window.gtag)gtag('event','four_tests_check',{held:n,answered:a})}catch(x){}})})();</script>"
            '<style>.chk-q{border:0;border-top:1px solid rgba(0,0,0,.12);padding:18px 0;margin:0}.chk-q legend{font-size:17px;line-height:1.45;padding:0;margin-bottom:10px}'
            '.chk-q legend .mono{display:block;font-size:12px;opacity:.7;margin-bottom:6px}.chk-q label{display:inline-flex;align-items:center;gap:8px;min-height:44px;margin-right:22px;cursor:pointer}'
            '.chk-out{margin-top:28px;padding:24px;border:1px solid rgba(0,0,0,.15);border-radius:4px;background:#fff}.chk-out li{margin:8px 0;line-height:1.5}'
            '@media print{body:has(.chk-out) header,body:has(.chk-out) footer,body:has(.chk-out) .chk,body:has(.chk-out) .cta,body:has(.chk-out) section:not(:has(.chk-out)){display:none!important}'
            'body:has(.chk-out) .chk-out{border:0;padding:0}}</style>')
    write("/american-sovereign-ai/check/", "Four Tests Checker: American Sovereign AI | American Stack",
          "Four yes or no questions from the definition of American sovereign AI. See which tests your operation holds, print the gap sheet and request a deployment.",
          ("", "\n\n".join([
              hero("The four tests checker", "Does your operation pass the four tests?",
                   "Answer four yes or no questions about the AI your operation runs today. You get a gap sheet naming which tests hold and the one step that closes each gap. Nothing you answer leaves this page.", cta=False),
              sec("The check", "Four questions. <em>About two minutes.</em>",
                  f"Each question is one test of the definition of American sovereign AI, version {DEF_VERSION}. All four must hold.", extra=tool, cls="tint"),
              sec("Read next", "The definition. <em>The models that pass the first test.</em>",
                  "The tests come from the citable definition. The register lists the American open weight families an operator can hold today.",
                  extra='<div class="cta" data-after><a class="btn dark" href="/american-sovereign-ai/definition/">The definition</a><a class="btn out" href="/american-open-weight-models/">The model register</a><a class="btn out" href="/integrators/">For systems integrators</a><a class="btn out" href="/american-sovereign-ai/">What American Sovereign AI means</a></div>'),
              goal, cta])))


def integrators(cta, goal):
    """Move 57 (23 Dec 2026): a one page brief a US systems integrator forwards to a utility or port: the four tests, the models we deploy, how a deployment runs, how to request one.
    Printed to /assets/american-stack-integrator-brief.pdf by the routine's trial_pdf step. Revert: git revert the commit."""
    models = "".join(f'<li><b>{e(d["name"])}</b> by {e(d["maker"])}. <a href="/deploy/{d["slug"]}/">The deployment</a></li>' for d in DEPLOY)
    tests = "".join(f"<li><b>{e(t)}.</b> {e(d)}</li>" for t, d in DEF_TESTS)
    runs = [("Week one", "We sit with the operator and choose one decision that matters: a rail cut, a reading queue, a water main repair."),
            ("Weeks two to six", "Our engineers work inside the operator's environment and write the operation down as an ontology the operator owns."),
            ("Weeks seven to twelve", "Agents draft the decision on an American open weight model on the operator's hardware; a named person approves each one."),
            ("Day ninety", "The operator holds the weights, the ontology, the rules and the record of every decision. Swap the model, keep the memory.")]
    run = "".join(f"<li><b>{e(a)}.</b> {e(b)}</li>" for a, b in runs)
    sheet = ('<div class="int-sheet" data-after>'
             '<p class="mono">American Stack · Brief for an operator · americanstack.ai/integrators/</p>'
             '<h3>American Sovereign AI, deployed inside your perimeter.</h3>'
             '<p>American Stack deploys American open weight models on hardware the operator holds in the United States, with the ontology, the agents, the memory and the inspection above them. Fully managed: our engineers work inside your environment, and you own everything at the end.</p>'
             f'<h4>The four tests, definition {DEF_VERSION}</h4><ol>' + tests + '</ol>'
             '<h4>The models we deploy</h4><ul>' + models + '</ul>'
             '<h4>How a deployment runs</h4><ul>' + run + '</ul>'
             '<h4>To request a deployment</h4><p>Write to us at americanstack.ai/contact/ with the operator, the decision and the integrator who sent this brief. A person reads every request.</p>'
             '</div>'
             '<div class="cta" data-after><a class="btn dark" href="/assets/american-stack-integrator-brief.pdf" id="int-pdf">Download the brief (PDF)</a>'
             '<button class="btn out" type="button" onclick="window.print()">Print the brief</button>'
             '<a class="btn out" href="/contact/?start=' + urllib.parse.quote("Integrator: ") + '">Request a deployment for a client</a></div>'
             "<script>(function(){var a=document.getElementById('int-pdf');a&&a.addEventListener('click',function(){try{if(window.gtag)gtag('event','integrator_brief_download')}catch(x){}})})();</script>")
    write("/integrators/", "For Systems Integrators: Deploy American Sovereign AI | American Stack",
          "For US systems integrators: a one page brief to forward to a utility or port, with the four tests, the American open weight models we deploy and the trial path.",
          ("", "\n\n".join([
              hero("For systems integrators", "One page your client can forward upstairs.",
                   "For the US integrators who bring technology to utilities, ports, pipelines and plants. Send your client this brief: what American sovereign AI is, the models we deploy, how a deployment runs and how to start one.", cta=False),
              sec("The brief", "Forward it, print it, <em>or leave it on the table.</em>",
                  "One page, written for the operator's leadership. Nothing in it is a claim about your client; it describes what a deployment of American Stack is.", extra=sheet, cls="tint"),
              sec("Why integrators", "You bring the operator. <em>We bring the stack and the engineers.</em>",
                  "The integrator keeps the client relationship and the systems it already runs. American Stack deploys the models, the ontology and the agents inside the operator's perimeter, and the operator owns what is built.",
                  extra='<div class="cta" data-after><a class="btn dark" href="/american-sovereign-ai/check/">The four tests checker</a><a class="btn out" href="/american-sovereign-ai/for-consulting-partners/">The partner test sheet</a><a class="btn out" href="/deploy/">Every model we deploy</a><a class="btn out" href="/american-sovereign-ai/">What American Sovereign AI means</a></div>'),
              goal, cta])))


def imaging(cta, goal):
    """Move 47 (22 Dec 2026): American sovereign AI for outpatient imaging centers; NIST SP 1800-24 as voluntary guidance, FDA section 524B as the manufacturer's duty; a reading queue shift record built in the browser."""
    tests = '<ol class="steps" data-after>' + "".join(f'<li><p class="mono">Test {i}</p><h3>{e(t)}</h3><p>{e(a)}</p></li>' for i, ((t, _), a) in enumerate(zip(DEF_TESTS, IMG_TESTS), 1)) + "</ol>"
    rs = "".join(f"<option>{e(h)}</option>" for h in IMG_REASONS)
    rec = ('<div class="builder" data-after>'
           '<p><label for="im-mod"><b>Modality</b></label><br><select id="im-mod"><option>MRI</option><option>CT</option><option>Ultrasound</option><option>X ray</option><option>Mammography</option></select></p>'
           '<p><label for="im-st"><b>Study (internal reference only, no patient details)</b></label><br><input id="im-st" type="text" maxlength="30" placeholder="Queue item number"></p>'
           '<p><label for="im-why"><b>Why its place in the queue changed</b></label><br><select id="im-why">' + rs + '</select></p>'
           '<p><label for="im-h"><b>Hours waiting to be read</b></label><br><input id="im-h" type="number" min="0" step="0.5" inputmode="decimal" value="6"></p>'
           '<p><label for="im-by"><b>Approved by (role)</b></label><br><input id="im-by" type="text" maxlength="40" placeholder="Reading radiologist"></p>'
           '<div id="im-out" class="sh-paper" aria-live="polite"></div>'
           '<div class="cta"><button class="btn dark" id="im-print" type="button">Print the shift record</button><a class="btn out" id="im-req" href="/contact/">Request a deployment for this center</a></div></div>')
    noscript = "<noscript><p>The record needs JavaScript. On paper it is five lines: the modality, the queue item, why it moved, the hours waiting and the role that approved the change.</p></noscript>"
    js = ("<script>(function(){function g(i){return document.getElementById(i)}var md=g('im-mod'),st=g('im-st'),why=g('im-why'),h=g('im-h'),by=g('im-by'),out=g('im-out'),q=g('im-req');"
          "function esc(s){var x=document.createElement('div');x.textContent=s;return x.innerHTML}"
          "function show(){var b=st.value||'(not entered)',r=by.value||'(not entered)',n=Math.max(0,+h.value||0);"
          "out.innerHTML='<p class=\"mono\">Reading queue shift record</p><h3>'+esc(md.value)+'</h3><ul><li><b>Queue item:</b> '+esc(b)+'</li><li><b>Why it moved:</b> '+esc(why.value)+'</li><li><b>Hours waiting:</b> '+n+'</li><li><b>Approved by:</b> '+esc(r)+'</li></ul>'"
          "+'<p>In a deployment the agent drafts this line, the role above approves it, and Hyper Engram keeps it inside your perimeter, so the next shift and the next model start from it.</p><p class=\"mono\">Prepared with americanstack.ai/american-sovereign-ai/imaging-centers/</p>';"
          "q.href='/contact/?start='+encodeURIComponent('Imaging: '+md.value+' reading queue, '+why.value.toLowerCase()+', '+n+' hours')}"
          "[md,st,why,h,by].forEach(function(x){x.addEventListener('input',show);x.addEventListener('change',show)});"
          "g('im-print').addEventListener('click',function(){try{if(window.gtag)gtag('event','imaging_record_printed')}catch(x){}window.print()});"
          "q.addEventListener('click',function(){try{if(window.gtag)gtag('event','imaging_request',{modality:md.value})}catch(x){}});show()})();</script>")
    write("/american-sovereign-ai/imaging-centers/", "American Sovereign AI for Imaging Centers | American Stack",
          "American sovereign AI for outpatient imaging centers: the four tests applied to scanners, the image archive and the reading queue, with a shift record.",
          ("", "\n\n".join([
              hero("Imaging centers", "American Sovereign AI at the scanner.",
                   "Written for the people who run American outpatient imaging centers. Swap the model, keep the memory of every shift: the four tests of American sovereign AI, applied to the scanners, the image archive and the reading queue.", cta=False),
              sec("The current state", "Two federal texts <em>already draw the lines.</em>",
                  f'NIST Special Publication 1800-24, <a href="{IMG_NIST}">Securing Picture Archiving and Communication System</a>, published in December 2020, is voluntary guidance: it shows how a healthcare delivery organization can protect the image archive and the systems around it, zone by zone. '
                  f'Section 524B of the Federal Food, Drug, and Cosmetic Act is a duty on the manufacturer: since 29 March 2023 a maker submitting a cyber device must include a plan for vulnerabilities, cybersecurity processes and a software bill of materials, as <a href="{IMG_FDA}">FDA guidance issued 3 February 2026</a> sets out.'),
              sec("Why it matters", "The device belongs to the maker's rules. <em>The queue belongs to the center.</em>",
                  "The scanner's maker answers for the device. Which study is read first, why it moved and who approved it is the center's own work, and that record is where an operator's AI either stays inside or leaves the building.", cls="tint"),
              sec("How", "The four tests, <em>applied to an imaging center.</em>",
                  "Each test is a fact about the operator: whose weights, whose hardware, whose records, whose decision.", extra=tests),
              sec("The memory", "One reading queue change, <em>kept by the center.</em>",
                  "Fill in one change to the reading queue the way a shift would hand it over, with no patient details. Everything runs in your browser and nothing is sent. In a deployment the agent drafts this line, a named role approves it, and Hyper Engram keeps it inside your perimeter, whichever model runs next.",
                  extra=rec + noscript + js, cls="tint"),
              sec("The value", "The operator holds the model of its center <em>and the decision.</em>",
                  "US origin open weight models on hardware the center holds, the work written down as an ontology the operator owns, and a named radiologist or technologist approving every change. That is American Sovereign AI at the scanner.",
                  extra='<div class="cta" data-after><a class="btn dark" href="/contact/?start=' + urllib.parse.quote("Imaging: ") + '">Request a deployment</a><a class="btn out" href="/american-sovereign-ai/">What American Sovereign AI means</a><a class="btn out" href="/american-sovereign-ai/definition/">The definition, version 1.0</a><a class="btn out" href="/hyper-engram/">Hyper Engram</a><a class="btn out" href="/american-sovereign-ai/ports/">The tests at a port terminal</a></div>'),
              goal, cta])))


VS_CLOUD = [  # move 42 (21 Dec 2026): seven layers, worded from the four tests of the definition; no vendor or product named. (layer, a sovereign cloud region, American sovereign AI, test number)
    ("Models", "The models the region's provider chooses to offer, often closed models reached through an interface.", "American open weight models; for federal, defence and critical infrastructure work, US origin open weights only.", 1),
    ("Weights", "Held by the model maker or the provider. The operator calls the model; it does not hold a copy.", "The operator holds a copy of the weights, and the copy keeps working if any contract ends.", 1),
    ("Hardware", "In the provider's data centre, placed in a chosen country, run and patched by the provider.", "Hardware the operator owns or controls inside the United States, on premises or air gapped where the work requires it.", 2),
    ("Records", "Stored in the region, under the provider's control plane and the provider's access policies.", "The data and the record of every action stay inside the operator's own perimeter.", 3),
    ("Ontology", "Not part of the region. Each application keeps its own meaning of the operation's records.", "One governed model of the operation, delivered as code in a repository the operator owns.", 3),
    ("Decisions", "Whatever each application decides, under that application's rules.", "Agents act on rules the operator wrote, and a named person at the operator approves every decision that matters.", 4),
    ("Memory", "What the system learns stays with each service, if it is kept at all.", "Feedback and the record of decisions are kept by the operator, so each year of work improves its own system.", 3),
]


def vs_cloud(cta, goal):
    """Move 42 (21 Dec 2026): American sovereign AI compared with a sovereign cloud region, layer by layer, from the four tests of the definition; no vendor named; printable checklist."""
    rows = "".join(f'<tr><td data-label="Layer"><b>{e(l)}</b></td><td data-label="A sovereign cloud region">{e(c)}</td><td data-label="American sovereign AI">{e(a)}</td><td class="mono" data-label="Definition">Test {t}</td></tr>' for l, c, a, t in VS_CLOUD)
    table = ('<section class="wide" data-after><div class="reg stack vs-sheet"><table><thead><tr><th>Layer</th><th>A sovereign cloud region</th><th>American sovereign AI</th><th>Definition</th></tr></thead><tbody>'
             + rows + '</tbody></table></div></section>')
    check = ('<div class="faq vs-sheet" data-after><h3>The checklist, seven questions for an operator</h3><ol>'
             + "".join(f'<li><b>{e(l)}.</b> {e(a)} <span class="mono">Held: yes / no</span></li>' for l, c, a, t in VS_CLOUD)
             + '</ol><p class="mono">Prepared with americanstack.ai, American sovereign AI compared with sovereign cloud</p></div>'
             '<div class="cta"><button class="btn dark" type="button" onclick="try{if(window.gtag)gtag(\'event\',\'vs_cloud_printed\')}catch(x){}window.print()">Print the checklist</button>'
             '<a class="btn out" href="/contact/?start=' + urllib.parse.quote("Deploy: move from a sovereign cloud region to American sovereign AI") + '">Request a deployment</a></div>')
    faq = [("Is a sovereign cloud region American sovereign AI?",
            "Not by itself. A region decides where the data centre stands. American sovereign AI also needs the operator to hold American open weight models on hardware it controls, keep every record inside its perimeter, and have a named person approve every decision that matters."),
           ("Can an operator use both?",
            "Yes. A region can host work that passes the four tests when the operator holds the weights and the hardware. The tests are facts about the operator, not about the building.")]
    head = ld({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]})
    write("/american-sovereign-ai/vs-sovereign-cloud/", "American Sovereign AI vs Sovereign Cloud | American Stack",
          "American sovereign AI compared with a sovereign cloud region, layer by layer: models, weights, hardware, records, ontology, decisions and memory.",
          ("", "\n\n".join([
              hero("A comparison", "American sovereign AI and a sovereign cloud region.",
                   "A sovereign cloud region decides where the data centre stands. American sovereign AI decides who holds the weights, the hardware, the records and the decisions. Seven layers, compared from the four tests of the definition.", cta=False),
              sec("Layer by layer", "Where the region stops, <em>the operator holds the rest.</em>",
                  "Each row is written from one of the four tests of the definition. No vendor is named: the tests are facts about the operator."),
              table,
              sec("The checklist", "Seven questions. <em>All seven held.</em>",
                  "Print it and answer it for one operation. Every no is the next layer to bring inside your perimeter.", extra=check, cls="tint"),
              sec("Questions", "Two questions operators ask.", "", extra='<div class="faq" data-after>' + "".join(f"<h3>{e(q)}</h3><p>{e(a)}</p>" for q, a in faq) + '</div>'),
              sec("Read next", "The definition. <em>The models that pass the first test.</em>", "",
                  extra='<div class="cta" data-after><a class="btn dark" href="/american-sovereign-ai/">What American Sovereign AI means</a><a class="btn out" href="/american-sovereign-ai/definition/">The definition, version 1.0</a><a class="btn out" href="/american-open-weight-models/">The model register</a><a class="btn out" href="/deploy/">Deploy</a></div>', cls="tint"),
              goal, cta])), head=head)


if __name__ == "__main__":
    main()
