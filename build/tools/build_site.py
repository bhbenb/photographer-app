"""Builds the ready-to-upload static website into /website and /website.zip.

Run:  python3 build/tools/build_site.py
Upload: cPanel > File Manager > public_html > Upload website.zip > Extract.

Copy rules: team voice ("we"), no prices, no promises, every call to action
is "contact us directly" at info@b2visuals.co.za."""
import html, json, os, re, shutil, sys, zipfile
from urllib.parse import quote
sys.path.insert(0, os.path.dirname(__file__))
from content import DOMAIN, EMAIL, ORG_ID, FAQS, SERVICES, PROJECTS, SEO
from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(ROOT, "website")
SRC_CSS = os.path.join(ROOT, "build", "site-src")
YEAR = "2026"
INSTAGRAM = "https://www.instagram.com/b.2.visuals/"
SEO_BY_SLUG = {slug: (t, d) for _, slug, t, d, _ in SEO}
MORE_WORK = ["eWrp0pjNwAk", "YMtlc2fUCtI", "kYjCuONyn2g"]  # titles to be added
AREAS = ["Johannesburg", "Sandton", "Randburg", "Roodepoort", "Krugersdorp", "Midrand", "Pretoria"]

e = html.escape

def mailto(subject=None):
    return f"mailto:{EMAIL}" + (f"?subject={quote(subject)}" if subject else "")

# ------------------------------------------------------------------ images
def build_images():
    src = os.path.join(ROOT, "assets", "placeholders")
    dst = os.path.join(OUT, "images"); os.makedirs(dst, exist_ok=True)
    for f in sorted(os.listdir(src)):
        if not f.endswith(".webp"): continue
        name = f.replace("b2-placeholder-", "").replace(".webp", "")
        im = Image.open(os.path.join(src, f)).convert("RGB")
        im.resize((1280, 720), Image.LANCZOS).save(os.path.join(dst, f"{name}-1280.webp"), quality=74, method=6)
        im.resize((640, 360), Image.LANCZOS).save(os.path.join(dst, f"{name}-640.webp"), quality=72, method=6)
    logo = Image.open(os.path.join(ROOT, "assets", "b2-visuals-logo.png")).convert("RGBA")
    logo = logo.crop(logo.getbbox())
    h = 120; w = round(logo.width * h / logo.height)
    small = logo.resize((w, h), Image.LANCZOS)
    small.save(os.path.join(dst, "b2-visuals-logo.png"), optimize=True)
    small.save(os.path.join(dst, "b2-visuals-logo.webp"), quality=90, method=6)
    logo.save(os.path.join(dst, "b2-visuals-logo-full.png"), optimize=True)
    # square icon on navy for favicon / apple-touch
    for size, name in ((512, "icon-512.png"), (180, "apple-touch-icon.png"), (48, "favicon-48.png")):
        bg = Image.new("RGBA", (size, size), (5, 11, 24, 255))
        pad = int(size * .12); lw = size - 2 * pad; lh = round(logo.height * lw / logo.width)
        lg = logo.resize((lw, lh), Image.LANCZOS)
        bg.paste(lg, (pad, (size - lh) // 2), lg)
        bg.convert("RGB").save(os.path.join(dst, name), optimize=True)
    return w, h

def img(name, alt, R, sizes="(max-width:600px) 100vw, (max-width:1100px) 50vw, 25vw", eager=False, cls=""):
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return (f'<img{c} src="{R}images/{name}-1280.webp" srcset="{R}images/{name}-640.webp 640w, {R}images/{name}-1280.webp 1280w" '
            f'sizes="{sizes}" width="1280" height="720" alt="{e(alt)}" {load}>')

# ------------------------------------------------------------------ icons
ICON = {
 "shield": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
 "trend": '<path d="M3 17l6-6 4 4 8-8"/><path d="M15 7h6v6"/>',
 "trophy": '<path d="M8 21h8M12 17v4M7 4h10v5a5 5 0 0 1-10 0z"/><path d="M17 5h3v2a3 3 0 0 1-3 3M7 5H4v2a3 3 0 0 0 3 3"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "team": '<path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.9M16 3.1a4 4 0 0 1 0 7.8"/>',
 "brief": '<path d="M3 7h18v13H3z"/><path d="M8 7V4h8v3"/>',
 "receipt": '<path d="M6 3h12v18l-3-2-3 2-3-2-3 2z"/><path d="M9 8h6M9 12h6"/>',
 "pin": '<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
 "person": '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
 "share": '<path d="M4 12v8h16v-8M12 3v13M7 8l5-5 5 5"/>',
 "check": '<path d="M5 12l5 5 9-10"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
}
def icon(k):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[k]}</svg>'
PLAY = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 4.5v15l13-7.5z"/></svg>'

def why_grid(items):
    return '<div class="why">' + "".join(f'<div>{icon(i)}<h3>{h}</h3><p>{p}</p></div>' for i, h, p in items) + '</div>'

def steps(items):
    return '<ol class="steps">' + "".join(f'<li><h3>{h}</h3><p>{p}</p></li>' for h, p in items) + '</ol>'

def faq_html(key):
    return '<div class="faq">' + "".join(
        f'<details><summary>{e(q)}</summary><p>{e(a).replace(e(EMAIL), f"<a href=\"{mailto()}\">{EMAIL}</a>")}</p></details>'
        for q, a in FAQS[key]) + '</div>'

def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + '</script>'

def faq_ld(key, url):
    return {"@context": "https://schema.org", "@type": "FAQPage", "@id": url + "#faq",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQS[key]]}

def crumbs_ld(trail):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": DOMAIN + u} for i, (n, u) in enumerate(trail)]}

area_served = [{"@type": "City", "name": c} for c in AREAS] + [{"@type": "Country", "name": "South Africa"}]

