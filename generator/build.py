#!/usr/bin/env python3
"""Build the Mandarin Community Club static demo."""
from __future__ import annotations
import json, shutil, html
from pathlib import Path
import data as D

GEN = Path(__file__).resolve().parent
ROOT = GEN.parent
FONTS_SRC = GEN / "fonts"
FONTS_DST = ROOT / "fonts"

PAGES = [
    ("index.html", "Home"),
    ("about.html", "About"),
    ("events.html", "Events"),
    ("venue.html", "Rent the Club"),
    ("membership.html", "Membership"),
    ("gallery.html", "Gallery"),
    ("contact.html", "Contact"),
]

def esc(s):
    return html.escape(s, quote=True)

def stars_row(rating=5.0):
    pct = max(0, min(100, float(rating) / 5.0 * 100))
    return (
        f'<span class="stars" aria-label="{rating} out of 5 stars">'
        f'<span class="stars-bg" aria-hidden="true">★★★★★</span>'
        f'<span class="stars-fg" style="width:{pct}%" aria-hidden="true">★★★★★</span>'
        f'</span>'
    )

def nav(here):
    return "\n".join(
        f'<a href="{fn}"{" aria-current=\"page\"" if fn==here else ""}>{label}</a>'
        for fn, label in PAGES
    )

def intro():
    return '''
<div id="intro" class="intro" hidden aria-hidden="true" role="dialog" aria-label="Introduction" tabindex="0">
  <div class="intro-stage">
    <div class="door l" aria-hidden="true"></div>
    <div class="door r" aria-hidden="true"></div>
  </div>
  <p class="intro-word">Mandarin Community Club</p>
  <p class="intro-skip">Click or press Esc to skip</p>
</div>'''

def header(here):
    return f'''
<a class="skip" href="#main">Skip to content</a>
{intro() if here == "index.html" else ""}
<header class="nav">
  <a class="nav-logo" href="index.html">
    <img src="img/emblem.png" alt="" width="44" height="62">
    <span><strong>MANDARIN</strong><em>Community Club</em></span>
  </a>
  <nav class="nav-links" aria-label="Primary">{nav(here)}</nav>
  <div class="nav-cta">
    <a class="btn ghost call" href="tel:{D.PHONE_TEL}">Call</a>
    <a class="btn solid" href="contact.html">Inquire</a>
    <button class="nav-burger" type="button" aria-expanded="false" aria-controls="menu" aria-label="Open menu"><span></span></button>
  </div>
  <div id="menu" class="nav-menu" hidden>
    {nav(here)}
    <a class="btn solid" href="tel:{D.PHONE_TEL}">Call {D.PHONE}</a>
  </div>
</header>
<aside class="demo" data-demo>Design preview by RGWebD <button type="button" aria-label="Dismiss">×</button></aside>'''

def footer():
    links = "".join(f'<a href="{fn}">{label}</a>' for fn, label in PAGES)
    return f'''
<footer class="foot">
  <div class="wrap foot-grid">
    <div>
      <a class="foot-brand" href="index.html">
        <img src="img/emblem.png" alt="" width="40" height="56">
        <span><strong>Mandarin Community Club</strong><em style="color:var(--moss);font-style:normal">Jacksonville, Florida</em></span>
      </a>
      <p>{esc(D.STREET)}<br>{esc(D.LOCALITY)}, {esc(D.REGION)} {esc(D.POSTAL)}</p>
      <p><a href="tel:{D.PHONE_TEL}">{esc(D.PHONE)}</a><br>
      <a href="mailto:{esc(D.EMAIL_INFO)}">{esc(D.EMAIL_INFO)}</a><br>
      <a href="mailto:{esc(D.EMAIL_RENT)}">{esc(D.EMAIL_RENT)}</a></p>
    </div>
    <div>
      <h2>Visit</h2>
      <nav class="foot-links">{links}</nav>
    </div>
    <div>
      <h2>The Club</h2>
      <p>A 501(c)(3) organization.<br>Donations are tax-deductible.</p>
      <p class="tiny"><a href="{esc(D.FB)}">Facebook</a> · <a href="{esc(D.IG)}">Instagram</a></p>
    </div>
    <div>
      <h2>The office</h2>
      <p>Call or write to ask about a program, a membership, or a rental date.</p>
      <p>The building is available to rent year round.</p>
    </div>
  </div>
  <p class="wrap foot-copy">© <span data-year></span> {esc(D.NAME_FORMAL)}. This page is a design preview by RGWebD — not the organization’s live site.</p>
</footer>
<div class="mbar" id="mbar">
  <a class="btn solid" href="tel:{D.PHONE_TEL}">Call</a>
  <a class="btn ghost" href="contact.html">Inquire</a>
</div>
<div class="progress" aria-hidden="true"><span></span></div>
'''

