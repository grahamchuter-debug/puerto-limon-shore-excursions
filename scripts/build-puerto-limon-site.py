#!/usr/bin/env python3
"""Generate Puerto Limon Shore Excursion static site pages."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOMAIN = "puertolimonshoreexcursion.com"
SITE = "Puerto Limon Shore Excursion"
BASE_URL = f"https://{DOMAIN}"

HERO_GRADIENT = (
    "linear-gradient(135deg, rgba(5, 150, 105, 0.62) 0%, "
    "rgba(20, 184, 166, 0.52) 50%, rgba(6, 78, 59, 0.48) 100%)"
)

TOUR_CHECKLIST = [
    "Cruise-friendly timing",
    "Wildlife opportunities (may vary by season — do not overpromise)",
    "Easy logistics from the cruise terminal",
    "Return-to-ship confidence with operator buffer",
    "Local naturalist expertise",
]

HEAD_COMMON = """  <script src="https://cdn.tailwindcss.com"></script>
  <script src="js/tailwind-config.js"></script>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;600;700&family=Source+Sans+3:wght@400;500;600;700&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="css/site.css" />"""

RETURN_BADGE = (
    '<span class="return-to-ship-badge" role="status">'
    '<svg fill="none" viewBox="0 0 24 24" stroke="currentColor" aria-hidden="true">'
    '<path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" '
    'd="M3 17h18M5 17l2-8h10l2 8M9 9l1-4h4l1 4"/></svg>'
    "Return To Ship On Time</span>"
)


def snapshot(items: dict[str, str]) -> str:
    rows = "".join(
        f'<div class="cruise-snapshot__item"><dt>{k}</dt><dd>{v}</dd></div>'
        for k, v in items.items()
    )
    return f'''<aside class="cruise-snapshot mb-10 px-4 sm:px-0" aria-label="Cruise passenger snapshot">
  <h3 class="font-display font-bold text-lg text-gray-900 mb-4">Cruise Passenger Snapshot</h3>
  <dl class="cruise-snapshot__grid">{rows}</dl>
</aside>'''


def related_links(links: list[tuple[str, str]]) -> str:
    parts = []
    for i, (href, label) in enumerate(links):
        if i:
            parts.append('<span class="text-gray-300">·</span>')
        parts.append(
            f'<a href="{href}" class="text-ocean-600 hover:text-ocean-800 font-medium">{label}</a>'
        )
    return f'''<nav class="mt-10 pt-8 border-t border-gray-100" aria-label="Related Puerto Limon guides">
  <p class="text-sm font-semibold text-gray-900 mb-3">Plan your port day</p>
  <div class="flex flex-wrap gap-3 text-sm">{"".join(parts)}</div>
</nav>'''


def cta_section() -> str:
    return '''<section class="py-16 cta-gradient"><div class="max-w-3xl mx-auto px-4 text-center">
  <h2 class="text-3xl font-display font-bold text-white mb-4">Plan Your Port Day</h2>
  <p class="text-white/85 text-sm mb-6">Compare Puerto Limon shore excursions, read the port guide and confirm departure times before you book.</p>
  <div class="flex flex-col sm:flex-row gap-4 justify-center flex-wrap">
    <a href="best-puerto-limon-shore-excursions.html" class="btn-primary inline-flex items-center justify-center text-white font-semibold px-8 py-4 rounded-full">View Puerto Limon Excursions</a>
    <a href="puerto-limon-cruise-port-guide.html" class="btn-outline inline-flex items-center justify-center text-white font-semibold px-8 py-4 rounded-full">Plan Your Port Day</a>
    <a href="tortuguero-canals-shore-excursion-puerto-limon.html" class="btn-outline inline-flex items-center justify-center text-white font-semibold px-8 py-4 rounded-full">Explore Wildlife Tours</a>
  </div>
</div></section>'''


def hero(
    path: str,
    *,
    breadcrumb: str | None = None,
    eyebrow: str,
    title_html: str,
    lead: str,
    image: str,
    aria: str,
    actions: str = "",
    tags: str = "",
) -> str:
    bc = ""
    if breadcrumb:
        bc = f'''<nav class="site-hero__breadcrumb flex items-center gap-2 mb-4 text-xs text-white/60" aria-label="Breadcrumb">
        <a href="index.html" class="hover:text-white transition-colors">Home</a>
        <svg class="w-3 h-3" fill="none" viewBox="0 0 24 24" stroke="currentColor" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"/></svg>
        <span class="text-white/80">{breadcrumb}</span>
      </nav>'''
    tag_block = (
        f'<div class="site-hero__tags flex flex-wrap gap-2 mt-5 pt-4 border-t border-white/20">{tags}</div>'
        if tags
        else ""
    )
    act_block = (
        f'<div class="site-hero__actions flex flex-col sm:flex-row gap-3">{actions}</div>'
        if actions
        else '<div class="site-hero__actions flex flex-col sm:flex-row gap-3"></div>'
    )
    return f'''<section class="site-hero">
  <div class="absolute inset-0 hero-bg-custom" style="background-image: {HERO_GRADIENT}, url('images/{image}');" role="img" aria-label="{aria}"></div>
  <div class="site-hero__inner max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
    <div class="max-w-3xl">{bc}
      <div class="site-hero__eyebrow inline-flex items-center gap-2 bg-white/15 backdrop-blur-sm border border-white/30 rounded-full px-4 py-1.5 mb-3">
        <span class="w-2 h-2 rounded-full bg-cr-400 animate-pulse"></span>
        <span class="text-white/90 text-xs font-semibold tracking-widest uppercase">{eyebrow}</span>
      </div>
      <h1 class="site-hero__title text-4xl sm:text-5xl lg:text-[3.25rem] font-display font-bold text-white leading-tight mb-3">{title_html}</h1>
      <p class="site-hero__lead text-base sm:text-lg text-white/85 font-light leading-relaxed mb-5 max-w-2xl">{lead}</p>
      {act_block}
      {tag_block}
    </div>
  </div>
  <div class="absolute bottom-0 left-0 right-0"><svg viewBox="0 0 1440 48" xmlns="http://www.w3.org/2000/svg" preserveAspectRatio="none" class="site-hero__wave" aria-hidden="true"><path d="M0 24 C360 48 1080 0 1440 24 L1440 48 L0 48 Z" fill="white"/></svg></div>
</section>'''


def shell(
    filename: str,
    *,
    title: str,
    description: str,
    keywords: str,
    canonical: str,
    preload: str,
    page: str,
    hero_file: str,
    content_file: str,
    ld_json: dict | list,
) -> None:
    ld = json.dumps(ld_json, indent=2)
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title}</title>
  <meta name="description" content="{description}" />
  <meta name="keywords" content="{keywords}" />
  <link rel="canonical" href="{canonical}" />
  <link rel="preload" as="image" href="images/{preload}" fetchpriority="high" />
  <meta property="og:type" content="website" />
  <meta property="og:url" content="{canonical}" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{description}" />
  <meta property="og:image" content="{BASE_URL}/images/{preload}" />
  <meta property="og:site_name" content="{SITE}" />
  <meta name="twitter:card" content="summary_large_image" />
  <script type="application/ld+json">
{ld}
  </script>
{HEAD_COMMON}
</head>
<body class="bg-white text-gray-800 antialiased" data-page="{page}" data-base="" data-hero="{hero_file}" data-content="{content_file}" data-trust-strip="partials/trust-strip.html">
  <div id="site-nav"></div>
  <div id="page-hero"></div>
  <div id="page-trust-strip"></div>
  <main id="page-content"></main>
  <div id="site-footer"></div>
  <script src="js/site.js"></script>
</body>
</html>'''
    (ROOT / filename).write_text(html)


def tour_content(
    name: str,
    badge: str,
    badge_class: str,
    intro: str,
    image: str,
    alt: str,
    highlights: list[tuple[str, str, str, str]],
    snap: dict[str, str],
    links: list[tuple[str, str]],
) -> str:
    checks = "".join(
        f'<li class="flex gap-2 text-sm text-gray-600"><span class="text-ocean-500">✓</span>{c}</li>'
        for c in TOUR_CHECKLIST
    )
    cards = ""
    for h_img, h_alt, h_title, h_desc in highlights:
        cards += f'''<div class="bg-white rounded-3xl overflow-hidden shadow-md border border-cr-100 flex flex-col">
      <div class="card-media h-40"><img src="images/{h_img}" alt="{h_alt}" width="400" height="240" loading="lazy" decoding="async" /></div>
      <div class="p-5"><h3 class="font-display font-semibold text-gray-900 mb-2">{h_title}</h3><p class="text-sm text-gray-600 leading-relaxed">{h_desc}</p></div>
    </div>'''
    return f'''<section class="pt-8 pb-4 bg-white"><div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8"><div class="grid lg:grid-cols-2 gap-12 items-start">
  <div>
    <div class="mb-3 flex flex-wrap gap-2"><span class="{badge_class}" role="status">{badge}</span> {RETURN_BADGE}</div>
    <h2 class="text-2xl font-display font-bold text-gray-900 mb-4">Why cruise passengers choose this excursion</h2>
    <p class="text-gray-600 leading-relaxed mb-6">{intro}</p>
    <ul class="space-y-3 mb-6">{checks}</ul>
    <p class="text-xs text-gray-500">Confirm departure times, inclusions and return policies with your operator before booking. Wildlife sightings are never guaranteed — seasons and weather affect what you may see.</p>
  </div>
  <div class="card-media rounded-3xl overflow-hidden aspect-[4/3] shadow-lg">
    <img src="images/{image}" alt="{alt}" width="600" height="450" loading="lazy" decoding="async" />
  </div>
</div></div></section>
<section class="py-14 bg-cr-50"><div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
  <div class="text-center mb-10"><h2 class="text-2xl sm:text-3xl font-display font-bold text-gray-900 mb-3">Tour Highlights</h2>
  <p class="text-gray-600 text-sm max-w-2xl mx-auto">What to expect on this Puerto Limon shore excursion.</p></div>
  <div class="grid sm:grid-cols-2 lg:grid-cols-3 gap-6">{cards}</div>
</div></section>
<section class="pb-8 bg-white"><div class="max-w-7xl mx-auto px-4">{snapshot(snap)}</div></section>
<section class="pb-16 bg-white"><div class="max-w-3xl mx-auto px-4">{related_links(links)}</div></section>
{cta_section()}'''


def faq_section(title: str, items: list[tuple[str, str]]) -> str:
    blocks = ""
    for q, a in items:
        blocks += f'''<details class="faq-item rounded-2xl border border-cr-100 p-5"><summary class="font-semibold text-gray-900 cursor-pointer">{q}</summary>
      <p class="mt-4 text-sm text-gray-500">{a}</p></details>'''
    return f'''<section class="py-16 bg-white"><div class="max-w-3xl mx-auto px-4">
  <h2 class="text-3xl font-display font-bold text-gray-900 text-center mb-8">{title}</h2>
  <div class="space-y-4">{blocks}</div>
</div></section>'''


def faq_schema(items: list[tuple[str, str]]) -> list[dict]:
    return [
        {
            "@type": "Question",
            "name": q,
            "acceptedAnswer": {"@type": "Answer", "text": a},
        }
        for q, a in items
    ]


# --- Partials ---
(ROOT / "partials").mkdir(exist_ok=True)
(ROOT / "content").mkdir(exist_ok=True)

(ROOT / "partials/nav.html").write_text('''<nav class="fixed top-0 left-0 right-0 z-50 bg-white/90 border-b border-cr-100 shadow-sm">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
    <div class="flex items-center justify-between h-12">
      <a href="index.html" class="flex items-center gap-2">
        <div class="w-7 h-7 rounded-full btn-ocean flex items-center justify-center">
          <svg class="w-4 h-4 text-white" fill="currentColor" viewBox="0 0 24 24" aria-hidden="true">
            <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-1 14H9V8h2v8zm4 0h-2V8h2v8z"/>
          </svg>
        </div>
        <span class="font-display font-semibold text-ocean-800 text-base leading-tight">Puerto Limon<br/><span class="text-[10px] font-body font-normal text-cr-600 tracking-widest uppercase">Shore Excursion</span></span>
      </a>
      <div class="hidden lg:flex items-center gap-5 text-sm font-medium">
        <a href="index.html" data-nav="home" class="text-gray-600 hover:text-ocean-600 transition-colors">Home</a>
        <a href="best-puerto-limon-shore-excursions.html" data-nav="excursions" class="text-gray-600 hover:text-ocean-600 transition-colors">Excursions</a>
        <a href="tortuguero-canals-shore-excursion-puerto-limon.html" data-nav="tortuguero" class="text-gray-600 hover:text-ocean-600 transition-colors">Tortuguero Canals</a>
        <a href="sloth-sanctuary-shore-excursion-puerto-limon.html" data-nav="sloth" class="text-gray-600 hover:text-ocean-600 transition-colors">Sloth Sanctuary</a>
        <a href="veragua-rainforest-shore-excursion-puerto-limon.html" data-nav="veragua" class="text-gray-600 hover:text-ocean-600 transition-colors">Veragua</a>
        <a href="puerto-limon-cruise-port-guide.html" data-nav="port" class="text-gray-600 hover:text-ocean-600 transition-colors">Port Guide</a>
      </div>
      <a href="best-puerto-limon-shore-excursions.html" class="hidden md:inline-flex items-center gap-2 btn-ocean text-white text-sm font-semibold px-4 py-2 rounded-full shadow-md">
        View Puerto Limon Excursions
      </a>
      <button type="button" class="lg:hidden p-2 rounded-lg text-gray-600 hover:bg-sand-50" aria-label="Open menu">
        <svg class="w-6 h-6" fill="none" viewBox="0 0 24 24" stroke="currentColor" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16"/></svg>
      </button>
    </div>
  </div>
</nav>''')

(ROOT / "partials/footer.html").write_text('''<footer class="bg-gray-900 text-gray-400 py-14">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
    <div class="grid sm:grid-cols-2 lg:grid-cols-4 gap-10 mb-12">
      <div class="sm:col-span-2 lg:col-span-1">
        <a href="index.html" class="font-display font-semibold text-white text-lg">Puerto Limon Shore Excursion</a>
        <p class="mt-3 text-sm leading-relaxed">Planning guide for cruise visitors to Puerto Limon, Limon province, Costa Rica. Not affiliated with any cruise line.</p>
        <p class="mt-2 text-sm"><a href="https://puertolimonshoreexcursion.com" class="hover:text-white transition-colors">puertolimonshoreexcursion.com</a></p>
      </div>
      <div>
        <h3 class="text-white text-sm font-semibold uppercase tracking-wider mb-4">Excursions</h3>
        <ul class="space-y-2 text-sm">
          <li><a href="tortuguero-canals-shore-excursion-puerto-limon.html" class="hover:text-white transition-colors">Tortuguero Canals</a></li>
          <li><a href="sloth-sanctuary-shore-excursion-puerto-limon.html" class="hover:text-white transition-colors">Sloth Sanctuary</a></li>
          <li><a href="veragua-rainforest-shore-excursion-puerto-limon.html" class="hover:text-white transition-colors">Veragua Rainforest</a></li>
          <li><a href="cahuita-national-park-shore-excursion-puerto-limon.html" class="hover:text-white transition-colors">Cahuita National Park</a></li>
          <li><a href="jaguar-rescue-centre-shore-excursion-puerto-limon.html" class="hover:text-white transition-colors">Jaguar Rescue Centre</a></li>
        </ul>
      </div>
      <div>
        <h3 class="text-white text-sm font-semibold uppercase tracking-wider mb-4">Guides</h3>
        <ul class="space-y-2 text-sm">
          <li><a href="best-puerto-limon-shore-excursions.html" class="hover:text-white transition-colors">Best Excursions</a></li>
          <li><a href="puerto-limon-cruise-port-guide.html" class="hover:text-white transition-colors">Port Guide</a></li>
          <li><a href="one-day-in-puerto-limon-from-a-cruise-ship.html" class="hover:text-white transition-colors">One Day in Puerto Limon</a></li>
          <li><a href="is-puerto-limon-worth-visiting.html" class="hover:text-white transition-colors">Is Puerto Limon Worth Visiting?</a></li>
          <li><a href="puerto-limon-vs-puntarenas-shore-excursions.html" class="hover:text-white transition-colors">Puerto Limon vs Puntarenas</a></li>
        </ul>
      </div>
    </div>
    <div class="border-t border-gray-800 pt-8 text-xs text-center sm:text-left">
      <p>&copy; 2026 Puerto Limon Shore Excursion · puertolimonshoreexcursion.com. Verify times and availability with operators before booking.</p>
    </div>
  </div>
</footer>''')

(ROOT / "partials/trust-strip.html").write_text('''<section class="trust-strip" aria-label="Puerto Limon shore excursion highlights">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
    <ul class="trust-strip__list">
      <li class="trust-strip__item"><span class="trust-strip__check" aria-hidden="true">✔</span> Sloths &amp; Monkeys</li>
      <li class="trust-strip__item"><span class="trust-strip__check" aria-hidden="true">✔</span> Rainforest Canals</li>
      <li class="trust-strip__item"><span class="trust-strip__check" aria-hidden="true">✔</span> Wildlife Safaris</li>
      <li class="trust-strip__item"><span class="trust-strip__check" aria-hidden="true">✔</span> Cruise-Friendly Returns</li>
    </ul>
  </div>
</section>''')

print("Partials written")

LINKS_DEFAULT = [
    ("puerto-limon-cruise-port-guide.html", "Port Guide"),
    ("best-puerto-limon-shore-excursions.html", "Best Excursions"),
    ("one-day-in-puerto-limon-from-a-cruise-ship.html", "One Day Itinerary"),
    ("tortuguero-canals-shore-excursion-puerto-limon.html", "Tortuguero Canals"),
    ("sloth-sanctuary-shore-excursion-puerto-limon.html", "Sloth Sanctuary"),
    ("veragua-rainforest-shore-excursion-puerto-limon.html", "Veragua Rainforest"),
]

HOME_FAQ = [
    ("How long do cruise ships stay in Puerto Limon?", "Most Puerto Limon port calls run 8 to 10 hours — enough for a full wildlife or rainforest excursion with return buffer before all aboard."),
    ("What is the best shore excursion from Puerto Limon?", "Tortuguero-style canal tours are the most popular for wildlife. Sloth sanctuaries suit families; Veragua and Cahuita offer rainforest and coastal nature. Match the tour to your interests and port time."),
    ("Can you see sloths and monkeys from Puerto Limon?", "Many excursions visit sanctuaries or rainforest areas where sloths and monkeys are often spotted, but sightings vary by season, weather and habitat — no operator can guarantee wildlife every trip."),
    ("Is Puerto Limon safe for cruise passengers?", "Tourist areas and organized shore excursions are generally safe when you stay with reputable operators, follow guide advice and avoid wandering alone in unfamiliar neighborhoods."),
    ("Ship excursion or book independently in Puerto Limon?", "Ship tours guarantee the vessel waits if the operator is late. Reputable local operators plan returns with buffer — always confirm policies and your all-aboard time before booking ashore."),
]

# --- Heroes ---
(ROOT / "partials/hero-home.html").write_text(hero(
    "partials/hero-home.html", eyebrow="Puerto Limon · Costa Rica", image="hero-puerto-limon.png",
    aria="Sloth hanging from a tree branch in Costa Rica rainforest on Puerto Limon shore excursion",
    title_html='Puerto Limon Shore<br/><span class="text-cr-300">Excursions</span><br/>from the Cruise Port',
    lead="Sloths, monkeys, rainforest canals, wildlife sanctuaries and national parks — the Costa Rica shore excursions cruise passengers book from Puerto Limon on the Caribbean coast.",
    actions='''<a href="best-puerto-limon-shore-excursions.html" class="btn-primary inline-flex items-center justify-center gap-2 text-white font-semibold px-7 py-3 rounded-full text-sm shadow-xl">View Puerto Limon Excursions</a>
          <a href="puerto-limon-cruise-port-guide.html" class="btn-outline inline-flex items-center justify-center gap-2 text-white font-semibold px-7 py-3 rounded-full text-sm">Plan Your Port Day</a>''',
    tags='''<span class="inline-flex items-center bg-white/10 border border-white/25 rounded-full px-3.5 py-1.5 text-xs font-semibold text-white">Sloths &amp; Monkeys</span>
          <span class="inline-flex items-center bg-white/10 border border-white/25 rounded-full px-3.5 py-1.5 text-xs font-semibold text-white">Rainforest Canals</span>
          <span class="inline-flex items-center bg-white/10 border border-white/25 rounded-full px-3.5 py-1.5 text-xs font-semibold text-white">Wildlife Safaris</span>
          <span class="inline-flex items-center bg-white/10 border border-white/25 rounded-full px-3.5 py-1.5 text-xs font-semibold text-white">Afro-Caribbean Culture</span>
          <span class="inline-flex items-center bg-white/10 border border-white/25 rounded-full px-3.5 py-1.5 text-xs font-semibold text-white">Cruise Passengers</span>'''
))

HERO_PAGES = [
    ("hero-best-excursions.html", "Best Excursions", "Costa Rica Wildlife", "best-puerto-limon-excursions.png",
     "Comparison of top Puerto Limon cruise shore excursions including canals, sloths and rainforest tours",
     "Best Puerto Limon<br/><span class=\"text-cr-300\">Shore Excursions</span>",
     "Compare Tortuguero canals, sloth sanctuaries, Veragua rainforest, Cahuita and rescue-centre tours timed for typical Puerto Limon port calls."),
    ("hero-port-guide.html", "Port Guide", "Puerto Limon / Moin Terminal", "puerto-limon-port.png",
     "Puerto Limon Costa Rica cruise port and Moin terminal for passenger shore excursions on the Caribbean coast",
     "Puerto Limon Cruise<br/><span class=\"text-cr-300\">Port Guide</span>",
     "Where ships dock, terminal logistics, excursion timing, wildlife opportunities and return-to-ship advice for first-time visitors."),
    ("hero-one-day.html", "One Day Itinerary", "Cruise Port Day", "one-day-puerto-limon.png",
     "Costa Rica rainforest wildlife and Caribbean culture for cruise passengers planning one day in Puerto Limon",
     "One Day in Puerto Limon<br/><span class=\"text-cr-300\">from a Cruise Ship</span>",
     "Sample itineraries for wildlife mornings, Afro-Caribbean lunch, afternoon rainforest and return advice."),
    ("hero-tortuguero.html", "Tortuguero Canals", "Rainforest Waterways", "tortuguero-canals.png",
     "Murky green canal winding through dense tropical rainforest at Tortuguero National Park on Puerto Limon shore excursion",
     "Tortuguero Canals<br/><span class=\"text-cr-300\">from Puerto Limon</span>",
     "Boat safari through jungle waterways — monkeys, birds, caimans and lush canal scenery on Costa Rica's Caribbean side."),
    ("hero-sloth.html", "Sloth Sanctuary", "Wildlife Up Close", "sloth-sanctuary.png",
     "Two-toed sloth hanging from a mossy tree branch in the lush green rainforest of a Sloth Sanctuary near Puerto Limon, Costa Rica",
     "Sloth Sanctuary<br/><span class=\"text-cr-300\">Shore Excursion</span>",
     "Family-friendly sanctuary visits with sloths, monkeys and rescued rainforest animals — easy logistics from the cruise terminal."),
    ("hero-veragua.html", "Veragua Rainforest", "Canopy &amp; Trails", "veragua-rainforest.png",
     "Three-toed sloth hanging from a tree branch in the lush green canopy of Veragua Rainforest on Puerto Limon shore excursion",
     "Veragua Rainforest<br/><span class=\"text-cr-300\">Shore Excursion</span>",
     "Aerial tram, waterfall trails and wildlife exhibits in a private rainforest reserve — Costa Rica's Caribbean biodiversity up close."),
    ("hero-cahuita.html", "Cahuita National Park", "Coastal Rainforest", "cahuita-national-park.png",
     "Raccoon on a sandy forest trail at Cahuita National Park on shore excursion from Puerto Limon, Costa Rica",
     "Cahuita National Park<br/><span class=\"text-cr-300\">Shore Excursion</span>",
     "Coastal trail through rainforest meeting turquoise Caribbean waters — snorkeling, wildlife and a quieter alternative to canal crowds."),
    ("hero-jaguar.html", "Jaguar Rescue Centre", "Wildlife Rehabilitation", "jaguar-rescue-centre.png",
     "Jaguar Rescue Centre wildlife rehabilitation tour on shore excursion from Puerto Limon Costa Rica cruise port",
     "Jaguar Rescue Centre<br/><span class=\"text-cr-300\">Shore Excursion</span>",
     "Guided visit to a respected rescue centre — sloths, monkeys, big cats and birds with conservation-focused naturalist guides."),
    ("hero-worth-visiting.html", "Worth Visiting?", "Cruise Planning", "puerto-limon-intro.png",
     "Costa Rica Caribbean rainforest and wildlife for cruise passengers evaluating Puerto Limon port calls",
     "Is Puerto Limon<br/><span class=\"text-cr-300\">Worth Visiting?</span>",
     "Honest guide for cruise passengers deciding whether Puerto Limon delivers enough wildlife and rainforest for your port day."),
    ("hero-vs-puntarenas.html", "Puerto Limon vs Puntarenas", "Costa Rica Cruise Ports", "rainforest-wildlife.png",
     "Costa Rica Caribbean and Pacific cruise port shore excursions compared for wildlife and rainforest planning",
     "Puerto Limon vs Puntarenas<br/><span class=\"text-cr-300\">Shore Excursions</span>",
     "Compare Caribbean rainforest wildlife at Puerto Limon with Pacific-side Puntarenas to pick the right Costa Rica port day."),
]

for hf, crumb, eyebrow, img, aria, title, lead in HERO_PAGES:
    (ROOT / f"partials/{hf}").write_text(hero(
        f"partials/{hf}", breadcrumb=crumb, eyebrow=eyebrow, image=img, aria=aria,
        title_html=title, lead=lead))

print("Heroes written")

# --- Home content ---
(ROOT / "content/home.html").write_text('''<section class="pt-8 pb-8 bg-white"><div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
  <div class="text-center mb-10">
    <div class="section-label mx-auto">Best Excursions</div>
    <h2 class="text-3xl sm:text-4xl font-display font-bold text-gray-900 mb-4">Best Puerto Limon Cruise Excursions</h2>
    <p class="text-gray-600 text-sm max-w-2xl mx-auto">Ranked for cruise schedules — Tortuguero canals, sloth sanctuaries, Veragua rainforest, Cahuita National Park and wildlife rescue centres across Costa Rica's Caribbean coast.</p>
  </div>
  <div class="grid sm:grid-cols-2 lg:grid-cols-4 gap-6">
    <div class="card-hover bg-white rounded-3xl overflow-hidden shadow-md border border-cr-50 flex flex-col">
      <div class="card-media h-44"><img src="images/tortuguero-canals.png" alt="Canal through dense tropical rainforest at Tortuguero National Park on shore excursion from Puerto Limon cruise port" width="600" height="352" loading="lazy" decoding="async" /></div>
      <div class="p-6 flex flex-col flex-1"><h3 class="text-lg font-display font-semibold text-gray-900 mb-2">Tortuguero Canals</h3><p class="text-sm text-gray-500 flex-1">Jungle waterway boat safari — Puerto Limon's signature wildlife experience.</p>
      <a href="tortuguero-canals-shore-excursion-puerto-limon.html" class="mt-5 btn-ocean inline-flex items-center justify-center text-white text-xs font-semibold px-5 py-2.5 rounded-full">Canal Tour</a></div>
    </div>
    <div class="card-hover bg-white rounded-3xl overflow-hidden shadow-md border border-cr-50 flex flex-col">
      <div class="card-media h-44"><img src="images/sloth-sanctuary.png" alt="Two-toed sloth hanging from a mossy tree branch at a Sloth Sanctuary on shore excursion from Puerto Limon cruise port" width="600" height="352" loading="lazy" decoding="async" /></div>
      <div class="p-6 flex flex-col flex-1"><h3 class="text-lg font-display font-semibold text-gray-900 mb-2">Sloth Sanctuary</h3><p class="text-sm text-gray-500 flex-1">Up-close sloths and monkeys — ideal for families and first-timers.</p>
      <a href="sloth-sanctuary-shore-excursion-puerto-limon.html" class="mt-5 btn-ocean inline-flex items-center justify-center text-white text-xs font-semibold px-5 py-2.5 rounded-full">Sloth Tour</a></div>
    </div>
    <div class="card-hover bg-white rounded-3xl overflow-hidden shadow-md border border-cr-50 flex flex-col">
      <div class="card-media h-44"><img src="images/veragua-rainforest.png" alt="Three-toed sloth in Veragua Rainforest canopy on shore excursion from Puerto Limon Costa Rica cruise port" width="600" height="352" loading="lazy" decoding="async" /></div>
      <div class="p-6 flex flex-col flex-1"><h3 class="text-lg font-display font-semibold text-gray-900 mb-2">Veragua Rainforest</h3><p class="text-sm text-gray-500 flex-1">Canopy tram, waterfalls and rainforest biodiversity.</p>
      <a href="veragua-rainforest-shore-excursion-puerto-limon.html" class="mt-5 btn-ocean inline-flex items-center justify-center text-white text-xs font-semibold px-5 py-2.5 rounded-full">Rainforest Tour</a></div>
    </div>
    <div class="card-hover bg-white rounded-3xl overflow-hidden shadow-md border border-cr-50 flex flex-col">
      <div class="card-media h-44"><img src="images/cahuita-national-park.png" alt="Raccoon on a forest trail at Cahuita National Park on hidden gem shore excursion from Puerto Limon Costa Rica" width="600" height="352" loading="lazy" decoding="async" /></div>
      <div class="p-6 flex flex-col flex-1"><h3 class="text-lg font-display font-semibold text-gray-900 mb-2">Cahuita National Park</h3><p class="text-sm text-gray-500 flex-1">Coastal rainforest trail and Caribbean reef scenery.</p>
      <a href="cahuita-national-park-shore-excursion-puerto-limon.html" class="mt-5 btn-ocean inline-flex items-center justify-center text-white text-xs font-semibold px-5 py-2.5 rounded-full">Cahuita Tour</a></div>
    </div>
  </div>
  <p class="text-center mt-8"><a href="best-puerto-limon-shore-excursions.html" class="text-ocean-600 font-semibold text-sm">See full comparison →</a></p>
</div></section>
<section class="pt-4 pb-8 bg-white"><div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8"><div class="grid lg:grid-cols-2 gap-12 items-center">
  <div>
    <div class="inline-flex items-center gap-2 text-ocean-600 text-xs font-semibold tracking-widest uppercase mb-3"><div class="w-8 h-px bg-ocean-400"></div>Puerto Limon Cruise Port</div>
    <h2 class="text-3xl sm:text-4xl font-display font-bold text-gray-900 mb-5">Why Cruise Passengers<br/><span class="text-ocean-600">Choose Puerto Limon</span></h2>
    <p class="text-gray-600 leading-relaxed mb-5">Puerto Limon is Costa Rica's Caribbean gateway — not a typical beach-only stop. From this port you reach <strong>rainforest canals</strong>, <strong>sloth sanctuaries</strong>, <strong>Veragua's canopy tram</strong>, <strong>Cahuita National Park</strong> and the <strong>Jaguar Rescue Centre</strong>. Most port calls run <strong>8–10 hours</strong>, enough for a full wildlife safari with return buffer. The city also reflects vibrant <strong>Afro-Caribbean culture</strong> — worth a taste if your schedule allows.</p>
    <a href="puerto-limon-cruise-port-guide.html" class="btn-ocean inline-flex items-center justify-center gap-2 text-white font-semibold px-7 py-3.5 rounded-full text-sm shadow-lg">Plan Your Port Day</a>
  </div>
  <div class="info-image rounded-3xl aspect-[4/3] shadow-2xl overflow-hidden">
    <img src="images/puerto-limon-intro.png" alt="Costa Rica Caribbean rainforest and wildlife representing Puerto Limon cruise shore excursion destinations" width="800" height="600" loading="lazy" decoding="async" />
  </div>
</div></div></section>
<section class="py-16 bg-cr-50"><div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
  <div class="text-center mb-12"><h2 class="text-3xl font-display font-bold text-gray-900">Featured Excursions</h2>
  <p class="text-gray-600 text-sm mt-3 max-w-xl mx-auto">Most-booked Puerto Limon shore excursions for cruise passengers.</p></div>
  <div class="grid sm:grid-cols-2 lg:grid-cols-4 gap-6">
    <div class="card-hover bg-white rounded-3xl overflow-hidden shadow-md border border-cr-50 flex flex-col">
      <div class="card-media h-44"><img src="images/jaguar-rescue-centre.png" alt="Jaguar Rescue Centre wildlife rehabilitation on shore excursion from Puerto Limon Costa Rica cruise port" width="600" height="352" loading="lazy" decoding="async" /></div>
      <div class="p-6 flex flex-col flex-1"><h3 class="text-lg font-display font-semibold text-gray-900 mb-2">Jaguar Rescue Centre</h3><p class="text-sm text-gray-500 flex-1">Conservation-focused visit with rescued rainforest animals.</p>
      <a href="jaguar-rescue-centre-shore-excursion-puerto-limon.html" class="mt-5 btn-ocean inline-flex items-center justify-center text-white text-xs font-semibold px-5 py-2.5 rounded-full">Rescue Centre</a></div>
    </div>
    <div class="card-hover bg-white rounded-3xl overflow-hidden shadow-md border border-cr-50 flex flex-col">
      <div class="card-media h-44"><img src="images/tortuguero-canals.png" alt="Rainforest canal at Tortuguero National Park on wildlife shore excursion from Puerto Limon cruise port" width="600" height="352" loading="lazy" decoding="async" /></div>
      <div class="p-6 flex flex-col flex-1"><h3 class="text-lg font-display font-semibold text-gray-900 mb-2">Canal Wildlife Safari</h3><p class="text-sm text-gray-500 flex-1">Boat tour through jungle waterways — Puerto Limon's top draw.</p>
      <a href="tortuguero-canals-shore-excursion-puerto-limon.html" class="mt-5 btn-ocean inline-flex items-center justify-center text-white text-xs font-semibold px-5 py-2.5 rounded-full">Tortuguero</a></div>
    </div>
    <div class="card-hover bg-white rounded-3xl overflow-hidden shadow-md border border-cr-50 flex flex-col">
      <div class="card-media h-44"><img src="images/sloth.png" alt="Two-toed sloth in lush green rainforest at a Sloth Sanctuary on wildlife shore excursion from Puerto Limon cruise port" width="600" height="352" loading="lazy" decoding="async" /></div>
      <div class="p-6 flex flex-col flex-1"><h3 class="text-lg font-display font-semibold text-gray-900 mb-2">Sloths &amp; Monkeys</h3><p class="text-sm text-gray-500 flex-1">Sanctuary and rainforest routes for reliable wildlife viewing.</p>
      <a href="sloth-sanctuary-shore-excursion-puerto-limon.html" class="mt-5 btn-ocean inline-flex items-center justify-center text-white text-xs font-semibold px-5 py-2.5 rounded-full">Wildlife Tour</a></div>
    </div>
    <div class="card-hover bg-white rounded-3xl overflow-hidden shadow-md border border-cr-50 flex flex-col">
      <div class="card-media h-44"><img src="images/veragua-rainforest.png" alt="Three-toed sloth in Veragua Rainforest on wildlife shore excursion from Puerto Limon cruise port" width="600" height="352" loading="lazy" decoding="async" /></div>
      <div class="p-6 flex flex-col flex-1"><h3 class="text-lg font-display font-semibold text-gray-900 mb-2">Rainforest Wildlife</h3><p class="text-sm text-gray-500 flex-1">Monkeys, birds and tropical flora across Caribbean Costa Rica.</p>
      <a href="veragua-rainforest-shore-excursion-puerto-limon.html" class="mt-5 btn-ocean inline-flex items-center justify-center text-white text-xs font-semibold px-5 py-2.5 rounded-full">Veragua Tour</a></div>
    </div>
  </div>
</div></section>''' + f'''
<section class="pb-8 bg-white"><div class="max-w-7xl mx-auto px-4">{snapshot({
    "Typical Time In Port": "8–10 hours (typical)",
    "Best For": "Wildlife, rainforest, canals &amp; sanctuaries",
    "Activity Level": "Varies — see comparison",
    "Family Friendly": "Excellent with age-appropriate tour picks",
    "Return To Ship Friendly": "Operators usually allow 60–90 min buffer",
    "Popular Excursion Types": "Canals, sloths, Veragua, Cahuita, rescue centre",
})}</div></section>''' + '''
<section class="py-16 bg-sand-50"><div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
  <h2 class="text-3xl font-display font-bold text-gray-900 text-center mb-10">Top Things To Do in Puerto Limon</h2>
  <div class="grid sm:grid-cols-2 lg:grid-cols-3 gap-6 text-sm">
    <div class="bg-white rounded-3xl p-6 border border-cr-100"><h3 class="font-display font-bold text-lg mb-2">Tortuguero Canals</h3><p class="text-gray-600">Boat safari through rainforest waterways — monkeys, birds, caimans and lush canal scenery on Costa Rica's Caribbean side.</p></div>
    <div class="bg-white rounded-3xl p-6 border border-cr-100"><h3 class="font-display font-bold text-lg mb-2">Sloth Sanctuaries</h3><p class="text-gray-600">Rescued sloths and monkeys up close — family-friendly with manageable drive times from the cruise terminal.</p></div>
    <div class="bg-white rounded-3xl p-6 border border-cr-100"><h3 class="font-display font-bold text-lg mb-2">Veragua Rainforest</h3><p class="text-gray-600">Aerial tram, waterfall trails and wildlife exhibits in a private reserve — strong rainforest immersion.</p></div>
    <div class="bg-white rounded-3xl p-6 border border-cr-100"><h3 class="font-display font-bold text-lg mb-2">Cahuita National Park</h3><p class="text-gray-600">Coastal trail where rainforest meets reef — snorkeling and wildlife with a quieter, hidden-gem feel.</p></div>
    <div class="bg-white rounded-3xl p-6 border border-cr-100"><h3 class="font-display font-bold text-lg mb-2">Jaguar Rescue Centre</h3><p class="text-gray-600">Respected rehabilitation centre with naturalist guides — sloths, monkeys, big cats and birds.</p></div>
    <div class="bg-white rounded-3xl p-6 border border-cr-100"><h3 class="font-display font-bold text-lg mb-2">Afro-Caribbean Culture</h3><p class="text-gray-600">Caribbean cuisine, music and market culture in Puerto Limon city when your schedule allows a town stop.</p></div>
  </div>
</div></section>
<section class="py-16 bg-white"><div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8"><div class="grid lg:grid-cols-2 gap-12 items-center">
  <div class="card-media rounded-3xl overflow-hidden aspect-[4/3] shadow-lg">
    <img src="images/veragua-rainforest.png" alt="Three-toed sloth in lush green Veragua Rainforest canopy on Puerto Limon shore excursion" width="600" height="450" loading="lazy" decoding="async" />
  </div>
  <div>
    <h2 class="text-3xl font-display font-bold text-gray-900 mb-4">Wildlife Safaris From Puerto Limon</h2>
    <p class="text-gray-600 leading-relaxed mb-4">Puerto Limon's real advantage is Caribbean rainforest access. <a href="tortuguero-canals-shore-excursion-puerto-limon.html" class="text-ocean-600 font-medium">Tortuguero-style canal tours</a> draw the biggest crowds but deliver iconic waterway wildlife. <a href="sloth-sanctuary-shore-excursion-puerto-limon.html" class="text-ocean-600 font-medium">Sloth sanctuaries</a> suit travelers who want predictable close-up encounters without long boat rides.</p>
    <p class="text-gray-600 leading-relaxed mb-5">Wildlife sightings vary by season and weather — no tour can guarantee monkeys or sloths every trip. Reputable operators use naturalist guides and plan return times with buffer before all aboard.</p>
    <a href="best-puerto-limon-shore-excursions.html" class="text-ocean-600 font-semibold text-sm">Compare all excursions →</a>
  </div>
</div></div></section>
<section class="py-16 bg-sand-50"><div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8"><div class="grid lg:grid-cols-2 gap-12 items-center">
  <div>
    <h2 class="text-3xl font-display font-bold text-gray-900 mb-4">Rainforest &amp; National Parks</h2>
    <p class="text-gray-600 leading-relaxed mb-4"><a href="veragua-rainforest-shore-excursion-puerto-limon.html" class="text-ocean-600 font-medium">Veragua Rainforest</a> pairs aerial tram rides with waterfall trails for strong canopy immersion. <a href="cahuita-national-park-shore-excursion-puerto-limon.html" class="text-ocean-600 font-medium">Cahuita National Park</a> offers a coastal rainforest walk where reef snorkeling may be possible in calm conditions.</p>
    <p class="text-gray-600 leading-relaxed mb-5">For animal lovers, the <a href="jaguar-rescue-centre-shore-excursion-puerto-limon.html" class="text-ocean-600 font-medium">Jaguar Rescue Centre</a> combines conservation education with rescued wildlife — a meaningful alternative to purely scenic tours.</p>
    <a href="veragua-rainforest-shore-excursion-puerto-limon.html" class="text-ocean-600 font-semibold text-sm">Veragua rainforest tours →</a>
  </div>
  <div class="card-media rounded-3xl overflow-hidden aspect-[4/3] shadow-lg">
    <img src="images/birds.png" alt="Tropical birds in Costa Rica rainforest canopy on Puerto Limon wildlife shore excursion" width="600" height="450" loading="lazy" decoding="async" />
  </div>
</div></div></section>
<section class="py-16 bg-sand-50"><div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
  <h2 class="text-3xl sm:text-4xl font-display font-bold text-gray-900 text-center mb-4">Which Puerto Limon Excursion Is Right for Me?</h2>
  <p class="text-center text-gray-600 text-sm max-w-2xl mx-auto mb-10">Match your port day to canals, sanctuaries, rainforest or coastal nature — timed for typical 8–10 hour Puerto Limon cruise calls in Costa Rica.</p>
  <div class="overflow-x-auto rounded-3xl border border-cr-100 shadow-sm">
    <table class="w-full text-sm text-left min-w-[720px]">
      <thead class="bg-ocean-800 text-white"><tr>
        <th class="py-4 px-4 font-semibold rounded-tl-3xl">Excursion</th>
        <th class="py-4 px-3 font-semibold">Duration</th>
        <th class="py-4 px-3 font-semibold">Best For</th>
        <th class="py-4 px-3 font-semibold">Wildlife Rating</th>
        <th class="py-4 px-4 font-semibold rounded-tr-3xl">Details</th>
      </tr></thead>
      <tbody class="bg-white">
        <tr class="border-b border-cr-50 hover:bg-sand-50/80"><td class="py-4 pr-4 font-semibold"><a href="tortuguero-canals-shore-excursion-puerto-limon.html" class="text-ocean-600">Tortuguero Canals</a></td><td class="py-4 px-3 text-gray-600">5–6 hrs</td><td class="py-4 px-3 text-gray-600">Canal wildlife safari</td><td class="py-4 px-3 text-gray-600">High (seasonal)</td><td class="py-4 pl-3"><a href="tortuguero-canals-shore-excursion-puerto-limon.html" class="text-cr-600 font-medium text-xs">Guide →</a></td></tr>
        <tr class="border-b border-cr-50 hover:bg-sand-50/80"><td class="py-4 pr-4 font-semibold"><a href="sloth-sanctuary-shore-excursion-puerto-limon.html" class="text-ocean-600">Sloth Sanctuary</a></td><td class="py-4 px-3 text-gray-600">4–5 hrs</td><td class="py-4 px-3 text-gray-600">Families &amp; first-timers</td><td class="py-4 px-3 text-gray-600">Very good (sanctuary)</td><td class="py-4 pl-3"><a href="sloth-sanctuary-shore-excursion-puerto-limon.html" class="text-cr-600 font-medium text-xs">Guide →</a></td></tr>
        <tr class="border-b border-cr-50 hover:bg-sand-50/80"><td class="py-4 pr-4 font-semibold"><a href="veragua-rainforest-shore-excursion-puerto-limon.html" class="text-ocean-600">Veragua Rainforest</a></td><td class="py-4 px-3 text-gray-600">5–6 hrs</td><td class="py-4 px-3 text-gray-600">Rainforest immersion</td><td class="py-4 px-3 text-gray-600">Good to high</td><td class="py-4 pl-3"><a href="veragua-rainforest-shore-excursion-puerto-limon.html" class="text-cr-600 font-medium text-xs">Guide →</a></td></tr>
        <tr class="border-b border-cr-50 hover:bg-sand-50/80"><td class="py-4 pr-4 font-semibold"><a href="cahuita-national-park-shore-excursion-puerto-limon.html" class="text-ocean-600">Cahuita National Park</a></td><td class="py-4 px-3 text-gray-600">5–6 hrs</td><td class="py-4 px-3 text-gray-600">Coastal hidden gem</td><td class="py-4 px-3 text-gray-600">Good (trail &amp; reef)</td><td class="py-4 pl-3"><a href="cahuita-national-park-shore-excursion-puerto-limon.html" class="text-cr-600 font-medium text-xs">Guide →</a></td></tr>
        <tr class="border-b border-cr-50 hover:bg-sand-50/80"><td class="py-4 pr-4 font-semibold"><a href="jaguar-rescue-centre-shore-excursion-puerto-limon.html" class="text-ocean-600">Jaguar Rescue Centre</a></td><td class="py-4 px-3 text-gray-600">4–5 hrs</td><td class="py-4 px-3 text-gray-600">Animal lovers</td><td class="py-4 px-3 text-gray-600">Very good (rescued animals)</td><td class="py-4 pl-3"><a href="jaguar-rescue-centre-shore-excursion-puerto-limon.html" class="text-cr-600 font-medium text-xs">Guide →</a></td></tr>
      </tbody>
    </table>
  </div>
</div></section>''' + faq_section("Puerto Limon Shore Excursions FAQ", HOME_FAQ) + cta_section())

print("Home content written")

# --- Tour pages ---
(ROOT / "content/tortuguero-canals-shore-excursion-puerto-limon.html").write_text(tour_content(
    "Tortuguero Canals", "Most Popular", "popular-badge",
    "Tortuguero-style canal tours are the headline Puerto Limon shore excursion — flat-bottom boats glide through rainforest waterways where howler monkeys, toucans, herons and caimans may appear along the banks. Naturalist guides explain Caribbean ecology while operators coordinate departure and return times with your ship's all-aboard schedule.",
    "tortuguero-canals.png",
    "Murky green canal winding through dense tropical rainforest at Tortuguero National Park on Puerto Limon shore excursion",
    [("tortuguero-canals.png", "Canal boat view of lush rainforest waterway at Tortuguero National Park on shore excursion from Puerto Limon", "Canal Boat Safari", "Slow-paced waterway tour through dense tropical forest — the classic Puerto Limon wildlife experience."),
     ("monkeys.png", "Howler or capuchin monkeys in rainforest canopy on Tortuguero canal tour from Puerto Limon Costa Rica", "Monkey Spotting", "Monkeys are frequently seen along canal routes, though sightings vary by season and time of day."),
     ("birds.png", "Tropical birds including toucans and herons on Tortuguero canal wildlife tour from Puerto Limon", "Birdwatching", "Caribbean lowland birds thrive along canal edges — bring binoculars if you have them.")],
    {"Best For": "Wildlife lovers &amp; first-time Costa Rica visitors", "Duration": "5–6 hours typical", "Walking Required": "Minimal — mostly seated boat tour", "Return To Ship Confidence": "High with reputable cruise operators", "Family Friendly": "Good — calm boat ride suits most ages", "Wildlife Rating": "High (seasonal — not guaranteed)"},
    LINKS_DEFAULT))

(ROOT / "content/sloth-sanctuary-shore-excursion-puerto-limon.html").write_text(tour_content(
    "Sloth Sanctuary", "Best for Families", "best-for-badge",
    "Sloth sanctuary excursions are Puerto Limon's most family-friendly shore option — rescued two- and three-toed sloths, monkeys and other rainforest animals in managed habitats with naturalist guides. Drive times from the cruise terminal are manageable, and the format suits mixed-age groups who want close-up wildlife without a long canal day.",
    "sloth-sanctuary.png",
    "Two-toed sloth hanging from a mossy tree branch in the lush green rainforest of a Sloth Sanctuary near Puerto Limon, Costa Rica",
    [("sloth.png", "Two-toed sloth hanging in Costa Rica rainforest at a Sloth Sanctuary on Puerto Limon shore excursion", "Sloth Encounters", "Sanctuary settings offer reliable viewing of rescued sloths — still respect that animals behave on their own schedule."),
     ("monkeys.png", "Capuchin monkeys at wildlife sanctuary on sloth tour shore excursion from Puerto Limon Costa Rica", "Monkeys &amp; More", "Many sanctuaries also care for monkeys, toucans and other rescued Caribbean species."),
     ("sloth-sanctuary.png", "Sloth hanging in lush green canopy at a wildlife sanctuary on Puerto Limon cruise shore excursion", "Naturalist Guides", "Local experts share conservation stories and rainforest ecology.")],
    {"Best For": "Families, kids &amp; first-timers", "Duration": "4–5 hours typical", "Walking Required": "Easy — short paths and viewing areas", "Return To Ship Confidence": "High — shorter format with buffer", "Family Friendly": "Excellent for all ages", "Wildlife Rating": "Very good (sanctuary animals)"},
    LINKS_DEFAULT))

(ROOT / "content/veragua-rainforest-shore-excursion-puerto-limon.html").write_text(tour_content(
    "Veragua Rainforest", "Best Rainforest Experience", "wildlife-badge",
    "Veragua Rainforest Adventure &amp; Research Park delivers Costa Rica's Caribbean biodiversity through aerial tram rides, waterfall trails and wildlife exhibits. It suits cruise passengers who want immersive rainforest scenery — canopy views, hummingbirds and forest trails — with structured timing back to the Puerto Limon/Moin cruise terminal.",
    "veragua-rainforest.png",
    "Three-toed sloth hanging from a tree branch in the lush green canopy of Veragua Rainforest on shore excursion from Puerto Limon cruise port",
    [("veragua-rainforest.png", "Sloth in Veragua Rainforest canopy on aerial tram and wildlife shore excursion from Puerto Limon Costa Rica", "Aerial Tram", "Glide through the canopy layer for a perspective you cannot get on foot."),
     ("rainforest-wildlife.png", "Costa Rica rainforest trail with tropical flora on Veragua shore excursion from Puerto Limon", "Waterfall Trails", "Guided walks to forest waterfalls with interpretive stops along the way."),
     ("birds.png", "Hummingbirds and tropical birds at Veragua Rainforest on Puerto Limon wildlife shore excursion", "Wildlife Exhibits", "Research park exhibits highlight Caribbean species — sightings in the wild still vary.")],
    {"Best For": "Rainforest immersion &amp; adventure seekers", "Duration": "5–6 hours typical", "Walking Required": "Moderate — trails and tram platforms", "Return To Ship Confidence": "High with cruise-timed departures", "Family Friendly": "Good for school-age children and up", "Wildlife Rating": "Good to high (forest habitat)"},
    LINKS_DEFAULT))

(ROOT / "content/cahuita-national-park-shore-excursion-puerto-limon.html").write_text(tour_content(
    "Cahuita National Park", "Hidden Gem", "hidden-gem-badge",
    "Cahuita National Park is Puerto Limon's hidden gem — a flat coastal trail where rainforest meets the Caribbean reef. Guided walks may reveal monkeys, sloths and tropical birds, while calm seas sometimes allow snorkeling over shallow reef sections. It is a quieter alternative to crowded canal routes for travelers who want nature plus beach scenery.",
    "cahuita-national-park.png",
    "Raccoon on a sandy forest trail at Cahuita National Park on hidden gem shore excursion from Puerto Limon, Costa Rica",
    [("cahuita-national-park.png", "Coastal forest trail wildlife at Cahuita National Park on Puerto Limon shore excursion", "Coastal Rainforest Trail", "Flat, scenic path where jungle and turquoise water meet."),
     ("cahuita-national-park.png", "Raccoon and wildlife along Cahuita National Park trail on shore excursion from Puerto Limon Costa Rica", "Trail Wildlife", "Monkeys and sloths are often spotted — but never guaranteed every visit."),
     ("cahuita-national-park.png", "Wildlife on sandy paths at Cahuita National Park on Puerto Limon cruise shore excursion", "Reef &amp; Snorkeling", "Snorkeling depends on weather and sea conditions — confirm with your operator.")],
    {"Best For": "Nature lovers seeking a quieter route", "Duration": "5–6 hours typical", "Walking Required": "Easy to moderate — flat coastal trail", "Return To Ship Confidence": "Good with planned buffer", "Family Friendly": "Good — trail suits mixed ages", "Wildlife Rating": "Good (trail &amp; reef habitat)"},
    LINKS_DEFAULT))

(ROOT / "content/jaguar-rescue-centre-shore-excursion-puerto-limon.html").write_text(tour_content(
    "Jaguar Rescue Centre", "Best for Animal Lovers", "best-for-badge",
    "The Jaguar Rescue Centre near Puerto Limon rehabilitates injured and orphaned rainforest animals — sloths, monkeys, anteaters, birds and big cats when present. Guided tours focus on conservation rather than performance, making this a meaningful shore excursion for animal lovers who want ethical wildlife encounters with naturalist expertise and cruise-friendly timing.",
    "jaguar-rescue-centre.png",
    "Jaguar Rescue Centre wildlife rehabilitation tour with rescued sloths and monkeys on shore excursion from Puerto Limon Costa Rica",
    [("jaguar-rescue-centre.png", "Guided tour at Jaguar Rescue Centre with rescued Costa Rica wildlife on Puerto Limon shore excursion", "Conservation Tour", "Learn how injured animals are rehabilitated for release when possible."),
     ("sloth.png", "Rescued sloth at Jaguar Rescue Centre on wildlife shore excursion from Puerto Limon Costa Rica cruise port", "Rescued Sloths", "Close viewing of sloths under expert supervision — animals on their own schedule."),
     ("monkeys.png", "Rescued monkeys at Jaguar Rescue Centre on animal lover shore excursion from Puerto Limon Costa Rica", "Monkey &amp; Bird Enclosures", "See Caribbean species cared for by dedicated staff and volunteers.")],
    {"Best For": "Animal lovers &amp; conservation-minded travelers", "Duration": "4–5 hours typical", "Walking Required": "Easy — guided paths between enclosures", "Return To Ship Confidence": "High — compact site, planned returns", "Family Friendly": "Excellent — educational for kids", "Wildlife Rating": "Very good (rescued animals on site)"},
    LINKS_DEFAULT))

print("Tour content written")

BEST_FAQ = [
    ("Which Puerto Limon excursion is best for wildlife?", "Tortuguero-style canal tours offer the broadest wild-habitat experience. Sloth sanctuaries and the Jaguar Rescue Centre provide more predictable animal viewing. Sightings always vary by season."),
    ("Best excursion for families with kids?", "Sloth sanctuary tours and the Jaguar Rescue Centre suit mixed ages with easy walking and close-up animals. Canal tours work well for children who can sit calmly on a boat."),
    ("Do I need a full port day for Puerto Limon tours?", "Most top excursions run 4–6 hours plus transport — comfortable on typical 8–10 hour port calls. Confirm end times against your all-aboard before booking."),
]

(ROOT / "content/best-puerto-limon-shore-excursions.html").write_text(f'''<section class="pt-8 pb-4 bg-white"><div class="max-w-3xl mx-auto px-4 text-center">
  <h2 class="text-3xl font-display font-bold text-gray-900 mb-4">Best Puerto Limon Shore Excursions</h2>
  <p class="text-gray-600 leading-relaxed text-sm">Operators meet at the <strong>Puerto Limon / Moin cruise terminal</strong> and plan returns with buffer before all aboard. Compare wildlife, rainforest and family options below and confirm times before booking.</p>
</div></section>
<section class="pb-8 bg-white"><div class="max-w-7xl mx-auto px-4">{snapshot({
    "Typical Time In Port": "8–10 hours (typical)",
    "Best For": "Comparing all excursion types",
    "Activity Level": "Varies — see comparison",
    "Family Friendly": "Excellent with right picks",
    "Return To Ship Friendly": "Operators usually allow 60–90 min buffer",
    "Popular Excursion Types": "See comparison table below",
})}</div></section>
<section class="py-16 bg-sand-50"><div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
  <h2 class="text-3xl sm:text-4xl font-display font-bold text-gray-900 text-center mb-4">Which Puerto Limon Excursion Is Right for Me?</h2>
  <p class="text-center text-gray-600 text-sm max-w-2xl mx-auto mb-10">Match your Puerto Limon port day to canals, sanctuaries, rainforest or coastal nature.</p>
  <div class="overflow-x-auto rounded-3xl border border-cr-100 shadow-sm">
    <table class="w-full text-sm text-left min-w-[720px]">
      <thead class="bg-ocean-800 text-white"><tr>
        <th class="py-4 px-4 font-semibold rounded-tl-3xl">Excursion</th>
        <th class="py-4 px-3 font-semibold">Duration</th>
        <th class="py-4 px-3 font-semibold">Best For</th>
        <th class="py-4 px-3 font-semibold">Wildlife Rating</th>
        <th class="py-4 px-4 font-semibold rounded-tr-3xl">Details</th>
      </tr></thead>
      <tbody class="bg-white">
        <tr class="border-b border-cr-50 hover:bg-sand-50/80"><td class="py-4 pr-4 font-semibold"><a href="tortuguero-canals-shore-excursion-puerto-limon.html" class="text-ocean-600">Tortuguero Canals</a> <span class="popular-badge text-[10px] py-0.5 px-2">Most Popular</span></td><td class="py-4 px-3 text-gray-600">5–6 hrs</td><td class="py-4 px-3 text-gray-600">Canal wildlife safari</td><td class="py-4 px-3 text-gray-600">High (seasonal)</td><td class="py-4 pl-3"><a href="tortuguero-canals-shore-excursion-puerto-limon.html" class="text-cr-600 font-medium text-xs">Guide →</a></td></tr>
        <tr class="border-b border-cr-50 hover:bg-sand-50/80"><td class="py-4 pr-4 font-semibold"><a href="sloth-sanctuary-shore-excursion-puerto-limon.html" class="text-ocean-600">Sloth Sanctuary</a> <span class="best-for-badge text-[10px] py-0.5 px-2">Best for Families</span></td><td class="py-4 px-3 text-gray-600">4–5 hrs</td><td class="py-4 px-3 text-gray-600">Families &amp; first-timers</td><td class="py-4 px-3 text-gray-600">Very good (sanctuary)</td><td class="py-4 pl-3"><a href="sloth-sanctuary-shore-excursion-puerto-limon.html" class="text-cr-600 font-medium text-xs">Guide →</a></td></tr>
        <tr class="border-b border-cr-50 hover:bg-sand-50/80"><td class="py-4 pr-4 font-semibold"><a href="veragua-rainforest-shore-excursion-puerto-limon.html" class="text-ocean-600">Veragua Rainforest</a> <span class="wildlife-badge text-[10px] py-0.5 px-2">Best Rainforest</span></td><td class="py-4 px-3 text-gray-600">5–6 hrs</td><td class="py-4 px-3 text-gray-600">Rainforest immersion</td><td class="py-4 px-3 text-gray-600">Good to high</td><td class="py-4 pl-3"><a href="veragua-rainforest-shore-excursion-puerto-limon.html" class="text-cr-600 font-medium text-xs">Guide →</a></td></tr>
        <tr class="border-b border-cr-50 hover:bg-sand-50/80"><td class="py-4 pr-4 font-semibold"><a href="cahuita-national-park-shore-excursion-puerto-limon.html" class="text-ocean-600">Cahuita National Park</a> <span class="hidden-gem-badge text-[10px] py-0.5 px-2">Hidden Gem</span></td><td class="py-4 px-3 text-gray-600">5–6 hrs</td><td class="py-4 px-3 text-gray-600">Coastal nature</td><td class="py-4 px-3 text-gray-600">Good (trail &amp; reef)</td><td class="py-4 pl-3"><a href="cahuita-national-park-shore-excursion-puerto-limon.html" class="text-cr-600 font-medium text-xs">Guide →</a></td></tr>
        <tr class="border-b border-cr-50 hover:bg-sand-50/80"><td class="py-4 pr-4 font-semibold"><a href="jaguar-rescue-centre-shore-excursion-puerto-limon.html" class="text-ocean-600">Jaguar Rescue Centre</a> <span class="best-for-badge text-[10px] py-0.5 px-2">Animal Lovers</span></td><td class="py-4 px-3 text-gray-600">4–5 hrs</td><td class="py-4 px-3 text-gray-600">Conservation &amp; rescued wildlife</td><td class="py-4 px-3 text-gray-600">Very good (on site)</td><td class="py-4 pl-3"><a href="jaguar-rescue-centre-shore-excursion-puerto-limon.html" class="text-cr-600 font-medium text-xs">Guide →</a></td></tr>
      </tbody>
    </table>
  </div>
</div></section>
<section class="py-12 bg-white"><div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
  <h2 class="text-2xl font-display font-bold text-center mb-8">Excursions by Traveler Type</h2>
  <div class="grid sm:grid-cols-2 lg:grid-cols-3 gap-6 text-sm">
    <div class="bg-sand-50 rounded-3xl p-6 border border-cr-100"><h3 class="font-display font-bold text-lg mb-2">Wildlife Seekers</h3><p class="text-gray-600 mb-3">Canal safaris for wild habitat; sanctuaries for close-up sloths and monkeys.</p><a href="tortuguero-canals-shore-excursion-puerto-limon.html" class="text-ocean-600 font-semibold">Tortuguero Canals →</a></div>
    <div class="bg-sand-50 rounded-3xl p-6 border border-cr-100"><h3 class="font-display font-bold text-lg mb-2">Families</h3><p class="text-gray-600 mb-3">Sloth sanctuaries and rescue centre tours with easy logistics and short walks.</p><a href="sloth-sanctuary-shore-excursion-puerto-limon.html" class="text-ocean-600 font-semibold">Sloth Sanctuary →</a></div>
    <div class="bg-sand-50 rounded-3xl p-6 border border-cr-100"><h3 class="font-display font-bold text-lg mb-2">First-Timers</h3><p class="text-gray-600 mb-3">Canals or sloth tours deliver iconic Costa Rica without extreme activity.</p><a href="tortuguero-canals-shore-excursion-puerto-limon.html" class="text-ocean-600 font-semibold">Canal Tour →</a></div>
    <div class="bg-ocean-50 rounded-3xl p-6 border border-ocean-100"><h3 class="font-display font-bold text-lg mb-2">Hidden Gem</h3><p class="text-gray-600 mb-3">Cahuita National Park — coastal rainforest trail away from canal crowds.</p><a href="cahuita-national-park-shore-excursion-puerto-limon.html" class="text-ocean-600 font-semibold">Cahuita →</a></div>
    <div class="bg-ocean-50 rounded-3xl p-6 border border-ocean-100"><h3 class="font-display font-bold text-lg mb-2">Rainforest Depth</h3><p class="text-gray-600 mb-3">Veragua aerial tram and waterfall trails for canopy immersion.</p><a href="veragua-rainforest-shore-excursion-puerto-limon.html" class="text-ocean-600 font-semibold">Veragua →</a></div>
    <div class="bg-ocean-50 rounded-3xl p-6 border border-ocean-100"><h3 class="font-display font-bold text-lg mb-2">Animal Lovers</h3><p class="text-gray-600 mb-3">Jaguar Rescue Centre — ethical conservation-focused wildlife visit.</p><a href="jaguar-rescue-centre-shore-excursion-puerto-limon.html" class="text-ocean-600 font-semibold">Rescue Centre →</a></div>
  </div>
</div></section>
<section class="pb-16 bg-white"><div class="max-w-3xl mx-auto px-4">{related_links(LINKS_DEFAULT)}</div></section>
{faq_section("Best Puerto Limon Excursions FAQ", BEST_FAQ)}
{cta_section()}''')

(ROOT / "content/puerto-limon-cruise-port-guide.html").write_text(f'''<section class="pt-8 pb-4 bg-white"><div class="max-w-3xl mx-auto px-4">
  <h2 class="text-3xl font-display font-bold text-gray-900 mb-4 text-center">Puerto Limon Cruise Port Guide</h2>
  <p class="text-gray-600 leading-relaxed text-sm text-center">Practical advice for first-time cruise passengers docking in Puerto Limon, Costa Rica — terminal layout, transport, wildlife excursions, safety and return-to-ship confidence.</p>
</div></section>
<section class="pb-8 bg-white"><div class="max-w-7xl mx-auto px-4">{snapshot({
    "Typical Time In Port": "8–10 hours (typical)",
    "Best For": "Caribbean rainforest &amp; wildlife gateway",
    "Activity Level": "Depends on excursion choice",
    "Family Friendly": "Excellent with age-appropriate tours",
    "Return To Ship Friendly": "Allow 60–90 min buffer on independent tours",
    "Popular Excursion Types": "Canals, sloths, Veragua, Cahuita",
})}</div></section>
<section class="py-12 bg-white"><div class="max-w-3xl mx-auto px-4 sm:px-6 space-y-8 text-sm text-gray-600 leading-relaxed">
  <div><h3 class="text-xl font-display font-bold text-gray-900 mb-3">Where do cruise ships dock?</h3>
  <p>Most ships use the <strong>Puerto Limon cruise terminal</strong> or the larger <strong>Moin container/cruise port</strong> a short distance north. Both serve Caribbean Costa Rica — confirm which terminal your ship uses on your cruise app. Terminal areas have taxi stands, vendor stalls and excursion meeting points; independent operators usually pick up at the terminal gate or a signed assembly area.</p></div>
  <div><h3 class="text-xl font-display font-bold text-gray-900 mb-3">Terminal info &amp; local transport</h3>
  <p>The port zone is functional rather than resort-style. <strong>Taxis</strong> and <strong>pre-booked tours</strong> are the practical options for wildlife excursions — public transport is limited for cruise timeframes. USD is widely accepted; Costa Rican colones (CRC) are official currency. ATMs may be available in town but not always at the pier — bring cash if your tour requires it.</p></div>
  <div><h3 class="text-xl font-display font-bold text-gray-900 mb-3">Excursion timing tips</h3>
  <ul class="list-disc pl-5 space-y-2"><li>Canal and rainforest tours often depart within 30–60 minutes of docking — be ready when you disembark.</li><li>Most wildlife excursions run 4–6 hours plus transport — fits 8–10 hour port calls comfortably.</li><li>Account for terminal walk-out time when meeting your guide.</li><li>Rainforest weather shifts quickly — pack a light rain layer and insect repellent.</li></ul></div>
  <div><h3 class="text-xl font-display font-bold text-gray-900 mb-3">Wildlife opportunities</h3>
  <p>Puerto Limon is Costa Rica's primary <strong>Caribbean wildlife port</strong>. Sloths, monkeys, toucans, caimans and tropical birds appear on canal and rainforest routes — but sightings vary by season, weather and habitat. Sanctuaries and rescue centres offer more predictable viewing of rescued animals. No operator should guarantee specific wild sightings every trip.</p></div>
  <div><h3 class="text-xl font-display font-bold text-gray-900 mb-3">Safety advice</h3>
  <p>Stay with organized excursions or reputable guides in unfamiliar areas. Avoid displaying valuables in crowded terminal zones. Drink bottled water if unsure. Follow naturalist instructions around wildlife — do not feed or touch wild animals. Puerto Limon city has vibrant Afro-Caribbean culture worth exploring with a guide if time allows.</p></div>
  <div><h3 class="text-xl font-display font-bold text-gray-900 mb-3">Return-to-ship advice</h3>
  <p>Ship excursions guarantee the vessel waits if the tour is late. Independent operators should state a return policy — look for tours that build in <strong>60–90 minutes</strong> before all aboard. Keep your cruise line's port contact number and confirm excursion end times the morning you dock.</p></div>
</div></section>
<section class="pb-16 bg-white"><div class="max-w-3xl mx-auto px-4">{related_links(LINKS_DEFAULT)}</div></section>
{cta_section()}''')

print("Guide content part 1 written")

(ROOT / "content/one-day-in-puerto-limon-from-a-cruise-ship.html").write_text(f'''<section class="pt-8 pb-4 bg-white"><div class="max-w-3xl mx-auto px-4 text-center">
  <h2 class="text-3xl font-display font-bold text-gray-900 mb-4">One Day in Puerto Limon from a Cruise Ship</h2>
  <p class="text-gray-600 text-sm">Sample itineraries for wildlife-focused port days. Adjust based on your ship's actual schedule and confirm tour availability before booking.</p>
</div></section>
<section class="pb-8 bg-white"><div class="max-w-7xl mx-auto px-4">{snapshot({
    "Typical Time In Port": "8–10 hours (typical)",
    "Best For": "Planning your full port day",
    "Activity Level": "Varies by itinerary",
    "Family Friendly": "Choose itinerary to match ages",
    "Return To Ship Friendly": "Always keep 60–90 min buffer",
    "Popular Excursion Types": "See itineraries below",
})}</div></section>
<section class="py-12 bg-sand-50"><div class="max-w-3xl mx-auto px-4 space-y-10">
  <div class="bg-white rounded-3xl p-6 border border-cr-100 shadow-sm">
    <span class="popular-badge mb-3 inline-block">Full Wildlife Day</span>
    <h3 class="text-xl font-display font-bold text-gray-900 mb-3">Morning: Tortuguero Canal Safari</h3>
    <ol class="text-sm text-gray-600 space-y-2 list-decimal pl-5">
      <li>Early departure from Puerto Limon/Moin terminal — meet your operator promptly after disembarkation.</li>
      <li>Coach to canal launch point, then 1.5–2 hour boat safari through rainforest waterways.</li>
      <li>Naturalist guide points out monkeys, birds and river wildlife — sightings vary by season.</li>
    </ol>
    <h3 class="text-xl font-display font-bold text-gray-900 mb-3 mt-6">Lunch: Afro-Caribbean Flavors</h3>
    <p class="text-sm text-gray-600">Many tours include lunch or stop at a local restaurant for rice-and-beans, plantains and Caribbean-spiced dishes — ask when booking.</p>
    <h3 class="text-xl font-display font-bold text-gray-900 mb-3 mt-6">Afternoon: Return &amp; Optional Shopping</h3>
    <p class="text-sm text-gray-600">Return to port with operator buffer. If time remains, browse terminal vendors for coffee, chocolate and Costa Rica souvenirs before all aboard.</p>
    <a href="tortuguero-canals-shore-excursion-puerto-limon.html" class="inline-block mt-4 text-ocean-600 font-semibold text-sm">Tortuguero Canals guide →</a>
  </div>
  <div class="bg-white rounded-3xl p-6 border border-cr-100 shadow-sm">
    <span class="best-for-badge mb-3 inline-block">Family Day</span>
    <h3 class="text-xl font-display font-bold text-gray-900 mb-3">Sloth Sanctuary + Town Stop</h3>
    <ol class="text-sm text-gray-600 space-y-2 list-decimal pl-5">
      <li>Morning sloth sanctuary visit — close-up rescued wildlife with short, easy walking paths.</li>
      <li>Lunch in Puerto Limon or at a tour stop with Caribbean cuisine.</li>
      <li>Afternoon return with time buffer; optional brief city market stop if your tour allows.</li>
      <li>Comfortable timing for 8-hour port calls — less driving than full canal routes.</li>
    </ol>
    <a href="sloth-sanctuary-shore-excursion-puerto-limon.html" class="inline-block mt-4 text-ocean-600 font-semibold text-sm">Sloth Sanctuary guide →</a>
  </div>
  <div class="bg-white rounded-3xl p-6 border border-cr-100 shadow-sm">
    <span class="hidden-gem-badge mb-3 inline-block">Rainforest + Coast</span>
    <h3 class="text-xl font-display font-bold text-gray-900 mb-3">Veragua or Cahuita Combo Day</h3>
    <ol class="text-sm text-gray-600 space-y-2 list-decimal pl-5">
      <li>Morning Veragua aerial tram and waterfall trail — canopy views and forest immersion.</li>
      <li>Or choose Cahuita National Park for coastal rainforest trail and possible reef snorkeling.</li>
      <li>Lunch near the park or included on tour — confirm inclusions when booking.</li>
      <li>Return advice: verify end time leaves 60–90 minutes before all aboard.</li>
    </ol>
    <a href="cahuita-national-park-shore-excursion-puerto-limon.html" class="inline-block mt-4 text-ocean-600 font-semibold text-sm">Cahuita guide →</a>
  </div>
</div></section>
<section class="pb-16 bg-white"><div class="max-w-3xl mx-auto px-4">{related_links(LINKS_DEFAULT)}</div></section>
{cta_section()}''')

WORTH_FAQ = [
    ("Is Puerto Limon worth visiting on a cruise?", "Yes — if you want Costa Rica rainforest wildlife, canals and sanctuaries. It is one of the best Caribbean ports for sloths, monkeys and jungle scenery."),
    ("What is Puerto Limon known for?", "Caribbean rainforest, Tortuguero-style canals, sloth sanctuaries, Afro-Caribbean culture and access to Veragua, Cahuita and wildlife rescue centres."),
    ("Is Puerto Limon safe for cruise passengers?", "Organized shore excursions and tourist routes are generally safe with reputable operators. Stay with your group, avoid wandering alone and follow guide advice."),
    ("What should cruise passengers do in Puerto Limon?", "Book a wildlife or rainforest excursion — canal safari, sloth sanctuary, Veragua or rescue centre — rather than staying at the terminal unless you have very limited time."),
]

(ROOT / "content/is-puerto-limon-worth-visiting.html").write_text(f'''<section class="pt-8 pb-4 bg-white"><div class="max-w-3xl mx-auto px-4">
  <h2 class="text-3xl font-display font-bold text-gray-900 mb-4 text-center">Is Puerto Limon Worth Visiting on a Cruise?</h2>
  <p class="text-gray-600 text-sm text-center leading-relaxed">An honest look at what Puerto Limon delivers for cruise passengers — and when another port day might suit you better.</p>
</div></section>
<section class="pb-8 bg-white"><div class="max-w-7xl mx-auto px-4">{snapshot({
    "Typical Time In Port": "8–10 hours (typical)",
    "Best For": "Wildlife &amp; rainforest",
    "Activity Level": "Easy to moderate on most tours",
    "Family Friendly": "Excellent with planning",
    "Return To Ship Friendly": "Plan buffer on all excursions",
    "Popular Excursion Types": "Canals, sloths, Veragua, Cahuita",
})}</div></section>
<section class="py-12 bg-white"><div class="max-w-3xl mx-auto px-4 space-y-6 text-sm text-gray-600 leading-relaxed">
  <p><strong>Yes — if you want Costa Rica wildlife over a beach-only stop.</strong> Puerto Limon is among the strongest Caribbean cruise ports for rainforest canals, sloth sanctuaries and tropical biodiversity. Unlike generic port towns, Puerto Limon positions you on Costa Rica's lush Caribbean side with long port times that make full wildlife excursions realistic.</p>
  <p><strong>Puerto Limon shines for nature and culture.</strong> Tortuguero-style canal safaris, sanctuary visits, Veragua's canopy tram and Cahuita's coastal trail are experiences you cannot replicate at a typical beach pier. The city also reflects vibrant Afro-Caribbean heritage — worth tasting local cuisine if your tour includes a stop.</p>
  <p><strong>Puerto Limon may disappoint if you only want resort beaches.</strong> This is a working Caribbean port and rainforest gateway, not a manicured beach club destination. Wildlife and jungle scenery are the draw — plan an excursion rather than expecting a tropical pool day at the terminal.</p>
  <p><strong>Wildlife is real but not guaranteed.</strong> Monkeys and sloths appear frequently on good tours, yet seasons and weather affect sightings. Sanctuaries offer more predictable viewing; wild canal routes offer greater habitat diversity with more variability.</p>
  <p><strong>Bottom line:</strong> Puerto Limon is worth visiting for cruise passengers who prioritize Costa Rica rainforest and wildlife. See our <a href="puerto-limon-vs-puntarenas-shore-excursions.html" class="text-ocean-600 font-medium">Puerto Limon vs Puntarenas comparison</a> if your itinerary includes both Costa Rica ports.</p>
</div></section>
<section class="py-12 bg-sand-50"><div class="max-w-3xl mx-auto px-4">
  <h3 class="text-xl font-display font-bold text-gray-900 mb-4 text-center">Quick Verdict</h3>
  <div class="grid sm:grid-cols-2 gap-4 text-sm">
    <div class="bg-white rounded-2xl p-5 border border-green-200"><p class="font-semibold text-green-800 mb-2">Worth it for</p><ul class="text-gray-600 space-y-1"><li>• Rainforest canal safaris</li><li>• Sloths &amp; monkey sanctuaries</li><li>• First-time Costa Rica wildlife</li><li>• Afro-Caribbean culture</li></ul></div>
    <div class="bg-white rounded-2xl p-5 border border-cr-200"><p class="font-semibold text-cr-800 mb-2">Less ideal for</p><ul class="text-gray-600 space-y-1"><li>• Resort beach lounging only</li><li>• Very short port calls</li><li>• Guaranteed wildlife every trip</li></ul></div>
  </div>
</div></section>
<section class="pb-16 bg-white"><div class="max-w-3xl mx-auto px-4">{related_links(LINKS_DEFAULT)}</div></section>
{faq_section("Is Puerto Limon Worth Visiting? FAQ", WORTH_FAQ)}
{cta_section()}''')

(ROOT / "content/puerto-limon-vs-puntarenas-shore-excursions.html").write_text(f'''<section class="pt-8 pb-4 bg-white"><div class="max-w-3xl mx-auto px-4 text-center">
  <h2 class="text-3xl font-display font-bold text-gray-900 mb-4">Puerto Limon vs Puntarenas Shore Excursions</h2>
  <p class="text-gray-600 text-sm">Both are Costa Rica cruise ports — but they sit on opposite coasts and deliver different port days. Use this comparison to set expectations.</p>
</div></section>
<section class="pb-8 bg-white"><div class="max-w-7xl mx-auto px-4">{snapshot({
    "Typical Time In Port": "Puerto Limon 8–10 hrs · Puntarenas 8–10 hrs",
    "Best For": "Depends on your priorities",
    "Activity Level": "Both offer easy to moderate options",
    "Family Friendly": "Both excellent with right picks",
    "Return To Ship Friendly": "Buffer on both — confirm operators",
    "Popular Excursion Types": "See comparison below",
})}</div></section>
<section class="py-12 bg-white"><div class="max-w-4xl mx-auto px-4">
  <div class="overflow-x-auto rounded-3xl border border-cr-100 shadow-sm">
    <table class="w-full text-sm text-left min-w-[600px]">
      <thead class="bg-ocean-800 text-white"><tr>
        <th class="py-4 px-4 font-semibold">Factor</th>
        <th class="py-4 px-4 font-semibold">Puerto Limon (Caribbean)</th>
        <th class="py-4 px-4 font-semibold">Puntarenas (Pacific)</th>
      </tr></thead>
      <tbody class="bg-white">
        <tr class="border-b border-cr-50"><td class="py-4 px-4 font-semibold text-gray-900">Main draw</td><td class="py-4 px-4 text-gray-600">Rainforest canals, sloths, Caribbean wildlife</td><td class="py-4 px-4 text-gray-600">Pacific rainforest, volcanoes, cloud forest day trips</td></tr>
        <tr class="border-b border-cr-50"><td class="py-4 px-4 font-semibold text-gray-900">Signature excursion</td><td class="py-4 px-4 text-gray-600"><a href="tortuguero-canals-shore-excursion-puerto-limon.html" class="text-ocean-600">Tortuguero Canals</a></td><td class="py-4 px-4 text-gray-600">Monteverde cloud forest or Pacific canopy tours</td></tr>
        <tr class="border-b border-cr-50"><td class="py-4 px-4 font-semibold text-gray-900">Wildlife focus</td><td class="py-4 px-4 text-gray-600">Canal monkeys, sloths, caimans, toucans</td><td class="py-4 px-4 text-gray-600">Pacific dry forest &amp; cloud forest species</td></tr>
        <tr class="border-b border-cr-50"><td class="py-4 px-4 font-semibold text-gray-900">Rainforest type</td><td class="py-4 px-4 text-gray-600">Humid Caribbean lowland rainforest</td><td class="py-4 px-4 text-gray-600">Pacific tropical dry forest &amp; montane cloud forest</td></tr>
        <tr class="border-b border-cr-50"><td class="py-4 px-4 font-semibold text-gray-900">Beaches</td><td class="py-4 px-4 text-gray-600">Cahuita coastal trail; working port city</td><td class="py-4 px-4 text-gray-600">Closer to Pacific resort beaches &amp; Nicoya access</td></tr>
        <tr class="border-b border-cr-50"><td class="py-4 px-4 font-semibold text-gray-900">Excursion types</td><td class="py-4 px-4 text-gray-600">Boat canals, sanctuaries, rescue centres</td><td class="py-4 px-4 text-gray-600">Cloud forest, zip-lines, volcano viewpoints</td></tr>
        <tr class="border-b border-cr-50"><td class="py-4 px-4 font-semibold text-gray-900">Best for families</td><td class="py-4 px-4 text-gray-600">Sloth sanctuaries, calm canal boats</td><td class="py-4 px-4 text-gray-600">Varies — cloud forest drives are longer</td></tr>
        <tr><td class="py-4 px-4 font-semibold text-gray-900">First-time Costa Rica</td><td class="py-4 px-4 text-gray-600">Iconic sloths &amp; canal wildlife — strong choice</td><td class="py-4 px-4 text-gray-600">Cloud forest drama — different but equally memorable</td></tr>
      </tbody>
    </table>
  </div>
  <p class="mt-8 text-sm text-gray-600 leading-relaxed">If your itinerary includes both Costa Rica ports, treat them as complementary — Caribbean wildlife canals in Puerto Limon and Pacific cloud forest or adventure tours from Puntarenas. Neither port is "better"; they showcase different sides of Costa Rica's biodiversity.</p>
</div></section>
<section class="pb-16 bg-white"><div class="max-w-3xl mx-auto px-4">{related_links(LINKS_DEFAULT)}</div></section>
{cta_section()}''')

print("All content written")

PAGES = [
    ("index.html", "home", "partials/hero-home.html", "content/home.html", "hero-puerto-limon.png",
     "Puerto Limon Shore Excursion | Wildlife, Rainforest &amp; Tours from Puerto Limon Cruise Port",
     "Plan Puerto Limon shore excursions for cruise passengers — Tortuguero canals, sloth sanctuaries, Veragua rainforest, Cahuita and wildlife tours from Costa Rica's Caribbean cruise port.",
     "Puerto Limon shore excursions, Puerto Limon cruise excursions, Puerto Limon cruise port excursions, Tortuguero canals Puerto Limon",
     BASE_URL + "/",
     {"@context": "https://schema.org", "@graph": [
         {"@type": "WebSite", "name": SITE, "url": BASE_URL + "/", "description": "Planning guide for Puerto Limon cruise shore excursions in Costa Rica"},
         {"@type": "LocalBusiness", "name": SITE, "url": BASE_URL + "/", "description": "Cruise passenger planning guide for Puerto Limon, Limon province shore excursions",
          "address": {"@type": "PostalAddress", "addressLocality": "Puerto Limon", "addressRegion": "Limon", "addressCountry": "CR"},
          "areaServed": {"@type": "City", "name": "Puerto Limon", "containedInPlace": {"@type": "AdministrativeArea", "name": "Limon"}}},
         {"@type": "TouristInformationCenter", "name": SITE, "url": BASE_URL + "/", "description": "Puerto Limon cruise port excursion planning information"},
         {"@type": "FAQPage", "mainEntity": faq_schema(HOME_FAQ)},
     ]}),
    ("best-puerto-limon-shore-excursions.html", "excursions", "partials/hero-best-excursions.html", "content/best-puerto-limon-shore-excursions.html", "best-puerto-limon-excursions.png",
     "Best Puerto Limon Shore Excursions | Compare Top Cruise Tours",
     "Compare the best Puerto Limon shore excursions for cruise passengers — Tortuguero canals, sloth sanctuaries, Veragua, Cahuita and rescue centre tours with return-to-ship timing.",
     "best shore excursions in Puerto Limon, Puerto Limon cruise excursions, Puerto Limon shore excursions comparison",
     BASE_URL + "/best-puerto-limon-shore-excursions.html",
     {"@context": "https://schema.org", "@graph": [
         {"@type": "TouristInformationCenter", "name": "Best Puerto Limon Shore Excursions", "url": BASE_URL + "/best-puerto-limon-shore-excursions.html", "description": "Comparison guide for Puerto Limon cruise shore excursions"},
         {"@type": "FAQPage", "mainEntity": faq_schema(BEST_FAQ)},
     ]}),
    ("puerto-limon-cruise-port-guide.html", "port", "partials/hero-port-guide.html", "content/puerto-limon-cruise-port-guide.html", "puerto-limon-port.png",
     "Puerto Limon Cruise Port Guide | Terminal, Timing &amp; Tips",
     "Puerto Limon cruise port guide — where ships dock at Puerto Limon/Moin terminal, excursion timing, wildlife opportunities, safety and return-to-ship advice.",
     "Puerto Limon cruise port guide, Puerto Limon cruise port excursions, Puerto Limon pier",
     BASE_URL + "/puerto-limon-cruise-port-guide.html",
     {"@context": "https://schema.org", "@type": "TouristInformationCenter", "name": "Puerto Limon Cruise Port Guide", "url": BASE_URL + "/puerto-limon-cruise-port-guide.html"}),
    ("one-day-in-puerto-limon-from-a-cruise-ship.html", "oneday", "partials/hero-one-day.html", "content/one-day-in-puerto-limon-from-a-cruise-ship.html", "one-day-puerto-limon.png",
     "One Day in Puerto Limon from a Cruise Ship | Itinerary Guide",
     "Sample one-day Puerto Limon itineraries for cruise passengers — wildlife mornings, Afro-Caribbean lunch, rainforest afternoons and return advice.",
     "one day Puerto Limon cruise ship, Puerto Limon itinerary cruise",
     BASE_URL + "/one-day-in-puerto-limon-from-a-cruise-ship.html",
     {"@context": "https://schema.org", "@type": "TouristInformationCenter", "name": "One Day in Puerto Limon", "url": BASE_URL + "/one-day-in-puerto-limon-from-a-cruise-ship.html"}),
    ("tortuguero-canals-shore-excursion-puerto-limon.html", "tortuguero", "partials/hero-tortuguero.html", "content/tortuguero-canals-shore-excursion-puerto-limon.html", "tortuguero-canals.png",
     "Tortuguero Canals Shore Excursion from Puerto Limon | Wildlife Safari",
     "Tortuguero canals shore excursion from Puerto Limon cruise port — rainforest boat safari with monkeys, birds and naturalist guides plus ship-timed returns.",
     "Tortuguero canals from Puerto Limon cruise port, Tortuguero shore excursion Puerto Limon",
     BASE_URL + "/tortuguero-canals-shore-excursion-puerto-limon.html",
     {"@context": "https://schema.org", "@type": "TouristTrip", "name": "Tortuguero Canals Shore Excursion from Puerto Limon", "description": "Rainforest canal wildlife safari from Puerto Limon cruise port.", "touristType": "Cruise passengers", "provider": {"@type": "Organization", "name": SITE, "url": BASE_URL}}),
    ("sloth-sanctuary-shore-excursion-puerto-limon.html", "sloth", "partials/hero-sloth.html", "content/sloth-sanctuary-shore-excursion-puerto-limon.html", "sloth-sanctuary.png",
     "Sloth Sanctuary Shore Excursion from Puerto Limon | Family Wildlife Tour",
     "Sloth sanctuary shore excursion from Puerto Limon — rescued sloths, monkeys and family-friendly wildlife with cruise-timed returns.",
     "Sloth sanctuary Puerto Limon cruise port, sloth tour Puerto Limon shore excursion",
     BASE_URL + "/sloth-sanctuary-shore-excursion-puerto-limon.html",
     {"@context": "https://schema.org", "@type": "TouristTrip", "name": "Sloth Sanctuary Shore Excursion from Puerto Limon", "description": "Family-friendly sloth sanctuary tour from Puerto Limon cruise port.", "touristType": "Cruise passengers", "provider": {"@type": "Organization", "name": SITE, "url": BASE_URL}}),
    ("veragua-rainforest-shore-excursion-puerto-limon.html", "veragua", "partials/hero-veragua.html", "content/veragua-rainforest-shore-excursion-puerto-limon.html", "veragua-rainforest.png",
     "Veragua Rainforest Shore Excursion from Puerto Limon | Canopy Tour",
     "Veragua Rainforest shore excursion from Puerto Limon — aerial tram, waterfall trails and Caribbean biodiversity with cruise-timed returns.",
     "Veragua Rainforest Puerto Limon cruise port, Veragua shore excursion Puerto Limon",
     BASE_URL + "/veragua-rainforest-shore-excursion-puerto-limon.html",
     {"@context": "https://schema.org", "@type": "TouristTrip", "name": "Veragua Rainforest Shore Excursion from Puerto Limon", "description": "Rainforest aerial tram and trail excursion from Puerto Limon cruise port.", "touristType": "Cruise passengers", "provider": {"@type": "Organization", "name": SITE, "url": BASE_URL}}),
    ("cahuita-national-park-shore-excursion-puerto-limon.html", "cahuita", "partials/hero-cahuita.html", "content/cahuita-national-park-shore-excursion-puerto-limon.html", "cahuita-national-park.png",
     "Cahuita National Park Shore Excursion from Puerto Limon | Coastal Trail",
     "Cahuita National Park shore excursion from Puerto Limon — coastal rainforest trail, wildlife and reef scenery on a hidden-gem Costa Rica tour.",
     "Cahuita National Park Puerto Limon cruise port, Cahuita shore excursion Puerto Limon",
     BASE_URL + "/cahuita-national-park-shore-excursion-puerto-limon.html",
     {"@context": "https://schema.org", "@type": "TouristTrip", "name": "Cahuita National Park Shore Excursion from Puerto Limon", "description": "Coastal rainforest national park tour from Puerto Limon cruise port.", "touristType": "Cruise passengers", "provider": {"@type": "Organization", "name": SITE, "url": BASE_URL}}),
    ("jaguar-rescue-centre-shore-excursion-puerto-limon.html", "jaguar", "partials/hero-jaguar.html", "content/jaguar-rescue-centre-shore-excursion-puerto-limon.html", "jaguar-rescue-centre.png",
     "Jaguar Rescue Centre Shore Excursion from Puerto Limon | Wildlife Tour",
     "Jaguar Rescue Centre shore excursion from Puerto Limon — conservation tour with rescued sloths, monkeys and rainforest animals plus cruise-timed returns.",
     "Jaguar Rescue Centre Puerto Limon cruise port, wildlife rescue Puerto Limon shore excursion",
     BASE_URL + "/jaguar-rescue-centre-shore-excursion-puerto-limon.html",
     {"@context": "https://schema.org", "@type": "TouristTrip", "name": "Jaguar Rescue Centre Shore Excursion from Puerto Limon", "description": "Wildlife rescue centre tour from Puerto Limon cruise port.", "touristType": "Cruise passengers", "provider": {"@type": "Organization", "name": SITE, "url": BASE_URL}}),
    ("is-puerto-limon-worth-visiting.html", "worth", "partials/hero-worth-visiting.html", "content/is-puerto-limon-worth-visiting.html", "puerto-limon-intro.png",
     "Is Puerto Limon Worth Visiting on a Cruise? | Honest Guide",
     "Is Puerto Limon worth visiting on a cruise? Honest guide for passengers — rainforest wildlife, sloths, canals vs beach-only expectations.",
     "is Puerto Limon worth visiting cruise, Puerto Limon cruise port worth it",
     BASE_URL + "/is-puerto-limon-worth-visiting.html",
     {"@context": "https://schema.org", "@graph": [
         {"@type": "TouristInformationCenter", "name": "Is Puerto Limon Worth Visiting", "url": BASE_URL + "/is-puerto-limon-worth-visiting.html"},
         {"@type": "FAQPage", "mainEntity": faq_schema(WORTH_FAQ)},
     ]}),
    ("puerto-limon-vs-puntarenas-shore-excursions.html", "vspuntarenas", "partials/hero-vs-puntarenas.html", "content/puerto-limon-vs-puntarenas-shore-excursions.html", "rainforest-wildlife.png",
     "Puerto Limon vs Puntarenas Shore Excursions | Costa Rica Cruise Ports",
     "Compare Puerto Limon vs Puntarenas shore excursions — Caribbean rainforest wildlife vs Pacific cloud forest for Costa Rica cruise passengers.",
     "Puerto Limon vs Puntarenas shore excursions, Puerto Limon or Puntarenas cruise",
     BASE_URL + "/puerto-limon-vs-puntarenas-shore-excursions.html",
     {"@context": "https://schema.org", "@type": "TouristInformationCenter", "name": "Puerto Limon vs Puntarenas Shore Excursions", "url": BASE_URL + "/puerto-limon-vs-puntarenas-shore-excursions.html"}),
]

for fname, page, hero_f, content_f, preload, title, desc, kw, canon, ld in PAGES:
    shell(fname, title=title, description=desc, keywords=kw, canonical=canon,
          preload=preload, page=page, hero_file=hero_f, content_file=content_f, ld_json=ld)

urls = [
    (BASE_URL + "/", "1.0", "weekly"),
    (BASE_URL + "/best-puerto-limon-shore-excursions.html", "0.9", "monthly"),
    (BASE_URL + "/puerto-limon-cruise-port-guide.html", "0.8", "monthly"),
    (BASE_URL + "/one-day-in-puerto-limon-from-a-cruise-ship.html", "0.8", "monthly"),
    (BASE_URL + "/tortuguero-canals-shore-excursion-puerto-limon.html", "0.9", "monthly"),
    (BASE_URL + "/sloth-sanctuary-shore-excursion-puerto-limon.html", "0.9", "monthly"),
    (BASE_URL + "/veragua-rainforest-shore-excursion-puerto-limon.html", "0.9", "monthly"),
    (BASE_URL + "/cahuita-national-park-shore-excursion-puerto-limon.html", "0.9", "monthly"),
    (BASE_URL + "/jaguar-rescue-centre-shore-excursion-puerto-limon.html", "0.9", "monthly"),
    (BASE_URL + "/is-puerto-limon-worth-visiting.html", "0.8", "monthly"),
    (BASE_URL + "/puerto-limon-vs-puntarenas-shore-excursions.html", "0.8", "monthly"),
]
sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for loc, pri, freq in urls:
    sitemap += f"  <url><loc>{loc}</loc><lastmod>2026-06-09</lastmod><changefreq>{freq}</changefreq><priority>{pri}</priority></url>\n"
sitemap += "</urlset>\n"
(ROOT / "sitemap.xml").write_text(sitemap)

(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {BASE_URL}/sitemap.xml\n")

(ROOT / "wrangler.jsonc").write_text('''{
  "$schema": "node_modules/wrangler/config-schema.json",
  "name": "puerto-limon-shore-excursions",
  "compatibility_date": "2026-06-09",
  "observability": { "enabled": true },
  "assets": { "directory": "." },
  "routes": [{ "pattern": "puertolimonshoreexcursion.com", "custom_domain": true }]
}
''')

print("Shells, sitemap, robots, wrangler written — DONE")