# ------------------------------------------------------------------ services (page copy)
SVC = {
 "corporate": dict(nav="Corporate &amp; Teleprompter", card_tag="Most requested", img="service-corporate", hero="corporate-hero-greenscreen",
   card="CEO messages, explainers and presenter-led studio videos, filmed so your people can speak naturally.", more="Corporate videos",
   kicker="Corporate video production in Johannesburg", h1="Clear message. <em>Confident delivery.</em>",
   synopsis="CEO messages, training videos, explainers and presenter-led studio videos. Filmed with a teleprompter, so your people can speak naturally without memorising a line.",
   tags=["Teleprompter", "Studio or on-site", "Johannesburg &amp; all of SA"],
   what_h="What is a teleprompter video?", what="A teleprompter video is a video where the presenter reads their script from a screen in front of the camera, so they look straight at the viewer without memorising a word. It's how CEO messages, training videos and explainers end up sounding natural and confident.",
   makes=[("CEO &amp; leadership messages", "Updates, announcements and results, delivered by your leaders."),
          ("Explainer videos", "Your product, service or process, made simple."),
          ("Training &amp; onboarding", "Record it once and use it with every new hire."),
          ("Presenter-led studio videos", "Including green screen, filmed in a studio that suits you.")],
   why=[("shield", "Builds credibility", "A polished video shows people you're established before they've spoken to you."),
        ("person", "Helps your team look confident", "Presenters look straight into the lens and speak naturally, without memorising."),
        ("trophy", "Helps you stand out", "Many businesses still rely on text and stock photos. Video helps people remember you."),
        ("share", "One shoot, many uses", "Use it on your website, on LinkedIn, in onboarding, in pitches and in email.")],
   steps=[("Share your brief", "Tell us who the video is for and what it must achieve."),
          ("Script and plan", "Send your key points. We can help shape them into a script, and arrange the studio or plan your office shoot."),
          ("Shoot day", "You read from the teleprompter and our crew guides each take."),
          ("Ready to use", "You get your finished video in the formats you need.")],
   related=[("strategy", "Filming often? We can help you build your own studio."), ("training", "Training staff? See training videos &amp; LMS.")],
   cta="Need your team to look this good on camera?"),
 "podcast": dict(nav="Podcasts &amp; Interviews", card_tag="Show", img="service-podcast", hero="service-podcast",
   card="Video podcasts, leadership interviews and panel discussions, with clips for social media.", more="Podcasts &amp; interviews",
   kicker="Podcast and interview production in Johannesburg", h1="Conversations people <em>want to watch.</em>",
   synopsis="Video podcasts, leadership interviews, expert Q&amp;As and panel discussions. We help plan the show, film it and turn each episode into short clips for social media.",
   tags=["Video podcasts", "Interviews", "Panels", "Social clips"],
   what_h="What is a video podcast?", what="A video podcast is a podcast that is filmed as well as recorded, so it can be watched on YouTube and clipped for social media as well as heard on audio platforms. It gives your business a regular show that builds authority and trust.",
   makes=[("Video podcasts", "A regular show for YouTube, Spotify and your website."),
          ("Leadership interviews", "Your leaders sharing their thinking, in a relaxed conversation."),
          ("Panel discussions", "Several voices, filmed so every speaker looks and sounds good."),
          ("Social clips", "The strongest moments cut into short videos for Reels, TikTok, LinkedIn and Shorts.")],
   why=[("shield", "Builds authority", "A regular show puts your expertise in front of the people you want to reach."),
        ("share", "One recording, many posts", "Each episode can become several clips for social media."),
        ("team", "Puts faces to your name", "People get to know the people behind your business."),
        ("brief", "Planned with you", "We help with the format, the set and the episode ideas.")],
   steps=[("Share your idea", "Tell us about your show, your guests and who it's for."),
          ("Plan the format", "We help shape the format, the set and the episode plan."),
          ("Record", "Our team films and records each episode at your premises, on location or in a studio."),
          ("Edit and clip", "You get full episodes and short clips, ready to publish.")],
   related=[("strategy", "Want your own podcast studio? See strategy &amp; studio builds."), ("social", "Need a steady flow of clips? See social media content.")],
   cta="Ready to start your show?"),
 "events": dict(nav="Events &amp; Corporate Functions", card_tag="Live moments", img="service-events", hero="service-events",
   card="Conferences, launches, award evenings and year-end functions: highlights, full recordings and interviews.", more="Event videos",
   kicker="Corporate event videography in Johannesburg", h1="Capture the room. <em>Share it for months.</em>",
   synopsis="Conferences, product launches, award evenings, year-end functions and team-building days. Highlights videos, full recordings of talks, interviews with guests and short clips for social media.",
   tags=["Conferences", "Launches", "Awards", "Year-end functions"],
   what_h="What do you get from an event video?", what="An event video gives you content to use long after the day itself: a short highlights video to share, full recordings of talks for people who missed them, interviews with guests and speakers, and clips for social media. We suggest the mix that suits your goals.",
   makes=[("Highlights videos", "The best moments of the day in a short, shareable video."),
          ("Full recordings", "Keynotes, panels and presentations recorded in full."),
          ("Guest &amp; speaker interviews", "Short interviews filmed on the day."),
          ("Social clips", "Short cuts for Instagram, LinkedIn, TikTok and Shorts.")],
   why=[("share", "Content for months", "One event can feed your website, newsletters and social media long after it ends."),
        ("team", "The right crew for the size", "From one camera to a full team, depending on your event."),
        ("pin", "Anywhere in SA", "We film at venues in Johannesburg and across South Africa."),
        ("brief", "Planned around your programme", "We plan the shoot around your run-of-show, so nothing important is missed.")],
   steps=[("Share the details", "Tell us the date, venue, programme and what you need afterwards."),
          ("Plan the shoot", "We plan the crew and coverage around your programme."),
          ("Event day", "Our team films the event and the interviews."),
          ("Delivery", "You get your highlights, recordings and clips, ready to use.")],
   related=[("podcast", "Interviewing speakers? See podcasts &amp; interviews."), ("social", "Want clips for social media? See social media content.")],
   cta="Got an event coming up?"),
 "training": dict(nav="Training Videos &amp; LMS", card_tag="Learning", img="service-training-lms", hero="service-training-lms",
   card="Training and e-learning videos, and the complete learning platform (LMS) your people log in to.", more="Training &amp; LMS",
   kicker="Training video production and LMS development", h1="Train once. <em>Teach every new hire.</em>",
   synopsis="Training and e-learning videos, plus the complete learning management system (LMS) your staff or customers log in to. Planned, produced and built by our team, or just the part you need.",
   tags=["Training videos", "E-learning", "LMS builds", "Onboarding"],
   what_h="What is an LMS?", what="An LMS (learning management system) is an online platform where your staff or customers log in to take courses, watch training videos, complete quizzes and track their progress. It keeps your training in one place and makes it available any time.",
   makes=[("Training &amp; e-learning videos", "Clear, presenter-led or screen-based lessons."),
          ("Onboarding programmes", "Everything a new hire needs, in one place."),
          ("Complete LMS builds", "Courses, quizzes and progress tracking on a platform built for you."),
          ("Videos for your current platform", "Produced in the formats your existing LMS needs.")],
   why=[("clock", "Saves time", "Record training once and use it with every new hire."),
        ("shield", "Consistent message", "Everyone gets the same training, every time."),
        ("brief", "One team for all of it", "Courses, videos and the platform, planned together."),
        ("person", "Easy for your people", "Training they can take any time, on any device.")],
   steps=[("Share your goals", "Tell us who you're training and what they need to learn."),
          ("Plan the courses", "We help plan the courses, the videos and the platform."),
          ("Produce and build", "We film the videos and build or set up your platform."),
          ("Launch", "Your people log in and start learning. We can help your team manage it.")],
   related=[("corporate", "Need presenter-led lessons? See corporate &amp; teleprompter videos."), ("strategy", "Filming training often? See strategy &amp; studio builds.")],
   cta="Ready to build your training platform?"),
 "testimonial": dict(nav="Testimonial Videos", card_tag="Trust", img="service-testimonial", hero="service-testimonial",
   card="Real customers telling their story on camera, for your website, ads and social media.", more="Testimonial videos",
   kicker="Testimonial video production in Johannesburg", h1="Let your customers <em>make the case.</em>",
   synopsis="Real customers telling their story on camera, in their own words. Made for your website, ads, social media, proposals and sales emails.",
   tags=["Customer stories", "Case studies", "Ads", "Social media"],
   what_h="What is a testimonial video?", what="A testimonial video is a short video of a real customer explaining, in their own words, the problem they had and how your business helped. People tend to trust other customers more than adverts, so testimonial videos can help prospects decide.",
   makes=[("Customer testimonials", "Short, honest stories from your happy customers."),
          ("Case study videos", "A longer look at a project and the difference it made."),
          ("Ad cut-downs", "Short versions shaped for online ads."),
          ("Vertical versions", "Made for Reels, TikTok and Shorts.")],
   why=[("shield", "Builds trust", "Prospects hear from people like them, not from you."),
        ("person", "No script to learn", "We have a conversation, so your customers sound like themselves."),
        ("share", "Use it everywhere", "Website, ads, social media, proposals and sales emails."),
        ("brief", "Help choosing who to film", "We help you pick the stories that match the clients you want more of.")],
   steps=[("Share your brief", "Tell us who your customers are and who you want to reach."),
          ("Choose the stories", "We help you choose and prepare the right customers."),
          ("Film the conversation", "We ask easy questions and let them tell their story."),
          ("Edit and deliver", "You get short, clear stories in the formats you need.")],
   related=[("social", "Want more short videos? See social media content."), ("corporate", "Need your own team on camera? See corporate &amp; teleprompter videos.")],
   cta="Ready to let your customers speak for you?"),
 "social": dict(nav="Social Media Content", card_tag="Visibility", img="service-social", hero="service-social",
   card="A steady flow of short videos for Instagram, TikTok, LinkedIn and Shorts.", more="Social content",
   kicker="Social media content creation in Johannesburg", h1="Show up <em>week after week.</em>",
   synopsis="Short videos planned, filmed and edited for Instagram, TikTok, Facebook, LinkedIn and YouTube Shorts. Many brands film a batch in one session and post them over several weeks.",
   tags=["Reels", "TikTok", "LinkedIn", "Shorts"],
   what_h="What does social media content creation include?", what="Social media content creation means planning, filming and editing short videos made for Instagram, TikTok, Facebook, LinkedIn and YouTube Shorts. We can also help you plan the campaign and content calendar around them.",
   makes=[("Short-form videos", "Vertical videos made for each platform."),
          ("Batch shoot days", "Film several weeks of content in one session."),
          ("Behind-the-scenes content", "Show the people and process behind your business."),
          ("Campaign content", "Videos planned around a launch, a season or an offer.")],
   why=[("trend", "Stay visible", "A steady flow of videos keeps you in front of your audience."),
        ("clock", "Less time on your side", "One shoot can cover weeks of posts."),
        ("brief", "Planned, not random", "We help you decide what to post and why."),
        ("trophy", "Helps you stand out", "Video gets noticed in a feed full of photos.")],
   steps=[("Share your goals", "Tell us who you want to reach and where."),
          ("Plan the content", "We help plan the ideas and the calendar."),
          ("Batch shoot", "Our team films a batch of videos in one session."),
          ("Edit and deliver", "You get finished videos, ready to post.")],
   related=[("strategy", "Planning a campaign? See strategy &amp; studio builds."), ("testimonial", "Want customers to vouch for you? See testimonial videos.")],
   cta="Ready to post more video?"),
 "strategy": dict(nav="Strategy &amp; Studio Builds", card_tag="Advice", img="service-studio-build", hero="service-studio-build",
   card="Video strategy, campaign planning, and help to plan, design and set up your own studio.", more="Strategy &amp; studios",
   kicker="Video strategy, campaign planning and studio builds", h1="Know what to make <em>before you film.</em>",
   synopsis="Advice on video strategy and marketing campaigns, and help to plan, design and set up your own in-house studio. Use our advice on its own, or together with our production team.",
   tags=["Video strategy", "Campaign planning", "Studio builds", "Team training"],
   what_h="Do you only film, or do you also give advice?", what="We also advise. We help businesses plan video strategies and marketing campaigns, decide what content to make and where to use it, and set up in-house studios. You can use our advice on its own or together with our production team.",
   makes=[("Video strategy", "What to make, who it's for and where to use it."),
          ("Campaign planning", "From the idea to the content calendar."),
          ("Studio design &amp; build", "An in-house studio for podcasts, presenter videos or content."),
          ("Team training", "We show your team how to use your studio.")],
   why=[("brief", "Clear plan", "Know what to make and why before anyone presses record."),
        ("trend", "Content that works together", "Every video has a job in your campaign."),
        ("clock", "Create in-house", "With your own studio, your team can film whenever they need to."),
        ("team", "Advice from a production team", "Our advice comes from making videos, not just talking about them.")],
   steps=[("Share your goals", "Tell us what you want to achieve."),
          ("We advise", "We suggest a strategy, a campaign plan or a studio design."),
          ("Build or produce", "We set up your studio or produce the content, if you want us to."),
          ("Hand over", "Your team gets the plan, the space and the know-how.")],
   related=[("podcast", "Building a podcast studio? See podcasts &amp; interviews."), ("training", "Building a training platform? See training videos &amp; LMS.")],
   cta="Want a plan before you film?"),
 "photo": dict(nav="Photography &amp; Design", card_tag="Brand", img="service-photo-design", hero="service-photo-design",
   card="Headshots, team, event and product photos, plus logos, social graphics and presentations.", more="Photography &amp; design",
   kicker="Photography and design in Johannesburg", h1="Every picture <em>on brand.</em>",
   synopsis="Corporate headshots, team photos, event and product photography, and design for logos, brand identities, social media, presentations and marketing material. Shot and designed by the same team that makes your videos.",
   tags=["Headshots", "Events", "Products", "Brand design"],
   what_h="Do you offer photography as well as video?", what="Yes. Our team photographs corporate headshots, team photos, events, products and brand campaigns, and can do it on the same day as a video shoot so your photos and videos match.",
   makes=[("Corporate headshots &amp; team photos", "At your office or in a studio."),
          ("Event photography", "Conferences, launches and corporate functions."),
          ("Product &amp; brand photography", "For your website, catalogue and social media."),
          ("Graphic design", "Logos, brand identities, social graphics, presentations and brochures.")],
   why=[("shield", "One consistent look", "Your videos, photos and design all match."),
        ("clock", "One shoot day", "Photos and video can be captured on the same day."),
        ("share", "Ready for everywhere", "Sized for your website, LinkedIn, social media and print."),
        ("team", "One team", "No juggling a photographer, a designer and a video crew.")],
   steps=[("Share your brief", "Tell us what you need photographed or designed."),
          ("Plan", "We plan the shoot or the design work with you."),
          ("Shoot and design", "Our team photographs and designs."),
          ("Delivery", "You get finished photos and designs in the formats you need.")],
   related=[("corporate", "Need video too? See corporate &amp; teleprompter videos."), ("social", "Need content every week? See social media content.")],
   cta="Need photos or design that match your video?"),
 "music": dict(nav="Music Videos", card_tag="For artists", img="service-music", hero="service-music",
   card="Music videos made for YouTube, Instagram and TikTok, with vertical versions for social.", more="Music videos",
   kicker="Music video production in South Africa", h1="Make your release <em>feel big.</em>",
   synopsis="Music videos for South African artists, managers and labels. Made for YouTube, Instagram and TikTok, with vertical versions for social media. Afrikaans and English, filmed anywhere in South Africa.",
   tags=["Afrikaans &amp; English", "Any genre", "Vertical versions"],
   what_h="Afrikaanse musiek verdien 'n video wat net so hard slaan.", what="Afrikaans music videos are a big part of our work, including Van West's \"Vuur En Vlam\", which has passed 370,000 views on YouTube. We film for artists in any language and any genre.",
   makes=[("Official music videos", "Built around your song and your story."),
          ("Performance videos", "Live or studio performance, filmed to look the part."),
          ("Vertical versions", "Cuts for Reels, TikTok and Shorts."),
          ("Release content", "Teasers and behind-the-scenes clips to build up to release day.")],
   why=[("trophy", "Big-release look", "A video that matches the work you put into the song."),
        ("share", "Made for every platform", "YouTube, Instagram and TikTok versions from one shoot."),
        ("pin", "Anywhere in SA", "On location or in a studio, wherever suits your idea."),
        ("brief", "Built around your idea", "We help shape your concept into something we can film.")],
   steps=[("Send your song", "Share your track, your idea and your city."),
          ("Plan the shoot", "We shape the concept, find locations or a studio, and plan the day."),
          ("Shoot day", "Our team films your video."),
          ("Release", "You get your video and vertical versions, ready for release.")],
   related=[("social", "Need teasers and clips? See social media content.")],
   cta="Got a song that deserves a video?"),
}
ORDER = ["corporate", "podcast", "events", "training", "testimonial", "social", "strategy", "photo", "music"]

