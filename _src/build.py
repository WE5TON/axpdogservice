#!/usr/bin/env python3
"""Builds every page of the AXP Dog Service site.

Edit the text or prices here, then run:  python3 _src/build.py
The folder starts with "_" so GitHub Pages does not publish it.
"""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://axpdogservice.co.uk"
EMAIL = "axpdogservice@outlook.com"
MOBILE, MOBILE_INTL = "07736 771170", "+447736771170"
LANDLINE, LANDLINE_INTL = "01269 608384", "+441269608384"
FACEBOOK = "https://www.facebook.com/A-X-P-Dog-Service-102608428257480"
REVIEW = "https://g.page/r/CcyqRtM9OPa5EAg/review"
AREA = "SA14, Carmarthenshire"
UPDATED = "2026-12-11"

ICONS = {
    "walk": '<path d="M13 4.5a1.5 1.5 0 1 0 0-.01M9 21l2.5-6-2.5-2 1-5 3.5 2 3 1.5M11.5 15l3 2.5.5 3.5M10 8l-3 2v3"/>',
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2.5M12 19.5V22M2 12h2.5M19.5 12H22M4.9 4.9l1.8 1.8M17.3 17.3l1.8 1.8M19.1 4.9l-1.8 1.8M6.7 17.3l-1.8 1.8"/>',
    "moon": '<path d="M20 14.5A8.5 8.5 0 0 1 9.5 4a8.5 8.5 0 1 0 10.5 10.5Z"/>',
    "door": '<path d="M5 21V4a1 1 0 0 1 1-1h12a1 1 0 0 1 1 1v17M3 21h18"/><circle cx="15" cy="12" r="1"/>',
    "paw": '<ellipse cx="5.5" cy="11" rx="1.8" ry="2.4"/><ellipse cx="9.5" cy="6" rx="1.8" ry="2.4"/><ellipse cx="14.5" cy="6" rx="1.8" ry="2.4"/><ellipse cx="18.5" cy="11" rx="1.8" ry="2.4"/><path d="M12 11.5c-2.8 0-5.6 4-5.6 6.4 0 3 3.400 1.600 5.600 1.600s5.600 1.400 5.600-1.600c0-2.400-2.800-6.400-5.600-6.400Z"/>',
    "chip": '<rect x="7" y="7" width="10" height="10" rx="2"/><path d="M10 3v4M14 3v4M10 17v4M14 17v4M3 10h4M3 14h4M17 10h4M17 14h4"/>',
    "check": '<path d="m5 12.500 4.500 4.500L19 7.500"/>',
    "phone": '<path d="M5 4h4l2 5-2.500 1.500a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2Z"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m4 7 8 6 8-6"/>',
    "text": '<path d="M4 5h16v11H9l-5 4Z"/>',
    "pin": '<path d="M12 21s7-6.200 7-11.500a7 7 0 1 0-14 0C5 14.800 12 21 12 21Z"/><circle cx="12" cy="9.500" r="2.500"/>',
    "shield": '<path d="M12 3 4 6v6c0 4.500 3.400 7.800 8 9 4.600-1.200 8-4.500 8-9V6Z"/><path d="m9 12 2 2 4-4"/>',
    "home": '<path d="M3 11.500 12 4l9 7.500M5.500 10v10h13V10"/>',
    "heart": '<path d="M12 20s-8-4.800-8-11a4.500 4.500 0 0 1 8-2.800A4.500 4.500 0 0 1 20 9c0 6.200-8 11-8 11Z"/>',
}


def icon(name):
    return f'<svg class="i" viewBox="0 0 24 24" aria-hidden="true">{ICONS[name]}</svg>'


def img(name, alt, w, h, eager=False, cls="", base=""):
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    c = f' class="{cls}"' if cls else ""
    return f'<img src="{base}img/{name}.webp" alt="{html.escape(alt)}" width="{w}" height="{h}" {load}{c}>'


