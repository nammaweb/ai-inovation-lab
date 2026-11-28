# -*- coding: utf-8 -*-
"""Static site generator for nammaweb.com. Usage: python3 tools/build.py  (no dependencies)"""
import os, json, html, sys
sys.path.insert(0, os.path.dirname(__file__))
from content import *
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
IMG = {
 "team-with-guests":([640,1170],1170,1330),"logo-icon":([128,256],256,198),  # name: (widths, aspect w,h of largest)
 "founder-portrait":([480,900],900,1200),"founder-office":([640,1280],1280,720),"team-research-lab":([640,1280],1280,720),
 "computer-lab-session":([640,1280],1280,960),"college-session-projector":([640,1280],1280,720),"college-session-talk":([640,1280],1280,719),
 "college-group-photo":([640,1280],1280,720),"industry-event-audience":([640,1280],1280,960),"kgtti-skill-programme":([640,1146],1146,796),
 "branch-collage":([600,1200],1200,1597),"iso-21001-certificate":([640,1170],1170,1121),"startup-india-certificate":([640,1127],1127,812),
 "itbt-karnataka-logo":([300,554],554,554),"logo-full":([320,640],640,640),"logo-mark":([400,720],720,710)}
R = "@@R@@"; PAGES = []
e = html.escape
def u(p): return (R + p) if p else "@@H@@"
def img(name, alt, lazy=True, sizes="(max-width:700px) 100vw, 600px", cls=""):
    ws, w, h = IMG[name]
    ss = ", ".join(f"{R}images/{name}-{x}.webp {x}w" for x in ws)
    return f'<img src="{R}images/{name}-{ws[-1]}.webp" srcset="{ss}" sizes="{sizes}" width="{w}" height="{h}" alt="{e(alt)}"{" loading=\"lazy\" decoding=\"async\"" if lazy else " fetchpriority=\"high\""}{f" class=\"{cls}\"" if cls else ""}>'
def mail(a, label=None): return f'<a href="mailto:{a}">{label or a}</a>'
def apply_btn(k, cls="btn btn-s"):
    f = FORM[k]; return f'<a class="{cls}" href="{f[3]}" target="_blank" rel="noopener noreferrer">{e(f[2])}</a>'
def btn(label, href, cls="btn btn-p", ext=False):
    return f'<a class="{cls}" href="{href}"' + (' target="_blank" rel="noopener noreferrer"' if ext else '') + f'>{e(label)}</a>'
