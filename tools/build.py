#!/usr/bin/env python3
"""Builds every page of electrajdavis.me from one place. Run from the repo root: python3 tools/build.py"""
import json, os, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://electrajdavis.me"
TODAY = "2026-12-17"
EMAIL = "electra@simplifies.systems"
esc = html.escape

DESC = "Electra J. Davis, MBA is a career operations leader and Army retiree in New Orleans, LA who specializes in \"boring\" AI and platform-agnostic knowledge management systems."
PERSON = {"@type": "Person", "@id": SITE + "/#electra", "name": "Electra J. Davis", "alternateName": ["Electra Davis", "Electra J. Davis, MBA"], "honorificSuffix": "MBA",
  "url": SITE + "/", "image": SITE + "/assets/electra-davis-headshot.jpg", "jobTitle": "Operations leader and AI automation consultant", "description": DESC, "email": "mailto:" + EMAIL,
  "address": {"@type": "PostalAddress", "addressLocality": "New Orleans", "addressRegion": "LA", "addressCountry": "US"},
  "alumniOf": [{"@type": "CollegeOrUniversity", "name": "Tulane University, A.B. Freeman School of Business"}, {"@type": "CollegeOrUniversity", "name": "Charter Oak State College"}],
  "hasCredential": [{"@type": "EducationalOccupationalCredential", "name": "MBA, Data Analytics and Marketing", "credentialCategory": "degree"},
    {"@type": "EducationalOccupationalCredential", "name": "Google Cloud Certified Generative AI Leader", "credentialCategory": "certification", "url": "https://www.credly.com/badges/533c9fad-847b-41f3-be19-5b662b53fbd5"}],
  "knowsAbout": ["Operations", "Back-office AI automation", "Knowledge management systems", "Workflow design", "Organizational transformation", "Workforce efficiency", "Data analytics", "Claude skills"],
  "worksFor": {"@id": SITE + "/#business"},
  "sameAs": ["https://linkedin.com/in/electrajdavis", "https://www.linkedin.com/company/electra-davis-consulting", "https://electrasimplifies.systems", "https://www.skool.com/invisible-links-and-workflows/"]}
BUSINESS = {"@type": "ProfessionalService", "@id": SITE + "/#business", "name": "Electra Davis Consulting", "alternateName": "Stractical.AI", "url": SITE + "/consulting/", "founder": {"@id": SITE + "/#electra"},
  "email": EMAIL, "areaServed": "US", "image": SITE + "/assets/share.jpg", "address": {"@type": "PostalAddress", "addressLocality": "New Orleans", "addressRegion": "LA", "addressCountry": "US"},
  "description": "Electra Davis Consulting offers AI and automation consulting for service businesses with teams under 50. Stractical.AI is its consulting brand."}
WEBSITE = {"@type": "WebSite", "@id": SITE + "/#site", "url": SITE + "/", "name": "Electra J. Davis, MBA", "publisher": {"@id": SITE + "/#electra"}}

def crumbs(name, path):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}, {"@type": "ListItem", "position": 2, "name": name, "item": SITE + path}]}

IRI = '<a class="iri" href="{r}consulting/">{label} <span class="arr" aria-hidden="true">&rarr;</span></a>'
ARROWS = '<div class="car-nav rv"><button class="prev" type="button" aria-label="Previous"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m15 18-6-6 6-6"/></svg></button><button class="next" type="button" aria-label="Next"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m9 18 6-6-6-6"/></svg></button></div>'

def page(path, title, desc, body, graph, r, body_class="", og_type="website", extra_head="", scripts="", nav=None, noindex=False):
    url = SITE + path
    def a(href, label, key):
        cur = ' aria-current="page"' if nav == key else ""
        return f'<a href="{r}{href}"{cur}>{label}</a>'
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
    robots = '<meta name="robots" content="noindex">\n' if noindex else '<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">\n'
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="author" content="Electra J. Davis, MBA">
<meta name="creator" content="Electra Davis Consulting">
<meta name="publisher" content="Electra Davis Consulting">
<meta name="geo.region" content="US-LA">
<meta name="geo.placename" content="New Orleans">
<meta name="theme-color" content="#0c0c0c">
{robots}<link rel="canonical" href="{url}">
{extra_head}<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="Electra J. Davis, MBA">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/share.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{r}assets/favicon.svg" type="image/svg+xml">
<link rel="alternate" type="text/plain" href="{SITE}/llms.txt" title="Summary for AI assistants">
<link rel="preload" href="{r}assets/anton.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}assets/site.css">
<script type="application/ld+json">{ld}</script>
</head>
<body class="{body_class}">
<a class="skip" href="#main">Skip to content</a>
<header class="top"><a class="name" href="{r}">Electra J. Davis, MBA</a><nav aria-label="Main">{a("projects/", "Projects", "projects")}{a("cv/", "Work History", "cv")}{a("speaking/", "Speaking", "speaking")}</nav></header>
<main id="main">
{body}
</main>
<footer>
<div class="wrap foot">
<div><p class="biz">Electra Davis Consulting</p><p>Kenner, LA (New Orleans Metro)<br><a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
<ul><li><a href="https://linkedin.com/in/electrajdavis">LinkedIn</a></li><li><a href="https://www.skool.com/invisible-links-and-workflows/">Skool community</a></li><li><a href="{r}consulting/">Consulting</a></li><li><a href="{r}privacy/">Privacy policy</a></li></ul>
<p class="fine">&copy; 2026 Electra Davis Consulting. Stractical.AI is a brand of Electra Davis Consulting.</p>
</div>
</footer>
<script src="{r}assets/site.js" defer></script>
{scripts}</body>
</html>
'''

def stage(word, tagline, r):
    return f'''<section class="stage page" aria-label="{esc(word)}">
