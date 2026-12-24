"""Generate the static portfolio. Run this file with Python 3.11+."""
from pathlib import Path
from html import escape as esc
from urllib.parse import urlsplit
from html.parser import HTMLParser
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs"
ORIGIN = "https://csinga.github.io"
GH = "https://github.com/csinga"
LI = "https://www.linkedin.com/in/cedric-singa-57761044/"
EMAIL = "csingapay&#64;gmail.com"
projects = json.loads((ROOT/"tools/projects.json").read_text())
by_key = {p["key"]:p for p in projects}
order = "facet manhattan open-cities coast jackson malaria napa virunga nj-care loss denver ndjili kivu bas-uele imagery planning maringa fire chester tshopo cumberland westmoreland burlington texas".split()
assert set(order)==set(by_key) and len(set(order))==len(projects)
plates = [im for p in projects for im in p["images"]]
urls = []


def url(key):
    return f"/projects/{key}/"


def save(path, content):
    dst = OUT/path
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(content.strip()+"\n", encoding="utf-8")


def page(path, title, content, description, cover="virunga-1", section="", extra_head=""):
    canonical = ORIGIN+"/"+path
    urls.append(canonical)
    def link(label,href):
        current = ' aria-current="page"' if section==label else ""
        return f'<a href="{href}"{current}>{label}</a>'
    title = esc(title)
    save(path+"index.html", f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} | Cedric Singa</title>
<meta name="description" content="{esc(description)}">
<meta name="author" content="Cedric Singa">
<meta property="og:title" content="{title} | Cedric Singa"><meta property="og:description" content="{esc(description)}">
<meta property="og:image" content="{ORIGIN}/previews/{cover}.jpg"><meta property="og:url" content="{canonical}">
<link rel="canonical" href="{canonical}"><link rel="icon" href="/mark.svg"><link rel="stylesheet" href="/style.css">
<script src="/site.js" defer></script>{extra_head}</head>
<body><a class="skip" href="#content">Skip to content</a>
<header><div class="wrap bar"><a class="brand" href="/"><img width="37" height="37" src="/mark.svg" alt="">Cedric Singa</a>
<nav aria-label="Main">{link("Projects","/#projects")}{link("About","/about/")}{link("Contact","/contact/")}<a class="gh" href="{GH}">GitHub <span aria-hidden="true">↗</span></a></nav></div></header>
<main id="content">{content}</main>
<footer><div class="wrap foot"><span>© 2026 Cedric Singa</span><a href="{LI}">LinkedIn ↗</a><a href="{GH}">GitHub ↗</a><a href="/contact/">Contact</a><a href="/privacy/">Privacy</a><a href="/accessibility/">Accessibility</a></div></footer>
</body></html>""")


def card(p):
    im = p["images"][0]
    label = p["theme"] + (" · 3D flight" if "flight" in p else "")
    return f"""<a class="card" data-theme="{esc(p['theme'])}" data-tags="{esc(p['tools']+' '+p['date']+' '+p['repo'])}" href="{url(p['key'])}">
<div class="crop c-{p['key']}"><img loading="lazy" alt="" src="/previews/{im['id']}.jpg"></div>
<div class="caption">{esc(label)}<span>↗</span></div>
<h3>{esc(p['title'])}</h3><div class="location">{esc(p['place'])}</div></a>"""


def home():
    features = [("virunga","Virunga · DR Congo"),("coast","Atlantic coast · Muanda"),("planning","Rivers and streets · Central Africa"),("napa","Napa Valley · California"),("jackson","Jackson County · Oregon")]
    slides = []
    for i,(key,label) in enumerate(features,1):
        p = by_key[key]
        k = "planning-2" if key=="planning" else p["images"][0]["id"]
        extra = 'fetchpriority="high"' if i==1 else 'loading="lazy"'
        slides.append(f"""<a class="slide c-{key}" href="{url(key)}" {"" if i==1 else "hidden"}>