# ------------------------------------------------------------------ shell
def head(R, title, desc, path, extra_ld="", og_img="hero-corporate-crew"):
    url = DOMAIN + path
    return f'''<!doctype html>
<html lang="en-ZA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#050B18">
<meta property="og:type" content="website">
<meta property="og:site_name" content="B2 Visuals">
<meta property="og:locale" content="en_ZA">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOMAIN}/images/{og_img}-1280.webp">
<meta property="og:image:width" content="1280">
<meta property="og:image:height" content="720">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" sizes="48x48" href="{R}images/favicon-48.png">
<link rel="apple-touch-icon" href="{R}images/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800;900&amp;display=swap">
<link rel="stylesheet" href="{R}css/style.css">
<script src="{R}js/main.js" defer></script>
{extra_ld}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
'''

def header(R, lw, lh, current=""):
    sub = "".join(f'<li><a href="{R}{SERVICES[k]["slug"]}/"{" aria-current=\"page\"" if current == k else ""}>{SVC[k]["nav"]}</a></li>' for k in ORDER)
    cur = lambda k: ' aria-current="page"' if current == k else ""
    return f'''<header class="nav wrap" id="nav">
  <a class="logo" href="{R or './'}" aria-label="B2 Visuals home"><picture><source srcset="{R}images/b2-visuals-logo.webp" type="image/webp"><img src="{R}images/b2-visuals-logo.png" alt="B2 Visuals" width="{lw}" height="{lh}"></picture></a>
  <button class="menu-btn" id="menuBtn" aria-expanded="false" aria-controls="navLinks">Menu</button>
  <nav aria-label="Main">
    <ul class="nav-links" id="navLinks">
      <li class="has-sub"><button class="sub-btn" aria-expanded="false" aria-controls="subServices">Services <span aria-hidden="true">▾</span></button>
        <ul class="sub" id="subServices">{sub}</ul></li>
      <li class="dup"><a href="{R}corporate-teleprompter-videos/"{cur("corporate")}>Corporate Video</a></li>
      <li class="dup"><a href="{R}training-videos-lms/"{cur("training")}>Training &amp; LMS</a></li>
      <li><a href="{R}about/"{cur("about")}>About</a></li>
      <li><a href="{R}contact/"{cur("contact")}>Contact</a></li>
    </ul>
  </nav>
  <a class="btn btn-primary" href="{R}contact/">Contact us</a>
</header>
'''