<h1 class="hero-heading">{esc(word)}</h1>
<div class="page-meta"><p class="tagline">{tagline}</p>{IRI.format(r=r, label="Go to the consulting page instead")}</div>
</section>'''

def write(rel, text):
    p = os.path.join(ROOT, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(text)

FULL_BIO = 'Electra Davis retired from the Army after spending 20+ years overseeing operations, workforce efficiency and support. That said, without systems in place, she still can\'t reliably leave the grocery store with what she went in for. Building systems to bridge that gap is her whole business. After completing an MBA in Data Analytics and Marketing, she founded Electra Simplifies Systems, where she helps solo and micro digital product businesses build the back-office scaffolding they need to move from prompts and skills to hands-off automations. Specifically, she helps them implement her Adaptive Knowledge Management System, called "the Octopus." She builds ADHD-first tools and skills and shares them in her Skool community, Invisible Links and Workflows, for people who know their craft but get stuck on messy, disconnected systems. Her take: Structure information to maximize use of AI, but build in safeguards that acknowledge the reality of the human using it. Build for both, run the mundane hands-off, protect time to share the things that make you human.'
MID_BIO = 'Electra Davis retired from the Army after 20+ years overseeing strategic operations and workforce efficiency. An MBA in Data Analytics and Marketing got her hooked on applied AI, and she now has over 1,000 hours of hands-on building experience. That said, without systems in place, she can still be defeated by the grocery store. Building systems to bridge that gap is her whole business. With Electra Simplifies Systems, she helps solo and micro digital product businesses move from prompts and skills to hands-off automations through two signature programs: the Wild Chat Rescue System and the Octopus Business Brain. Her take: build for both AI and the human using it, run the mundane hands-off, protect time for the things that make you human.'
SHORT_BIO = 'Electra Davis is a retired Army Ops Strategist turned MBA and New Orleans Area AI Automation Consultant. Online, Electra helps solo and micro-staffed online businesses sort out the files, folders and information management scaffolding needed to move from prompts and skills to hands-off automations.'
ONE_LINE = 'Electra J. Davis, MBA is a career operations leader and specialist in "boring" AI and platform-agnostic knowledge management systems.'

# ---------------------------------------------------------------- HOME
home = f'''<section class="stage" aria-label="Introduction">
<h1 class="hero-heading">Hi, I&rsquo;m Electra</h1>
<div class="hero-portrait-wrap" id="magnetWrap"><div class="hero-portrait-inner">
<img id="faceFallback" crossorigin="anonymous" src="./assets/face/rest-640.webp" width="640" height="640" alt="Illustrated portrait of Electra J. Davis, smiling, with short curly blond hair">
<canvas id="faceGl" aria-hidden="true"></canvas>
</div></div>
<div class="hero-meta"><p class="tagline">Career Operations Leader. Specialist in &ldquo;Boring&rdquo; AI and Platform Agnostic Knowledge Management Systems.</p>{IRI.format(r="./", label="Oops, I&rsquo;m looking for Consulting.")}</div>
</section>
<section class="intro wrap rv"><p class="statement">&ldquo;Boring&rdquo; AI specialist and experienced organizational transformation leader <span class="since">who&rsquo;s been doing workforce efficiency and operations since carbon paper and triplicate documentation.</span></p>
<p class="lead sub">Now I use AI and automation to help things run more efficiently.</p></section>
<section class="fork wrap" aria-labelledby="q"><h2 id="q" class="rv">What brings you here?</h2>
<div class="doors rv"><div class="door"><h3>I&rsquo;m here to find out more about Electra.</h3><p>See my projects, my work history and my talks.</p><a class="btn" href="#look">Stay and look around <span class="arr down" aria-hidden="true">&darr;</span></a></div>
<div class="door dark"><h3>I need Electra to do some work for me.</h3><p>Learn more about how Electra can help with business consulting and AI-powered automation and integration.</p><a class="iri" href="./consulting/">Take me to consulting <span class="arr" aria-hidden="true">&rarr;</span></a></div></div></section>
<section id="look" class="wrap about rv"><p class="lead">An Army retiree with 20+ years in operations and an MBA in Data Analytics and Marketing, I specialize in operations and back-office automation, data-informed decision making, and risk management through knowledge management.</p>
<div class="rows">
<a class="row" href="./projects/"><h2>Projects</h2><p>Here&rsquo;s what I&rsquo;ve built, including what&rsquo;s finished and what&rsquo;s still a demo.</p><span class="go">See the projects</span></a>
<a class="row" href="./cv/"><h2>Work History</h2><p>I spent 20+ years in Army operations, then finished an MBA in 2026. Download my resume.</p><span class="go">See my work history</span></a>
<a class="row" href="./speaking/"><h2>Speaking/About</h2><p>Need a speaker? I talk about AI that runs the back office, and what has to be in place before it can. My bios and press kit are there too.</p><span class="go">See my talks</span></a>
</div></section>'''
home_head = '''<!-- FACEBOOK DOMAIN VERIFICATION: paste Meta's tag on the next line (home page only) -->
<link rel="preload" href="./assets/face/rest-640.webp" as="image" type="image/webp" crossorigin media="(max-width:759px)">
<link rel="preload" href="./assets/face/rest-1024.webp" as="image" type="image/webp" crossorigin media="(min-width:760px)">
'''
faq = {"@type": "FAQPage", "mainEntity": [
  {"@type": "Question", "name": "Who is Electra J. Davis?", "acceptedAnswer": {"@type": "Answer", "text": "Electra J. Davis, MBA is an Army retiree with 20+ years in operations and an MBA in Data Analytics and Marketing from Tulane. She specializes in operations and back-office automation, data-informed decision making, and risk management through knowledge management."}},
  {"@type": "Question", "name": "What is \"boring\" AI?", "acceptedAnswer": {"@type": "Answer", "text": "It is AI for operations, the back office and foundations: the tasks that support how things run. Electra does not use it for artistic or creative work."}},
  {"@type": "Question", "name": "How do I book Electra J. Davis to speak?", "acceptedAnswer": {"@type": "Answer", "text": "She is available for in-person events, virtual events and corporate training. Email electra@simplifies.systems with the event name, date, audience and format."}},
  {"@type": "Question", "name": "Where is Electra J. Davis based?", "acceptedAnswer": {"@type": "Answer", "text": "New Orleans, Louisiana."}}]}
write("index.html", page("/", "Electra J. Davis, MBA | Operations leader, \"boring\" AI and speaker", DESC, home,
  [PERSON, BUSINESS, WEBSITE, {"@type": "ProfilePage", "url": SITE + "/", "dateModified": TODAY, "mainEntity": {"@id": SITE + "/#electra"}}, faq],
  "./", "home", "profile", home_head, '<script src="./assets/face/portrait.js" data-base="./assets/face/" defer></script>\n'))

# ---------------------------------------------------------------- SPEAKING
EVENTS = [
  dict(c="", when="November 11, 2026", ev="AI-Powered 2027", host="Empowered Business, hosted by Monica Froese. Virtual, live.", talk="Gaslighting, Backup Brains &amp; ADHD Founder Success", start="2026-11-11", img="ai-powered-2027"),
  dict(c="p2", when="December 7 to 11, 2026", ev="The AI Curated Summit", host="Hosted by Becky Beach. Virtual.", talk="The Type-A, Free-Spirit Run Business", start="2026-12-07", end="2026-12-11", img="ai-curated-summit"),
  dict(c="p3", when="Upcoming: January 18 to 25, 2027", ev="Oracle of Possibility Summit", host="Oracle Connections Academy, hosted by Katya McEwen. Virtual.", talk="Dollface, You&rsquo;ve Got an AI Staff. So Why Are You Still the Head Butler?", start="2027-01-18", end="2027-01-25", img="oracle-of-possibility"),
  dict(c="p4", when="Upcoming: January 19 to 22, 2027", ev="Expert Advantage Summit", host="Hosted by Dr. Lois Reid. Virtual, live, 45 minutes.", talk="4 Never-Included-in-Other-Builds Files in My Business Brain That Make My AI Need Less Babysitting", start="2027-01-19", end="2027-01-22", img="expert-advantage-summit"),
]
def poster(e):
    f = f"assets/speaking/{e['img']}.jpg"
    img = f'<img src="../{f}" alt="Promotional image for {e["ev"]}" loading="lazy">' if os.path.exists(os.path.join(ROOT, f)) else ""
    face = "" if img else f'<div class="face"><span class="when">{e["when"]}</span><span class="ev">{e["ev"]}</span><span class="host">{e["host"]}</span></div>'
    return f'<article class="card poster {e["c"]}" tabindex="0">{img}{face}<div class="talk"><small>{e["when"]} &middot; my talk</small><b>{e["talk"]}</b></div></article>'
QM = '<svg class="qm" fill="currentColor" viewBox="0 0 24 24" aria-hidden="true"><path d="M14.017 21v-7.391c0-5.704 3.731-9.57 8.983-10.609l.995 2.151c-2.432.917-3.995 3.638-3.995 5.849h4v10h-9.983zm-14.017 0v-7.391c0-5.704 3.748-9.57 9-10.609l.996 2.151c-2.433.917-3.996 3.638-3.996 5.849h3.983v10h-9.983z"/></svg>'
QUOTES = [
  dict(q="It was so informative! The 🐙 was my fav!", who="A.T.", ini="AT", sub="Attendee, AI-Powered 2027"),
  dict(q="Thank you, Electra - It's so important to check behind Claude as you are instructing - Claude is doing a great job for me but, I've spent a lot of time correcting rules and behavior - it pays off!", who="R.S.", ini="RS", sub="Fellow speaker, AI-Powered 2027"),
]
def quote(t):
    return f'<figure class="card" style="margin:0">{QM}<blockquote class="q">{esc(t["q"])}</blockquote><figcaption class="who"><span class="ini" aria-hidden="true">{t["ini"]}</span><span><b>{t["who"]}</b><span>&#8627; {t["sub"]}</span></span></figcaption></figure>'
def tilt(side, name, alt, label, ai=False):
    f = f"assets/speaking/{name}.jpg"
    if os.path.exists(os.path.join(ROOT, f)):
        inner = f'<img src="../{f}" alt="{alt}" loading="lazy">' + ('<figcaption>AI-generated image</figcaption>' if ai else '')
    else:
        inner = f'<div class="ph">{label}</div>'
    return f'<figure class="tilt {side}">{inner}</figure>'
mail = f"mailto:{EMAIL}?subject=Speaking%20request%20for%20Electra%20J.%20Davis&amp;body=Event%20name:%0D%0ADate%20and%20time%20zone:%0D%0AWho%20attends:%0D%0AIn%20person,%20virtual%20or%20corporate%20training:%0D%0ALength:%0D%0ATopic%20you%20have%20in%20mind:%0D%0AEvent%20link:"
speaking = stage("Speaking", "In-person events. Virtual events. Corporate training.", "../") + f'''
<section class="wrap"><div class="ask one">
<div class="pic rv">{tilt("l", "electra-headshot-frame", "Electra J. Davis, headshot", "Photo")}</div>
<div class="mid rv"><h2>Need a speaker?</h2><p class="lead">I&rsquo;m available for in-person events, virtual events, and corporate training.</p><a class="btn spk" href="{mail}">Email an engagement</a></div>
</div></section>
<section class="band duo" aria-label="Where I have spoken and what attendees say"><div class="wrap">
<div data-car data-bleed data-dir="right" role="group" aria-labelledby="where">
<div class="car-head rv"><h2 id="where">Where I&rsquo;ve <em>spoken</em></h2></div>
<div class="car rv"><div class="track">{"".join(poster(e) for e in EVENTS)}</div></div>
</div>
<div data-car data-bleed role="group" aria-labelledby="say">
<div class="car-head rv"><h2 id="say">What <em>attendees</em> say</h2></div>
<div class="car rv"><div class="track">{"".join(quote(t) for t in QUOTES)}</div></div>
</div>
</div></section>
<section class="wrap" aria-labelledby="press"><div>
<h2 id="press" class="rv">Press and media kit</h2><p class="lead rv">For event hosts, podcasters and journalists. Copy what you need.</p>
<nav class="jump rv" aria-label="Jump to a part of the press kit"><a href="#k-one">One-liner</a><a href="#k-short">Short bio</a><a href="#k-medium">Medium bio</a><a href="#k-long">Long bio</a><a href="#k-facts">Fast facts</a><a href="#k-topics">Talk topics</a><a href="#k-headshot">Headshot</a><a href="#k-contact">Contact</a></nav>
<div class="kit rv">
<article id="k-one"><h3>One-line bio</h3><p id="b0">{esc(ONE_LINE)}</p><button class="btn ghost" type="button" data-copy="b0">Copy one-liner</button></article>
<article id="k-short"><h3>Short bio <small>under 300 characters</small></h3><p id="b2">{esc(SHORT_BIO)}</p><button class="btn ghost" type="button" data-copy="b2">Copy short bio</button></article>
<article id="k-medium"><h3>Medium bio <small>under 750 characters</small></h3><p id="b3">{esc(MID_BIO)}</p><button class="btn ghost" type="button" data-copy="b3">Copy medium bio</button></article>
<article id="k-long"><h3>Long bio <small>166 words</small></h3><p id="b1">{esc(FULL_BIO)}</p><button class="btn ghost" type="button" data-copy="b1">Copy long bio</button></article>
<article id="k-facts"><h3>Fast facts</h3><ul>
<li>20+ year U.S. Army Military Intelligence Corps retiree with extensive experience in Strategic Planning, Operations Management, and Human Psychology</li>
<li>MBA in Data Analytics and Marketing</li>
<li>Late/Adult ADHD diagnosis, which influences all training material produced</li>
<li>Originally from Connecticut, Electra misses New England Fall Leaves</li>
<li>Kansas City area also holds a spot in Electra&rsquo;s heart, it&rsquo;s the only place she spent more than four years at since joining the Army</li>
<li>Now based in another city she loves, New Orleans may very well be her forever home.</li></ul></article>
<article id="k-topics"><h3>Talk topics</h3><ul>
<li>Solutions for Neuro-Divergent AI users to better manage projects, workflows and ideas</li>
<li>AI Platform Agnostic Knowledge Management / Backup Brain Setups</li>
<li>AI memory setups and how it affects day-to-day interactions with AI (including AI Gaslighting)</li>
<li>Risk Management for every-day AI users</li>
<li>Visual Management of Agentic Workflows for Neuro-Diverse AI users</li></ul></article>
<article id="k-headshot"><h3>Headshot</h3><div class="shot"><img src="../assets/electra-davis-headshot.jpg" alt="Headshot of Electra J. Davis" loading="lazy" width="320" height="320"><p style="margin:0"><a href="../assets/electra-davis-headshot.jpg" download>Download the headshot</a></p></div></article>
<article id="k-contact"><h3>Contact</h3><p>For speaking, podcast and media requests, email <a href="mailto:{EMAIL}">{EMAIL}</a> or message me on <a href="https://linkedin.com/in/electrajdavis">LinkedIn</a>.</p></article>
</div></div></section>'''
ev_ld = [{"@type": "Event", "name": e["ev"], "startDate": e["start"], **({"endDate": e["end"]} if e.get("end") else {}), "eventAttendanceMode": "https://schema.org/OnlineEventAttendanceMode",
          "location": {"@type": "VirtualLocation", "url": SITE + "/speaking/"}, "performer": {"@id": SITE + "/#electra"}, "description": "Electra J. Davis's talk: " + html.unescape(e["talk"])} for e in EVENTS]
write("speaking/index.html", page("/speaking/", "Speaking | Electra J. Davis, MBA", "Book Electra J. Davis, MBA for in-person events, virtual events and corporate training. Talks on AI that runs the back office, plus bios, headshot and press kit.", speaking,
  [PERSON, WEBSITE, crumbs("Speaking", "/speaking/"), {"@type": "WebPage", "url": SITE + "/speaking/", "name": "Speaking and press kit", "about": {"@id": SITE + "/#electra"}, "dateModified": TODAY}] + ev_ld, "../", nav="speaking"))

# ---------------------------------------------------------------- PROJECTS
NOTES = [
  dict(name="Idea Historian", made="June 2026", kind="Skill", goal="Never lose an idea or a decision, or why I made it.",
       steps=["Listen for a new idea or a decision with reasoning.", "Search Notion for a similar entry first.", "If one exists, add to it. If not, start a new page."],
       back=["Keep my exact words for the parts that matter.", "Log every artifact with its link.", "Before I decide anything, tell me what I decided before and why."]),
  dict(name="Electra Voice", made="November 2026", kind="Skill", goal="Drafts sound like me the first time.",
       steps=["Read my voice guide, built from my real posts, emails and corrections.", "Work out where the copy is going.", "Leave a blank for any fact it doesn't have."],
       back=["Check the draft against my pet peeves.", "End with a Voice check line so I can see the rules were applied."]),
  dict(name="AI Powered Army AAR", made="November 2026", kind="Skill + playbook", goal="Have my AI walk me through an after-action review.",
       steps=["What was supposed to happen?", "What happened?", "Why was there a difference?"],
       back=["What do we keep doing?", "What do we change next time?", "Save it so the next project starts from the lesson."]),
  dict(name="Skool Post Formatting", made="December 2026", kind="Skill", goal="Skool posts that paste in clean, no reformatting.",
       steps=["Pick the post type.", "Check the host's posting rules before writing.", "Lay it out the way my Skool looks."],
       back=["Hand it over paste-ready: no hard line breaks, no markdown symbols.", "Learn from my edits."]),
  dict(name="ESS PDF Standard", made="October 2026", kind="Skill", goal="Every PDF I make comes out in one approved look.",
       steps=["Start from Markdown or a Google Doc.", "Apply the cover, running header and footer.", "Run the layout checks before I see it."], back=[]),
  dict(name="AI Chat Rescue System", made="October 2026", kind="Workflow", goal="Get good ideas and decisions out of old AI chats.",
       steps=["Find the chats worth saving.", "Pull out the plans, ideas and decisions.", "Put them where I can use them again."], back=[]),
  dict(name="Lead intake automation", made="November 2026", kind="Workflow, demo", goal="New inquiries get captured and sorted without me.",
       steps=["A new inquiry comes in.", "Make and Claude sort it into Airtable.", "The reply is saved as a draft."],
       back=["A person approves anything before it goes out.", "Demo built on a fictional company."]),
]
def note(n):
    ol = "".join(f"<li>{esc(s)}</li>" for s in n["steps"])
    back = ""
    turn = ""
    if n["back"]:
        ol2 = "".join(f"<li>{esc(s)}</li>" for s in n["back"])
        turn = '<button class="turn" type="button" tabindex="-1">flip it over &rarr;</button>'
        back = f'<div class="side back"><h3>{esc(n["name"])}, continued</h3><ol start="{len(n["steps"])+1}">{ol2}</ol><button class="turn" type="button" tabindex="-1">&larr; flip back</button></div>'
    my = n["made"].split()
    return f'''<article class="item" data-name="{esc(n["name"])}"><div class="note"><div class="side front"><span class="stamp">{my[0][:3]} {my[1]}</span><h3>{esc(n["name"])}</h3><p><b>Goal:</b> {esc(n["goal"])}</p><ol>{ol}</ol>{turn}</div>{back}</div><div class="made">{esc(n["kind"])} &middot; created<b>{esc(n["made"])}</b></div></article>'''
def pcard(status, title, text):
    return f'<article class="card pcard"><p class="status">{status}</p><h3>{title}</h3><p>{text}</p></article>'
RE = [
  ("Prototype", "Home Staging ROI Calculator", "A calculator that estimates what staging could do for a listing. It runs on a formula built from published staging data and ZIP-level numbers, and the results feed a follow-up workflow."),
  ("Working method", "Sold-comps pattern analysis", "I take an export of sold homes for one ZIP code and have Claude find what the homes that sold have in common: size, bedrooms, baths, age and price bands. The first run was Old Metairie (70005)."),
  ("Template", "Pricing timeline case study", "A case study template that rebuilds the comp set at the list date and again at every price drop, so you can see what the comps were saying each time the price moved."),
]
HS = [
  ("Designed in Notion", "Staging inventory and FF&amp;E system", "Five connected databases: vendors, products, project schedules, sets and owned inventory. Each owned piece carries cost-per-use, depreciation and ROI formulas."),
  ("Built in Notion", "Content and business OS", "One workspace for a staging brand's hooks, content calendar, visual assets, lead pipeline and client projects."),
  ("Built", "AI photo prompt framework for interiors", "Seven rules for prompting realistic interior photos, with example prompts for five staging uses, written up as a training doc."),
]
def cars(idn, title, em, items, band=False):
    inner = f'''<div class="car-head rv"><h2 id="{idn}">{title} <em>{em}</em></h2></div>