def org_ld():
    reviews = []
    for r in D.REVIEWS:
        if r["src"] != "Google":
            continue
        item = {
            "@type": "Review",
            "author": {"@type": "Person", "name": r["name"]},
            "reviewBody": r["text"],
            "publisher": {"@type": "Organization", "name": r["src"]},
            "reviewRating": {"@type": "Rating", "ratingValue": r["stars"], "bestRating": 5},
        }
        reviews.append(item)
    return {
        "@context": "https://schema.org",
        "@type": ["CivicStructure", "EventVenue", "NGO"],
        "name": D.NAME,
        "legalName": D.NAME_FORMAL,
        "description": D.HERO_SUB,
        "telephone": D.PHONE_TEL,
        "email": D.EMAIL_INFO,
        "url": D.SITE_CANON,
        "image": D.SITE_CANON + "img/og.png",
        "logo": D.SITE_CANON + "img/emblem.png",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": D.STREET,
            "addressLocality": D.LOCALITY,
            "addressRegion": D.REGION,
            "postalCode": D.POSTAL,
            "addressCountry": "US",
        },
        "geo": {"@type": "GeoCoordinates", "latitude": D.LAT, "longitude": D.LNG},
        "hasMap": D.GMAPS,
        "sameAs": [D.GMAPS, D.FB, D.IG],
        "aggregateRating": {
            "@type": "AggregateRating",
            "ratingValue": str(D.RATING),
            "reviewCount": str(D.REVIEW_COUNT),
            "bestRating": "5",
            "worstRating": "1",
        },
        "review": reviews,
        "nonprofitStatus": "Nonprofit501c3",
        "areaServed": {"@type": "Place", "name": "Mandarin, Jacksonville, Florida"},
    }

def faq_ld():
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in D.FAQS
        ],
    }

def page_head(title, desc, here, extra_json=None):
    canon = D.SITE_CANON + ("" if here == "index.html" else here)
    ld = [org_ld()]
    if extra_json:
        ld.extend(extra_json)
    ld_html = "\n".join(
        f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>'
        for x in ld
    )
    if here not in ("index.html", "404.html"):
        crumbs = {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": D.SITE_CANON},
                {"@type": "ListItem", "position": 2, "name": title.split(" | ")[0], "item": canon},
            ],
        }
        ld_html += f'\n<script type="application/ld+json">{json.dumps(crumbs, ensure_ascii=False)}</script>'
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canon}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{D.SITE_CANON}img/og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{D.SITE_CANON}img/og.png">
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="icon" type="image/svg+xml" href="favicon.svg">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="stylesheet" href="styles.css">
{ld_html}
</head>
<body data-page="{here}">
'''

def cta_band(title, lead):
    return f'''
<section class="cta-band">
  <div class="wrap">
    <p class="eyebrow">Come by the grounds</p>
    <h2>{esc(title)}</h2>
    <p>{esc(lead)}</p>
    <div class="ctas">
      <a class="btn solid xl" href="tel:{D.PHONE_TEL}">Call {esc(D.PHONE)}</a>
      <a class="btn ghost xl" href="contact.html">Write to the Club</a>
    </div>
  </div>
</section>'''

def review_card(r):
    return f'''
<figure class="rev-card" data-r>
  <figcaption>
    {stars_row(r["stars"])}
    <strong>{esc(r["name"])}</strong>
    <span>{esc(r["when"])} · {esc(r["src"])} review</span>
  </figcaption>
  <blockquote><p>{esc(r["text"])}</p></blockquote>
</figure>'''

def pic(stem, alt, framed=False, eager=False, cls=""):
    loading = "eager" if eager else "lazy"
    fp = "fetchpriority=\"high\"" if eager else ""
    img = (
        f'<picture><source srcset="img/{stem}.webp" type="image/webp">'
        f'<img src="img/{stem}.jpg" alt="{esc(alt)}" loading="{loading}" {fp}></picture>'
    )
    if framed:
        return f'<figure class="picket {cls}">{img}<figcaption>{esc(alt)}</figcaption></figure>'
    return img

def home():
    home_revs = "".join(review_card(r) for r in D.REVIEWS if r.get("home"))
    tape_items = ["Art Festival", "Tree Giveaway", "Tree Lighting", "Flag Retirement", "Wreath-Laying",
                  "Candidate Forums", "Halloween BINGO", "Weddings", "The Stowe Pavilion", "Billard Park"]
    tape = "".join(f"<span>{esc(m)}</span>" for m in tape_items * 2)
    return f'''