def cta_band(R, h, p, subject):
    return f'''<section class="wrap" aria-label="Contact us">
  <div class="cta-band">
    <h2>{h}</h2>
    <p>{p}</p>
    <div class="hero-ctas"><a class="btn btn-primary" href="{mailto(subject)}">{icon("mail")}Email us</a><a class="btn btn-ghost" href="{R}contact/">Contact page</a></div>
    <p class="cta-mail">Or write to <a href="{mailto(subject)}">{EMAIL}</a></p>
  </div>
</section>
'''

def footer(R, lw, lh):
    svcs = "".join(f'<li><a href="{R}{SERVICES[k]["slug"]}/">{SVC[k]["nav"]}</a></li>' for k in ORDER)
    return f'''<footer>
  <div class="wrap">
    <div class="f-grid">
      <div>
        <img src="{R}images/b2-visuals-logo.png" alt="B2 Visuals" width="{lw}" height="{lh}" loading="lazy" style="height:60px;width:auto">
        <div class="nap"><b>B2 Visuals</b><span>Video, photography and design</span><span>Johannesburg, Gauteng, South Africa</span><a href="{mailto()}">{EMAIL}</a></div>
      </div>
      <div><h2>Services</h2><ul>{svcs}</ul></div>
      <div><h2>Company</h2><ul><li><a href="{R}about/">About us</a></li><li><a href="{R}contact/">Contact</a></li><li><a href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram</a></li><li><a href="{R}privacy-policy/">Privacy policy</a></li></ul></div>
      <div><h2>Areas we film</h2><ul><li>Johannesburg · Sandton · Randburg</li><li>Roodepoort · Krugersdorp</li><li>Midrand · Pretoria</li><li>Anywhere in South Africa</li></ul></div>
    </div>
    <div class="f-bottom"><span>© {YEAR} B2 Visuals. All rights reserved.</span><span>Video, photography and design in Johannesburg and across South Africa</span></div>
  </div>
</footer>
</body>
</html>
'''

def breadcrumb(R, name):
    return f'<nav class="crumbs" aria-label="Breadcrumb"><a href="{R or "./"}">Home</a><span aria-hidden="true">›</span><span>{name}</span></nav>'

def write(path, content):
    full = os.path.join(OUT, path); os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w", encoding="utf-8").write(content)