SERVICES = [
    {
        "slug": "ser-pet-walking", "name": "Dog Walking", "icon": "walk",
        "price": "£12.50", "unit": "per hour, plus expenses", "amount": "12.50",
        "photo": ("walk-path", "Small dog walking along a woodland path", 1400, 933),
        "card": "Safe, reliable walks planned around your dog, from woodland trails to a splash in the stream.",
        "title": "Dog Walking in SA14, Carmarthenshire | AXP Dog Service",
        "desc": "Insured, family-run dog walking in SA14. Routes tailored to your dog, water breaks included. £12.50 per hour plus expenses.",
        "h1": "Safe, reliable dog walking",
        "body": [
            "Our dog walking service is easy, reliable and safe. We keep an eye on how every dog is getting on, so your friend enjoys their time out without being worn out.",
            "Routes are tailored to your dog, on suitable ground and with the things they love most. Does your dog love going through woodland? No problem. Do they love a little splash? So do we!",
        ],
        "includes": ["Professional dog walking", "A route that suits your dog", "Water breaks", "Reliable, consistent care"],
        "faqs": [
            ("How much does dog walking cost?", "Dog walking is £12.50 per hour, plus expenses."),
            ("Can you tailor the walk to my dog?", "Yes. We choose routes and terrain to suit your dog and what they enjoy."),
        ],
    },
    {
        "slug": "ser-dog-daycare", "name": "Dog Day Care", "icon": "sun",
        "price": "£28", "unit": "per day", "amount": "28", "tag": "Small dogs only",
        "photo": ("toys-terrier", "Small dog sitting with soft toys", 1400, 933),
        "card": "A day of company, play and attention in a family home while you are out.",
        "title": "Dog Day Care for Small Dogs, SA14 | AXP Dog Service",
        "desc": "Home-from-home day care for small dogs in SA14, Carmarthenshire. No kennels, flexible hours, play and exercise. £28 per day.",
        "h1": "Day care in a real home, not a kennel",
        "body": [
            "Finding the right place for your friend to spend the day can be difficult. At AXP we are consistently reliable and give your dog a home-from-home experience.",
            "At your free consultation we get to know your dog, their quirks and their habits, and start building the trust that helps them feel settled.",
        ],
        "includes": ["Flexible hours", "Custom meals", "A variety of toys", "Time to socialise", "Exercise", "Treats, if you would like"],
        "faqs": [
            ("How much is dog day care?", "A day stay is £28 per day."),
            ("Which dogs can come for day care?", "Day care is for small dogs only, and they need to be house trained."),
        ],
    },
    {
        "slug": "ser-dog-boarding", "name": "Dog Boarding", "icon": "moon",
        "price": "£35", "unit": "per day", "amount": "35", "tag": "Small dogs only",
        "photo": ("bed-dog", "Small dog resting in a grey dog bed", 1400, 1050),
        "card": "Overnight stays in our home with their own routine, comfy sleeping arrangements and walks.",
        "title": "Kennel-Free Dog Boarding, SA14 | AXP Dog Service",
        "desc": "Kennel-free boarding for small dogs in SA14. Your dog's own routine, comfy sleeping and walks, in a family home. £35 per day.",
        "h1": "Go away happy. They are staying with family.",
        "body": [
            "Leaving your friend behind can be stressful. We understand the bond you share, and that putting your dog just anywhere can do more harm than good.",
            "We work hard to build a bond with your dog, learning their quirks and behaviour and adapting to them, so that staying with us feels like home. We never use kennels.",
        ],
        "includes": ["A routine of your choice", "Comfy sleeping arrangements", "Professional dog walking", "Custom meals", "Toys, play and company", "Exercise", "Flexible hours", "Treats, if you would like"],
        "faqs": [
            ("Do you use kennels?", "No. Dogs stay in our home, which is why they need to be house trained."),
            ("How much is dog boarding?", "Boarding is £35 per day, for small dogs only."),
        ],
    },
    {
        "slug": "ser-drop-ins", "name": "Drop-In Visits", "icon": "door",
        "price": "Ask us", "unit": "priced to your needs",
        "photo": ("lounge-bulldog", "French bulldog resting in a bright living room", 1400, 1000),
        "card": "Drop-in visits for feeding, play, attention and fresh water.",
        "title": "Pet Drop-In Visits in SA14 | AXP Dog Service",
        "desc": "Reliable pet drop-in visits in SA14, Carmarthenshire: feeding, play, attention and fresh water. Contact us for a price.",
        "h1": "Reliable drop-in visits",
        "body": [
            "A reliable drop-in service with consistency, for feeding, play and fresh water.",
            "Tell us what your pet needs and we will talk you through the price.",
        ],
        "includes": ["Feeding", "Play and attention", "Water refilled and refreshed", "Any other requirements you have"],
        "faqs": [("How much is a drop-in visit?", "It depends on what your pet needs. Contact us for a price.")],
    },
    {
        "slug": "ser-smallpets", "name": "Small Pet Care", "icon": "paw",
        "price": "£28", "unit": "day stay · £35 boarding", "amount": "28",
        "photo": ("guinea-pigs", "Three guinea pigs on a pink blanket", 1400, 933),
        "card": "Our smaller friends get the AXP experience too.",
        "title": "Small Pet Boarding & Day Care, SA14 | AXP Dog Service",
        "desc": "Small pet day stays and boarding in SA14. Feeding, cleaning and your pet's own routine. Day stay £28, boarding £35 per day.",
        "h1": "Care for your smaller family members too",
        "body": [
            "We offer a range of services for small pets, with the same standard of care throughout.",
            "At your free consultation we talk through what your pet needs and anything particular to the kind of animal they are.",
        ],
        "includes": ["Flexible hours", "Feeding", "Cleaning", "A routine of your choice", "Overnight stays when boarding"],
        "faqs": [("How much is small pet care?", "A day stay is £28 per day and boarding is £35 per day.")],
    },
    {
        "slug": "ser-microchipping", "name": "Microchipping", "icon": "chip",
        "price": "£10", "unit": "per pet, with a £20 gift voucher", "amount": "10",
        "photo": ("microchipping", "Dog being microchipped by a trained professional", 850, 500),
        "card": "Stress-free microchipping for £10, with a £20 gift voucher included.",
        "title": "Pet Microchipping £10 in SA14 | AXP Dog Service",
        "desc": "Stress-free, professional pet microchipping in SA14, Carmarthenshire. £10 per pet and includes a £20 gift voucher. Book with AXP Dog Service.",
        "h1": "Stress-free microchipping for £10",
        "body": [
            "We understand the importance of microchipping your pets, so we have taken the time to ensure we are fully qualified to assist you.",
            "Our microchipping service is stress-free, professional and easy, and includes a £20 gift voucher.",
        ],
        "includes": ["Professional microchipping", "£20 gift voucher", "Easy and stress-free", "Flexible appointments"],
        "faqs": [
            ("How much is microchipping?", "£10 per pet, which includes a £20 gift voucher."),
        ],
    },
]