<section class="hero">
  <div class="hero-bg">{pic("hero-picket", "The Mandarin Community Club schoolhouse behind a white picket fence and live oaks.", eager=True)}</div>
  <div class="wrap hero-copy">
    <p class="eyebrow">{esc(D.HERO_KICKER)}</p>
    <h1>{esc(D.HERO_TITLE)}</h1>
    <p class="lede" style="max-width:42ch;color:inherit">An 1872 schoolhouse, a civic club since 1923, and three historic properties in the heart of Mandarin.</p>
    <div class="trust">
      {stars_row(D.RATING)}
      <span><strong>{D.RATING}</strong> from {D.REVIEW_COUNT} Google reviews</span>
    </div>
    <div class="ctas">
      <a class="btn solid xl" href="tel:{D.PHONE_TEL}">Call {esc(D.PHONE)}</a>
      <a class="btn ghost xl" href="venue.html">Rent the Club</a>
      <a class="btn ghost xl" href="membership.html">Become a member</a>
    </div>
  </div>
</section>
<div class="strip" aria-hidden="true"><div class="marq"><div>{tape}</div></div></div>
<section class="sec">
  <div class="wrap split">
    <div data-r>
      <p class="eyebrow">The Club</p>
      <h2>Open to all, especially those who live in Mandarin.</h2>
      <p>{esc(D.HERO_SUB)}</p>
      <p>The Club building was once the Mandarin School, founded by Harriet Beecher Stowe in 1872, and stands on Mandarin Road, the only designated Historic Corridor in Jacksonville, near the St. Johns River.</p>
      <div class="ctas"><a class="btn ink" href="about.html">Our history</a><a class="btn ink" href="events.html">Programs &amp; events</a></div>
    </div>
    {pic("oak", "A live oak hung with Spanish moss on the Club grounds.", framed=True)}
  </div>
</section>
<section class="sec tight" style="background:#EFEBE0">
  <div class="wrap">
    <p class="eyebrow">This year</p>
    <h2>Gather under the oaks.</h2>
    <div class="cards">
      <a class="card" href="events.html" data-r>
        <h3>Mandarin Art Festival</h3>
        <p>Every Easter weekend since 1968. In 2026, April 4 from 10 to 5 and April 5 from 10 to 4.</p>
      </a>
      <a class="card" href="venue.html" data-r>
        <h3>Host your event</h3>
        <p>Weddings, parties, and neighborhood meetings in the historic hall, at the Stowe pavilion, or at the Billard Park gazebo.</p>
      </a>
      <a class="card" href="membership.html" data-r>
        <h3>Join the Club</h3>
        <p>Membership is open to all who wish to support the mission and the historic structures.</p>
      </a>
    </div>
  </div>
</section>
<section class="sec tight">
  <div class="wrap">
    <div class="counters">
      <div class="counter" data-r><b>1872</b><span>Mandarin School</span></div>
      <div class="counter" data-r><b>1923</b><span>The Club is founded</span></div>
      <div class="counter" data-r><b>1968</b><span>Art Festival begins</span></div>
      <div class="counter" data-r><b>{D.RATING}</b><span>Google rating</span></div>
    </div>
  </div>
</section>
<section class="sec">
  <div class="wrap">
    <p class="eyebrow">From neighbors and guests</p>
    <h2>In their own words.</h2>
    <div class="rev-grid">{home_revs}</div>
    <p style="margin-top:1.2rem"><a class="btn ink" href="gallery.html">See the grounds</a></p>
  </div>
</section>
{cta_band("The number is (904) 268-1622.", "Call about a program, a membership, or a date for the hall or the pavilion.")}
'''

def about():
    offs = "".join(f"<li><strong>{esc(r)}</strong> — {esc(n)}</li>" for r,n in D.OFFICERS)
    board = "".join(f"<li>{esc(n)}</li>" for n in D.BOARD)
    return f'''
<section class="phero"><div class="wrap">
  <p class="eyebrow">About</p>
  <h1>A civic club in a schoolhouse from 1872.</h1>
  <p class="lede">Founded July 2, 1923, from the Mandarin Liberty League, and still at home in the old Mandarin School.</p>