<img src="/previews/{k}.jpg" alt="" {extra}>
<span class="slidecap"><small>0{i} / 05</small> {label} <span aria-hidden="true">↗</span></span></a>""")
    cats = ["All","Forests","Land cover","Terrain & risk","Cities & access","Machine learning"]
    filters = "".join(f'<button type="button" aria-pressed="{str(i==0).lower()}">{esc(t)}</button>' for i,t in enumerate(cats))
    cards = "".join(card(by_key[k]) for k in order)
    page("", "Geospatial data scientist", f"""
<section class="wrap hero">
<div class="intro"><div class="eyebrow"><i></i> Geospatial data scientist</div>
<h1>Cedric Singa</h1>
<p>I use satellite imagery, field observations and machine learning to study how forests and cities change.</p>
<p class="sub">From forest monitoring in the Congo Basin to urban access in the United States, my work connects maps with the decisions people make on the ground.</p>
<div class="actions"><a class="primary" href="#projects">Explore projects <span>↓</span></a><a class="under" href="/about/">About me ↗</a></div></div>
<div class="feature" role="region" aria-label="Featured map details"><div class="slides" aria-live="polite">{''.join(slides)}</div>
<div class="cross" aria-hidden="true"></div>
<div class="controls" hidden><button aria-label="Previous featured map">←</button><button aria-label="Next featured map">→</button></div></div>
</section>
<section class="wrap atlas" id="projects"><div class="top"><h2>Project atlas <sup>{len(projects)}</sup></h2>
<label class="search" hidden><svg width="19" height="19" viewBox="0 0 20 20" aria-hidden="true"><circle cx="8" cy="8" r="6"/><path d="M12.5 12.5L18 18"/></svg><input type="search" placeholder="Search maps, places, tools" aria-label="Search projects"></label></div>
<div class="filters" hidden>{filters}</div><p id="count" class="sr" role="status"></p>
<div class="grid">{cards}</div><div id="empty" hidden><p>No projects match this search.</p><button class="primary">Clear filters</button></div>
</section>
<div class="end"><section class="wrap"><div><div class="eyebrow">Beyond the atlas</div><h2>More work on GitHub</h2><p>Explore my work in geospatial AI evaluation, fleet analytics, forecasting and software training.</p></div><a class="primary" href="{GH}#project-directory">Full project directory ↗</a></section></div>
""","Explore Cedric Singa’s maps, research projects, and code in Earth observation, GIS, AI evaluation and applied data science.")


def flight_study(p):
    im, flight = p["images"][0], p["flight"]
    path = url(p["key"])
    head = (f'<link rel="stylesheet" href="{path}study.css">'
            f'<script src="{path}flight.js" defer></script>')
    stops = "".join(f'<button type="button" data-start="{start}">{esc(label)}</button>'
                    for label, start in flight["stops"])
    template = (ROOT / "tools" / (p["key"] + ".html")).read_text(encoding="utf-8")
    layout = template.strip().format(
        title=esc(p["title"]), lead=esc(p["lead"]), detail=esc(p["detail"]),
        place=esc(p["place"]), theme=esc(p["theme"]), repo=f'{GH}/{p["repo"]}',
        image=esc(im["src"]), alt=esc(im["alt"]), video=esc(flight["source"]),
        poster=esc(flight["poster"]), stops=stops)
    return layout, head


def study(i,key):
    p = by_key[key]
    media = []
    for j,im in enumerate(p["images"]):
        alt=esc(im["alt"])
        media.append(f"""<figure><a class="plate" href="/media/{im['src']}" aria-label="Enlarge image {j+1}, {alt}"><img alt="{alt}" src="/previews/{im['id']}.jpg" {'' if not j else 'loading="lazy"'}><span aria-hidden="true">⤢</span></a>