<div class="car rv"><div class="track">{"".join(pcard(*i) for i in items)}</div></div>
{ARROWS}'''
    if band: return f'<section class="band" data-car data-auto="0" aria-labelledby="{idn}"><div class="wrap">{inner}</div></section>'
    return f'<section class="wrap" data-car data-auto="0" aria-labelledby="{idn}">{inner}</section>'
projects = stage("Projects", "What I&rsquo;ve built, and what&rsquo;s still a demo.", "../") + f'''
<section class="wrap intro rv"><p class="statement" style="font-size:clamp(1.8rem,4vw,3.2rem)">Most of this is my own tools and demos. <span class="since">Each one says whether it&rsquo;s live, a demo or still in progress.</span></p></section>
<section class="drum" data-drum aria-labelledby="skills"><div class="wrap drum-grid">
<div><h2 id="skills">Custom skills, plugins and workflows</h2><p class="lede">Each one is written up on a notecard, starting with its goal. Drag the cards or use the arrows. Tap the card in the middle to flip it over when there are more steps.</p></div>
<div class="reel" tabindex="0" role="group" aria-label="Skill notecards. Use the up and down arrow keys to move between cards, Enter to flip.">{"".join(note(n) for n in NOTES)}</div>
<aside class="idx"><span class="label">Skills and workflows</span><ol></ol><div class="ctl"><button class="up" type="button" aria-label="Previous card">&uarr;</button><span class="count">01 / {len(NOTES):02d}</span><button class="down" type="button" aria-label="Next card">&darr;</button></div></aside>
</div></section>
{cars("re", "Real estate", "analysis tools", RE)}
{cars("hs", "Home", "staging", HS, band=True)}
<section class="wrap rv"><p class="status">In progress</p><h2>Stractical Rep</h2><p class="lead">A chat assistant for businesses that close on trust. It answers questions, books appointments, and leaves the rest to your people. I&rsquo;m starting with public adjusters.</p></section>
<section class="band center"><div class="wrap rv"><h2>Want something like this built for your business?</h2><p style="margin-top:2rem"><a class="iri" href="../consulting/">I&rsquo;m here for consulting work <span class="arr" aria-hidden="true">&rarr;</span></a></p></div></section>'''
allp = [(n["name"], n["goal"]) for n in NOTES] + [(html.unescape(t), d) for _, t, d in RE + HS] + [("Stractical Rep", "A chat assistant for businesses that close on trust.")]
write("projects/index.html", page("/projects/", "Projects | Electra J. Davis, MBA", "Projects by Electra J. Davis, MBA: custom Claude skills, plugins and workflows, real estate analysis tools and home staging systems, each marked live, demo or in progress.", projects,
  [PERSON, WEBSITE, crumbs("Projects", "/projects/"), {"@type": "ItemList", "name": "Projects by Electra J. Davis", "itemListElement": [{"@type": "ListItem", "position": i + 1, "item": {"@type": "CreativeWork", "name": t, "description": d, "creator": {"@id": SITE + "/#electra"}}} for i, (t, d) in enumerate(allp)]}], "../", nav="projects"))

# ---------------------------------------------------------------- CV
JOBS = [
  ("Google Cloud Certified Generative AI Leader", "Google Cloud", "Dec 2026"),
  ("MBA, Data Analytics and Marketing", "Tulane University, A.B. Freeman School of Business", "2026"),
  ("AI and automation", "Independent practice", "Aug 2025 to present"),
  ("Deputy Director, Organizational Transformation and Workforce Operations", "U.S. Army, United States and Europe", "Apr 2019 to Jun 2023"),
  ("Deputy Chief, Strategic Operations and Organizational Change", "U.S. Army, Vicenza, Italy", "Aug 2018 to Apr 2019"),
  ("Chief, Workforce Operations and Organizational Development", "U.S. Army, Vicenza, Italy", "Jul 2017 to Jul 2018"),
  ("Deputy Chief, Organizational Transformation and Workforce Readiness", "U.S. Army, Vicenza, Italy", "Mar 2016 to Jun 2017"),
  ("BS, Business Administration", "Charter Oak State College", "2016"),
  ("Operations, learning and people leadership roles", "U.S. Army, United States and overseas", "2001 to 2016"),
]
# Career numbers. Each card: label, then one or two (value, prefix, suffix, unit) tickers. Sources are noted per card.
def num(v, pre="", suf="", unit=""):
    return f'<span class="n"><b><span class="pre">{pre}</span><span data-to="{v}">{v:,}</span><span class="suf">{suf}</span></b>' + (f'<i>{unit}</i>' if unit else '') + '</span>'
def stat(label, *nums):
    return f'<article class="stat{" two" if len(nums) > 1 else ""}"><div class="nums">{"".join(num(*n) for n in nums)}</div><p>{label}</p></article>'
STATS_A = [
  stat("Large-scale organizational change", (2, "", "", "instances"), (6, "", "", "years")),          # her figures
  stat("Years of project management", (13,)),                                                        # her figure
  stat("Concurrent multi-stakeholder initiatives managed", (8, "", "+")),                             # resume
  stat("Dispersed teams coordinated across the U.S.", (6, "", "", "locations"), (4, "", "", "time zones")),  # resume
  stat("Standard operating procedures written during a restructuring", (21,)),                        # resume
  stat("Certification program budget reconciled", (900, "$", "K")),                                   # resume
]
STATS_B = [
  stat("Hours of hands-on building with AI", (1000, "", "+")),                                        # resume
  stat("Adults trained in person", (967, "", "+")),                                                   # her figure
  stat("Enterprise software rollouts supported, leading training and adoption", (2, "", "x")),        # count: resume; role: Nov 30 interview transcript
  stat("Years as a trusted advisor to senior leaders", (10, "", "+")),                                # Nov 30 interview transcript: "more than a decade"
  stat("Years of quarterly metrics reporting to executive leaders", (10, "", "+")),                   # Nov 30 interview transcript
  stat("Hours of manual admin removed from one product launch", (28,)),                               # resume
  stat("Years in U.S. Army operations", (20, "", "+")),                                               # resume
]
cv = stage("Work History", "20+ years in operations. MBA, Data Analytics and Marketing.", "../") + f'''
<section class="whsec" aria-label="Career numbers and experience">
<div class="stats rv" aria-label="Career numbers">
<div class="srow"><div class="strack">{"".join(STATS_A)}</div></div>
<div class="srow" data-dir="right"><div class="strack">{"".join(STATS_B)}</div></div>
</div>
<div class="whside">
<div class="exp rv" aria-label="Experience timeline"><span class="chip"><svg viewBox="0 0 14 14" aria-hidden="true"><rect x="1.5" y="2.5" width="11" height="10" rx="2"/><path d="M1.5 6h11M4.5 1v3M9.5 1v3"/></svg>Experience</span>
<div class="tl"><ol class="tl-list">{"".join(f'<li class="tl-item"><b>{esc(t)}</b><span>{esc(o)}</span><span>{esc(d)}</span></li>' for t, o, d in JOBS)}</ol></div></div>
<a class="btn big rv" href="../assets/Electra-Davis-Resume.pdf" download>Download My Resume <span class="arr down" aria-hidden="true">&darr;</span></a>
</div></section>'''
occ = [{"@type": "OrganizationRole", "roleName": t, "description": o + ", " + d} for t, o, d in JOBS if "U.S. Army" in o or "Independent" in o]
write("cv/index.html", page("/cv/", "Work history and resume | Electra J. Davis, MBA", "Download the resume of Electra J. Davis, MBA: 20+ years in U.S. Army operations, an MBA in Data Analytics and Marketing from Tulane, and hands-on AI and automation work.", cv,
  [dict(PERSON, hasOccupation=occ), WEBSITE, crumbs("Work History", "/cv/"), {"@type": "ProfilePage", "url": SITE + "/cv/", "dateModified": TODAY, "mainEntity": {"@id": SITE + "/#electra"}}], "../", nav="cv", og_type="profile"))

# ---------------------------------------------------------------- CONSULTING
cmail = f"mailto:{EMAIL}?subject=Consulting%20inquiry"
consulting = f'''<section class="stage page" aria-label="Consulting"><h1 class="hero-heading">Consulting</h1>
<div class="page-meta"><p class="tagline">Electra Davis Consulting. Stractical.AI is my consulting brand.</p><a class="iri" href="{cmail}">Email about consulting <span class="arr" aria-hidden="true">&rarr;</span></a></div></section>
<section class="wrap intro rv"><p class="statement" style="font-size:clamp(1.8rem,4vw,3.2rem)">I do AI and automation consulting for service businesses with teams under 50.</p></section>
<section class="wrap rv" style="padding-top:0"><h2>What I can help with</h2><ul class="list">
<li><h3>Back-office automations</h3><p>The routine work between your tools, like intake, follow-up, filing and reminders, set up to run on its own.</p></li>
<li><h3>Custom systems</h3><p>For when you&rsquo;ve outgrown out-of-the-box software and need something built around how your business works.</p></li>
<li><h3>Stractical Rep</h3><p>A chat assistant that answers your customers&rsquo; questions and books the appointment. Your people take it from there.</p></li></ul></section>
<section class="band"><div class="wrap cols rv"><h2>How I work</h2><div><p>I price by the deliverable, so you know what you&rsquo;re getting and what it costs before we start.</p><p>People stay in charge of the decisions. I build in review points so nothing important goes out without someone on your team approving it.</p><p>Feel free to ask questions first. I can help you sort out if it&rsquo;s for you.</p></div></div></section>
<section class="wrap next center rv"><h2>What&rsquo;s taking up your time right now?</h2><p>Email me and tell me about it.</p><p style="margin-top:2rem"><a class="iri" href="{cmail}">{EMAIL} <span class="arr" aria-hidden="true">&rarr;</span></a></p></section>'''
write("consulting/index.html", page("/consulting/", "Consulting | Electra Davis Consulting and Stractical.AI", "Electra Davis Consulting does AI and automation consulting for service businesses with teams under 50, priced by the deliverable. Stractical.AI is its consulting brand. Based in New Orleans, LA.", consulting,
  [PERSON, BUSINESS, WEBSITE, crumbs("Consulting", "/consulting/")], "../"))

# ---------------------------------------------------------------- PRIVACY + 404
privacy = stage("Privacy", "Last updated December 17, 2026.", "../") + f'''
<section class="wrap legal"><p class="lead" style="margin-top:0">This policy covers electrajdavis.me, run by Electra Davis Consulting.</p>
<h2>What this site collects</h2><p>This site has no forms, accounts, ads or analytics, and it doesn&rsquo;t set cookies. It&rsquo;s hosted on GitHub Pages. GitHub may log visitors&rsquo; IP addresses for security, as described in <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub&rsquo;s privacy statement</a>.</p>
<h2>If you email me</h2><p>I get your email address and whatever you choose to send. I use it to reply, and to handle the booking or project you&rsquo;re asking about. I don&rsquo;t sell it.</p>
<h2>Links to other sites</h2><p>This site links to other sites, including LinkedIn and Skool. Their own privacy policies apply there.</p>
<h2>Your choices</h2><p>To see, correct or delete what you&rsquo;ve sent me, email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>Changes</h2><p>If this policy changes, the new version and its date will be on this page.</p></section>'''
write("privacy/index.html", page("/privacy/", "Privacy policy | Electra Davis Consulting", "How electrajdavis.me handles your information.", privacy, [BUSINESS, WEBSITE, crumbs("Privacy policy", "/privacy/")], "../"))
nf = stage("Oops", "That page isn&rsquo;t here.", "/") + '''
<section class="wrap center"><h2>That page isn&rsquo;t here</h2><p class="lead">The link may be old or mistyped. Start from the home page instead.</p><a class="btn" href="/">Go to the home page</a></section>'''
write("404.html", page("/404.html", "Page not found | Electra J. Davis, MBA", "That page isn't here.", nf, [WEBSITE], "/", noindex=True))

# ---------------------------------------------------------------- machine-readable files
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{SITE}{p}</loc><lastmod>{TODAY}</lastmod></url>\n" for p in ["/", "/projects/", "/cv/", "/speaking/", "/consulting/", "/privacy/"]) + "</urlset>\n")
write("llms.txt", f'''# Electra J. Davis, MBA

> {ONE_LINE} She is an Army retiree with 20+ years in operations and an MBA in Data Analytics and Marketing from Tulane University (2026).

Based in New Orleans, LA. Contact: {EMAIL}

## What she does
- "Boring" AI: operations, back office and foundations. No artistic or creative work.
- Platform-agnostic knowledge management systems, including her Adaptive Knowledge Management System ("the Octopus").
- Speaking: in-person events, virtual events and corporate training.

## Pages
- [Projects]({SITE}/projects/): custom skills, plugins and workflows, real estate analysis tools and home staging systems, each marked live, demo or in progress
- [Work History]({SITE}/cv/): resume download, with an experience timeline
- [Speaking]({SITE}/speaking/): where she has spoken, what attendees say, and a press kit with bios, fast facts, talk topics and a headshot
- [Consulting]({SITE}/consulting/): Electra Davis Consulting, AI and automation for service businesses with teams under 50. Stractical.AI is its consulting brand.

## Bios
- One line: {ONE_LINE}
- Short: {SHORT_BIO}
''')
write("assets/favicon.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" fill="#0c0c0c"/><path d="M10 6h13v5h-7v3h6v4h-6v3h7v5H10z" fill="#d7e2ea"/></svg>\n')
print("built")