</div></section>
<section class="sec">
  <div class="wrap split">
    <div data-r>
      <h2>Rich in history</h2>
      <p>During World War I, citizens in Mandarin formed the Liberty League. The group met at the Mandarin School. When the war ended they kept meeting, and on July 2, 1923, twenty-seven people founded the Mandarin Community Club. The first president was village postmaster Walter Jones.</p>
      <p>Located in the heart of historic Mandarin near the St. Johns River, the Club building was once the Mandarin School founded by Harriet Beecher Stowe in 1872 and listed as a Local Landmark of Historical Significance. Mandarin children received instruction here for more than 57 years; the school closed in 1929. In 1936, Edwin and Carr Mina Jones purchased the building and presented it as a gift to the Club.</p>
      <p>{esc(D.MISSION)}</p>
    </div>
    {pic("historic", "A historic photograph of the Mandarin School, now the Mandarin Community Club.", framed=True)}
  </div>
</section>
<section class="sec tight" style="background:#EFEBE0">
  <div class="wrap">
    <p class="eyebrow">Three historic properties</p>
    <h2>The school, the post office, and the park.</h2>
    <div class="cards">
      <article class="card" data-r>
        <h3>The Mandarin Community Club</h3>
        <p>The 1872 Mandarin School at 12447 Mandarin Road. Interior and exterior refurbishments in 2004 and 2005 keep the historic structure in use for meetings, weddings, parties, and more.</p>
      </article>
      <article class="card" data-r>
        <h3>Walter Jones Post Office &amp; General Store</h3>
        <p>The 1911 store, owned by the Club and leased to the Mandarin Museum and Historical Society, which offers historical tours to the public.</p>
      </article>
      <article class="card" data-r>
        <h3>Billard Commemorative Park</h3>
        <p>At 11642 Brady Road, dedicated in November 2007 on the site of the late-1890s Frederick Billard farmhouse. A veterans memorial, a butterfly garden, sidewalks, and a gazebo — with a Buy a Brick program that began in 2008.</p>
      </article>
    </div>
  </div>
</section>
<section class="sec">
  <div class="wrap split">
    <div data-r>
      <h2>Recognition</h2>
      <p>The City of Jacksonville honored the Club in 1999 for outstanding contributions to historic preservation. In 2006 the Club received the Mayor’s Neighborhood Organization Award. In 2008 it received the Jacksonville Pride Neighborhood Award of Excellence for the planning and development of Billard Commemorative Park.</p>
      <p>On May 7, 2015, the Club, together with the Mandarin Museum &amp; Historical Society, Councilman Matt Schellenberg, and the City of Jacksonville Department of Parks, Recreation, and Community Services, received the Great Save Award for their combined work to preserve the last remaining one-room schoolhouse in Duval County for the public’s benefit.</p>
    </div>
    {pic("gazebo", "The gazebo at Billard Commemorative Park.", framed=True)}
  </div>
</section>
<section class="sec tight" style="background:#EFEBE0">
  <div class="wrap" data-r>
    <p class="eyebrow">2026</p>
    <h2>Officers and board.</h2>
    <p>Officers are elected at the annual December meeting and take office in January, for a one-year term.</p>
    <div class="split">
      <div><h3>Officers</h3><ul>{offs}</ul></div>
      <div><h3>Board members</h3><ul>{board}</ul></div>
    </div>
  </div>
</section>
{cta_band("Walk the historic corridor.", "Mandarin Road is the only designated Historic Corridor in Jacksonville. The Club is at 12447.")}
'''

def events():
    rows = "".join(
        f'<li><time>{esc(d)}</time><span>{esc(t)}</span><span class="tiny">{esc(tm)}</span></li>'
        for d,t,tm in D.CAL_2026
    )
    return f'''
<section class="phero"><div class="wrap">
  <p class="eyebrow">Programs &amp; events</p>
  <h1>An Easter tradition, and a calendar that fills the year.</h1>
  <p class="lede">Civic programs, the Mandarin Art Festival, and gatherings that are often free and open to the public.</p>
</div></section>
<section class="sec">
  <div class="wrap split">
    <div data-r>
      <h2>Mandarin Art Festival</h2>
      <p>One of the Club’s most outstanding achievements is the annual Mandarin Art Festival, held every Easter weekend since 1968, except during the pandemic. Founded in 1968 by Judge Westberry and a group of local artists, it is the longest-running event of its kind in northeast Florida.</p>
      <p>Thousands of visitors return year after year. In 2026 the festival is Saturday, April 4, from 10 a.m. to 5 p.m., and Sunday, April 5, from 10 a.m. to 4 p.m.</p>
      <p><a class="btn ink" href="{esc(D.FEST_URL)}">Mandarin Art Festival site</a></p>
    </div>
    {pic("festival", "Tents and visitors at the Mandarin Art Festival under the oaks.", framed=False)}
  </div>