<figcaption>{alt} <a href="/media/{im['src']}" target="_blank" rel="noopener">Full resolution ↗</a></figcaption></figure>""")
    prev,nxt=order[i-1],order[(i+1)%len(order)]
    text = "The repository includes my original notebooks and a separate comparison script." if key=="malaria" else "The code uses sample inputs to illustrate the method. Its example results are separate from the mapped study."
    extra_head = ""
    layout = f"""<div class="split"><div class="notes"><div class="eyebrow">{esc(p['theme'])} &nbsp; / &nbsp; {esc(p['date'])}</div>
<h1>{esc(p['title'])}</h1><div class="place">{esc(p['place'])}</div>
<p class="lead">{esc(p['lead'])}</p><p>{esc(p['detail'])}</p>
<p class="tech">{esc(p['tools'])}</p><a class="primary" href="{GH}/{p['repo']}">View code on GitHub ↗</a><p class="fine">{text}</p></div>
<div class="plates">{''.join(media)}</div></div>"""
    if "flight" in p:
        layout, extra_head = flight_study(p)
    page(url(key)[1:],p["title"],f"""
<article class="wrap study"><a class="back" href="/#projects">← Project atlas</a>
{layout}
<div class="adjacent"><a href="{url(prev)}">← {esc(by_key[prev]['title'])}</a><a href="{url(nxt)}">{esc(by_key[nxt]['title'])} →</a></div></article>
<dialog aria-label="Image viewer"><div class="toolbar"><button id="prev" aria-label="Previous image">←</button><button id="next" aria-label="Next image">→</button><button id="zoom">Zoom in</button><a id="full" target="_blank" rel="noopener">Original ↗</a><button id="close" aria-label="Close viewer">×</button></div>
<div class="stage" tabindex="0"><img alt=""></div><div class="description" aria-live="polite"></div></dialog>""",p['lead'],p["images"][0]["id"],"Projects",extra_head)


def basic(slug,title,lead,body,section=""):
    page(slug+"/",title,f"""<div class="wrap article"><a class="back" href="/">← Home</a>
<h1>{esc(title)}</h1><p class="lead">{esc(lead)}</p>{body}</div>""",lead,section=section)


def profile():
    basic("about","About me","I’m Cedric Singa, a geospatial data scientist, remote sensing specialist and GIS developer based in Pennsylvania.",f"""
<div class="aboutmap"><img src="/previews/planning-2.jpg" alt="River, contour and street patterns from my city planning work"></div>
<p>For more than twelve years I’ve worked with satellite images, spatial databases and observations from the field. I’m interested in how well a model describes what people can see on the ground. That question connects my work in environmental monitoring, biodiversity, public services and AI evaluation.</p>
<h2>Forests and fieldwork</h2>
<p>At the Satellite Observatory of Central African Forests (OSFAC), from 2008 to 2020, I worked on forest cover, land use, fires and urban expansion. I produced maps for the <a href="/projects/facet/">FACET atlases</a> of the Democratic Republic of the Congo, Gabon and the Republic of the Congo. I also trained analysts in change detection and cartography.</p>
<p>During research visits to the University of Maryland’s Global Land Analysis and Discovery (GLAD) Laboratory, I worked with Landsat, MODIS, Sentinel and SRTM data. I studied how to distinguish clearing, fire, agriculture and exposed soil across time. In Kinshasa, I worked on <a href="/projects/open-cities/">flooding and erosion</a> with Open Cities Africa.</p>
<h2>Data systems and AI</h2>
<p>At Kintrack I build GPS tools and analyze vehicle movements, travel times and maintenance needs. I also design tasks that test how AI agents use GIS software, run Python, interpret imagery and explain spatial results. I prepare reference data, check model outputs and evaluate multilingual and multimodal content.</p>
<p>My applied machine learning work includes image classification, forecasting, language models and transformer-based systems. My microscopy <a href="/projects/malaria/">capstone</a> documents both the experiment and the limitations of its recorded results.</p>
<h2>Education and tools</h2>
<p>I studied Agricultural Engineering with a specialization in Natural Resources at the University of Kinshasa. I completed the Applied Data Science Program at MIT Professional Education in 2024 and pursued Esri training in ArcGIS Pro, spatial analysis, Python, enterprise GIS and geodatabase management.</p>
<ul><li>Earth observation and mapping with QGIS, ArcGIS Pro, ArcGIS Online, Earth Engine, ENVI, ERDAS IMAGINE and PCI Geomatica.</li>
<li>Spatial data engineering with Python, SQL, PostGIS, GeoPandas, GDAL, Rasterio, NumPy and pandas.</li>
<li>Modeling with scikit-learn, PyTorch, Keras, TensorFlow and Hugging Face Transformers. I also use FreeCAD and BlenderBIM for design work.</li></ul>
<p>I speak English, French and Lingala.</p><div class="actions"><a class="primary" href="/contact/">Get in touch ↗</a><a href="{GH}/csinga/blob/main/PROJECTS.md">Project history ↗</a></div>""","About")
    basic("contact","Get in touch","I welcome questions about my maps, research collaborations and geospatial data projects.",f"""