FAQS = [
    ("How do I book?", f"Send us an enquiry from the contact page, call {MOBILE} or message us on Facebook."),
    ("Do you offer a consultation?", "Yes. We offer a free consultation with every service, because it is a crucial part of getting to know your pet."),
    ("Does my dog have to be house trained?", "Yes. We do not use kennels, so your dog needs to be house trained."),
    ("What area do you cover?", "We cover the SA14 postcode area in Carmarthenshire."),
    ("Are you insured and licensed?", "Yes, we are both insured and licensed."),
    ("What size of dog can stay with you?", "Day care and boarding are for small dogs only."),
    ("When can I call?", "Our calling hours are 9am to 6pm, seven days a week. These are for bookings and enquiries and are not our operating times."),
    ("How much do your services cost?", "Dog walking is £12.50 per hour plus expenses, day care £28 per day, boarding £35 per day and microchipping £10. Drop-in visits are priced to your needs."),
]


TOPICS = dict(zip([q for q, _ in FAQS], ["booking", "booking", "care", "business", "business", "care", "booking", "prices"]))


def business():
    return {
        "@type": "LocalBusiness", "@id": f"{SITE}/#business",
        "name": "AXP Dog Service", "url": f"{SITE}/",
        "description": "Family-run, insured and licensed dog walking, day care, kennel-free boarding, drop-in visits, small pet care and microchipping.",
        "image": f"{SITE}/img/share.jpg", "logo": f"{SITE}/img/logo.png",
        "telephone": LANDLINE_INTL, "email": EMAIL,
        "address": {"@type": "PostalAddress", "addressRegion": "Carmarthenshire", "postalCode": "SA14", "addressCountry": "GB"},
        "areaServed": {"@type": "AdministrativeArea", "name": "SA14, Carmarthenshire"},
        "founder": [{"@type": "Person", "name": "April"}, {"@type": "Person", "name": "Phil"}],
        "sameAs": [FACEBOOK],
        "contactPoint": {
            "@type": "ContactPoint", "telephone": MOBILE_INTL, "contactType": "bookings",
            "hoursAvailable": {"@type": "OpeningHoursSpecification", "opens": "09:00", "closes": "18:00",
                               "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]},
        },
    }


def faq_schema(faqs):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}


def url(page):
    return f"{SITE}/" if page == "index.html" else f"{SITE}/{page}"


def page(filename, title, desc, content, current="", schema=(), crumbs=(), noindex=False):
    base = "/" if filename == "404.html" else ""

    def nav_link(href, label, key):
        cur = ' aria-current="page"' if key == current else ""
        return f'<li><a href="{base}{href}"{cur}>{label}</a></li>'

    nav = "".join(nav_link(*x) for x in [
        ("index.html", "Home", "home"), ("services.html", "Services &amp; prices", "services"),
        ("about.html", "About", "about"), ("faq.html", "FAQs", "faq"), ("contact.html", "Contact", "contact")])
    graph = [business(), *schema]
    if crumbs:
        trail = [("Home", "index.html"), *crumbs]
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i, "name": n, "item": url(p)} for i, (n, p) in enumerate(trail, 1)]})
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("<", "\\u003c")
    t, d = html.escape(title), html.escape(desc)
    seo = '<meta name="robots" content="noindex">' if noindex else f'''<link rel="canonical" href="{url(filename)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="AXP Dog Service">
<meta property="og:locale" content="en_GB">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:url" content="{url(filename)}">
<meta property="og:image" content="{SITE}/img/share-card.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="AXP Dog Service: dog walking, day care and boarding in SA14, with a free consultation">
<meta name="twitter:image" content="{SITE}/img/share-card.jpg">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{ld}</script>'''
    foot_services = "".join(f'<li><a href="{base}{s["slug"]}.html">{s["name"]}</a></li>' for s in SERVICES)
    doc = f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{d}">
{seo}
<meta name="theme-color" content="#1d3043">
<link rel="icon" href="{base}img/favicon-32x32.png" sizes="32x32">
<link rel="icon" href="{base}img/favicon-16x16.png" sizes="16x16">
<link rel="apple-touch-icon" href="{base}img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600;700&family=Fraunces:ital,opsz,wght@0,9..144,500;0,9..144,600;1,9..144,500&display=swap">
<link rel="stylesheet" href="{base}css/site.css">
<script src="{base}js/site.js" defer></script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="topbar"><div class="wrap">
  <span>{icon("pin")} Serving {AREA}</span>
  <span class="topbar-links"><a href="tel:{MOBILE_INTL}">{icon("phone")} {MOBILE}</a><a href="mailto:{EMAIL}">{icon("mail")} {EMAIL}</a></span>