def svc_card(R, k, flag=False):
    s = SVC[k]
    return (f'<a class="svc{" flag" if flag else ""}" href="{R}{SERVICES[k]["slug"]}/"><div class="thumb">{img(s["img"], "", R)}'
            f'<span class="num">{s["card_tag"]}</span></div><div class="body"><h3>{s["nav"]}</h3><p>{s["card"]}</p>'
            f'<span class="more">{s["more"]} ›</span></div></a>')

def yt_card(p, slug, R):
    return (f'<button class="card yt" type="button" data-yt="{p["yt"]}" aria-label="Play {e(p["name"])}">'
            f'<span class="thumb"><img src="https://i.ytimg.com/vi/{p["yt"]}/hqdefault.jpg" width="480" height="360" alt="" loading="lazy" decoding="async">'
            f'<span class="ttl"><small>{e(p["artist"])} · {p["year"]}</small>{e(p["name"].split(" – ")[1].replace(" (Official Music Video)", ""))}</span>'
            f'<span class="playdot">{PLAY}</span></span></button>')

def more_card(vid):
    return (f'<button class="card yt" type="button" data-yt="{vid}" aria-label="Play video">'
            f'<span class="thumb"><img src="https://i.ytimg.com/vi/{vid}/hqdefault.jpg" width="480" height="360" alt="" loading="lazy" decoding="async">'
            f'<span class="ttl"><small>B2 Visuals</small>More of our work</span>'
            f'<span class="playdot">{PLAY}</span></span></button>')

# ------------------------------------------------------------------ pages
def home(lw, lh):
    R = ""
    t, d = SEO_BY_SLUG["/"]
    business = {
        "@context": "https://schema.org", "@type": ["LocalBusiness", "ProfessionalService"], "@id": ORG_ID,
        "name": "B2 Visuals", "alternateName": "b² Visuals",
        "description": "B2 Visuals is a video production, photography and design company in Johannesburg, South Africa. Its team produces corporate and teleprompter videos, video podcasts and interviews, event and corporate function videos, training videos, testimonial videos, social media content, music videos, photography and graphic design, and advises businesses on video strategy, marketing campaigns, in-house studio builds and learning management systems (LMS).",
        "url": DOMAIN + "/", "logo": DOMAIN + "/images/b2-visuals-logo-full.png", "image": DOMAIN + "/images/hero-corporate-crew-1280.webp",
        "email": EMAIL,
        "address": {"@type": "PostalAddress", "addressLocality": "Johannesburg", "addressRegion": "Gauteng", "addressCountry": "ZA"},
        "areaServed": area_served,
        "founder": {"@type": "Person", "@id": DOMAIN + "/about/#ben", "name": "Ben Badenhorst", "jobTitle": "Founder and director", "url": DOMAIN + "/about/"},
        "knowsAbout": ["Corporate video production", "Teleprompter video production", "Video podcast production", "Event videography", "Training and e-learning video", "Learning management systems", "Studio design and build", "Video marketing strategy", "Testimonial video production", "Social media content creation", "Music video production", "Afrikaans music videos", "Corporate photography", "Event photography", "Product photography", "Graphic design", "Brand identity design"],
        "makesOffer": [{"@type": "Offer", "itemOffered": {"@id": f"{DOMAIN}/{SERVICES[k]['slug']}/#service"}} for k in ORDER],
        "sameAs": [INSTAGRAM]}
    website = {"@context": "https://schema.org", "@type": "WebSite", "@id": DOMAIN + "/#website", "url": DOMAIN + "/", "name": "B2 Visuals", "publisher": {"@id": ORG_ID}, "inLanguage": "en-ZA"}
    cards = "".join(svc_card(R, k, k == "corporate") for k in ORDER)
    minis = "".join(yt_card(p, s, R) for s, p in PROJECTS.items())
    more_cards = "".join(more_card(v) for v in MORE_WORK)
    body = f'''<section class="hero" aria-label="Introduction">
  <div class="hero-media" aria-hidden="true">{img("hero-corporate-crew", "", R, sizes="100vw", eager=True)}</div>
  <div class="hero-fade" aria-hidden="true"></div>
  <div class="hero-content wrap">
    <span class="badge">Video, photo &amp; design</span>
    <h1><span class="h1-kicker">Video production, photography and design in Johannesburg</span><span class="h1-title">Look as established <em>as you are.</em></span></h1>
    <p class="synopsis">A full creative team for businesses and brands: video, photography and design. Corporate videos, podcasts, events, training platforms, social content and brand design, plus the advice to make it all work. In a studio or at your premises, anywhere in South Africa.</p>
    <p class="tags"><span>Video</span><span>Photography</span><span>Design</span><span>Training &amp; LMS</span><span>Strategy &amp; Studios</span></p>
    <div class="hero-ctas">
      <a class="btn btn-primary" href="{mailto("Video project enquiry")}">{icon("mail")}Email us</a>
      <a class="btn btn-ghost" href="#services">See what we do</a>
    </div>
  </div>
</section>

<main id="main">
  <div class="wrap">
    <div class="trust"><span>The right crew for every job</span><span>Video, photo and design under one roof</span><span>Anywhere in South Africa</span></div>
  </div>

  <section class="wrap" id="services" aria-labelledby="svcH">
    <div class="sec-head"><h2 id="svcH">What we do</h2><p>Video, photography, design, advice and platforms. We put together the right team for each job.</p></div>
    <div class="svc-grid">{cards}</div>
  </section>

  <section class="wrap" aria-labelledby="workH">
    <div class="sec-head"><h2 id="workH">Some of our work</h2><p>Music videos and productions for artists and brands, and many more.</p></div>
    <div class="mini work">{minis}{more_cards}</div>
    <p class="links-line" style="margin-top:16px">And many more. See more on <a href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram</a>, or <a href="{mailto("Request for examples")}">email us</a> for examples close to your project.</p>
  </section>

  <section class="wrap" aria-labelledby="outH">
    <div class="sec-head"><h2 id="outH">What video can do for your business</h2><p>People often decide who to trust before they ever call you. Video helps you make that first impression count.</p></div>
    {why_grid([("shield", "Builds credibility", "A professional video shows people you're established before they've spoken to you."),
               ("trend", "Starts more conversations", "Video on your website, LinkedIn and in ads gives people a reason to get in touch."),
               ("trophy", "Helps you stand out", "Many businesses still rely on text and stock photos. Video helps people remember you."),
               ("clock", "Makes training easier", "Record training and onboarding once, and use it with every new hire.")])}
  </section>

  <section class="wrap" aria-labelledby="advH">
    <div class="sec-head"><h2 id="advH">More than a camera crew</h2><p>Not sure what to make, or how to keep it going? We advise, plan and build, as well as film.</p></div>
    <div class="adv">
      <div class="panel"><span class="eyebrow">Strategy</span><h3>Campaign &amp; content planning</h3><p>We help you decide what to make, who it's for and where to use it, from a single launch to a year of content.</p><a class="more" href="strategy-studio-builds/">Plan a campaign ›</a></div>
      <div class="panel"><span class="eyebrow">Studios</span><h3>Studio design &amp; build</h3><p>Want to create content in-house? We help you plan, design and set up your own studio, and train your team to use it.</p><a class="more" href="strategy-studio-builds/">Build a studio ›</a></div>
      <div class="panel"><span class="eyebrow">Platforms</span><h3>Training platforms (LMS)</h3><p>We can build your entire training platform: the courses, the videos and the learning management system your people log in to.</p><a class="more" href="training-videos-lms/">Build a training platform ›</a></div>
    </div>
  </section>

  <section class="wrap" aria-labelledby="teleH">
    <div class="tele">
      <div>
        <span class="badge" style="margin-bottom:12px">Teleprompter videos</span>
        <h2 id="teleH">No memorising. No awkward takes.</h2>
        <p>Your script scrolls on a screen in front of the camera, at your pace. You look straight at your viewer and speak naturally, and we guide every take.</p>
        <div class="hero-ctas" style="margin-top:18px"><a class="btn btn-ghost" href="corporate-teleprompter-videos/">How teleprompter videos work</a></div>
      </div>
      <div class="screen" aria-hidden="true">{img("teleprompter", "", R, sizes="(max-width:860px) 100vw, 50vw")}<div class="script"><span>Welcome to our quarterly update.</span><span class="on">This year, we grew in every region.</span><span>Here's what that means for you.</span></div></div>
    </div>
  </section>

  <section class="wrap" aria-labelledby="whyH">
    <div class="sec-head"><h2 id="whyH">Why work with B2 Visuals</h2><p>You get a finished video, not a list of things to organise.</p></div>
    {why_grid([("team", "The right team for every job", "Directors, camera crew, sound, editors and producers, put together to suit the size of your project."),
               ("brief", "Advice, not just filming", "We help you plan what to make and how to use it, before anyone presses record."),
               ("receipt", "Quotes built around your job", "Every job is different, so every quote is put together for your project."),
               ("pin", "Anywhere in SA", "Based in Johannesburg. At your office, on location, or in a studio in your city.")])}
  </section>

  <section class="wrap" aria-labelledby="how">
    <div class="sec-head"><h2 id="how">How it works</h2><p>Every project is different, but most follow these four steps.</p></div>
    {steps([("Email your brief", f'Tell us who the video is for and what it must achieve, at <a href="{mailto("Video project enquiry")}">{EMAIL}</a>.'),
            ("We advise and quote", "We suggest the best approach and put together a quote for your project."),
            ("Production", "Our team plans and runs the shoot and brings what it needs."),
            ("Delivery", "You get your finished content in the formats you need, ready to use.")])}
  </section>

  <section class="wrap" aria-labelledby="artH">
    <div class="panel artists">
      <div style="display:flex;flex-direction:column;gap:12px">
        <span class="eyebrow">For artists</span>
        <h2 id="artH">Music videos that make your release feel big.</h2>
        <p style="color:#D9DEE8">Made for YouTube, Instagram and TikTok, with vertical versions for social media. Our work for Van West has passed 370,000 YouTube views.</p>
        <p class="af-line" lang="af">Afrikaanse musiek verdien 'n video wat net so hard slaan.</p>
        <div class="links"><a class="chip" href="music-videos/">Music videos</a></div>
      </div>
      <div class="mini">{minis}</div>
    </div>
  </section>

  <section class="wrap" aria-labelledby="areasH">
    <div class="about-strip" style="grid-template-columns:1fr">
      <div>
        <h2 id="areasH" style="font-size:clamp(22px,2.4vw,30px);margin-bottom:10px">Video, photo and design in Johannesburg and across South Africa</h2>
        <p><b>B2 Visuals</b> is a video production, photography and design company in Johannesburg. Our team works across Gauteng and travels anywhere in South Africa: to your office, on location, or to a studio in the city that suits you. <a href="about/">About us</a></p>
        <div class="areas">{"".join(f"<span>{a}</span>" for a in AREAS)}<span class="all">Anywhere in South Africa</span></div>
      </div>
    </div>
  </section>

  {cta_band(R, "Ready to look as established as you are?", "Tell us what you need. Every job is different, so we'll ask a few questions and put together a quote for your project.", "Video project enquiry")}
</main>
'''
    write("index.html", head(R, t, d, "/", ld(business) + ld(website)) + header(R, lw, lh) + body + footer(R, lw, lh))