<div class="contacts"><a id="email" href="mailto:{EMAIL}">{EMAIL}</a><a href="tel:+12674447607">+1 267 444 7607</a><a href="{LI}">LinkedIn ↗</a><a href="{GH}">GitHub ↗</a></div><p>Pennsylvania, United States · English, français, lingála</p>
<form hidden><h2>Draft an email</h2><p>This opens your email app. Review the draft there before sending it. You can also copy your message and use the address above.</p>
<div class="fields"><label>First name<input id="first" autocomplete="given-name" required maxlength="60"></label><label>Last name<input id="last" autocomplete="family-name" required maxlength="60"></label>
<label>Email<input id="reply" type="email" autocomplete="email" required maxlength="180"></label><label>Phone (optional)<input id="phone" type="tel" autocomplete="tel" maxlength="36"></label></div>
<label>Message<textarea id="message" maxlength="1500" required rows="6"></textarea></label>
<div class="actions"><button class="primary">Open email app ↗</button><button class="under" type="button" id="copy">Copy message</button></div><p id="notice" role="status"></p></form>""","Contact")
    basic("privacy","Privacy","This website serves static pages, images and code from GitHub Pages.",f"""
<p>I do not use analytics scripts, advertising cookies or a contact database. Search and filters run in your browser. The contact form opens a draft in your own email application. Your email service handles the message when you choose to send it.</p>
<p>GitHub may log requests, including your IP address, for security. See the <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub privacy statement</a>. External sites have their own policies.</p>
<p>For questions, email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>""")
    basic("accessibility","Accessibility","You can browse the project pages with a keyboard, enlarge a map and open its full-resolution original.",f"""
<p>Use Tab to move between controls, Enter to open a map, the left and right arrow keys to change images in the viewer, and Escape to close it. There is no automatic slide rotation.</p>
<p>Each study has a text summary and image captions. Some historical map sheets use small labels, color-coded legends and French annotations. The summaries cannot convey every detail of the originals.</p>
<p>For a text explanation or help reading a figure, email <a href="mailto:{EMAIL}">{EMAIL}</a> with the project title.</p>""")


if __name__=="__main__":
    home()
    profile()
    for i,key in enumerate(order):
        study(i,key)
    save("sitemap.xml",'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+s+'</loc></url>' for s in urls)+'</urlset>')
    save("robots.txt","User-agent: *\nAllow: /\nSitemap: "+ORIGIN+"/sitemap.xml")
    save("404.html",'<html lang="en"><meta charset="utf-8"><title>Page unavailable | Cedric Singa</title><link rel="stylesheet" href="/style.css"><main class="wrap article"><h1>Page unavailable</h1><a class="primary" href="/#projects">Browse the project atlas</a></main></html>')
    save(".nojekyll","")
    print(len(urls),"pages and",len(plates),"figures")

