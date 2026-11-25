"""Generates build/schema/*.html (JSON-LD to paste into Elementor HTML widgets)
and fills {{FAQ:key}} markers in BUILD-GUIDE.template.md -> BUILD-GUIDE.md."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from content import DOMAIN, ORG_ID, FAQS, SERVICES, PROJECTS, SEO

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(ROOT, "build", "schema")
os.makedirs(OUT, exist_ok=True)

def block(obj, note):
    js = json.dumps(obj, indent=2, ensure_ascii=False)
    return f"<!-- {note} -->\n<script type=\"application/ld+json\">\n{js}\n</script>\n"

def faq(key, page_url):
    return {"@context": "https://schema.org", "@type": "FAQPage", "@id": page_url + "#faq",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQS[key]]}

AREAS = ["Johannesburg", "Roodepoort", "Krugersdorp", "Randburg", "Sandton", "Midrand", "Pretoria"]
area_served = [{"@type": "City", "name": c} for c in AREAS] + [{"@type": "Country", "name": "South Africa"}]

business = {
 "@context": "https://schema.org",
 "@type": ["LocalBusiness", "ProfessionalService"],
 "@id": ORG_ID,
 "name": "B2 Visuals",
 "alternateName": "b² Visuals",
 "description": "B2 Visuals is a video production company in Johannesburg, South Africa. Its team produces corporate and teleprompter videos, video podcasts and interviews, event and corporate function videos, training videos, testimonial videos, social media content and music videos, and advises businesses on video strategy, marketing campaigns, in-house studio builds and learning management systems (LMS). It works on location or in studios anywhere in South Africa.",
 "url": DOMAIN + "/",
 "logo": DOMAIN + "/wp-content/uploads/b2-visuals-logo.png",
 "image": DOMAIN + "/wp-content/uploads/b2-visuals-showreel-poster.webp",
 "telephone": "[PHONE, e.g. +27 82 123 4567]",
 "email": "[EMAIL]",
 "address": {"@type": "PostalAddress", "addressLocality": "Johannesburg", "addressRegion": "Gauteng", "addressCountry": "ZA"},
 "areaServed": area_served,
 "founder": {"@type": "Person", "@id": DOMAIN + "/about/#ben", "name": "Ben Badenhorst", "jobTitle": "Founder and director", "url": DOMAIN + "/about/"},
 "knowsAbout": ["Corporate video production", "Teleprompter video production", "Video podcast production", "Event videography", "Training and e-learning video", "Learning management systems", "Studio design and build", "Video marketing strategy", "Testimonial video production", "Social media content creation", "Music video production", "Afrikaans music videos"],
 "makesOffer": [{"@type": "Offer", "itemOffered": {"@id": f"{DOMAIN}/{s['slug']}/#service"}} for s in SERVICES.values()],
 "sameAs": ["https://www.instagram.com/b.2.visuals/", "[YOUTUBE CHANNEL URL]", "[FACEBOOK]", "[GOOGLE BUSINESS PROFILE]"],
}
with open(os.path.join(OUT, "01-home-localbusiness.html"), "w") as f:
    f.write(block(business, "HOME PAGE ONLY. Paste into an HTML widget at the bottom of the Home page. Replace every [BRACKET] and YOURDOMAIN.co.za. Delete any sameAs line you don't have yet (and the comma before it)."))

for key, s in SERVICES.items():
    url = f"{DOMAIN}/{s['slug']}/"
    svc = {"@context": "https://schema.org", "@type": "Service", "@id": url + "#service",
           "name": s["name"], "serviceType": s["serviceType"], "description": s["desc"], "url": url,
           "provider": {"@id": ORG_ID}, "areaServed": area_served,
           "availableChannel": {"@type": "ServiceChannel", "serviceUrl": DOMAIN + "/contact/"}}
    with open(os.path.join(OUT, f"02-service-{s['slug']}.html"), "w") as f:
        f.write(block(svc, f"/{s['slug']}/ ONLY. Service schema.") + "\n" +
                block(faq(key, url), f"/{s['slug']}/ ONLY. FAQ schema. Must match the FAQ text on the page word for word."))

with open(os.path.join(OUT, "03-contact-faq.html"), "w") as f:
    f.write(block(faq("general", DOMAIN + "/contact/"), "/contact/ ONLY. FAQ schema for the general FAQs."))

for slug, p in PROJECTS.items():
    url = f"{DOMAIN}/music-videos/"
    v = {"@context": "https://schema.org", "@type": "VideoObject", "@id": f"{url}#video-{slug}",
         "name": p["name"], "description": p["desc"],
         "thumbnailUrl": [f"https://i.ytimg.com/vi/{p['yt']}/maxresdefault.jpg"],
         "uploadDate": f"[{p['year']}-MM-DD: copy the exact date shown under the video on YouTube]",
         "embedUrl": f"https://www.youtube.com/embed/{p['yt']}",
         "url": f"https://www.youtube.com/watch?v={p['yt']}",
         "genre": ["Music video", p["genre"]], "inLanguage": "af",
         "musicBy": {"@type": "MusicGroup", "name": p["artist"]},
         "productionCompany": {"@id": ORG_ID},
         "mainEntityOfPage": url}
    if p["director"]:
        v["director"] = {"@type": "Person", "name": p["director"]}
    if p["views"]:
        v["interactionStatistic"] = {"@type": "InteractionCounter",
            "interactionType": {"@type": "WatchAction"}, "userInteractionCount": p["views"]}
    with open(os.path.join(OUT, f"04-video-{slug}.html"), "w") as f:
        f.write(block(v, f"Music Videos page (where this video is embedded). Move to /work/{slug}/ if you build project pages later. VideoObject. Replace uploadDate with the real date, e.g. 2022-08-19. Update userInteractionCount now and then."))

corp = {"@context": "https://schema.org", "@type": "VideoObject", "@id": DOMAIN + "/corporate-teleprompter-videos/#video-client",
        "name": "[CLIENT] – Corporate Teleprompter Video", "description": "Presenter-led teleprompter video for [CLIENT], filmed by B2 Visuals in a green-screen studio in Sunninghill, Johannesburg.",
        "thumbnailUrl": ["[URL of your video still]"], "uploadDate": "[YYYY-MM-DD]", "embedUrl": "[LINK: YouTube embed URL https://www.youtube.com/embed/VIDEO_ID]",
        "productionCompany": {"@id": ORG_ID}, "genre": "Corporate video", "inLanguage": "en"}
with open(os.path.join(OUT, "04-video-corporate-teleprompter.html"), "w") as f:
    f.write(block(corp, "Corporate & Teleprompter page, once the [CLIENT] video is embedded there. Fill in the brackets."))

# ---- fill FAQ markers in guide ----
tpl_path = os.path.join(ROOT, "build", "BUILD-GUIDE.template.md")
if os.path.exists(tpl_path):
    tpl = open(tpl_path).read()
    def repl(m):
        key = m.group(1)
        return "\n".join(f"**Q: {q}**  \nA: {a}\n" for q, a in FAQS[key])
    out = re.sub(r"\{\{FAQ:(\w+)\}\}", repl, tpl)
    rows = ["| Page | Slug / URL | SEO title (chars) | Meta description (chars) | Focus keyword |", "|---|---|---|---|---|"]
    for page, slug, t, d, k in SEO:
        assert len(t) < 60, (t, len(t)); assert len(d) < 155, (d, len(d))
        rows.append(f"| {page} | `{slug}` | {t} ({len(t)}) | {d} ({len(d)}) | {k} |")
    out = out.replace("{{SEO_TABLE}}", "\n".join(rows))
    open(os.path.join(ROOT, "BUILD-GUIDE.md"), "w").write(out)
print("ok")
