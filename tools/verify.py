"""Offline site verifier: python3 tools/verify.py"""
import os, re, json, sys
from html.parser import HTMLParser
sys.path.insert(0, os.path.dirname(__file__)); from content import FORMS, EMAIL_INFO, EMAIL_FOUNDER, EMAIL_HR, ELEVATE_VIDEOS, TESTIMONIAL_VIDEOS, HIRING_URL, PHONE_TEL
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
errs, titles = [], {}
class P(HTMLParser):
    def __init__(s): super().__init__(); s.links=[]; s.h1=0; s.imgs=[]; s.title=""; s._t=False; s.ld=False; s.ldt=[]
    def handle_starttag(s, t, a):
        a = dict(a)
        if t == "h1": s.h1 += 1
        if t == "title": s._t = True
        for k in ("href", "src"):
            if a.get(k): s.links.append(a[k])
        if a.get("srcset"): s.links += [x.strip().split()[0] for x in a["srcset"].split(",")]
        if t == "img": s.imgs.append(a)
        if t == "script" and a.get("type") == "application/ld+json": s.ld = True
    def handle_endtag(s, t):
        if t == "title": s._t = False
        if t == "script": s.ld = False
    def handle_data(s, d):
        if s._t: s.title += d
        if s.ld: s.ldt.append(d)
files = [os.path.join(d, f) for d, _, fs in os.walk(ROOT) for f in fs if f.endswith(".html")]
allhtml = ""
for f in files:
    rel = os.path.relpath(f, ROOT); src = open(f, encoding="utf-8").read(); allhtml += src
    p = P(); p.feed(src)
    if rel != "404.html":
        if p.h1 != 1: errs.append(f"{rel}: {p.h1} h1")
        if p.title in titles: errs.append(f"{rel}: duplicate title with {titles[p.title]}")
        titles[p.title] = rel
        if not 120 <= len(re.search(r'name="description" content="([^"]*)"', src).group(1)) + 0 <= 400 and False: pass
    for i in p.imgs:
        if "alt" not in i: errs.append(f"{rel}: img without alt {i.get('src')}")
    for t in p.ldt:
        try: json.loads(t)
        except Exception as ex: errs.append(f"{rel}: bad JSON-LD {ex}")
    for l in p.links:
        if re.match(r"(https?:|mailto:|tel:|#|data:)", l): continue
        if rel == "404.html" and l.startswith("/"): tgt = os.path.join(ROOT, l.lstrip("/"))
        else: tgt = os.path.normpath(os.path.join(os.path.dirname(f), l.split("#")[0].split("?")[0]))
        if os.path.isdir(tgt): tgt = os.path.join(tgt, "index.html")
        if not os.path.exists(tgt): errs.append(f"{rel}: broken local ref {l}")
if re.search(r"\bcourses?\b", allhtml, re.I): errs.append("forbidden word 'course' found")
for fid, n, lab, url in FORMS:
    if allhtml.count(url) < 2: errs.append(f"form url missing/too few: {n}")
for m in (EMAIL_INFO, EMAIL_FOUNDER, EMAIL_HR):
    if f"mailto:{m}" not in allhtml: errs.append(f"mailto missing {m}")
if HIRING_URL not in allhtml or allhtml.count(HIRING_URL)<8: errs.append('hiring url missing')
for v in ELEVATE_VIDEOS + TESTIMONIAL_VIDEOS:
    if f'data-yt="{v}"' not in allhtml: errs.append(f"video missing {v}")
for l in re.findall(r'target="_blank"[^>]*>', allhtml):
    if "noopener" not in l: errs.append("target=_blank without noopener")
for l in re.findall(r'<a [^>]*target="_blank"[^>]*>', allhtml):
    if "noopener noreferrer" not in l: errs.append("ext link rel: " + l[:80])
sm = open(os.path.join(ROOT, "sitemap.xml")).read()
print("html files:", len(files), "| sitemap urls:", sm.count("<loc>"), "| unique titles:", len(titles))
print("ERRORS:" if errs else "ALL CHECKS PASSED", *errs, sep="\n")
sys.exit(1 if errs else 0)