</section>
<section class="sec tight" style="background:#EFEBE0">
  <div class="wrap">
    <p class="eyebrow">Through the year</p>
    <h2>How the Club gathers.</h2>
    <div class="cards">
      <article class="card" data-r><h3>Tree Giveaway</h3><p>Started on Arbor Day 2017, this annual event provides free trees to the Mandarin community. In 2026 it is March 7, from 9 a.m. to 12 p.m.</p></article>
      <article class="card" data-r><h3>Christmas Tree Lighting</h3><p>Thousands of lights on a giant live tree, topped with a signature Mandarin orange tree topper. The event began in 2020 and returns December 4, 2026.</p></article>
      <article class="card" data-r><h3>Flag retirement &amp; wreath-laying</h3><p>An annual flag retirement with the Sons of the American Revolution, and a Veterans Day wreath-laying at Billard Commemorative Park, free and open to the public.</p></article>
      <article class="card" data-r><h3>Forums &amp; storm preparation</h3><p>Candidate forums and public meetings on storm and weather preparation, with guests that have included NOAA, the City of Jacksonville, and the American Red Cross. These events are free and open to the public.</p></article>
      <article class="card" data-r><h3>Halloween BINGO</h3><p>Classic BINGO, a costume contest, and carnival-style food, typically the Friday before Halloween. In 2026, October 23.</p></article>
      <article class="card" data-r><h3>Florida Citrus Fundraiser</h3><p>A partnership with the Florida Farm Bureau Federation. The 2026 pre-order period has closed; pickup is encouraged at the December 4 tree lighting, and orders should be picked up by December 6.</p></article>
    </div>
  </div>
</section>
<section class="sec">
  <div class="wrap" data-r>
    <p class="eyebrow">2026</p>
    <h2>Calendar of events.</h2>
    <ol class="cal">{rows}</ol>
  </div>
</section>
{cta_band("Save a date on the calendar.", "Call (904) 268-1622 with questions about a program or a volunteer shift.")}
'''

def venue():
    return f'''
<section class="phero"><div class="wrap">
  <p class="eyebrow">Rent the Club</p>
  <h1>A historic hall, a new pavilion, and an oak for a backdrop.</h1>
  <p class="lede">Weddings, parties, and neighborhood meetings, year round, in the heart of historic Mandarin.</p>
</div></section>
<section class="sec">
  <div class="wrap split">
    <div data-r>
      <h2>The Harriet Beecher Stowe pavilion</h2>
      <p>This covered pavilion has overhead fans and lights for day or evening events. A huge, up-lit ancient oak sits nearby as a background for a wedding or a special event, and the historic Community Club sits right next door with the catering kitchen.</p>
      <p>Email <a href="mailto:{esc(D.EMAIL_RENT)}">{esc(D.EMAIL_RENT)}</a> or call {esc(D.PHONE)} for information, dates, and rates.</p>
    </div>
    {pic("pavilion", "The Harriet Beecher Stowe pavilion on the Club grounds.", framed=True)}
  </div>
</section>
<section class="sec tight" style="background:#EFEBE0">
  <div class="wrap">
    <p class="eyebrow">The hall</p>
    <h2>About 1,500 square feet, for 80 to 115 people.</h2>
    <div class="cards">
      <article class="card" data-r><h3>The kitchen</h3><p>Two full-size electric ranges with two large ovens and two microwaves, a 20 cubic-foot refrigerator/freezer, and a commercial-size refrigerator.</p></article>
      <article class="card" data-r><h3>The floor</h3><p>Historic hardwood floors — a fitting room for dancing — with fifteen 6-foot and two 8-foot rectangular tables and more than 100 folding chairs included.</p></article>
      <article class="card" data-r><h3>The grounds</h3><p>Handicap accessible, with ample parking. The gazebo at Billard Commemorative Park is available with a Club rental for an additional fee.</p></article>
    </div>
    <div class="split" style="margin-top:2rem">
      {pic("hall", "The Club hall set for a gathering, looking toward the stage.", framed=True)}
      {pic("kitchen", "The Club kitchen.", framed=True)}
    </div>
  </div>
</section>
<section class="sec">
  <div class="wrap split">
    <div data-r>
      <h2>Rental information</h2>
      <p>A charming historic exterior with an updated and well-maintained interior, the Mandarin Community Club is available for rent year round.</p>
      <p>Costs vary depending on the day of the week. Seasonal and holiday rates may apply. Payment may be made by cashier’s check, check, money order, or credit card (Visa and Mastercard).</p>
      <p>Please help honor the history of this building with care and respect during use as an event venue.</p>
      <div class="ctas">
        <a class="btn solid" href="contact.html">Request a date</a>
        <a class="btn ink" href="gallery.html">Rental gallery</a>
      </div>
    </div>
    {pic("ceremony-front", "A ceremony on the front walk of the schoolhouse.", framed=True)}
  </div>