def service_page(k, lw, lh):
    R = "../"; s = SVC[k]; sv = SERVICES[k]; slug = f"/{sv['slug']}/"; url = DOMAIN + slug
    t, d = SEO_BY_SLUG[slug]
    svc_ld = {"@context": "https://schema.org", "@type": "Service", "@id": url + "#service", "name": sv["name"], "serviceType": sv["serviceType"],
              "description": sv["desc"], "url": url, "provider": {"@id": ORG_ID}, "areaServed": area_served,
              "availableChannel": {"@type": "ServiceChannel", "serviceUrl": DOMAIN + "/contact/"}}
    lds = ld(svc_ld) + ld(faq_ld(k, url)) + ld(crumbs_ld([("Home", "/"), (sv["name"].replace(" & ", " and "), slug)]))
    subject = f"Enquiry: {html.unescape(s['nav'])}"
    makes = "".join(f'<div>{icon("check")}<span><h3>{h}</h3><p>{p}</p></span></div>' for h, p in s["makes"])
    what_lang = ' lang="af"' if k == "music" else ""
    work = ""
    if k == "music":
        cards = "".join(yt_card(p, sl, R) for sl, p in PROJECTS.items())
        work = f'''<section class="wrap" aria-labelledby="wk">
    <div class="sec-head"><h2 id="wk">Selected music videos</h2><p>Press play to watch here, or find them on YouTube.</p></div>
    <div class="mini">{cards}</div>
    <div class="credits-list"><p>And many more. See more on <a href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram</a>.</p><p><b>Van West – Vuur En Vlam</b> (2022). Directed by Jannes Erasmus; cinematography and edit by Ben Badenhorst. 370,000+ YouTube views.</p><p><b>Van West – Krake</b> (2023). Directed by Ben Badenhorst.</p><p><b>Jan Mattys – Nog Nie</b> (2026). Filmed and edited by B2 Visuals at Greensleeves Medieval Kingdom.</p></div>
  </section>'''
    related = " ".join(re.sub(r"See (.+)\.$", lambda m: f'See <a href="{R}{SERVICES[rk]["slug"]}/">{m.group(1)}</a>.', txt)
                       if "See " in txt else txt for rk, txt in s["related"])
    related = related.replace("build your own studio.", f'<a href="{R}strategy-studio-builds/">build your own studio</a>.')
    body = f'''<section class="title-hero" aria-label="{e(html.unescape(s['nav']))}">
  <div class="hero-media" aria-hidden="true">{img(s["hero"], "", R, sizes="100vw", eager=True)}</div>
  <div class="hero-fade" aria-hidden="true"></div>
  <div class="hero-content wrap">
    {breadcrumb(R, s["nav"])}
    <span class="badge">{s["nav"]}</span>
    <h1 class="svc-h1"><span class="h1-kicker">{s["kicker"]}</span><span class="h1-title">{s["h1"]}</span></h1>
    <p class="synopsis">{s["synopsis"]}</p>
    <p class="tags">{"".join(f"<span>{x}</span>" for x in s["tags"])}</p>
    <div class="hero-ctas"><a class="btn btn-primary" href="{mailto(subject)}">{icon("mail")}Email us</a><a class="btn btn-ghost" href="#faq-h">Questions</a></div>
  </div>
</section>
<main id="main">
  <section class="wrap" aria-labelledby="mk">
    <div class="tele">
      <div><h2 id="mk"{what_lang}>{s["what_h"]}</h2><p>{s["what"]}</p></div>
      <div class="uses one">{makes}</div>
    </div>
  </section>
  {work}
  <section class="wrap" aria-labelledby="wy">
    <div class="sec-head"><h2 id="wy">What it does for you</h2></div>
    {why_grid(s["why"])}
  </section>
  <section class="wrap" aria-labelledby="st">
    <div class="sec-head"><h2 id="st">How it comes together</h2><p>Every project is different, but most follow these steps.</p></div>
    {steps(s["steps"])}
  </section>
  <section class="wrap" aria-labelledby="faq-h">
    <div class="sec-head"><h2 id="faq-h">Questions</h2></div>
    {faq_html(k)}
  </section>
  <div class="wrap"><p class="links-line">{related}</p></div>
  {cta_band(R, s["cta"], "Tell us what you need. Every job is different, so we'll ask a few questions and put together a quote for your project.", subject)}
</main>
'''
    write(f"{sv['slug']}/index.html", head(R, t, d, slug, lds, og_img=s["hero"]) + header(R, lw, lh, k) + body + footer(R, lw, lh))