</div></div>
<header class="header"><div class="wrap">
  <a class="brand" href="{base}index.html"><img src="{base}img/logo.png" alt="AXP Dog Service home" width="202" height="56"></a>
  <button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav"><span></span><span></span><span></span><b class="sr">Menu</b></button>
  <nav id="nav" aria-label="Main"><ul>{nav}</ul><a class="btn" href="{base}contact.html">Free consultation</a></nav>
</div></header>
<main id="main">
{content}
</main>
<footer class="footer">
  <div class="wrap footer-grid">
    <div><p class="footer-brand">AXP Dog Service</p><p>Family-run pet care in {AREA}. Insured, licensed and never any kennels.</p><p><a href="{FACEBOOK}" rel="noopener">Follow us on Facebook</a></p></div>
    <div><h2>Services</h2><ul>{foot_services}</ul></div>
    <div><h2>Explore</h2><ul><li><a href="{base}about.html">About us</a></li><li><a href="{base}services.html">Prices</a></li><li><a href="{base}faq.html">FAQs</a></li><li><a href="{base}contact.html">Contact</a></li></ul></div>
    <div><h2>Get in touch</h2><ul><li><a href="tel:{MOBILE_INTL}">{MOBILE}</a></li><li><a href="tel:{LANDLINE_INTL}">{LANDLINE}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li>Calls 9am–6pm, every day</li></ul></div>
  </div>
  <div class="wrap legal">© <span data-year>2026</span> AXP Dog Service. All rights reserved.</div>
</footer>
<div class="actionbar">
  <a href="tel:{MOBILE_INTL}">{icon("phone")}Call</a>
  <a href="sms:{MOBILE_INTL}">{icon("text")}Text</a>
  <a class="primary" href="{base}contact.html">{icon("paw")}Enquire</a>
</div>
</body>
</html>
'''
    (ROOT / filename).write_text(doc, encoding="utf-8")


# ---------- shared blocks ----------
def head_block(kicker, title, intro="", level=2, center=True):
    c = " center" if center else ""
    p = f"<p>{intro}</p>" if intro else ""
    return f'<div class="head{c} reveal"><p class="kicker">{kicker}</p><h{level}>{title}</h{level}>{p}</div>'


def faq_list(faqs, tagged=False):
    out = []
    for item in faqs:
        q, a = item
        tag = f' data-topic="{TOPICS[q]}"' if tagged else ""
        out.append(f'<details class="reveal"{tag}><summary>{q}</summary><p>{a}</p></details>')
    return f'<div class="faqs">{"".join(out)}</div>'


def checks(items, cls="checks"):
    return f'<ul class="{cls}">' + "".join(
        f'<li class="reveal" style="--d:{n * 60}ms">{icon("check")}{i}</li>' for n, i in enumerate(items)) + "</ul>"


def price_html(s):
    if s.get("amount"):
        return f'£<span data-count="{s["amount"]}">{s["price"][1:]}</span>'
    return s["price"]


TRAIL = '<div class="trail" aria-hidden="true">' + "".join(f"<i>{icon('paw')}</i>" for _ in range(9)) + "</div>"

PLANNER = f'''<section class="section planner-wrap" id="planner"><div class="wrap">
{head_block("Plan their care", "Build a plan in three taps", "See what suits your pet and get a price straight away.")}
<div class="planner reveal" data-planner hidden>
  <div class="planner-steps">
    <fieldset><legend><b>1</b>Who is it for?</legend><div class="choices">
      <label><input type="radio" name="pet" value="small" checked><span>Small dog</span></label>
      <label><input type="radio" name="pet" value="large"><span>Medium or large dog</span></label>
      <label><input type="radio" name="pet" value="critter"><span>Small pet</span></label>
    </div></fieldset>
    <fieldset><legend><b>2</b>What do you need?</legend><div class="choices">
      <label><input type="radio" name="need" value="walk" checked><span>{icon("walk")}Walks</span></label>
      <label><input type="radio" name="need" value="day"><span>{icon("sun")}Day care</span></label>
      <label><input type="radio" name="need" value="night"><span>{icon("moon")}Overnight</span></label>
      <label><input type="radio" name="need" value="dropin"><span>{icon("door")}Drop-ins</span></label>
      <label><input type="radio" name="need" value="chip"><span>{icon("chip")}Microchip</span></label>
    </div><p class="why" data-why></p></fieldset>
    <fieldset><legend><b>3</b><span data-qty-label>How many hours?</span></legend>
      <div class="stepper"><button type="button" data-step="-1" aria-label="Fewer">−</button><output data-qty>1</output><button type="button" data-step="1" aria-label="More">+</button></div>
    </fieldset>
  </div>
  <div class="ticket" aria-live="polite">
    <p class="kicker">Your plan</p>
    <h3 data-title>Dog Walking</h3>
    <p class="total" data-total>£12.50</p>
    <p data-sum></p>
    <ul data-notes></ul>
    <a class="btn gold big" data-send href="contact.html">Send this plan to AXP</a>
  </div>