</section>
{cta_band("Tell us about the day you have in mind.", "The rental desk is " + D.EMAIL_RENT + ", or call " + D.PHONE + ".")}
'''

def membership():
    levels = "".join(f'<div class="level" data-r><span>{esc(n)}</span><b>{esc(p)}</b></div>' for n,p in D.MEMBER_LEVELS)
    bens = "".join(f"<li>{esc(b)}</li>" for b in D.MEMBER_BENEFITS)
    gifts = "".join(f"<li><strong>{esc(n)}</strong> — {esc(p)}</li>" for n,p in D.MEMBER_GIFTS)
    return f'''
<section class="phero"><div class="wrap">
  <p class="eyebrow">Membership &amp; support</p>
  <h1>Help keep the schoolhouse, the park, and the festival going.</h1>
  <p class="lede">Membership is open to all who wish to support the Club’s mission and the preservation of its historic structures.</p>
</div></section>
<section class="sec">
  <div class="wrap">
    <p>Although most members are residents of Mandarin, that is not a requirement to join. All levels include:</p>
    <ul>{bens}</ul>
    <div class="levels">{levels}</div>
    <p style="margin-top:1.2rem">Additional contributions on the membership form include the following gifts:</p>
    <ul>{gifts}</ul>
    <p>Mail a completed form and a check payable to Mandarin Community Club to Attn: Membership, 12447 Mandarin Road, Jacksonville, FL 32223 — or write to <a href="mailto:{esc(D.EMAIL_INFO)}">{esc(D.EMAIL_INFO)}</a>.</p>
    <div class="ctas">
      <a class="btn solid" href="mailto:{esc(D.EMAIL_INFO)}?subject=Membership%20Inquiry">Write about membership</a>
    </div>
  </div>
</section>
<section class="sec tight" style="background:#EFEBE0">
  <div class="wrap split">
    <div data-r>
      <h2>Give, or buy a brick.</h2>
      <p>The Mandarin Community Club is a 501(c)(3) organization. Donations are tax-deductible. Online gifts are accepted, and checks may be mailed to Attn: Pat Adams, 12447 Mandarin Road, Jacksonville, FL 32223.</p>
      <p>The Buy a Brick program offers personalized bricks at Billard Commemorative Park — along the sidewalks, in the Veterans Memorial area, or near the butterfly garden. Call the office at {esc(D.PHONE)} for current brick pricing and an order form.</p>
      <div class="ctas">
        <a class="btn solid" href="{esc(D.PAYPAL_DONATE)}">Donate online</a>
        <a class="btn ink" href="tel:{D.PHONE_TEL}">Call about a brick</a>
      </div>
    </div>
    {pic("tree-giveaway", "Neighbors at the annual tree giveaway.", framed=True)}
  </div>
</section>
{cta_band("The Club is glad to have you.", "Write to " + D.EMAIL_INFO + " or call " + D.PHONE + ".")}
'''

def gallery():
    items = []
    for i, (stem, alt, framed) in enumerate(D.GALLERY):
        cls = "wide" if i in (0, 3) else ""
        items.append(
            f'<a href="img/{stem}.jpg" data-lb data-alt="{esc(alt)}" class="{cls}">'
            f'<picture><source srcset="img/{stem}.webp" type="image/webp">'
            f'<img src="img/{stem}.jpg" alt="{esc(alt)}" loading="lazy"></picture></a>'
        )
    return f'''
<section class="phero"><div class="wrap">
  <p class="eyebrow">Gallery</p>
  <h1>The schoolhouse, the oak, the hall, and the festival.</h1>
</div></section>
<section class="sec">
  <div class="wrap">
    <div class="ggrid">{"".join(items)}</div>
  </div>
</section>
{cta_band("See it in person.", "Call " + D.PHONE + " to ask about a visit or a rental tour.")}
'''

def contact():
    faqs = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q,a in D.FAQS)
    revs = "".join(review_card(r) for r in D.REVIEWS)
    return f'''
<section class="phero"><div class="wrap">
  <p class="eyebrow">Contact</p>
  <h1>12447 Mandarin Road, under the canopy.</h1>
  <p class="lede">{esc(D.LOCALITY)}, {esc(D.REGION)} {esc(D.POSTAL)}. {esc(D.PHONE)}.</p>