def about(lw, lh):
    R = "../"; t, d = SEO_BY_SLUG["/about/"]
    person = {"@context": "https://schema.org", "@type": "Person", "@id": DOMAIN + "/about/#ben", "name": "Ben Badenhorst",
              "jobTitle": "Founder and director", "worksFor": {"@id": ORG_ID}, "url": DOMAIN + "/about/"}
    about_pg = {"@context": "https://schema.org", "@type": "AboutPage", "url": DOMAIN + "/about/", "about": {"@id": ORG_ID}}
    body = f'''<section class="title-hero short" aria-label="About B2 Visuals">
  <div class="hero-media" aria-hidden="true">{img("hero-corporate-crew", "", R, sizes="100vw", eager=True)}</div>
  <div class="hero-fade" aria-hidden="true"></div>
  <div class="hero-content wrap">
    {breadcrumb(R, "About")}
    <span class="badge">About us</span>
    <h1 class="svc-h1"><span class="h1-kicker">Video, photography and design team in Johannesburg</span><span class="h1-title">A creative team <em>that also advises.</em></span></h1>
    <p class="synopsis">B2 Visuals is a video production, photography and design company in Johannesburg, working with businesses, brands and artists across South Africa.</p>
  </div>
</section>
<main id="main">
  <section class="wrap" aria-labelledby="ab1">
    <div class="twocol">
      <div class="story">
        <h2 id="ab1">Who we are</h2>
        <p>B2 Visuals was founded by director Ben Badenhorst. Today we work as a production company: for each project we put together the right team of directors, camera crew, sound, editors and producers, sized to the job.</p>
        <p>Most of our work is for businesses: corporate and teleprompter videos, podcasts and interviews, events and corporate functions, training videos and full learning platforms, testimonial videos and social media content, plus photography and design. We also advise on video strategy and marketing campaigns, and help businesses build their own studios.</p>
        <p>We still make music videos for South African artists, in Afrikaans and English. Our work for Van West has passed 370,000 views on YouTube.</p>
      </div>
      <div class="panel">
        <span class="eyebrow">How we work</span>
        <ul>
          <li>We start with what the video must achieve, then plan how to make it.</li>
          <li>Every job is different, so every quote is put together for your project.</li>
          <li>We film at your premises, on location or in a studio, anywhere in South Africa.</li>
          <li>You get finished content in the formats you need.</li>
        </ul>
      </div>
    </div>
  </section>
  <section class="wrap" aria-labelledby="ab2">
    <div class="sec-head"><h2 id="ab2">Why work with us</h2></div>
    {why_grid([("team", "The right team for every job", "We put together the crew your project needs, from a small team to a full production."),
               ("brief", "Advice, not just filming", "We help you plan what to make and how to use it."),
               ("receipt", "Quotes built around your job", "No packages that don't fit. Every quote is for your project."),
               ("pin", "Anywhere in SA", "Based in Johannesburg, working across South Africa.")])}
  </section>
  <section class="wrap" aria-labelledby="ab3">
    <div class="sec-head"><h2 id="ab3">What we do</h2></div>
    <div class="svc-grid">{"".join(svc_card(R, k) for k in ORDER)}</div>
  </section>
  {cta_band(R, "Let's talk about your project.", "Tell us what you need and we'll put together a quote.", "Video project enquiry")}
</main>
'''
    write("about/index.html", head(R, t, d, "/about/", ld(about_pg) + ld(person) + ld(crumbs_ld([("Home", "/"), ("About", "/about/")]))) + header(R, lw, lh, "about") + body + footer(R, lw, lh))