</div>
<noscript><p class="center"><a href="services.html">See all services and prices</a></p></noscript>
</div></section>'''

# ---------- gallery ----------
GALLERY = [
    ("bedlingtons-field", "Two Bedlington Terriers in a sunny field", 570, 570, "Big skies"),
    ("walk-woods", "Dog walking through sunlit woodland", 370, 220, "Woodland sniffs"),
    ("bedlingtons-stream", "Bedlington Terriers paddling in a stream", 270, 270, "Splash time"),
    ("walk-meadow", "Dog exploring a meadow path", 270, 270, "Meadow explorer"),
    ("bedlington-grass", "Bedlington Terrier standing on the grass", 270, 270, "Looking sharp"),
    ("walk-track", "Two dogs on a countryside track", 370, 220, "Walking buddies"),
    ("walk-lane", "Black dog trotting along a country path", 270, 270, "Off we go"),
    ("walk-spaniel", "Curly-coated black dog out on a grassy walk", 370, 220, "Nose to the ground"),
]
shots = "".join(
    f'<li><button type="button" class="shot" data-full="img/{n}.webp">{img(n, alt, w, h)}<span>{cap}</span></button></li>'
    for n, alt, w, h, cap in GALLERY)
GALLERY_BLOCK = f'''<section class="section film"><div class="wrap film-head">
  {head_block("Out and about", "Muddy paws, happy faces", f'Drag to explore, or tap a photo. More on our <a href="{FACEBOOK}" rel="noopener">Facebook page</a>.', center=False)}
  <div class="arrows"><button type="button" data-scroll="-1" aria-label="Previous photos">←</button><button type="button" data-scroll="1" aria-label="More photos">→</button></div>
</div>
<ul class="filmstrip" tabindex="0" aria-label="Photo gallery">{shots}</ul>
<dialog class="lightbox"><button type="button" class="x" aria-label="Close">×</button><img src="img/walk-woods.webp" alt=""><p></p></dialog>
</section>'''

STEPS = f'''<section class="section"><div class="wrap">
{head_block("How it works", "From hello to tail wags")}
<ol class="journey" data-draw>
  <li class="reveal"><span>{icon("text")}</span><h3>Say hello</h3><p>Send a quick enquiry, call or text. Tell us about your pet and what you need.</p></li>
  <li class="reveal" style="--d:150ms"><span>{icon("heart")}</span><h3>Free consultation</h3><p>We meet you both, learn their routine and quirks, and answer your questions.</p></li>
  <li class="reveal" style="--d:300ms"><span>{icon("home")}</span><h3>Relax</h3><p>Book your dates and get on with your day. Your pet is with family.</p></li>
</ol>
</div></section>'''

CTA = f'''<section class="cta">{TRAIL}<div class="wrap center reveal">
  <h2>Come and say hello</h2><p>We offer a free consultation with every service.</p>
  <div class="cta-actions"><a class="btn gold big" href="contact.html">Book a free consultation</a><a class="btn ghost big" href="tel:{MOBILE_INTL}">{icon("phone")} {MOBILE}</a></div>
</div></section>'''

# ---------- home ----------
words = "".join(f"<span{' class=on' if n == 0 else ' aria-hidden=true'}>{w}</span>" for n, w in enumerate(["at home.", "like family.", "safe.", "adored."]))
TICKS = ["No kennels, ever", "Free consultation", "Insured &amp; licensed", "Bedlington Terrier specialists", "Family run", "Local to SA14"]
ticker = "".join(f"<span>{icon('paw')}{t}</span>" for t in TICKS)

tabs, panels = [], []
for n, s in enumerate(SERVICES):
    name, alt, w, h = s["photo"]
    tabs.append(f'<button type="button" role="tab" id="tab-{n}" aria-controls="panel-{n}" aria-selected="{str(n == 0).lower()}" tabindex="{0 if n == 0 else -1}">{icon(s["icon"])}<span>{s["name"]}</span></button>')
    tag = f'<span class="tag">{s["tag"]}</span>' if s.get("tag") else ""
    panels.append(f'''<article class="panel-view" role="tabpanel" id="panel-{n}" aria-labelledby="tab-{n}">
  {img(name, alt, w, h)}
  <div class="panel-copy">{tag}<h3>{s["name"]}</h3><p>{s["card"]}</p>
  <p class="price"><b>{price_html(s)}</b> {s["unit"]}</p>
  <a class="btn gold" href="{s["slug"]}.html">More about {s["name"].lower()}</a></div>