</div></section>
<section class="sec">
  <div class="wrap split">
    <div data-r>
      <h2>Request a date, or a conversation.</h2>
      <p>Rental questions go to {esc(D.EMAIL_RENT)}. Membership questions go to {esc(D.EMAIL_INFO)}. Nothing is sent until you send the message from your own mail.</p>
      <form data-mail="{esc(D.EMAIL_RENT)}" data-subject="Rental inquiry">
        <label>Name <input name="Name" type="text" autocomplete="name" required></label>
        <label>Phone <input name="Phone" type="tel" autocomplete="tel" required></label>
        <label>Email <input name="Email" type="email" autocomplete="email"></label>
        <label>I am writing about
          <select name="Topic">
            <option>A rental date</option>
            <option>Membership</option>
            <option>A program or volunteering</option>
            <option>Something else</option>
          </select>
        </label>
        <label>Event type
          <select name="Event type">
            <option>Wedding ceremony and/or reception</option>
            <option>Bridal or baby shower</option>
            <option>Birthday reception</option>
            <option>Other event celebration</option>
            <option>Organization meeting</option>
            <option>Business or corporate meeting</option>
            <option>Not a rental</option>
          </select>
        </label>
        <label>Event date <input name="Event date" type="text" placeholder="m/d/yy"></label>
        <label>Estimated number of guests <input name="Guests" type="text"></label>
        <label>A short note <textarea name="Note" rows="5" required></textarea></label>
        <p class="tiny">If you chose membership, you can also write directly to {esc(D.EMAIL_INFO)}.</p>
        <button class="btn solid xl" type="submit">Open a message</button>
      </form>
    </div>
    <div data-r>
      <h2>The grounds</h2>
      <p>In the heart of historic Mandarin near the St. Johns River, on Mandarin Road between the canopy of live oaks.</p>
      <p><a href="tel:{D.PHONE_TEL}">{esc(D.PHONE)}</a><br>
      Membership: <a href="mailto:{esc(D.EMAIL_INFO)}">{esc(D.EMAIL_INFO)}</a><br>
      Rentals: <a href="mailto:{esc(D.EMAIL_RENT)}">{esc(D.EMAIL_RENT)}</a></p>
      <p class="tiny">Call or write to ask about the office, a program, or a date. The building is available to rent year round. The Club is handicap accessible, with ample parking and a wheelchair-accessible entrance and parking lot.</p>
      <div class="map-wrap">
        <iframe title="Map of 12447 Mandarin Road, Jacksonville" src="{esc(D.MAP_EMBED)}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
      </div>
      <p class="tiny"><a href="{esc(D.GMAPS)}">Open in Google Maps</a></p>
    </div>
  </div>
</section>
<section class="sec tight" style="background:#EFEBE0">
  <div class="wrap">
    <p class="eyebrow">Questions</p>
    <h2>Before you call.</h2>
    <div class="acc">{faqs}</div>
  </div>
</section>
<section class="sec">
  <div class="wrap">
    <p class="eyebrow">Reviews</p>
    <h2>{D.RATING} from {D.REVIEW_COUNT} Google reviews.</h2>
    <div class="rev-grid">{revs}</div>
  </div>
</section>
{cta_band("We’ll meet you at the picket fence.", "Call " + D.PHONE + ".")}
'''

def not_found():
    return f'''
<section class="notfound">
  <div>
    <p class="eyebrow">404</p>
    <h1>This path isn’t on the grounds.</h1>
    <p class="lede">The address you opened is not a page on this preview.</p>
    <div class="ctas" style="justify-content:center">
      <a class="btn solid" href="index.html">Back to the Club</a>
      <a class="btn ink" href="tel:{D.PHONE_TEL}">Call {esc(D.PHONE)}</a>
    </div>
  </div>