def faq(items): return "".join(f'<details class="faq"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in items)
def ul(items, cls="tick"): return f'<ul class="{cls}">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"
def card(title, text, link=None, label="Learn more", tag=None, tagc=""):
    t = f'<span class="tag {tagc}">{e(tag)}</span>' if tag else ""
    l = f'<a class="more" href="{link}">{label} →</a>' if link else ""
    return f'<div class="card">{t}<h3>{e(title)}</h3><p>{text}</p>{l}</div>'
def sec(title, inner, sub=None, cls=""):
    s = f'<p class="sub">{sub}</p>' if sub else ""
    h = f'<h2>{title}</h2>' if title else ""
    return f'<section class="s {cls}"><div class="wrap">{h}{s}{inner}</div></section>'
def vid(vid_id, title, short=True):
    th = f"https://i.ytimg.com/vi/{vid_id}/hqdefault.jpg"
    url = f"https://www.youtube.com/shorts/{vid_id}" if short else f"https://youtu.be/{vid_id}"
    st = "" if short else ' style="aspect-ratio:16/9"'
    return (f'<div><button class="vid" type="button" data-yt="{vid_id}" data-title="{e(title)}" aria-label="Play video: {e(title)}"{st}>'
            f'<img src="{th}" alt="" loading="lazy" width="480" height="360"><span class="play"></span></button>'
            f'<div class="vcap">{e(title)} · <a href="{url}" target="_blank" rel="noopener noreferrer">Watch on YouTube</a></div></div>')
def cta_band(h="Partner With Namma Web", p="Tell us about your institution, programme or project. We respond to every enquiry.", extra=""):
    return (f'<section class="s"><div class="wrap"><div class="cta-band"><h2>{h}</h2><p>{p}</p><div class="ctas">'
            f'{btn("Contact Namma Web", u("contact/"), "btn btn-s")}{btn("Connect With Founder", "mailto:"+EMAIL_FOUNDER, "btn btn-w")}{extra}</div></div></div></section>')
NAV = [("Sovereign AI","sovereign-ai/"),("Solutions","solutions/"),("Products","products/saraswathi-ai/"),
       ("Fellowships","fellowships/"),("College CoE","college-coe/"),("Impact","impact/elevate-shakthi/"),("About","about/"),("Contact","contact/")]
def header(cur):
    items = "".join(f'<li><a href="{u(h)}"{" aria-current=\"page\"" if cur and cur.startswith(h.split("/")[0]) else ""}>{n}</a></li>' for n, h in NAV)
    return (f'<a class="skip" href="#main">Skip to content</a><header class="top"><div class="wrap bar">'
      f'<a class="brand" href="{u("")}" aria-label="Namma Web home">{img("logo-icon","Namma Web logo",lazy=False,sizes="56px")}<span><b>Namma Web</b><small>Sovereign AI &amp; Deep-Tech</small></span></a>'
      f'<button class="menu-btn" aria-expanded="false" aria-controls="mainnav">Menu</button>'
      f'<nav class="main" id="mainnav" aria-label="Main"><ul>{items}<li><a class="btn btn-s btn-sm" href="{HIRING_URL}" target="_blank" rel="noopener noreferrer">Aptitude Test</a></li></ul></nav></div></header>')
def footer():
    br = "".join(f'<li><strong>{e(n)}</strong><br><a href="{m}" target="_blank" rel="noopener noreferrer">View on map</a></li>' for n, a, m, p in BRANCHES)
    return (f'<footer class="foot"><div class="wrap"><div class="fgrid"><div><span class="footlogo">{img("logo-full","Namma Web — Born to Innovate. Built to Inspire.",sizes="110px")}</span><p>Namma Web LLP · Indian Sovereign AI &amp; Deep-Tech company.<br>Intelligence. Independence. Impact.</p>'
      f'<p>Collaborations: {mail(EMAIL_INFO)}<br>Careers &amp; internships: {mail(EMAIL_HR)}<br>Founder: {mail(EMAIL_FOUNDER)}<br>Phone: <a href="tel:{PHONE_TEL}">{PHONE}</a></p></div>'
      f'<div><h3>Company</h3><ul><li><a href="{u("about/")}">About</a></li><li><a href="{u("founder/")}">Founder</a></li><li><a href="{u("recognition/")}">Recognition</a></li><li><a href="{u("gallery/")}">Gallery</a></li><li><a href="{u("locations/")}">Locations</a></li><li><a href="{u("careers/")}">Careers</a></li><li><a href="{u("contact/")}">Contact</a></li></ul></div>'
      f'<div><h3>Explore</h3><ul><li><a href="{u("sovereign-ai/")}">Sovereign AI</a></li><li><a href="{u("offline-ai/")}">Offline &amp; Edge AI</a></li><li><a href="{u("technology/4-bit-slm/")}">4-bit SLM</a></li><li><a href="{u("research-labs/")}">Research Labs</a></li><li><a href="{u("solutions/")}">Solutions</a></li><li><a href="{u("products/saraswathi-ai/")}">Saraswathi AI</a></li><li><a href="{u("products/shakthi-ai/")}">Shakthi AI</a></li><li><a href="{u("fellowships/")}">Fellowships</a></li><li><a href="{u("college-coe/")}">College CoE</a></li><li><a href="{HIRING_URL}" target="_blank" rel="noopener noreferrer">Aptitude / Placement Test</a></li><li><a href="{u("testimonials/")}">Testimonials</a></li><li><a href="{u("insights/")}">Insights</a></li></ul></div>'
      f'<div><h3>Branches</h3><ul>{br}</ul></div></div>'
      f'<div class="fine">© 2026 NAMMAWEB LLP. All rights reserved. · <a href="{u("privacy/")}">Privacy Policy</a> · <a href="{u("terms/")}">Terms</a> · Application forms are hosted on Google Forms.</div></div></footer>')
def page(path, title, desc, body, crumbs=None, extra_schema=None, cur=None, og="images/og-image.png", index=True):
    depth = len([p for p in path.split("/") if p]); rp = "../" * depth
    canon = SITE + "/" + (path.strip("/") + "/" if path.strip("/") else "")
    sch = [{"@context":"https://schema.org","@type":"WebPage","name":title,"description":desc,"url":canon,"isPartOf":{"@type":"WebSite","name":"Namma Web","url":SITE}}]
    if crumbs:
        sch.append({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":SITE+"/"+h} for i,(n,h) in enumerate([("Home","")]+crumbs)]})
    if path == "":
        sch.append({"@context":"https://schema.org","@type":"Organization","name":"Namma Web","legalName":"NAMMAWEB LLP","url":SITE,"logo":SITE+"/icons/icon-512.png","email":EMAIL_INFO,"telephone":PHONE,
          "slogan":"Building India's Sovereign AI Future.","founder":{"@type":"Person","name":"Mallikarjun S. Nandyal"},
          "address":{"@type":"PostalAddress","streetAddress":"111, 1st Main Rd, Nagara Bavi, Nalagadderanahalli","addressLocality":"Bengaluru","addressRegion":"Karnataka","postalCode":"560073","addressCountry":"IN"}})
        sch.append({"@context":"https://schema.org","@type":"WebSite","name":"Namma Web","url":SITE})
    if extra_schema: sch += extra_schema
    cr = ""
    if crumbs:
        parts = [f'<a href="{u("")}">Home</a>'] + [f'<a href="{u(h)}">{n}</a>' for n, h in crumbs[:-1]] + [e(crumbs[-1][0])]
        cr = '<nav class="crumbs" aria-label="Breadcrumb">' + " › ".join(parts) + "</nav>"
    body = body.replace("%%CRUMBS%%", cr)
    out = (f'<!doctype html><html lang="en-IN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
      f'<title>{e(title)}</title><meta name="description" content="{e(desc)}">'
      f'<link rel="canonical" href="{canon}">{"" if index else "<meta name=\"robots\" content=\"noindex\">"}<meta name="theme-color" content="#101C32">'
      f'<meta property="og:type" content="website"><meta property="og:site_name" content="Namma Web"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">'
      f'<meta property="og:url" content="{canon}"><meta property="og:image" content="{SITE}/{og}"><meta property="og:locale" content="en_IN">'
      f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{SITE}/{og}">'
      f'<link rel="icon" href="{R}favicon.ico" sizes="any"><link rel="icon" type="image/png" href="{R}icons/favicon-32.png"><link rel="apple-touch-icon" href="{R}icons/apple-touch-icon.png"><link rel="manifest" href="{R}manifest.webmanifest">'
      f'<link rel="stylesheet" href="{R}css/style.css">'
      + "".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in sch) +
      f'</head><body>{header(cur or path)}<main id="main">{body}</main>{footer()}<script src="{R}js/site.js" defer></script></body></html>')
    out = out.replace("@@H@@", rp or "./").replace("@@R@@", rp)
    fp = os.path.join(ROOT, path, "index.html") if path else os.path.join(ROOT, "index.html")
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, "w", encoding="utf-8").write(out)
    if index: PAGES.append(canon)
def hero(h1, lead, ctas="", kicker="", image=None):
    return (f'<section class="hero page-hero"><div class="wrap">%%CRUMBS%%' if not image else '') if False else ""
def phero(h1, lead, ctas="", kicker=""):
    k = f'<span class="kicker">{kicker}</span>' if kicker else ""
    return f'<section class="hero page-hero"><div class="wrap">%%CRUMBS%%{k}<h1>{h1}</h1><p class="lead">{lead}</p><div class="ctas">{ctas}</div></div></section>'
def recog_banner():
    return (f'<div class="win"><div class="tile">{img("itbt-karnataka-logo","Government of Karnataka Department of ITBT emblem",sizes="150px")}</div><div>'
      f'<div class="medal">★ Idea2PoC · ELEVATE SHAKTI 2026 · Winner</div><h2>Recognised by the Government of Karnataka</h2>'
      f'<p>Namma Web is listed among the winners in the Department of IT &amp; BT, Government of Karnataka announcement for ELEVATE SHAKTI 2026. Shakthi AI™ was selected under the Idea2PoC track.</p>'
      f'<div class="ctas">{btn("View official announcement", ELEVATE_URL, "btn btn-s", True)}{btn("All recognitions", u("recognition/"), "btn btn-w")}</div></div></div>')
DISC = '<div class="note"><strong>Content note:</strong> Items marked “to be confirmed” are placeholders pending approval by Namma Web. Nothing on this site should be read as a guarantee of outcome.</div>'

# ---------------- HOME ----------------
def home():
    prog_cards = "".join(card(f[1], PROG_DESC[f[0]], u(f"fellowships/{f[0]}/"), "View programme", "Fellowship", "b") for f in FORMS[:4])
    fig = lambda n, alt, cap: f'<figure>{img(n, alt, sizes="(max-width:700px) 50vw, 280px")}<figcaption>{cap}</figcaption></figure>'
    body = (f'<section class="hero"><div class="wrap grid2"><div><span class="kicker">Intelligence. Independence. Impact.</span><h1>Building India’s Sovereign AI Future.</h1>'
      f'<p class="lead">Namma Web is an Indian AI and Deep-Tech company developing privacy-first, secure and locally deployable artificial intelligence solutions for institutions, enterprises and communities.</p>'
      f'<div class="ctas">{btn("Explore Our AI Solutions", u("solutions/"), "btn btn-s")}{btn("Partner With Namma Web", u("contact/"), "btn btn-w")}{btn("Connect With Founder", "mailto:"+EMAIL_FOUNDER, "btn btn-w")}</div>'
      f'<p style="margin-top:18px;font-size:.92rem;color:#BFD3F5">Founder: {mail(EMAIL_FOUNDER)} · Collaborations: {mail(EMAIL_INFO)} · {PHONE}</p></div>'
      f'<figure class="hp-wrap">{img("founder-portrait","Mallikarjun S Nandyal, Founder and CEO of Namma Web, seated at his desk",lazy=False,sizes="(max-width:980px) 90vw, 380px")}<figcaption class="badge"><strong>Mallikarjun S Nandyal</strong><br>Founder &amp; CEO, Namma Web LLP</figcaption></figure></div></section>')
    body += sec("", recog_banner(), cls="alt")
    body += sec("Verified credentials", '<div class="grid g3">' +
      card("DPIIT-recognised startup", "NAMMAWEB LLP is recognised by the Department for Promotion of Industry and Internal Trade (Certificate No. DIPP199820).", u("recognition/"), "View certificate", "Verified", "g") +
      card("ISO 21001:2018", "Educational Organizations Management System, assessed by Anglia Compliance Group.", u("recognition/"), "View certificate", "Verified", "g") +
      card("ELEVATE SHAKTI 2026", "Idea2PoC winner listed in the Government of Karnataka Department of IT &amp; BT announcement.", u("recognition/"), "Details", "Verified", "g") + "</div>")
    body += sec("About Namma Web", f'<div class="split"><div><span class="logo-tile">{img("logo-full","Namma Web logo — Born to Innovate. Built to Inspire.",sizes="130px")}</span><p style="margin-top:16px">Namma Web LLP, incorporated in Bengaluru on 20 March 2025, builds offline and edge AI, Small Language Models and AI learning initiatives for schools, colleges, CSR partners and enterprises. It is led by Founder &amp; CEO Mallikarjun S Nandyal together with Director &amp; Co-Founder P. Dakshayani.</p>'
      f'<div class="ctas">{btn("About Namma Web", u("about/"), "btn btn-p")}{btn("Meet the Founder", u("founder/"), "btn btn-o")}{btn("Connect With Founder", "mailto:"+EMAIL_FOUNDER, "btn btn-s")}</div></div>'
      f'<figure>{img("branch-collage","Collage of the Namma Web Nelamangala branch signage, workspace and AI Research Associates",sizes="(max-width:700px) 100vw, 460px")}<figcaption>Nelamangala branch — signage, workspace and AI Research Associates.</figcaption></figure></div>', cls="alt")
    body += sec("Sovereign AI capabilities", '<div class="grid g3">' +
      card("Sovereign AI", "Data control, local processing and privacy-first AI architecture for Indian institutions.", u("sovereign-ai/")) +
      card("Offline AI &amp; Edge AI", "Run AI locally, close to the data, with or without internet access.", u("offline-ai/")) +
      card("Small Language Models &amp; 4-bit", "Efficient, quantised models that fit modest hardware. Trade-offs explained plainly.", u("technology/4-bit-slm/")) + "</div>")
    body += sec("Flagship products", '<div class="grid g2">' +
      card("Saraswathi AI™", "A 4-bit offline Small Language Model for schools — AI tutoring and school software on campus, without needing internet.", u("products/saraswathi-ai/"), "Product page", "Product") +
      card("Shakthi AI™", "Offline, multilingual health-screening support, nutrition education and impact tracking — Swasthya, Shiksha and Suraksha modules. Not a diagnostic tool.", u("products/shakthi-ai/"), "Product page", "Product") + "</div>", cls="alt")
    body += sec("", f'<div class="band"><div><h2>College Placement Cells &amp; Students</h2><p>Namma Web’s College Centre of Excellence (CoE) connects colleges and students to AI internships and placement pathways. Start with the Namma Web aptitude / college placement test.</p></div><div class="ctas" style="margin:0">{btn("Take the Aptitude Test", HIRING_URL, "btn btn-s", True)}{btn("College CoE details", u("college-coe/"), "btn btn-w")}</div></div>')
    body += sec("Solutions for institutions", '<div class="grid g3">' + "".join(card(v["name"], e(v["desc"]), u(f"solutions/{k}/")) for k, v in SOLUTIONS.items()) + "</div>", cls="alt")
    body += sec("Shakthi AI &amp; ELEVATE SHAKTI 2026", f'<div class="split"><div><p>Shakthi AI™ is Namma Web’s offline AI suite for adolescent and maternal anaemia awareness, screening support and tracking, built for CSR and District Mineral Foundation partnerships and selected under Idea2PoC – ELEVATE SHAKTI 2026. Outcomes are reported only when verified.</p>{btn("Explore the initiative", u("impact/elevate-shakthi/"), "btn btn-p")}</div>'
      f'<div class="vgrid" style="grid-template-columns:repeat(2,1fr)">{vid(ELEVATE_VIDEOS[0],"Elevate Shakti video 1")}{vid(ELEVATE_VIDEOS[1],"Elevate Shakti video 2")}</div></div>')
    body += sec("AI Fellowships &amp; Research Labs", f'<div class="grid g4">{prog_cards}</div><p style="margin-top:20px">{btn("Explore AI Fellowships", u("fellowships/"), "btn btn-s")} {btn("Research Labs", u("research-labs/"), "btn btn-o")}</p>', cls="alt")
    body += sec("In the field", '<div class="mosaic">' +
      fig("kgtti-skill-programme","Speaker at a government skill-development programme at KGTTI","Skill-development programme, KGTTI") +
      fig("college-group-photo","Namma Web AI session cohort with faculty and students","AI session with faculty and students") +
      fig("college-session-projector","Namma Web speaker presenting to college students","AI awareness session with students") +
      fig("industry-event-audience","Audience at an industry and community conclave in Bengaluru","Industry &amp; community conclave") + f'</div><p style="margin-top:16px">{btn("View full gallery", u("gallery/"), "btn btn-o")}</p>', "Real photographs from Namma Web sessions, labs and events.")
    body += sec("Inside our labs", '<div class="grid g3">' + fig("founder-office","Namma Web office workspace with the founder","Namma Web workspace") + fig("team-research-lab","Namma Web AI research lab team with identity lanyards","AI research lab team") + fig("computer-lab-session","Computer lab session with students and Namma Web team members","AI session in a computer lab") + "</div>", cls="alt")
    body += sec("Our locations", '<div class="grid g3">' + "".join(f'<div class="card"><h3>{e(n)}</h3><p>{e(a)}</p><a class="more" href="{m}" target="_blank" rel="noopener noreferrer">Open in Google Maps →</a></div>' for n, a, m, p in BRANCHES) + "</div>")
    body += sec("Student testimonials", '<div class="vgrid">' + "".join(vid(v, f"Student testimonial {i+1}", SHORTS.get(v, True)) for i, v in enumerate(TESTIMONIAL_VIDEOS[:4])) + f'</div><p style="margin-top:18px">{btn("See all testimonials", u("testimonials/"), "btn btn-o")}</p>', "Real student videos. No scripted or invented quotes.", "alt")
    body += sec("Founder", f'<div class="split"><figure style="max-width:360px">{img("founder-portrait","Mallikarjun S Nandyal, Founder and CEO of Namma Web",sizes="360px")}</figure><div><h3>Mallikarjun S Nandyal</h3><p>Founder, Director &amp; CEO — Chief AI Architect, Namma Web LLP.</p><p>Write to the founder directly: {mail(EMAIL_FOUNDER)}</p><div class="ctas">{btn("Founder profile", u("founder/"), "btn btn-p")}{btn("Connect With Founder", "mailto:"+EMAIL_FOUNDER, "btn btn-s")}</div></div></div>', cls="alt")
    body += sec("Insights", '<div class="grid g3">' + "".join(card(a["title"], e(a["desc"]), u(f"insights/{a['slug']}/"), "Read", a["cat"], "b") for a in ARTICLES) + "</div>")
    body += cta_band("Partner With Namma Web", "Collaborations, CSR, government and enterprise enquiries: info@nammaweb.com. Careers and internship applications: hr.recruitment.nammaweb@outlook.in.", btn("Email info@nammaweb.com", "mailto:"+EMAIL_INFO, "btn btn-w"))
    page("", "Namma Web | Sovereign AI & Deep-Tech Company in India", "Namma Web is an Indian Sovereign AI and Deep-Tech company focused on offline AI, private AI deployment, Edge AI, Small Language Models, research and institutional technology solutions.", body)
# ---------------- ABOUT / FOUNDER / RECOGNITION / LOCATIONS ----------------
def about():
    b = phero("About Namma Web", "An Indian Sovereign AI and Deep-Tech company based in Bengaluru, Karnataka.", btn("Partner With Namma Web", u("contact/"), "btn btn-s") + btn("Connect With Founder", "mailto:"+EMAIL_FOUNDER, "btn btn-w"), "Company")
    b += sec("Company overview", f'<div class="split"><div><p>NAMMAWEB LLP was incorporated as a Limited Liability Partnership on 20 March 2025 and is recognised as a startup by the Department for Promotion of Industry and Internal Trade (DPIIT). Namma Web develops privacy-first, locally deployable AI and runs AI learning, fellowship and research initiatives from hubs in Nagasandra &amp; Peenya, Kengeri and Nelamangala. Its ISO 21001:2018 registration covers website development, web design, educational services, IT services and digital solutions.</p>'
      f'<span class="logo-tile">{img("logo-full","Namma Web logo",sizes="130px")}</span></div><figure>{img("team-research-lab","The Namma Web AI research team with identity lanyards")}<figcaption>Namma Web AI research lab team.</figcaption></figure></div>')
    b += sec("Leadership", '<div class="grid g2">' + card("Mallikarjun S Nandyal", "Founder, Director, CEO &amp; Chief AI Architect. Ex-BEL engineer; creator of ECI Chatbot Mitra and oscilloscope/microscope automation systems; architect of Namma Web’s 4-bit offline Small Language Models.", u("founder/"), "Founder profile") + card("P. Dakshayani", "Director &amp; Co-Founder. Leads women-empowerment initiatives, Self-Help Group mobilisation and adolescent health outreach under Shakthi AI™.") + "</div><p class=\"sub\" style=\"margin-top:14px\">Namma Web describes itself as a women-led startup.</p>", cls="alt")
    b += sec("Vision and mission", '<div class="grid g2">' + card("Vision", "To help build India’s sovereign AI future — AI that Indian institutions can own, understand and trust.") + card("Mission", "To develop secure, privacy-first and locally deployable AI, and to widen access to AI learning and research across India.") + "</div>")
    b += sec("Technology philosophy", ul(["<strong>Privacy first:</strong> keep data under the owner’s control wherever possible.","<strong>Efficient by design:</strong> prefer small, optimised models that run on modest hardware.","<strong>Honest about limits:</strong> we state trade-offs rather than overclaim.","<strong>Impact oriented:</strong> technology should reach schools, communities and public institutions."]), cls="alt")
    b += sec("Recognition", recog_banner() + f'<p style="margin-top:14px">Also: DPIIT startup recognition (DIPP199820), ISO 21001:2018 and an FKCCI MANTHAN business-plan competition recognition. <a href="{u("recognition/")}">See certificates</a>.</p>')
    b += sec("Social impact", f'<p>Shakthi AI™ and the ELEVATE SHAKTI 2026 work focus on anaemia awareness and girls’ educational continuity. <a href="{u("impact/elevate-shakthi/")}">Read more</a>.</p>', cls="alt")
    b += cta_band()
    page("about", "About Namma Web | Indian Sovereign AI Company, Bengaluru", "About Namma Web (NAMMAWEB LLP): vision, mission, leadership, recognitions and social impact of an Indian sovereign AI and deep-tech company in Bengaluru.", b, [("About","about/")])
def founder():
    b = phero("Mallikarjun S Nandyal", "Founder, Director &amp; CEO — Chief AI Architect, Namma Web LLP", btn("Connect With Founder", "mailto:"+EMAIL_FOUNDER, "btn btn-s") + btn("About Namma Web", u("about/"), "btn btn-w"), "Founder &amp; Leadership")
    b += sec("Profile", f'<div class="split top"><figure style="max-width:420px">{img("founder-portrait","Mallikarjun S Nandyal, Founder and CEO of Namma Web, seated at his desk",lazy=False,sizes="420px")}</figure><div>'
      f'<p>Mallikarjun S Nandyal is the Founder, Director and CEO of Namma Web LLP, a Bengaluru-based Indian AI and deep-tech company working on sovereign AI, offline and edge AI, Small Language Models and AI learning initiatives. He is a former engineer at Bharat Electronics Limited (BEL) and serves as Namma Web’s Chief AI Architect.</p>'
      f'<p>He is the creator of ECI Chatbot Mitra and of oscilloscope and microscope automation systems, and the architect of Namma Web’s 4-bit offline Small Language Models, Saraswathi AI™ and Shakthi AI™. He co-leads the company with Director and Co-Founder P. Dakshayani.</p>'
      f'<h3>Vision for Indian Sovereign AI</h3><p>Namma Web’s direction is to build secure, privacy-first AI that Indian schools, hospitals and institutions can deploy and control locally.</p>'
      f'<h3>Contact the founder</h3><p>{mail(EMAIL_FOUNDER)}</p><p>{btn("Connect With Founder", "mailto:"+EMAIL_FOUNDER, "btn btn-p")}</p>'
      f'<div class="note"><strong>To be confirmed:</strong> academic qualifications, awards, publications, interviews and a LinkedIn link have not been supplied and are intentionally not stated.</div></div></div>')
    b += sec("In the field", f'<div class="grid g3"><figure>{img("kgtti-skill-programme","Speaker addressing a government skill-development programme at KGTTI")}<figcaption>Skill-development programme, KGTTI.</figcaption></figure><figure>{img("founder-office","Founder at the Namma Web workspace")}<figcaption>At the Namma Web workspace.</figcaption></figure><figure>{img("college-group-photo","Namma Web AI session with faculty and students")}<figcaption>AI session with faculty and students.</figcaption></figure></div>', cls="alt")
    b += cta_band("Connect With the Founder", "For partnerships, research collaboration and institutional enquiries.")
    per = [{"@context":"https://schema.org","@type":"Person","name":"Mallikarjun S Nandyal","alternateName":["Mallikarjun S. Nandyal","Mallikarjun Nandyal"],"jobTitle":"Founder, Director & CEO","worksFor":{"@type":"Organization","name":"Namma Web LLP","url":SITE},"email":EMAIL_FOUNDER,"image":SITE+"/images/founder-portrait-900.webp","url":SITE+"/founder/"}]
    page("founder", "Mallikarjun S Nandyal | Founder & CEO, Namma Web", "Mallikarjun S Nandyal is Founder, Director and CEO of Namma Web, an Indian sovereign AI and deep-tech company in Bengaluru. Contact the founder.", b, [("Founder","founder/")], per)
def recognition():
    b = phero("Recognition &amp; Certifications", "Verified recognitions held by Namma Web, shown with the supplied documents.", "", "Credibility")
    b += sec("Idea2PoC – ELEVATE SHAKTI 2026 — Winner", recog_banner() + '<p class="sub" style="margin-top:14px">Namma Web’s listing is in the Department’s published winners announcement. Please verify on the official page.</p>')
    b += sec("DPIIT Startup Recognition", f'<div class="split"><figure>{img("startup-india-certificate","DPIIT Certificate of Recognition for NAMMAWEB LLP, number DIPP199820")}</figure><div><ul class="tick"><li>Entity: NAMMAWEB LLP (LLP incorporated 20-03-2025)</li><li>Certificate No. DIPP199820</li><li>Issued 15-04-2025; valid up to 19-03-2035</li><li>Sector: Education / Skill Development (self-certified)</li></ul></div></div>', cls="alt")
    b += sec("ISO 21001:2018", f'<div class="split"><figure>{img("iso-21001-certificate","ISO 21001:2018 certificate of registration issued by Anglia Compliance Group to Namma Web")}</figure><div><ul class="tick"><li>Educational Organizations Management System</li><li>Assessed by Anglia Compliance Group</li><li>Activities: website development, web design services, educational services, IT services, digital solutions</li></ul></div></div>')
    b += cta_band()
    page("recognition", "Recognition & Certifications | Namma Web", "Namma Web recognitions: Idea2PoC ELEVATE SHAKTI 2026 winner, DPIIT-recognised startup and ISO 21001:2018 registration.", b, [("Recognition","recognition/")])
def locations():
    cards = "".join(f'<div class="card"><h3>{e(n)}</h3><p>{e(a)}</p>' + (f'<p>Phone: <a href="tel:{p.replace(" ","")}">{p}</a></p>' if p else "") + f'<a class="btn btn-p btn-sm" href="{m}" target="_blank" rel="noopener noreferrer">Open in Google Maps</a></div>' for n, a, m, p in BRANCHES)
    b = phero("Our Locations", "Namma Web hubs in Nagasandra &amp; Peenya, Nelamangala and Kengeri.", "", "Bengaluru · Karnataka")
    b += sec("Branches", f'<div class="grid g3">{cards}</div><p class="sub" style="margin-top:16px">Main phone: <a href="tel:{PHONE_TEL}">{PHONE}</a> · {mail(EMAIL_INFO)}</p>')
    b += sec("Nelamangala flagship lab", f'<div class="split"><figure>{img("branch-collage","Collage of Namma Web Nelamangala branch signage, workspaces and AI Research Associates",sizes="(max-width:700px) 100vw, 480px")}</figure><div><p>The Nelamangala branch sits next to Harsha International Public School. The collage shows the branch signage, workspaces and the Namma Web AI Research Associates team.</p><figure>{img("founder-office","Namma Web workspace")}<figcaption>Workspace.</figcaption></figure></div></div>', cls="alt")
    b += cta_band()
    local = [{"@context":"https://schema.org","@type":"Organization","name":"Namma Web","location":[{"@type":"Place","name":n,"address":a} for n, a, m, p in BRANCHES]}]
    page("locations", "Locations | Namma Web Hubs in Bengaluru and Nelamangala", "Namma Web locations: Nagasandra & Peenya, Nelamangala and Kengeri in Karnataka, with map links.", b, [("Locations","locations/")], local)
# ---------------- TECH PAGES ----------------
def tech_pages():
    cmp = ('<div class="scroll"><table><tr><th>Approach</th><th>Where inference runs</th><th>Data leaves your control?</th><th>Typical trade-off</th></tr>'
      '<tr><td>Public cloud AI</td><td>Provider’s data centres</td><td>Yes, sent to provider</td><td>Most capable models; least control</td></tr>'
      '<tr><td>Private AI</td><td>Your private cloud or servers</td><td>Under your governance</td><td>Setup and operating effort</td></tr>'
      '<tr><td>Offline AI</td><td>Local machine, no internet needed</td><td>No transmission required</td><td>Smaller models; limited by local hardware</td></tr>'
      '<tr><td>Edge AI</td><td>On or near the device</td><td>Stays at the edge</td><td>Tight memory and power budgets</td></tr></table></div>')
    b = phero("Sovereign AI for India", "What sovereign AI means, why Indian institutions need it, and how privacy-first architecture works in practice.", btn("Request Government AI Proposal", u("solutions/government/"), "btn btn-s") + btn("Book Technical Consultation", u("solutions/enterprise/"), "btn btn-w"), "Sovereign AI")
    b += sec("What is Sovereign AI?", "<p>Sovereign AI means operating AI under your own control: your data, your infrastructure and your governance. It includes data ownership, local data processing, private deployment and the ability to audit how a system behaves. It is a spectrum — every deployment should be assessed against real architecture and evidence, not slogans.</p>")
    b += sec("Public, private, offline and edge AI", cmp, cls="alt")
    b += sec("Key considerations", '<div class="grid g3">' + card("Data ownership", "Know where data is stored, who can access it and how it is deleted.") + card("Privacy-first architecture", "Minimise data collection; keep sensitive processing inside the institution’s boundary.") + card("Security", "Access control, logging, patching and model provenance matter as much as location. No deployment is secure by default.") + card("Language infrastructure", "Indian-language support needs careful model selection and evaluation.") + card("Efficient AI systems", "Small and quantised models can lower hardware cost.", u("technology/4-bit-slm/"), "4-bit SLM") + card("Government applications", "Document assistants, multilingual services and skilling — scoped with each department.", u("solutions/government/"), "Government") + "</div>")
    b += '<section class="s"><div class="wrap"><div class="note">Namma Web does not claim complete data sovereignty or security for any system without an architecture review and implementation evidence specific to that deployment.</div></div></section>' + cta_band()
    page("sovereign-ai", "Sovereign AI India | Private, Offline & Secure AI | Namma Web", "What sovereign AI means for Indian organisations: data ownership, local processing, private and offline AI, edge AI and secure AI infrastructure.", b, [("Sovereign AI","sovereign-ai/")])
    b = phero("Offline AI &amp; Edge AI", "Local AI inference for schools, institutions and enterprises — with or without internet.", btn("Book Technical Consultation", u("solutions/enterprise/"), "btn btn-s"), "Offline AI")
    b += sec("How it works", '<div class="grid g3">' + card("Offline inference", "The model runs on local hardware; prompts and documents need not leave the premises.") + card("Local deployment", "A server, workstation or lab computers host the model and any document index.") + card("Edge computing", "Processing happens on or near the device, useful in low-connectivity locations.") + "</div>")
    b += sec("Hardware and model optimisation", ul(["Memory (RAM/VRAM) is the main constraint: it decides which model sizes are practical.","Quantised small language models (see <a href=\"%s\">4-bit SLM</a>) reduce memory needs.","Local storage holds models and document indexes; plan backups.","Typical architecture: user interface → local inference server → local document store."] ) % u("technology/4-bit-slm/"), cls="alt")
    b += sec("Use cases", ul(["Offline AI assistance in schools and colleges","Private document Q&amp;A for institutions","AI in low-connectivity field locations","Secure internal assistants for enterprises"]))
    b += sec("Available vs proposed", '<div class="grid g2">' + card("Product in focus", "Saraswathi AI — offline-oriented educational AI. See the product page for current status.", u("products/saraswathi-ai/"), "Saraswathi AI", "Product") + card("Proposed capabilities", "Edge deployments and enterprise private AI are scoped per engagement and are proposals until a deployment is agreed.", None, "", "Proposed") + "</div>", cls="alt")
    b += cta_band()
    page("offline-ai", "Offline AI & Edge AI Solutions India | Local AI Inference | Namma Web", "Offline AI, on-device and edge AI for schools, institutions and enterprises in India: local inference, hardware needs and deployment architecture.", b, [("Offline AI","offline-ai/")])
    svg = ('<svg viewBox="0 0 520 190" role="img" aria-label="Weight memory for a 7 billion parameter model: about 14 GB at 16-bit and about 3.5 GB at 4-bit" width="100%" style="max-width:560px"><rect width="520" height="190" fill="#F3F6FA" rx="12"/>'
      '<text x="20" y="34" font-size="15" font-weight="700" fill="#101C32">Approx. weight memory, 7B-parameter model</text><rect x="20" y="56" width="440" height="32" fill="#2563EB" rx="4"/><text x="28" y="77" font-size="14" fill="#fff">16-bit: ≈ 14 GB</text>'
      '<rect x="20" y="104" width="110" height="32" fill="#F59E0B" rx="4"/><text x="28" y="125" font-size="14" fill="#101C32">4-bit: ≈ 3.5 GB</text><text x="20" y="166" font-size="12" fill="#5B6678">Excludes scales, KV cache and runtime overheads. Illustrative arithmetic, not a Namma Web benchmark.</text></svg>')
    b = phero("4-bit Small Language Models &amp; Model Optimisation", "A technical overview of SLMs, quantisation, trade-offs and local deployment.", btn("Explore Research Collaboration", u("research-labs/"), "btn btn-s"), "Technology")
    b += sec("Small Language Models and 4-bit quantisation", f'<div class="split"><div><p>Small Language Models (SLMs) have far fewer parameters than frontier models, so they fit on modest hardware. Quantisation stores weights in fewer bits; at 4-bit, weight memory is roughly one quarter of 16-bit.</p><p>4-bit quantisation can reduce memory needs, but does not guarantee identical accuracy or speed across models and hardware.</p></div><div>{svg}</div></div>')
    b += sec("Formats and methods", '<div class="scroll"><table><tr><th>Name</th><th>What it is</th></tr><tr><td>GPTQ</td><td>Post-training weight quantisation using second-order information, layer by layer.</td></tr><tr><td>AWQ</td><td>Activation-aware weight quantisation that protects the most important weights.</td></tr><tr><td>GGUF</td><td>A file format used by llama.cpp; includes several 4-bit schemes such as Q4_K variants, suited to CPU and mixed CPU/GPU inference.</td></tr><tr><td>NF4 (bitsandbytes)</td><td>4-bit data type commonly used for memory-efficient fine-tuning and inference.</td></tr></table></div>', cls="alt")
    b += sec("Trade-offs to evaluate", ul(["Accuracy: measure on your own tasks, including Indian-language tasks.","Latency and throughput: depend on kernels, hardware and batch size.","Memory: include KV cache and runtime overhead, not just weights.","Hardware support: not every device accelerates 4-bit equally."]))
    b += '<section class="s alt"><div class="wrap"><div class="note">Namma Web does not publish model benchmarks or hardware results on this page. Any such claims will be added only with supporting evidence.</div></div></section>' + cta_band()
    page("technology/4-bit-slm", "4-bit SLM & AI Model Quantisation | Namma Web Research", "Technical overview of Small Language Models, 4-bit quantisation (GPTQ, AWQ, GGUF), trade-offs and local deployment.", b, [("Technology","technology/4-bit-slm/"),("4-bit SLM","technology/4-bit-slm/")])

# ---------------- SOLUTIONS / PRODUCTS / RESEARCH ----------------
def solutions():
    b = phero("AI Solutions", "Sovereign, private and efficient AI for government, CSR, enterprise, healthcare, education and financial technology.", btn("Partner With Namma Web", u("contact/"), "btn btn-s"), "Solutions")
    b += sec("Choose your sector", '<div class="grid g3">' + "".join(card(v["name"], e(v["desc"]), u(f"solutions/{k}/")) for k, v in SOLUTIONS.items()) + "</div>")
    b += cta_band()
    page("solutions", "AI Solutions for Government, CSR & Enterprise | Namma Web", "Namma Web AI solutions for government, CSR, enterprise, healthcare, education and financial technology in India.", b, [("Solutions","solutions/")])
    for k, v in SOLUTIONS.items():
        b = phero(v["name"], e(v["desc"]), btn(v["cta"], u("contact/"), "btn btn-s") + btn("Connect With Founder", "mailto:"+EMAIL_FOUNDER, "btn btn-w"), "Solutions")
        b += sec("The challenge", f'<div class="split"><div><p>{e(v["problem"])}</p><h3>Our approach</h3><p>{e(v["approach"])}</p></div><figure>{img(v["img"], v["name"]+" — Namma Web photograph")}</figure></div>')
        b += sec("Capabilities", ul([e(x) for x in v["caps"]]), cls="alt")
        b += sec("Deployment and use cases", f'<div class="grid g2"><div class="card"><h3>Deployment possibilities</h3>{ul([e(x) for x in v["deploy"]])}</div><div class="card"><h3>Example use cases</h3>{ul([e(x) for x in v["uses"]])}</div></div><div class="note">Capabilities are proposed and scoped per engagement. They are not claims of completed deployments.</div>')
        b += sec("Implementation methodology", ul(["Discovery: objectives, data and constraints","Scoping: use cases, risks and success measures","Pilot: a small, evaluated deployment","Scale: rollout, training and reporting"]), cls="alt")
        b += sec("Frequently asked questions", faq(v["faq"]))
        b += cta_band(v["cta"], "Start with a short conversation.")
        page(f"solutions/{k}", f"{v['name']} | Namma Web", v["desc"], b, [("Solutions","solutions/"),(v["name"],f"solutions/{k}/")])
def products():
    spec = [
     ("saraswathi-ai","Saraswathi AI™","4-bit offline Small Language Model for schools","Saraswathi AI™ is Namma Web’s 4-bit offline Small Language Model for schools. It is designed to run on campus without an internet connection and to bring AI tutoring and school software together in one offline system.",
      ["Offline AI tutoring and assistance for students and teachers","School software in one place: ERP, attendance, exam evaluation, library, timetable and admin","Automated question-paper generation","NEP-aligned companion for ICSE, CBSE and Karnataka State Board","Designed for Government, aided and private schools","Built with minor-data privacy in mind (DPDP Act 2023 and POCSO considerations; compliance to be assessed per deployment)"],
      "These descriptions follow Namma Web’s current website. Deployment counts and school names are <strong>to be confirmed</strong> and are not stated here.", "Book School Offline AI Demo", "School Offline AI Demo", "education"),
     ("shakthi-ai","Shakthi AI™","Offline AI for anaemia awareness, screening support and tracking","Shakthi AI™ is Namma Web’s offline, multilingual AI suite for adolescent and maternal anaemia awareness, screening support and follow-up, selected under Idea2PoC – ELEVATE SHAKTI 2026.",
      ["<strong>Shakthi Swasthya:</strong> offline vernacular health-screening support and haemoglobin risk tracking for adolescent girls, pregnant women and health workers","<strong>Shakthi Shiksha:</strong> Kannada and regional-language nutrition education, IFA supplementation reminders and school wellness modules","<strong>Shakthi Suraksha:</strong> privacy-conscious health data handling, impact dashboards for CSR boards and DMF stakeholders, and follow-up alerts","Works in low-connectivity settings"],
      "<strong>Important:</strong> Shakthi AI supports awareness, screening and follow-up. It is not a medical diagnosis and does not replace a qualified clinician. Verified outcome figures are <strong>to be confirmed</strong>.", "Discuss CSR / DMF Partnership", "Shakthi AI CSR Partnership", "csr")]
    for slug, name, tag, desc, pts, extra, cta, subj, rel in spec:
        b = phero(name, tag, f'<a class="btn btn-s" href="mailto:{EMAIL_INFO}?subject={subj.replace(" ","%20")}">{cta}</a>' + btn("Connect With Founder", "mailto:"+EMAIL_FOUNDER, "btn btn-w"), "Flagship product")
        b += sec("Overview", f'<p>{desc}</p>' + ul(pts) + f'<div class="note">{extra}</div>')
        other = "shakthi-ai" if slug == "saraswathi-ai" else "saraswathi-ai"
        b += sec("Related", f'<p><a href="{u("products/"+other+"/")}">Our other product</a> · <a href="{u("offline-ai/")}">Offline AI</a> · <a href="{u("solutions/"+rel+"/")}">Related solutions</a></p>', cls="alt")
        b += cta_band("Talk to Namma Web", f"Collaborations: info@nammaweb.com · Phone {PHONE}")
        page(f"products/{slug}", f"{name} | Namma Web Flagship AI Product", desc, b, [("Products",f"products/{slug}/"),(name,f"products/{slug}/")])
def elevate():
    b = phero("ELEVATE SHAKTI 2026 &amp; Shakthi AI", "Shakthi AI™ supports anaemia awareness, screening support and girls’ continued education — selected under Idea2PoC – ELEVATE SHAKTI 2026.", btn("Discuss CSR Partnership", u("solutions/csr/"), "btn btn-s") + btn("Official announcement", ELEVATE_URL, "btn btn-w", True), "Social impact")
    b += sec("", recog_banner())
    b += sec("Videos", '<div class="vgrid">' + "".join(vid(v, f"Elevate Shakti video {i+1}") for i, v in enumerate(ELEVATE_VIDEOS)) + "</div>", cls="alt")
    b += sec("The initiative", '<div class="grid g3">' + card("Shakthi Swasthya", "Offline screening support and haemoglobin risk tracking, with referral to qualified professionals.") + card("Shakthi Shiksha", "Nutrition education and supplementation reminders in Kannada and regional languages, for schools and Anganwadi networks.") + card("Shakthi Suraksha", "Privacy-conscious data handling, dashboards for CSR boards and DMF stakeholders, and follow-up alerts.") + card("Rural community challenges", "Anaemia can affect health, energy and school attendance, particularly for adolescent girls.") + card("Educational continuity", "Supporting girls to stay in school and return to school.") + card("Impact measurement", "Only verified outcomes, with dates and evidence, will be reported.") + "</div>")
    b += '<section class="s"><div class="wrap"><div class="note">Namma Web does not claim that anaemia has been eradicated or that every beneficiary has returned to school. No medical claims are made; this work supports awareness, screening support and referral. Beneficiary privacy and dignity are protected. Verified results: <strong>to be confirmed</strong>.</div></div></section>' + cta_band("Support Shakthi AI", "CSR, DMF and institutional partners are welcome: info@nammaweb.com")
    page("impact/elevate-shakthi", "ELEVATE SHAKTI 2026 | Shakthi AI Anaemia Awareness | Namma Web", "ELEVATE SHAKTI 2026 winner Shakthi AI: offline AI supporting anaemia awareness, screening support and girls’ continued education in Karnataka.", b, [("Impact","impact/elevate-shakthi/"),("ELEVATE SHAKTI 2026","impact/elevate-shakthi/")])
def research():
    b = phero("Namma Web Advanced AI Research Labs", "Applied research and deployment in sovereign AI, Small Language Models, 4-bit quantisation, offline AI and edge AI.", btn("Explore Research Collaboration", u("contact/"), "btn btn-s") + btn("Explore AI Fellowships", u("fellowships/"), "btn btn-w"), "Research")
    b += sec("Research areas", '<div class="grid g3">' + "".join(card(t, d) for t, d in [("Sovereign AI","Privacy-first, locally controlled AI."),("Small Language Models","Compact models for local use."),("4-bit quantisation","Memory-efficient inference."),("Offline &amp; Edge AI","AI on local and edge hardware."),("Generative AI","Applied generative AI and responsible use."),("Fellowships &amp; workshops","Hands-on research exposure for students.")]) + "</div>")
    b += sec("The lab", f'<div class="grid g2"><figure>{img("team-research-lab","Namma Web AI Research Lab team members wearing identity lanyards")}<figcaption>Namma Web AI Research Lab team.</figcaption></figure><figure>{img("computer-lab-session","Computer lab session with students and Namma Web team members")}<figcaption>Computer lab session.</figcaption></figure></div><div class="note">No publications, patents, hardware specifications or benchmark results are claimed on this page.</div>', cls="alt")
    b += cta_band()
    page("research-labs", "Advanced AI Research Labs India | Namma Web", "Namma Web Advanced AI Research Labs: sovereign AI, small language models, 4-bit quantisation, offline and edge AI, with research fellowships.", b, [("Research Labs","research-labs/")])

# ---------------- FELLOWSHIPS / TESTIMONIALS / INSIGHTS ----------------
def fellowships():
    cards = "".join(f'<div class="card"><span class="tag b">Fellowship</span><h3>{e(f[1])}</h3><p>{PROG_DESC[f[0]]}</p>{apply_btn(f[0],"btn btn-s btn-sm")}<a class="more" style="margin-top:12px" href="{u("fellowships/"+f[0]+"/")}">Programme details →</a></div>' for f in FORMS)
    b = phero("AI Fellowships &amp; Initiatives", "AI Research Fellowships, workshops and internship fellowships for students and aspiring researchers.", btn("Take the Aptitude Test", HIRING_URL, "btn btn-s", True) + btn("College CoE", u("college-coe/"), "btn btn-w"), "Fellowships")
    b += sec("Programmes", f'<div class="grid g2">{cards}</div><div class="note">Selected fellows may be considered for opportunities at Namma Web and partner organisations such as InfiniTalent Pvt Ltd. No job or placement is guaranteed.</div>' + DISC)
    b += sec("Questions?", f'<p>Programme support: {mail(EMAIL_INFO)}. Internship applications and careers: {mail(EMAIL_HR)}. Applications are submitted through Google Forms; responses are stored in the form owner’s Google account.</p>', cls="alt")
    page("fellowships", "AI Fellowship Bangalore & India | AI Internship Fellowship | Namma Web", "Namma Web AI fellowships and initiatives: generative AI, FinTech AI, AI marketing, 15-day AI internship fellowship, NEET/CET/JEE and K-12 AI initiatives with application links.", b, [("Fellowships","fellowships/")])
    for f in FORMS:
        k, n, lab, url = f
        sup = PROG_EMAIL.get(k, EMAIL_INFO)
        b = phero(n, PROG_DESC[k], apply_btn(k), "AI Fellowship")
        b += sec("Programme details", '<div class="grid g2"><div class="card"><h3>Who can apply</h3><p>As specified on the application form. Eligibility: <strong>to be confirmed</strong>.</p></div><div class="card"><h3>Objectives</h3><p>Applied AI learning and project exposure. Detailed objectives: <strong>to be confirmed</strong>.</p></div><div class="card"><h3>Duration</h3><p>To be confirmed.</p></div><div class="card"><h3>Fees and certificates</h3><p>No fees, scholarships, certificates or placement guarantees are stated on this page. Please check the application form or ask us.</p></div></div>')
        b += sec("Apply", f'<p>{apply_btn(k)}</p><p>Support: {mail(sup)}</p><p><small>The button opens a Google Form in a new tab. Do not share sensitive personal data beyond what the form requests.</small></p>', cls="alt")
        b += sec("FAQ", faq([("Where is the application submitted?","On Google Forms, via the button above."),("Who do I contact?","Email "+sup+".")]))
        page(f"fellowships/{k}", f"{n} | AI Fellowship | Namma Web", PROG_DESC[k], b, [("Fellowships","fellowships/"),(n,f"fellowships/{k}/")])
def testimonials():
    b = phero("Student Testimonials", "Real student videos shared with Namma Web.", "", "Testimonials")
    b += sec("Video gallery", '<div class="vgrid">' + "".join(vid(v, f"Student testimonial {i+1}", SHORTS.get(v, True)) for i, v in enumerate(TESTIMONIAL_VIDEOS)) + '</div><p class="sub" style="margin-top:20px">Videos load only when played. No names, ratings or quotes have been added by us.</p>')
    b += cta_band("Explore AI Fellowships", "See how to apply.", btn("Fellowships", u("fellowships/"), "btn btn-w"))
    page("testimonials", "Student Testimonials | Namma Web AI Fellowships", "Watch real student testimonial videos from Namma Web AI fellowships and initiatives.", b, [("Testimonials","testimonials/")])
def insights():
    b = phero("Insights &amp; Knowledge Centre", "Plain-language explainers on sovereign AI, offline AI, SLMs and AI in education.", "", "Insights")
    b += sec("Latest", '<div class="grid g3">' + "".join(card(a["title"], e(a["desc"]), u(f"insights/{a['slug']}/"), "Read", a["cat"], "b") for a in ARTICLES) + "</div>")
    page("insights", "AI Insights | Sovereign AI, Offline AI, SLMs | Namma Web", "Namma Web insights on sovereign AI, offline AI, small language models, 4-bit quantisation and AI in education.", b, [("Insights","insights/")])
    for a in ARTICLES:
        rel = "".join(f'<li><a href="{u("insights/"+x["slug"]+"/")}">{e(x["title"])}</a></li>' for x in ARTICLES if x is not a)
        b = phero(a["title"], f'{a["cat"]} · Published {a["date"]} · Updated {a["date"]} · By Namma Web', "", "Insight")
        b += sec("", "".join(f"<p>{p}</p>" for p in a["body"]) + f'<p>Related: <a href="{u("sovereign-ai/")}">Sovereign AI</a> · <a href="{u("technology/4-bit-slm/")}">4-bit SLM</a></p><h3>Related articles</h3><ul>{rel}</ul>').replace("<h2></h2>", "")
        art = [{"@context":"https://schema.org","@type":"Article","headline":a["title"],"datePublished":a["date"],"dateModified":a["date"],"author":{"@type":"Organization","name":"Namma Web"},"publisher":{"@type":"Organization","name":"Namma Web"},"description":a["desc"]}]
        page(f"insights/{a['slug']}", a["title"][:62] + " | Namma Web" if len(a["title"]) < 50 else a["title"], a["desc"], b, [("Insights","insights/"),(a["cat"],f"insights/{a['slug']}/")], art)

def coe():
    b = phero("College Centre of Excellence &amp; Placement Test", "For college placement cells, principals, HODs and students: AI Centre of Excellence support, 6-month internships and the Namma Web aptitude / college placement test.", btn("Take the Aptitude Test", HIRING_URL, "btn btn-s", True) + btn("Email the CoE team", "mailto:"+EMAIL_INFO+"?subject=College%20CoE", "btn btn-w"), "Colleges &amp; students")
    b += sec("Aptitude / college placement test", f'<div class="band"><div><h2>Start with the aptitude test</h2><p>Students and placement cells can take the Namma Web aptitude / college placement test on the hiring portal. It opens in a new tab.</p></div><div class="ctas" style="margin:0">{btn("Take the Aptitude Test", HIRING_URL, "btn btn-s", True)}</div></div>')
    b += sec("For colleges", f'<div class="split"><div><p>Namma Web offers colleges an offline AI Centre of Excellence (CoE) model and a 6-month placement pipeline with Namma Web LLP and InfiniTalent Pvt Ltd. Commercial terms and setup requirements are agreed directly with each college.</p>{ul(["AI workshops, hackathons and faculty-development sessions","On-campus offline AI lab setup","Student internships and assessed placement pathways"])}<p>Placement cells: {mail(EMAIL_INFO)}</p></div><figure>{img("college-group-photo","Namma Web AI session cohort with college faculty and students")}<figcaption>AI session with faculty and students.</figcaption></figure></div>', cls="alt")
    b += sec("For students", f'<div class="grid g2">' + card("AI Research Internship", "For final-year BE/B.Tech, MCA, M.Sc and BCA students.") + card("College Internship (6 months)", "For BCA, B.Sc, BE, BBA and B.Com students.") + f'</div><p style="margin-top:16px">Internship applications: {mail(EMAIL_HR)}</p><div class="note">No job placement is guaranteed.</div>')
    b += cta_band("Take the Aptitude Test", "Begin your Namma Web college placement journey.", btn("Take the Aptitude Test", HIRING_URL, "btn btn-w", True))
    page("college-coe", "College Centre of Excellence & Aptitude Test | Namma Web", "Namma Web College Centre of Excellence: AI internships, placement pathways and the aptitude / college placement test for colleges and students.", b, [("College CoE","college-coe/")])
    page("aptitude-test", "Aptitude Test | Namma Web", "Redirecting to the Namma Web aptitude and college placement test.", f'<meta http-equiv="refresh" content="0; url={HIRING_URL}">' + phero("Aptitude Test", "Redirecting to the Namma Web hiring portal…", btn("Open the Aptitude Test", HIRING_URL, "btn btn-s"), ""), None, index=False)

def gallery():
    def f(n, alt, cap, cls=""):
        ws = IMG[n][0]
        return f'<figure class="{cls}"><a href="{R}images/{n}-{ws[-1]}.webp" target="_blank" rel="noopener noreferrer">{img(n, alt, sizes="(max-width:700px) 100vw, 300px")}</a><figcaption>{cap}</figcaption></figure>'
    b = phero("Photo Gallery", "Labs, sessions, events and certificates — real photographs from Namma Web.", "", "Gallery")
    b += sec("Founder, office &amp; labs", '<div class="pgrid">' + f("founder-portrait","Mallikarjun S Nandyal, Founder and CEO of Namma Web","Mallikarjun S Nandyal — Founder &amp; CEO","tall") + f("founder-office","Namma Web office workspace","Inside the Namma Web workspace") + f("branch-collage","Collage of the Nelamangala branch signage, workspace and AI Research Associates","Nelamangala branch — signage, workspace and AI Research Associates","tall") + f("team-research-lab","Namma Web AI research lab team with identity lanyards","AI research lab team") + f("computer-lab-session","Computer lab session with students and Namma Web team members","AI session in a computer lab") + "</div>")
    b += sec("Sessions &amp; events", '<div class="pgrid">' + f("kgtti-skill-programme","Speaker at a government skill-development programme at KGTTI","Skill-development programme, KGTTI") + f("college-session-projector","Namma Web speaker presenting to college students","AI awareness session with students") + f("college-session-talk","Namma Web speaker addressing students","AI awareness session with students") + f("college-group-photo","Namma Web AI session cohort with faculty and students","AI session with faculty and students") + f("industry-event-audience","Audience at an industry and community conclave in Bengaluru","Industry &amp; community conclave") + f("team-with-guests","Namma Web team members with guests","Namma Web team with guests","tall") + "</div>", cls="alt")
    b += sec("Certificates &amp; brand", '<div class="pgrid">' + f("startup-india-certificate","DPIIT Certificate of Recognition for NAMMAWEB LLP","DPIIT Startup India Certificate — DIPP199820") + f("iso-21001-certificate","ISO 21001:2018 certificate of registration for Namma Web","ISO 21001:2018 Certificate of Registration") + f("itbt-karnataka-logo","Government of Karnataka Department of ITBT emblem","Government of Karnataka — Department of ITBT") + f("logo-full","Namma Web logo — Born to Innovate. Built to Inspire.","Namma Web — Born to Innovate. Built to Inspire.") + "</div><p class=\"sub\" style=\"margin-top:14px\">Click any photo to view it larger.</p>")
    b += cta_band()
    page("gallery", "Photo Gallery | Namma Web Labs, Sessions & Certificates", "Photographs of Namma Web labs, AI sessions, events and certificates.", b, [("Gallery","gallery/")])

# ---------------- CAREERS / CONTACT / LEGAL / 404 ----------------
def careers():
    b = phero("Careers &amp; Internships", "Join Namma Web’s AI research, technology and growth teams. Careers and internship applications go to our recruitment team.", f'<a class="btn btn-s" href="mailto:{EMAIL_HR}?subject=Application">Send Your Application</a>' + btn("Take the Aptitude Test", HIRING_URL, "btn btn-w", True), "Careers")
    b += sec("Opportunities", '<div class="grid g3">' + card("AI Research Internship", "Applied LLM fine-tuning, offline RAG and agentic AI evaluation inside the Namma Web research labs. Suited to final-year BE/B.Tech, MCA, M.Sc and BCA students.", None, "", "Research track") + card("College Internship (6 months)", "University-compliant internship for BCA, B.Sc, BE, BBA and B.Com students.", u("college-coe/"), "College CoE", "Internship") + card("General Internship Program", "Rotational 6-month internships across AI engineering, AI marketing, business development and academic alliances.", None, "", "Internship") + card("AI Academic Alliance Partner", "Full-time role onboarding schools, PU colleges and universities into Namma Web programmes.", None, "", "Full-time") + card("Executive Assistant", "Full-time role in Bengaluru supporting the CEO and Director’s office.", None, "", "Full-time") + card("General application", "Technology, research and marketing candidates are welcome to apply.") + "</div>" + '<div class="note">No job placement is guaranteed. Vacancies follow Namma Web’s current website and may change.</div>')
    b += sec("How to apply", f'<p>Email your CV and a short note to {mail(EMAIL_HR)}, or take the aptitude test first.</p><p><a class="btn btn-p" href="mailto:{EMAIL_HR}?subject=Application">Send Your Application</a> {btn("Take the Aptitude Test", HIRING_URL, "btn btn-o", True)}</p><p>Collaboration enquiries (not job applications): {mail(EMAIL_INFO)}</p>', cls="alt")
    page("careers", "Careers & AI Internships | Namma Web Bengaluru", "Careers and AI internship opportunities at Namma Web: send your application to the recruitment team or take the aptitude test.", b, [("Careers","careers/")])
def contact():
    rows = [("Government and public-sector enquiries",EMAIL_INFO,"Request Government AI Proposal"),("CSR / DMF and social-impact partnerships",EMAIL_INFO,"Discuss CSR Partnership"),("Enterprise AI enquiries",EMAIL_INFO,"Book Technical Consultation"),("Research collaboration",EMAIL_INFO,"Explore Research Collaboration"),("Schools, colleges and CoE",EMAIL_INFO,"Contact Namma Web"),("Careers and internship applications",EMAIL_HR,"Send Your Application"),("Founder communication",EMAIL_FOUNDER,"Connect With Founder")]
    cards = ""
    for t, m, l in rows:
        cards += f'<div class="card"><h3>{t}</h3><p>{m}</p><a class="btn btn-p btn-sm" href="mailto:{m}?subject={e(t).replace(" ","%20")}">{l}</a></div>'
    cards += f'<div class="card"><h3>Fellowship applications</h3><p>Apply through Google Forms</p><a class="btn btn-p btn-sm" href="{u("fellowships/")}">Explore AI Fellowships</a></div>'
    cards += f'<div class="card"><h3>Aptitude / placement test</h3><p>Colleges and students</p><a class="btn btn-s btn-sm" href="{HIRING_URL}" target="_blank" rel="noopener noreferrer">Take the Aptitude Test</a></div>'
    cards += f'<div class="card"><h3>Phone</h3><p>{PHONE}</p><a class="btn btn-p btn-sm" href="tel:{PHONE_TEL}">Call Namma Web</a></div>'
    b = phero("Contact Namma Web", "Collaborations go to info@nammaweb.com. Careers and internship applications go to hr.recruitment.nammaweb@outlook.in.", "", "Contact")
    b += sec("Enquiries", f'<div class="grid g3">{cards}</div>')
    b += sec("Visit us", '<div class="grid g3">' + "".join(f'<div class="card"><h3>{e(n)}</h3><p>{e(a)}</p><a href="{m}" target="_blank" rel="noopener noreferrer">Open in Maps</a></div>' for n, a, m, p in BRANCHES) + "</div>", cls="alt")
    page("contact", "Contact Namma Web | Government, CSR, Enterprise & Research Enquiries", "Contact Namma Web for government, CSR, enterprise, research, careers and founder enquiries. Phone, email and branch maps.", b, [("Contact","contact/")])
def legal():
    b = phero("Privacy Policy", "How this website handles information.", "", "Legal")
    b += sec("", "<p>This website is static and does not run its own user database. Contact links open your email app. Fellowship application buttons open Google Forms; data you enter there is collected and stored in the Google account that owns each form and is subject to Google’s terms.</p><p>YouTube videos load only after you press play, using YouTube’s privacy-enhanced domain; YouTube may set cookies at that point. Thumbnails are loaded from YouTube’s image servers.</p><p>Students and minors: please involve a parent or guardian before submitting personal information. We do not claim compliance with any specific data-protection law on this page; a formal assessment is pending.</p><p>Contact: " + mail(EMAIL_INFO) + "</p>").replace("<h2></h2>", "")
    page("privacy", "Privacy Policy | Namma Web", "Namma Web privacy policy: contact, Google Forms and YouTube embeds.", b, [("Privacy Policy","privacy/")])
    b = phero("Terms &amp; Conditions", "Terms for using this website.", "", "Legal")
    b += sec("", "<p>Information on this website is provided for general purposes and may change. Descriptions of solutions are proposals unless stated as products. Health initiatives support awareness and screening and are not medical advice. Fellowship details, fees and eligibility are as stated on the relevant application form. External sites are governed by their own terms.</p>").replace("<h2></h2>", "")
    page("terms", "Terms & Conditions | Namma Web", "Terms and conditions for using the Namma Web website.", b, [("Terms","terms/")])
    b = phero("Page not found", "The page you were looking for does not exist.", btn("Go to homepage", "/", "btn btn-s"), "404")
    page("404x", "Page not found | Namma Web", "Page not found.", b, None, index=False)

for fn in (home, about, founder, recognition, locations, tech_pages, solutions, products, elevate, research, fellowships, testimonials, insights, coe, gallery, careers, contact, legal): fn()
# 404.html at root (absolute asset paths so it works at any URL)
s = open(os.path.join(ROOT, "404x", "index.html"), encoding="utf-8").read().replace('../css', '/css').replace('../js', '/js').replace('../images', '/images').replace('../icons', '/icons').replace('../favicon', '/favicon').replace('../manifest', '/manifest')
import re, shutil
s = re.sub(r'href="(\.\./)+', 'href="/', s)
open(os.path.join(ROOT, "404.html"), "w", encoding="utf-8").write(s); shutil.rmtree(os.path.join(ROOT, "404x"))
sm = '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{p}</loc><lastmod>2026-11-28</lastmod></url>" for p in sorted(PAGES)) + "</urlset>"
open(os.path.join(ROOT, "sitemap.xml"), "w").write(sm)
open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
json.dump({"name":"Namma Web","short_name":"Namma Web","start_url":"/","display":"standalone","background_color":"#ffffff","theme_color":"#101C32","icons":[{"src":"/icons/icon-192.png","sizes":"192x192","type":"image/png"},{"src":"/icons/icon-512.png","sizes":"512x512","type":"image/png"}]}, open(os.path.join(ROOT, "manifest.webmanifest"), "w"))
json.dump([{"id":f[0],"programme":f[1],"button":f[2],"url":f[3]} for f in FORMS], open(os.path.join(ROOT, "config", "forms.json"), "w"), indent=2, ensure_ascii=False)
print(len(PAGES), "pages built")