</article>''')

home = f'''<section class="hero"><div class="wrap hero-grid">
  <div class="hero-copy">
    <h1><span class="h1-top">Dog walking, day care &amp; boarding in SA14</span>
    <span class="h1-big">Where your dog feels <span class="rotator">{words}</span></span></h1>
    <p class="lead">Kennel-free, family-run care for dogs and small pets in Carmarthenshire.</p>
    <div class="actions"><a class="btn big" href="#planner">Plan their care</a><a class="btn big line" href="contact.html">Free consultation</a></div>
    <p class="hero-note">{icon("shield")} Insured and licensed · Calls 9am–6pm, every day</p>
  </div>
  <div class="collage" data-parallax>
    <figure class="c1" data-depth="14">{img("home-sofa-dog", "Small dog sitting happily on a leather sofa", 1400, 1050, eager=True)}</figure>
    <figure class="c2" data-depth="30">{img("bedlingtons-field", "Bedlington Terriers out in a field", 570, 570, eager=True)}<figcaption>Out exploring</figcaption></figure>
    <figure class="c3" data-depth="44">{img("rug-beagle", "Beagle resting on a cream rug", 1400, 933, eager=True)}</figure>
    <div class="sticker" data-depth="24">{icon("heart")}<span><b>Free consultation</b>with every service</span></div>
  </div>
</div></section>
<div class="ticker"><div class="ticker-run">{ticker}<span class="dup" aria-hidden="true">{ticker}</span></div></div>
{PLANNER}
<section class="section sky"><div class="wrap">
{head_block("Services", "Pick what your week needs")}
<div class="explorer" data-tabs><div class="tablist" role="tablist" aria-label="Services">{"".join(tabs)}</div><div>{"".join(panels)}</div></div>
</div></section>
<section class="section story"><div class="wrap split">
  <div class="stack reveal">{img("bedlingtons-stream", "Two Bedlington Terriers paddling in a stream", 270, 270)}{img("walk-woods", "Dog walking in sunlit woodland", 370, 220)}</div>
  <div class="reveal">
    <p class="kicker">April &amp; Phil</p>
    <blockquote>Somewhere we would leave <mark>our own pets</mark> without a second thought.</blockquote>
    <p>That is the standard we set when we started AXP, after seeing first hand how some dog services were run. Your furry friend joins the family and is treated like one of our own.</p>
    <a class="btn line" href="about.html">Read our story</a>
  </div>
</div></section>
{STEPS}
{GALLERY_BLOCK}
<section class="section sage"><div class="wrap split top">
  <div>
    {head_block("Good to know", "Quick answers", center=False)}
    {faq_list(FAQS[1:5])}
    <p><a class="more" href="faq.html">All questions and answers →</a></p>
  </div>
  <aside class="review reveal">
    <p class="stars" aria-hidden="true">❝</p>
    <h2>Already part of the pack?</h2>
    <p>A few words from you helps other local pet owners choose with confidence.</p>
    <a class="btn" href="{REVIEW}" rel="noopener">Leave a Google review</a>
  </aside>
</div></section>
{CTA}'''

page("index.html", "Dog Walking, Day Care & Boarding in SA14 | AXP Dog Service",
     "Family-run, insured and licensed dog walking, day care and kennel-free boarding in SA14. Free consultation with every service.",
     home, "home", schema=[{"@type": "WebSite", "name": "AXP Dog Service", "url": f"{SITE}/"}])


def phead(h1, intro, photos, crumbs="", extra=""):
    """Wide photo(s) with a white title card overlapping the bottom edge."""
    shots = "".join(f'<div>{img(n, alt, w, h, eager=True)}</div>' for n, alt, w, h in photos)
    return f'''<section class="phead"><div class="wrap">
<div class="phead-photo n{len(photos)} enter">{shots}</div>
<div class="phead-card enter">{crumbs}<h1>{h1}</h1><p class="lead">{intro}</p>{extra}</div>
</div></section>'''


def crumbs_for(*trail):
    links = "".join(f'<a href="{p}">{n}</a> / ' for n, p in trail[:-1])
    return f'<nav class="crumbs" aria-label="Breadcrumb">{links}<span>{trail[-1][0]}</span></nav>'


# ---------- services ----------
jump = "".join(f'<a href="#{s["slug"]}">{icon(s["icon"])}{s["name"]}</a>' for s in SERVICES)
menu = ""
for n, s in enumerate(SERVICES):
    name, alt, w, h = s["photo"]
    tag = f'<span class="tag">{s["tag"]}</span>' if s.get("tag") else ""
    menu += f'''<article class="menu-card reveal" id="{s["slug"]}" style="--d:{(n % 2) * 100}ms">
  <div class="menu-img">{img(name, alt, w, h)}</div>
  <div class="menu-body">{tag}<h2>{s["name"]}</h2><p>{s["card"]}</p>
  <p class="price"><b>{price_html(s)}</b> {s["unit"]}</p>
  <div class="menu-links"><a class="btn" href="{s["slug"]}.html">Details<span class="sr"> of {s["name"].lower()}</span></a><a class="btn line" href="contact.html?service={s["slug"]}">Enquire<span class="sr"> about {s["name"].lower()}</span></a></div></div>