def contact(lw, lh):
    R = "../"; t, d = SEO_BY_SLUG["/contact/"]
    opts = "".join(f"<option>{html.unescape(SVC[k]['nav'])}</option>" for k in ORDER) + "<option>Something else</option>"
    body = f'''<section class="title-hero short" aria-label="Contact B2 Visuals">
  <div class="hero-media" aria-hidden="true">{img("service-corporate", "", R, sizes="100vw", eager=True)}</div>
  <div class="hero-fade" aria-hidden="true"></div>
  <div class="hero-content wrap">
    {breadcrumb(R, "Contact")}
    <span class="badge">Contact</span>
    <h1 class="svc-h1"><span class="h1-kicker">Get a quote for your video project</span><span class="h1-title">Tell us <em>what you need.</em></span></h1>
    <p class="synopsis">Email us directly. Every job is different, so we'll ask a few questions and then put together a quote for your project.</p>
  </div>
</section>
<main id="main">
  <section class="wrap" aria-labelledby="c1">
    <div class="contact-grid">
      <div class="panel email-card">
        <span class="eyebrow">Email us</span>
        <h2 id="c1"><a href="{mailto("Video project enquiry")}">{EMAIL}</a></h2>
        <p>The more you tell us, the more exact your quote. It helps to include:</p>
        <ul>
          <li>What you want to make, and who it's for</li>
          <li>Where you'd like to film</li>
          <li>Any dates or deadlines</li>
          <li>Examples of videos you like</li>
        </ul>
        <div class="hero-ctas"><a class="btn btn-primary" href="{mailto("Video project enquiry")}">{icon("mail")}Email us</a><a class="btn btn-ghost" href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram</a></div>
        <div class="nap"><b>B2 Visuals</b><span>Johannesburg, Gauteng, South Africa</span><span>Filming anywhere in South Africa</span></div>
      </div>
      <form class="form panel" id="mailForm" data-to="{EMAIL}">
        <span class="eyebrow full">Or fill this in</span>
        <p class="full form-note">This opens a ready-made email in your email app. Nothing is stored on this website.</p>
        <label>Your name<input name="name" required autocomplete="name"></label>
        <label>Company or artist name<input name="company" autocomplete="organization"></label>
        <label class="full">What do you need?
          <select name="service" required><option value="">Choose one</option>{opts}</select></label>
        <label>Where would you like to film?<input name="location" placeholder="e.g. Sandton office"></label>
        <label>Any dates or deadlines?<input name="when" placeholder="e.g. Launch in March"></label>
        <label class="full">Tell us about your project<textarea name="message" rows="5" required></textarea></label>
        <button class="btn btn-primary" type="submit">{icon("mail")}Create my email</button>
      </form>
    </div>
  </section>
  <section class="wrap" aria-labelledby="faq-h">
    <div class="sec-head"><h2 id="faq-h">Questions</h2></div>
    {faq_html("general")}
  </section>
</main>
'''
    lds = ld({"@context": "https://schema.org", "@type": "ContactPage", "url": DOMAIN + "/contact/", "about": {"@id": ORG_ID}}) + ld(faq_ld("general", DOMAIN + "/contact/")) + ld(crumbs_ld([("Home", "/"), ("Contact", "/contact/")]))
    write("contact/index.html", head(R, t, d, "/contact/", lds) + header(R, lw, lh, "contact") + body + footer(R, lw, lh))

def privacy(lw, lh):
    R = "../"
    body = f'''<main id="main" class="page-top">
  <section class="wrap prose">
    {breadcrumb(R, "Privacy policy")}
    <h1>Privacy policy</h1>
    <p>This policy explains how B2 Visuals ("we") handles personal information in line with the Protection of Personal Information Act (POPIA).</p>
    <h2>What we collect</h2>
    <p>This website does not have accounts, does not store form entries and does not use advertising trackers. When you email us, we receive the information you choose to send, such as your name, company, email address and project details.</p>
    <h2>How we use it</h2>
    <p>We use your information only to reply to you, prepare a quote and deliver your project. We do not sell it or share it with third parties, except people who work on your project with us and need it to do so.</p>
    <h2>Third-party services</h2>
    <p>This website loads fonts from Google Fonts. Music videos are played from YouTube only when you press play. These services may receive technical information such as your IP address, under their own privacy policies.</p>
    <h2>Your rights</h2>
    <p>You may ask us what information we hold about you, ask us to correct it or ask us to delete it. Email <a href="{mailto("Privacy request")}">{EMAIL}</a>.</p>
    <h2>Contact</h2>
    <p>B2 Visuals, Johannesburg, Gauteng, South Africa. <a href="{mailto()}">{EMAIL}</a></p>
  </section>
</main>
'''
    write("privacy-policy/index.html", head(R, "Privacy Policy | B2 Visuals", "How B2 Visuals handles personal information under POPIA.", "/privacy-policy/") + header(R, lw, lh) + body + footer(R, lw, lh))

def not_found(lw, lh):
    R = "/"
    body = f'''<main id="main" class="page-top">
  <section class="wrap prose">
    <h1>Page not found</h1>
    <p>The page you're looking for isn't here. Try the <a href="/">homepage</a>, see <a href="/#services">what we do</a>, or email <a href="{mailto()}">{EMAIL}</a>.</p>
  </section>
</main>
'''
    h = head(R, "Page not found | B2 Visuals", "This page could not be found.", "/404.html").replace('content="index, follow, max-image-preview:large"', 'content="noindex"')
    write("404.html", h + header(R, lw, lh) + body + footer(R, lw, lh))

# ------------------------------------------------------------------ root files
def root_files():
    shutil.copy(os.path.join(ROOT, "build", "robots.txt"), os.path.join(OUT, "robots.txt"))
    r = open(os.path.join(OUT, "robots.txt")).read().replace("/sitemap_index.xml", "/sitemap.xml").replace("YOURDOMAIN.co.za", "b2visuals.co.za")
    r = re.sub(r"https://[^/\s]+/sitemap.xml", DOMAIN + "/sitemap.xml", r)
    r = r.replace("Disallow: /wp-admin/\nAllow: /wp-admin/admin-ajax.php\n", "Allow: /\n")
    open(os.path.join(OUT, "robots.txt"), "w").write(r)
    llms = open(os.path.join(ROOT, "build", "llms.txt")).read()
    llms = re.sub(r"https://YOURDOMAIN\.co\.za", DOMAIN, llms)
    llms = llms.replace("- Phone / WhatsApp: [PHONE]\n", "").replace("[EMAIL]", EMAIL)
    llms = "\n".join(l for l in llms.split("\n") if "[PHOTOGRAPHY SITE URL]" not in l)
    llms = re.sub(r"\n+## Optional\s*$", "\n", llms)
    assert "[" not in re.sub(r"\[[^\]]+\]\(", "", llms), "placeholder left in llms.txt"
    open(os.path.join(OUT, "llms.txt"), "w").write(llms)
    urls = ["/"] + [f"/{SERVICES[k]['slug']}/" for k in ORDER] + ["/about/", "/contact/", "/privacy-policy/"]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
         "".join(f"  <url><loc>{DOMAIN}{u}</loc><lastmod>2026-12-07</lastmod></url>\n" for u in urls) + "</urlset>\n"
    open(os.path.join(OUT, "sitemap.xml"), "w").write(sm)
    shutil.copy(os.path.join(SRC_CSS, ".htaccess"), os.path.join(OUT, ".htaccess"))

def main():
    if os.path.exists(OUT): shutil.rmtree(OUT)
    os.makedirs(os.path.join(OUT, "css")); os.makedirs(os.path.join(OUT, "js"))
    shutil.copy(os.path.join(SRC_CSS, "style.css"), os.path.join(OUT, "css", "style.css"))
    shutil.copy(os.path.join(SRC_CSS, "main.js"), os.path.join(OUT, "js", "main.js"))
    lw, lh = build_images()
    home(lw, lh)
    for k in ORDER: service_page(k, lw, lh)
    about(lw, lh); contact(lw, lh); privacy(lw, lh); not_found(lw, lh)
    root_files()
    for _, slug, t, dd, _ in SEO:
        assert len(t) < 60 and len(dd) < 155, slug
    zp = os.path.join(ROOT, "website.zip")
    with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
        for base, _, files in os.walk(OUT):
            for f in files:
                full = os.path.join(base, f); z.write(full, os.path.relpath(full, OUT))
    print("ok", zp)

if __name__ == "__main__":
    main()