</section>
'''

def write_page(fn, title, desc, body, extra=None):
    html_out = page_head(title, desc, fn, extra) + header(fn) + f'<main id="main">{body}</main>' + footer() + '<script src="script.js" defer></script>\n</body></html>\n'
    (ROOT / fn).write_text(html_out, encoding="utf-8")
    print("wrote", fn, (ROOT / fn).stat().st_size)

def write_meta():
    (ROOT / "styles.css").write_text((GEN / "styles.css").read_text(), encoding="utf-8")
    (ROOT / "script.js").write_text((GEN / "script.js").read_text(), encoding="utf-8")
    FONTS_DST.mkdir(exist_ok=True)
    for f in FONTS_SRC.iterdir():
        if f.suffix == ".woff2":
            shutil.copy2(f, FONTS_DST / f.name)
    pages = [fn for fn, _ in PAGES]
    urls = []
    for p in pages:
        loc = D.SITE_CANON if p == "index.html" else D.SITE_CANON + p
        urls.append(f"  <url><loc>{loc}</loc></url>")
    (ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(urls) + "\n</urlset>\n", encoding="utf-8")
    (ROOT / "robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: " + D.SITE_CANON + "sitemap.xml\n", encoding="utf-8")
    (ROOT / "llms.txt").write_text(
        f"""# {D.NAME}

This is a design preview by RGWebD, not the organization’s live website.
Live preview: {D.SITE_CANON}

{D.NAME_FORMAL} is a 501(c)(3) civic organization at {D.STREET}, {D.LOCALITY}, {D.REGION} {D.POSTAL}.
Phone: {D.PHONE}. Membership email: {D.EMAIL_INFO}. Rental email: {D.EMAIL_RENT}.
The Club building is the 1872 Mandarin School, given to the Club in 1936. The Club was founded July 2, 1923.
It also owns the 1911 Walter Jones Post Office & General Store (leased to the Mandarin Museum and Historical Society) and Billard Commemorative Park at 11642 Brady Road.
The Mandarin Art Festival is held every Easter weekend since 1968. In 2026: April 4, 10 a.m.–5 p.m., and April 5, 10 a.m.–4 p.m.
The hall is about 1,500 square feet and accommodates 80 to 115 people. The Harriet Beecher Stowe pavilion is an outdoor event venue on the grounds.
Google rating as of November 30, 2026: {D.RATING} from {D.REVIEW_COUNT} reviews.
Hours are not listed on Google.
Membership levels: Individual or Family $35, Patron $50, Benefactor $100, Life $1,000.
""",
        encoding="utf-8",
    )
    (ROOT / "README.md").write_text(
        f"""# {D.NAME} — design preview

A static design preview by **RGWebD** for the Mandarin Community Club, a Jacksonville, Florida civic organization in the 1872 Mandarin School.

This is not the organization’s live website. Nothing here was requested from, or sent to, the Club.

- Preview: {D.SITE_CANON}
- Rebuild: `python3 generator/build.py` (also `python3 generator/logo.py` for the schoolhouse lockup)

The schoolhouse mark is redrawn from the Club’s own logo. The palette comes from the gray clapboard, red doors, white picket fence, and live oaks — not from the current website’s layout. Sources were gathered 2026-11-30.
""",
        encoding="utf-8",
    )
    print("meta written")

def main():
    write_page("index.html", "Mandarin Community Club | Jacksonville, Florida",
               "The Mandarin Community Club is a 501(c)(3) civic organization in the 1872 Mandarin School at 12447 Mandarin Road, Jacksonville. Call (904) 268-1622.",
               home())
    write_page("about.html", "About & History | Mandarin Community Club",
               "The Mandarin Community Club was founded July 2, 1923, and is at home in the 1872 Mandarin School. It also owns the 1911 Walter Jones Post Office and Billard Commemorative Park.",
               about())
    write_page("events.html", "Programs & Events | Mandarin Community Club",
               "The Mandarin Art Festival, the tree giveaway, the Christmas tree lighting, and the 2026 calendar of the Mandarin Community Club in Jacksonville, Florida.",
               events())
    write_page("venue.html", "Rent the Club | Mandarin Community Club",
               "Rent the historic Mandarin Community Club hall, the Harriet Beecher Stowe pavilion, or the Billard Park gazebo for a wedding, party, or meeting. Call (904) 268-1622.",
               venue())
    write_page("membership.html", "Membership & Support | Mandarin Community Club",
               "Join the Mandarin Community Club or make a tax-deductible gift. Membership levels begin at $35. Call (904) 268-1622.",
               membership())
    write_page("gallery.html", "Gallery | Mandarin Community Club",
               "Photographs of the Mandarin Community Club schoolhouse, the grounds, the hall, the Stowe pavilion, and the Mandarin Art Festival.",
               gallery())
    write_page("contact.html", "Contact | Mandarin Community Club",
               "Contact the Mandarin Community Club at 12447 Mandarin Road, Jacksonville, Florida 32223. Call (904) 268-1622.",
               contact(), extra=[faq_ld()])
    html_out = page_head("Page not found | Mandarin Community Club", "This path isn’t on the grounds.", "404.html") + header("404.html") + f'<main id="main">{not_found()}</main>' + footer() + '<script src="script.js" defer></script>\n</body></html>\n'
    (ROOT / "404.html").write_text(html_out, encoding="utf-8")
    print("wrote 404.html")
    write_meta()
    print("build complete")

if __name__ == "__main__":
    main()