</article>'''
page("services.html", "Pet Care Services & Prices in SA14 | AXP Dog Service",
     "Prices for dog walking (£12.50/hr), day care (£28), kennel-free boarding (£35), small pet care and £10 microchipping in SA14, Carmarthenshire.",
     phead("Services &amp; prices", "Clear prices, and a free consultation with every service.",
           [("running-dog", "Small white dog running across the grass", 1400, 1000)],
           extra=f'<nav class="jump" aria-label="Jump to a service">{jump}</nav>')
     + f'<section class="section"><div class="wrap menu-grid">{menu}</div></section>' + PLANNER + CTA,
     "services", crumbs=[("Services", "services.html")])

# ---------- one page per service ----------
for s in SERVICES:
    offer = {"@type": "Service", "name": s["name"], "description": s["desc"], "provider": {"@id": f"{SITE}/#business"},
             "areaServed": "SA14, Carmarthenshire", "url": url(s["slug"] + ".html")}
    if s.get("amount"):
        offer["offers"] = {"@type": "Offer", "price": s["amount"], "priceCurrency": "GBP"}
    others = "".join(
        f'<a class="mini reveal" href="{o["slug"]}.html" style="--d:{n * 60}ms">{img(o["photo"][0], "", o["photo"][2], o["photo"][3])}<span>{o["name"]}</span></a>'
        for n, o in enumerate(x for x in SERVICES if x is not s))
    tag = f'<span class="tag">{s["tag"]}</span>' if s.get("tag") else ""
    included = "".join(f'<li class="reveal" style="--d:{(n % 4) * 80}ms"><span>{icon("check")}</span>{i}</li>' for n, i in enumerate(s["includes"]))
    price = f'''<div class="pricebar"><p><b>{price_html(s)}</b> {s["unit"]}</p>{tag}</div>
<div class="phead-actions"><a class="btn big" href="contact.html?service={s["slug"]}">Enquire now</a><a class="btn big line" href="tel:{MOBILE_INTL}">{icon("phone")} {MOBILE}</a></div>'''
    body = phead(s["h1"], s["card"], [s["photo"]],
                 crumbs_for(("Home", "index.html"), ("Services", "services.html"), (s["name"], "")), price) + f'''
<section class="section"><div class="wrap intro">
  <h2 class="reveal">{s["name"]} with AXP</h2>
  <div class="reveal" style="--d:100ms">{"".join(f"<p>{p}</p>" for p in s["body"])}</div>
</div></section>
<section class="section sky"><div class="wrap">{head_block("Included", "What you get")}<ul class="included">{included}</ul></div></section>
<section class="section"><div class="wrap narrow">{head_block("Good to know", s["name"] + " questions")}{faq_list(s["faqs"])}</div></section>
<section class="section sand"><div class="wrap">{head_block("More from AXP", "Other services")}<div class="minis">{others}</div></div></section>''' + CTA
    page(s["slug"] + ".html", s["title"], s["desc"], body, "services",
         schema=[offer, faq_schema(s["faqs"])], crumbs=[("Services", "services.html"), (s["name"], s["slug"] + ".html")])

# ---------- about ----------
PROMISES = [("heart", "Pet care", "Your pet’s care is at the heart of everything we do."),
            ("shield", "Safety", "Your pet’s safety is our number one priority."),
            ("check", "Reliability", "We are reliable for both you and your pets."),
            ("home", "No kennels", "Pets stay in a family home. We are insured and licensed.")]
promises = "".join(f'<li class="reveal" style="--d:{n * 90}ms"><span>{icon(i)}</span><h3>{t}</h3><p>{p}</p></li>' for n, (i, t, p) in enumerate(PROMISES))
page("about.html", "About April & Phil, Family-Run Pet Care | AXP Dog Service",
     "Meet April and Phil, founders of AXP Dog Service: insured, licensed, kennel-free pet care in SA14 and Bedlington Terrier specialists.",
     phead("A family business, with plenty of paws", "AXP is run by April and Phil, with your pets at the heart of everything we do.",
           [("walk-woods", "Dog walking through sunlit woodland", 370, 220),
            ("bedlingtons-field", "Two Bedlington Terriers in a field", 570, 570),
            ("bedlingtons-stream", "Bedlington Terriers paddling in a stream", 270, 270)])
     + f'''<section class="section"><div class="wrap letter">
  <div class="letter-title reveal"><p class="kicker">Our story</p><h2>Why we started AXP</h2><img class="signature" src="img/signature.png" alt="Signed by April and Phil" width="312" height="176" loading="lazy"></div>
  <div class="letter-body reveal" style="--d:120ms">
    <p class="first">We created AXP Dog Service when we experienced first hand how some of the dog services out there were operating. It was unacceptable.</p>
    <p>We wanted to create something not only reliable but outstanding in every way, somewhere we would put our own pets without hesitation.</p>
    <p>When your pet joins the AXP family they have a home away from home, where they are always welcome and you can be worry free.</p>
    <p>We have put an incredible amount of work into AXP, with much more still to come.</p>
  </div>
</div></section>
<section class="section sky"><div class="wrap">{head_block("What matters to us", "Our four promises")}<ul class="promises">{promises}</ul></div></section>'''
     + GALLERY_BLOCK + CTA, "about", crumbs=[("About", "about.html")])

# ---------- faq ----------
chips = "".join(f'<button type="button" data-filter="{k}" aria-pressed="{str(k == "all").lower()}">{v}</button>'
                for k, v in [("all", "All questions"), ("booking", "Booking"), ("care", "Care"), ("prices", "Prices"), ("business", "About AXP")])
search = '<div class="search" data-js hidden><label class="sr" for="q">Search questions</label><input id="q" type="search" placeholder="Search, e.g. boarding or insurance"></div>'
page("faq.html", "Dog Walking & Boarding FAQs, SA14 | AXP Dog Service",
     "Answers about booking, the free consultation, house training, areas covered in SA14, insurance, licensing and prices.",
     phead("Ask us anything", "Search or filter. Can’t see yours? Just ask.",
           [("rug-beagle", "Beagle resting on a cream rug", 1400, 933)], extra=search)
     + f'''<section class="section"><div class="wrap faq-layout" data-faq>
<aside><div class="topics" data-js hidden>{chips}</div>
  <div class="ask"><h2>Still wondering?</h2><p>Call or text us, 9am to 6pm.</p><a class="btn" href="tel:{MOBILE_INTL}">{icon("phone")} {MOBILE}</a></div></aside>
<div>{faq_list(FAQS, tagged=True)}<p class="empty center" hidden>No match. <a href="contact.html">Ask us directly</a>.</p></div>
</div></section>''' + CTA,
     "faq", schema=[faq_schema(FAQS)], crumbs=[("FAQs", "faq.html")])

# ---------- contact ----------
picks = "".join(f'<label><input type="radio" name="service" value="{s["slug"]}" data-name="{s["name"]}"><span>{icon(s["icon"])}{s["name"]}</span></label>' for s in SERVICES)
page("contact.html", "Book a Free Consultation | AXP Dog Service, SA14",
     f"Book a free consultation with AXP Dog Service. Call {MOBILE} or {LANDLINE}, text, email or send an enquiry. Serving SA14.",
     f'''<section class="contact-page"><div class="wrap contact">
<div class="contact-intro enter">
  <h1>Let’s meet your pet</h1>
  <p class="lead">Tell us a little about them and we’ll arrange your free consultation.</p>
  <p class="live" data-live hidden></p>
</div>
<form id="enquiry" class="form enter" novalidate>
  <h2>Send an enquiry</h2>
  <div class="meter" aria-hidden="true"><i></i></div>
  <fieldset><legend>What are you after?</legend><div class="choices">{picks}<label><input type="radio" name="service" value="" data-name="Not sure yet" checked><span>Not sure yet</span></label></div></fieldset>
  <div class="row">
    <label>Your name<input name="name" autocomplete="name" required></label>
    <label>Phone number<input name="phone" type="tel" autocomplete="tel" required></label>
  </div>
  <div class="row">
    <label>About your pet <small>(name, breed, age)</small><input name="pet" required></label>
    <label>Preferred start date <small>(optional)</small><input name="date" type="date"></label>
  </div>
  <label>Anything else? <small>(optional)</small><textarea name="message" rows="4"></textarea></label>
  <p class="error" role="alert" hidden>Please fill in your name, phone number and a line about your pet.</p>
  <div class="actions">
    <button class="btn big" type="submit" value="email">Send by email</button>
    <button class="btn big line" type="submit" value="text">Send by text</button>
  </div>
  <p class="hint">This opens your email or messaging app with your details filled in. Press send there to reach us.</p>
  <p class="status" role="status" hidden>Nothing opened? <button type="button" class="linklike" id="copy">Copy your message</button> and send it to us at <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</form>
<aside class="reach">
  <ul>
    <li><a href="tel:{MOBILE_INTL}">{icon("phone")}<span><b>Call or text</b>{MOBILE}</span></a></li>
    <li><a href="tel:{LANDLINE_INTL}">{icon("phone")}<span><b>Landline</b>{LANDLINE}</span></a></li>
    <li><a href="mailto:{EMAIL}">{icon("mail")}<span><b>Email</b>{EMAIL}</span></a></li>
    <li><a href="{FACEBOOK}" rel="noopener">{icon("heart")}<span><b>Facebook</b>Message our page</span></a></li>
  </ul>
  <p><b>Calling hours:</b> Monday to Sunday, 9am–6pm. These are for bookings and enquiries, not our operating times.</p>
  <p><b>Area covered:</b> {AREA}.</p>
  {img("curly-dog", "Curly-coated small dog looking at the camera", 1400, 933)}
</aside>
</div></section>''', "contact", crumbs=[("Contact", "contact.html")])

# ---------- 404, sitemap, robots ----------
page("404.html", "Page not found | AXP Dog Service", "That page could not be found.",
     f'<section class="cta lost">{TRAIL}<div class="wrap center"><h1>This one’s wandered off</h1><p>The page you were looking for isn’t here.</p><a class="btn gold big" href="/index.html">Back to the home page</a></div></section>', noindex=True)

pages = ["index.html", "services.html", *[s["slug"] + ".html" for s in SERVICES], "about.html", "faq.html", "contact.html"]
(ROOT / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{url(p)}</loc><lastmod>{UPDATED}</lastmod></url>\n" for p in pages) + "</urlset>\n")
(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
print("Built", len(pages) + 1, "pages")
