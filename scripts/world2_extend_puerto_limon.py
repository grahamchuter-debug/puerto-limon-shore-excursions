#!/usr/bin/env python3
"""World 2.0 content extensions for Puerto Limon Shore Excursion.

Self-contained (build script writes on import). Focus: rainforest/wildlife vs
cultural day, canals vs inland nature, ZERO guaranteed wildlife language,
legal/trust, schedule sitemap merge.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOMAIN = "https://puertolimonshoreexcursion.com"
SITE = "Puerto Limon Shore Excursion"
DATE = "2026-09-04"
HERO_GRADIENT = (
    "linear-gradient(135deg, rgba(5, 150, 105, 0.62) 0%, "
    "rgba(20, 184, 166, 0.52) 50%, rgba(6, 78, 59, 0.48) 100%)"
)
HEAD_COMMON = """  <script src="https://cdn.tailwindcss.com"></script>
  <script src="js/tailwind-config.js"></script>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;600;700&family=Source+Sans+3:wght@400;500;600;700&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="css/site.css" />"""


def write(rel: str, text: str) -> None:
    path = ROOT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    print(f"  wrote {rel}")


def soft_claims_in_text(html: str) -> str:
    replacements = [
        (
            r"Ship excursions guarantee the vessel waits if the tour is late\.",
            "Ship-sold tours often include a wait-if-late policy from the cruise line.",
        ),
        (
            r"Ship tours guarantee the vessel waits if the operator is late\.",
            "Ship-sold tours often include a wait-if-late policy from the cruise line.",
        ),
        (
            r"60[–-]90 minutes? before all aboard",
            "a sensible return window before all aboard",
        ),
        (
            r"build in <strong>60[–-]90 minutes</strong> before all aboard",
            "plan a sensible return window before all aboard",
        ),
        (r"Return To Ship On Time", "Plan a return window"),
        (
            r"Return To Ship Confidence</dt><dd>High with reputable cruise operators",
            "Return Window</dt><dd>Confirm with your operator; ship-sold tours often include wait-if-late",
        ),
        (
            r"Up-close sloths and monkeys [—-] ideal for families",
            "Sanctuary visits where you may see rescued sloths and monkeys - ideal for families",
        ),
        (
            r"Jungle waterway boat safari [—-] Puerto Limon's signature wildlife experience\.",
            "Jungle waterway boat safari - a habitat-first day where wildlife may appear.",
        ),
        (
            r"Monkeys and sloths are often spotted [—-] but never guaranteed every visit\.",
            "Look for monkeys and sloths along trails - sightings vary and are never promised.",
        ),
        (r"guarantee monkeys or sloths", "promise monkeys or sloths"),
        (r"guarantee wildlife", "promise wildlife"),
        (r"guarantee specific wild sightings", "promise specific wild sightings"),
        (
            r'<div class="cruise-snapshot__item"><dt>Wildlife Rating</dt><dd>[^<]*</dd></div>',
            "",
        ),
        (
            r'<div class="cruise-snapshot__item"><dt>Wildlife note</dt><dd>[^<]*</dd></div>',
            "",
        ),
        (r'<th class="[^"]*">Wildlife Rating</th>\s*', ""),
        (r'<th class="[^"]*">Wildlife note</th>\s*', ""),
        (
            r'<td class="[^"]*">(?:High \(seasonal[^<]*|Very good[^<]*|Good to high[^<]*|Good \(trail[^<]*)</td>\s*',
            "",
        ),
    ]
    out = html
    for pat, repl in replacements:
        out = re.sub(pat, repl, out, flags=re.IGNORECASE)
    return out.replace("\u2014", " - ").replace("\u2013", "-")


def soft_all_content() -> None:
    for folder in (ROOT / "content", ROOT / "partials"):
        if not folder.exists():
            continue
        for path in folder.rglob("*.html"):
            original = path.read_text(encoding="utf-8")
            updated = soft_claims_in_text(original)
            if updated != original:
                path.write_text(updated, encoding="utf-8")
                print(f"  softened {path.relative_to(ROOT)}")
    build = ROOT / "scripts" / "build-puerto-limon-site.py"
    if build.exists():
        original = build.read_text(encoding="utf-8")
        updated = soft_claims_in_text(original)
        updated = re.sub(r',\s*"Wildlife Rating":\s*"[^"]*"', "", updated)
        updated = re.sub(
            r'<th class="py-4 px-3 font-semibold">Wildlife Rating</th>\s*',
            "",
            updated,
        )
        if updated != original:
            build.write_text(updated, encoding="utf-8")
            print("  softened scripts/build-puerto-limon-site.py")


def shell(**kw) -> None:
    ld = json.dumps(kw["ld_json"], indent=2)
    html = f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{kw['title']}</title>
  <meta name="description" content="{kw['description']}" />
  <meta name="keywords" content="{kw['keywords']}" />
  <link rel="canonical" href="{kw['canonical']}" />
  <link rel="preload" as="image" href="images/{kw['preload']}" fetchpriority="high" />
  <meta property="og:type" content="website" />
  <meta property="og:url" content="{kw['canonical']}" />
  <meta property="og:title" content="{kw['title']}" />
  <meta property="og:description" content="{kw['description']}" />
  <meta property="og:image" content="{DOMAIN}/images/{kw['preload']}" />
  <meta property="og:site_name" content="{SITE}" />
  <meta name="twitter:card" content="summary_large_image" />
  <script type="application/ld+json">
{ld}
  </script>
{HEAD_COMMON}
</head>
<body class="bg-white text-gray-800 antialiased" data-page="{kw['page']}" data-base="" data-hero="{kw['hero_file']}" data-content="{kw['content_file']}" data-trust-strip="partials/trust-strip.html">
  <div id="site-nav"></div>
  <div id="page-hero"></div>
  <div id="page-trust-strip"></div>
  <main id="page-content"></main>
  <div id="site-footer"></div>
  <script src="js/site.js"></script>
</body>
</html>"""
    write(kw["filename"], html)


def hero(*, breadcrumb=None, eyebrow="", title_html="", lead="", image="", aria="", actions="", tags="") -> str:
    bc = ""
    if breadcrumb:
        bc = (
            '<nav class="site-hero__breadcrumb flex items-center gap-2 mb-4 text-xs text-white/60" aria-label="Breadcrumb">'
            '<a href="index.html" class="hover:text-white transition-colors">Home</a>'
            '<svg class="w-3 h-3" fill="none" viewBox="0 0 24 24" stroke="currentColor" aria-hidden="true">'
            '<path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"/></svg>'
            f'<span class="text-white/80">{breadcrumb}</span></nav>'
        )
    tag_block = f'<div class="site-hero__tags flex flex-wrap gap-2 mt-5 pt-4 border-t border-white/20">{tags}</div>' if tags else ""
    act_block = f'<div class="site-hero__actions flex flex-col sm:flex-row gap-3">{actions}</div>' if actions else '<div class="site-hero__actions"></div>'
    return f"""<section class="site-hero">
  <div class="absolute inset-0 hero-bg-custom" style="background-image: {HERO_GRADIENT}, url('images/{image}');" role="img" aria-label="{aria}"></div>
  <div class="site-hero__inner max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
    <div class="max-w-3xl">{bc}
      <div class="site-hero__eyebrow inline-flex items-center gap-2 bg-white/15 backdrop-blur-sm border border-white/30 rounded-full px-4 py-1.5 mb-3">
        <span class="w-2 h-2 rounded-full bg-emerald-300 animate-pulse"></span>
        <span class="text-white/90 text-xs font-semibold tracking-widest uppercase">{eyebrow}</span>
      </div>
      <h1 class="site-hero__title text-4xl sm:text-5xl lg:text-[3.25rem] font-display font-bold text-white leading-tight mb-3">{title_html}</h1>
      <p class="site-hero__lead text-base sm:text-lg text-white/90 font-light leading-relaxed mb-5 max-w-2xl">{lead}</p>
      {act_block}
      {tag_block}
    </div>
  </div>
  <div class="absolute bottom-0 left-0 right-0"><svg viewBox="0 0 1440 48" xmlns="http://www.w3.org/2000/svg" preserveAspectRatio="none" class="site-hero__wave" aria-hidden="true"><path d="M0 24 C360 48 1080 0 1440 24 L1440 48 L0 48 Z" fill="white"/></svg></div>
</section>"""


def ensure_css() -> None:
    css_path = ROOT / "css" / "site.css"
    css = css_path.read_text(encoding="utf-8")
    if ".decision-grid" not in css:
        css += """
.section-label { display:inline-flex; align-items:center; gap:.5rem; color:#059669; font-size:.7rem; font-weight:600; letter-spacing:.12em; text-transform:uppercase; margin-bottom:.75rem; }
.decision-grid { display:grid; gap:1rem; }
@media (min-width:640px){ .decision-grid{ grid-template-columns:repeat(2,1fr);} }
@media (min-width:1024px){ .decision-grid{ grid-template-columns:repeat(3,1fr);} }
.decision-card { background:#fff; border:1px solid #d1fae5; border-radius:1.25rem; padding:1.25rem 1.35rem; }
.decision-card h3 { font-size:1.05rem; margin-bottom:.4rem; }
.decision-card p { font-size:.875rem; color:#4b5563; line-height:1.55; margin-bottom:.75rem; }
.concierge-panel { background:linear-gradient(135deg,#064e3b 0%,#0d9488 100%); border-radius:1.5rem; padding:2rem; color:#fff; }
"""
        css_path.write_text(css, encoding="utf-8")
        print("  updated css/site.css")


def write_nav() -> None:
    write("partials/nav.html", """<nav class="fixed top-0 left-0 right-0 z-50 bg-white/90 border-b border-emerald-100 shadow-sm">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
    <div class="flex items-center justify-between h-12">
      <a href="index.html" class="font-display font-semibold text-emerald-900 text-base leading-tight">Puerto Limón<br/><span class="text-[10px] font-body font-normal text-teal-600 tracking-widest uppercase">Shore Excursion</span></a>
      <div class="hidden lg:flex items-center gap-5 text-sm font-medium">
        <a href="index.html" data-nav="home" class="text-gray-600 hover:text-emerald-700 transition-colors">Home</a>
        <a href="best-puerto-limon-shore-excursions.html" data-nav="excursions" class="text-gray-600 hover:text-emerald-700 transition-colors">Excursions</a>
        <a href="puerto-limon-cruise-port-guide.html" data-nav="port" class="text-gray-600 hover:text-emerald-700 transition-colors">Port Guide</a>
        <a href="ship-schedule/" data-nav="schedule" class="text-gray-600 hover:text-emerald-700 transition-colors">Ship Schedule</a>
        <a href="puerto-limon-rainforest-vs-cultural.html" class="text-gray-600 hover:text-emerald-700 transition-colors">Nature vs Culture</a>
        <a href="contact.html" data-nav="contact" class="text-gray-600 hover:text-emerald-700 transition-colors">Contact</a>
      </div>
      <a href="ship-schedule/" class="hidden md:inline-flex items-center gap-2 btn-ocean text-white text-sm font-semibold px-4 py-2 rounded-full shadow-md">Find your ship</a>
      <button type="button" class="lg:hidden p-2 rounded-lg text-gray-600 hover:bg-emerald-50" aria-label="Open menu"><svg class="w-6 h-6" fill="none" viewBox="0 0 24 24" stroke="currentColor" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16"/></svg></button>
    </div>
  </div>
</nav>
""")


def write_footer() -> None:
    write("partials/footer.html", f"""<footer class="bg-gray-900 text-gray-400 py-14">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
    <div class="grid sm:grid-cols-2 lg:grid-cols-4 gap-10 mb-12">
      <div><a href="index.html" class="font-display font-semibold text-white text-lg">{SITE}</a>
        <p class="mt-3 text-sm leading-relaxed">Independent planning guide for cruise visitors calling at Puerto Limón, Costa Rica. Not affiliated with any cruise line.</p></div>
      <div><h3 class="text-white text-sm font-semibold uppercase tracking-wider mb-4">Excursions</h3>
        <ul class="space-y-2 text-sm">
          <li><a href="best-puerto-limon-shore-excursions.html" class="hover:text-white transition-colors">Best Excursions</a></li>
          <li><a href="tortuguero-canals-shore-excursion-puerto-limon.html" class="hover:text-white transition-colors">Tortuguero Canals</a></li>
          <li><a href="sloth-sanctuary-shore-excursion-puerto-limon.html" class="hover:text-white transition-colors">Sloth Sanctuary</a></li>
          <li><a href="veragua-rainforest-shore-excursion-puerto-limon.html" class="hover:text-white transition-colors">Veragua Rainforest</a></li>
          <li><a href="puerto-limon-rainforest-vs-cultural.html" class="hover:text-white transition-colors">Nature vs Culture</a></li>
          <li><a href="puerto-limon-canals-vs-inland.html" class="hover:text-white transition-colors">Canals vs Inland</a></li>
        </ul></div>
      <div><h3 class="text-white text-sm font-semibold uppercase tracking-wider mb-4">Resources</h3>
        <ul class="space-y-2 text-sm">
          <li><a href="puerto-limon-cruise-port-guide.html" class="hover:text-white transition-colors">Port Guide</a></li>
          <li><a href="ship-schedule/" class="hover:text-white transition-colors">Ship Schedule</a></li>
          <li><a href="one-day-in-puerto-limon-from-a-cruise-ship.html" class="hover:text-white transition-colors">One Day</a></li>
          <li><a href="methodology.html" class="hover:text-white transition-colors">Methodology</a></li>
        </ul></div>
      <div><h3 class="text-white text-sm font-semibold uppercase tracking-wider mb-4">Legal</h3>
        <ul class="space-y-2 text-sm">
          <li><a href="about.html" class="hover:text-white transition-colors">About</a></li>
          <li><a href="contact.html" class="hover:text-white transition-colors">Contact</a></li>
          <li><a href="privacy.html" class="hover:text-white transition-colors">Privacy</a></li>
          <li><a href="terms.html" class="hover:text-white transition-colors">Terms</a></li>
        </ul></div>
    </div>
    <div class="border-t border-gray-800 pt-8 text-xs"><p>&copy; 2026 {SITE}. Wildlife sightings are never guaranteed. Confirm times with your cruise line and operators.</p></div>
  </div>
</footer>
""")


def content_home() -> str:
    return """<section class="pt-8 pb-6 bg-white"><div class="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
  <p class="section-label mx-auto">Puerto Limón cruise call</p>
  <h2 class="text-2xl sm:text-3xl font-display font-bold text-gray-900 mb-3">Costa Rica's Caribbean port is rainforest first, beach second</h2>
  <p class="text-gray-600 text-sm sm:text-base leading-relaxed">Ships use the Limón / Moín area for Caribbean Costa Rica calls. From here the useful day is usually canals, canopy or a sanctuary visit - not a generic Caribbean beach script. Plan for habitat and culture; treat animal sightings as possible, never promised.</p>
</div></section>
<section class="pb-10 bg-white"><div class="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8">
  <div class="decision-grid">
    <div class="decision-card"><h3 class="font-display font-bold text-gray-900">Canal waterways</h3><p>Slow boat time through rainforest channels where you look for wildlife without scripting a checklist.</p><a href="tortuguero-canals-shore-excursion-puerto-limon.html" class="text-ocean-600 font-semibold text-sm">Tortuguero canals →</a></div>
    <div class="decision-card"><h3 class="font-display font-bold text-gray-900">Sanctuary day</h3><p>Rescued animals in care settings - more predictable viewing than wild trails, still not a performance.</p><a href="sloth-sanctuary-shore-excursion-puerto-limon.html" class="text-ocean-600 font-semibold text-sm">Sloth sanctuary →</a></div>
    <div class="decision-card"><h3 class="font-display font-bold text-gray-900">Canopy &amp; inland</h3><p>Veragua-style rainforest structure: tram, trails and biodiversity storytelling.</p><a href="veragua-rainforest-shore-excursion-puerto-limon.html" class="text-ocean-600 font-semibold text-sm">Veragua →</a></div>
    <div class="decision-card"><h3 class="font-display font-bold text-gray-900">Nature vs culture</h3><p>Afro-Caribbean town energy versus a full habitat day - choose the mood that fits your call length.</p><a href="puerto-limon-rainforest-vs-cultural.html" class="text-ocean-600 font-semibold text-sm">Compare →</a></div>
    <div class="decision-card"><h3 class="font-display font-bold text-gray-900">Canals vs inland</h3><p>Boat safari pacing versus trail or canopy days inland from the pier.</p><a href="puerto-limon-canals-vs-inland.html" class="text-ocean-600 font-semibold text-sm">Decide →</a></div>
    <div class="decision-card"><h3 class="font-display font-bold text-gray-900">Find your ship</h3><p>Search Puerto Limón call dates, then leave a sensible return window before all aboard.</p><a href="ship-schedule/" class="text-ocean-600 font-semibold text-sm">Ship schedule →</a></div>
  </div>
</div></section>
<section class="py-12 bg-emerald-50"><div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8"><div class="grid lg:grid-cols-2 gap-12 items-center">
  <div>
    <p class="section-label">Port orientation</p>
    <h2 class="text-3xl font-display font-bold text-gray-900 mb-4">Limón / Moín logistics before the rainforest</h2>
    <p class="text-gray-600 leading-relaxed mb-4">Confirm where your sailing arrives and how operators organise pickup. Transfers inland take real time - stack fewer stops and keep your own buffer rather than chasing every attraction.</p>
    <a href="puerto-limon-cruise-port-guide.html" class="btn-ocean inline-flex items-center gap-2 text-white font-semibold px-7 py-3.5 rounded-full text-sm shadow-lg">Port guide</a>
  </div>
  <div class="info-image rounded-3xl aspect-[4/3] shadow-2xl overflow-hidden">
    <img src="images/cahuita-national-park.png" alt="Coastal rainforest trail near Puerto Limón, Costa Rica" width="800" height="600" loading="lazy" decoding="async" />
  </div>
</div></div></section>
<section class="py-12 bg-white"><div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
  <div class="text-center mb-10"><p class="section-label mx-auto">Signature days</p>
  <h2 class="text-3xl font-display font-bold text-gray-900 mb-3">Four Puerto Limón patterns cruise guests compare</h2></div>
  <div class="grid sm:grid-cols-2 lg:grid-cols-4 gap-6">
    <div class="bg-white rounded-3xl overflow-hidden shadow-md border border-emerald-50 flex flex-col">
      <div class="card-media h-44"><img src="images/tortuguero-canals.png" alt="Rainforest canal boat day from Puerto Limón" width="600" height="352" loading="lazy" decoding="async" /></div>
      <div class="p-6 flex flex-col flex-1"><h3 class="text-lg font-display font-semibold text-gray-900 mb-2">Canals</h3><p class="text-sm text-gray-500 flex-1">Habitat-first waterway time.</p><a href="tortuguero-canals-shore-excursion-puerto-limon.html" class="mt-5 text-ocean-600 font-semibold text-sm">Canals →</a></div>
    </div>
    <div class="bg-white rounded-3xl overflow-hidden shadow-md border border-emerald-50 flex flex-col">
      <div class="card-media h-44"><img src="images/sloth-sanctuary.png" alt="Sloth sanctuary visit from Puerto Limón" width="600" height="352" loading="lazy" decoding="async" /></div>
      <div class="p-6 flex flex-col flex-1"><h3 class="text-lg font-display font-semibold text-gray-900 mb-2">Sanctuary</h3><p class="text-sm text-gray-500 flex-1">Rescued animals; sightings still vary.</p><a href="sloth-sanctuary-shore-excursion-puerto-limon.html" class="mt-5 text-ocean-600 font-semibold text-sm">Sanctuary →</a></div>
    </div>
    <div class="bg-white rounded-3xl overflow-hidden shadow-md border border-emerald-50 flex flex-col">
      <div class="card-media h-44"><img src="images/veragua-rainforest.png" alt="Veragua rainforest canopy near Puerto Limón" width="600" height="352" loading="lazy" decoding="async" /></div>
      <div class="p-6 flex flex-col flex-1"><h3 class="text-lg font-display font-semibold text-gray-900 mb-2">Rainforest</h3><p class="text-sm text-gray-500 flex-1">Canopy and trail structure inland.</p><a href="veragua-rainforest-shore-excursion-puerto-limon.html" class="mt-5 text-ocean-600 font-semibold text-sm">Veragua →</a></div>
    </div>
    <div class="bg-white rounded-3xl overflow-hidden shadow-md border border-emerald-50 flex flex-col">
      <div class="card-media h-44"><img src="images/jaguar-rescue-centre.png" alt="Wildlife rescue centre shore excursion from Puerto Limón" width="600" height="352" loading="lazy" decoding="async" /></div>
      <div class="p-6 flex flex-col flex-1"><h3 class="text-lg font-display font-semibold text-gray-900 mb-2">Rescue centre</h3><p class="text-sm text-gray-500 flex-1">Conservation storytelling with cared-for animals.</p><a href="jaguar-rescue-centre-shore-excursion-puerto-limon.html" class="mt-5 text-ocean-600 font-semibold text-sm">Rescue centre →</a></div>
    </div>
  </div>
</div></section>
<section class="py-14 bg-emerald-900"><div class="max-w-3xl mx-auto px-4 text-center">
  <h2 class="text-3xl font-display font-bold text-white mb-4">Find your Puerto Limón ship date</h2>
  <p class="text-emerald-100 mb-8">Authority-synced schedule for this port only - then choose a habitat day that fits your return window.</p>
  <a href="ship-schedule/" class="btn-primary inline-flex items-center justify-center text-white font-semibold px-8 py-4 rounded-full">Open ship schedule</a>
</div></section>
"""


def content_rainforest_vs_cultural() -> str:
    return """<section class="pt-10 pb-16 bg-white"><div class="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8">
  <p class="section-label">Puerto Limón decision</p>
  <h1 class="text-3xl font-display font-bold text-gray-900 mb-4">Rainforest / wildlife day vs cultural port day</h1>
  <p class="text-gray-600 leading-relaxed mb-6">Puerto Limón is not a swap-in Caribbean beach port. The useful choice is usually habitat time versus a lighter cultural or town-focused day when you want less transfer risk.</p>
  <div class="grid sm:grid-cols-2 gap-6 mb-10">
    <div class="decision-card"><h2 class="font-display font-bold text-gray-900 mb-2">Habitat day</h2><p>Canals, sanctuaries, Cahuita trails or Veragua canopy. Expect transfer time and weather. Look for wildlife; do not book on a promise of specific animals.</p><a href="best-puerto-limon-shore-excursions.html" class="text-ocean-600 font-semibold text-sm">Excursion options →</a></div>
    <div class="decision-card"><h2 class="font-display font-bold text-gray-900 mb-2">Cultural / lighter day</h2><p>Afro-Caribbean town flavour, shorter loops and less stacking. Better when the call is tight or mobility is limited.</p><a href="one-day-in-puerto-limon-from-a-cruise-ship.html" class="text-ocean-600 font-semibold text-sm">One-day paths →</a></div>
  </div>
  <p class="text-sm text-gray-500">We do not invent prices, inclusions or guaranteed sightings. Confirm operator details directly.</p>
</div></section>"""


def content_canals_vs_inland() -> str:
    return """<section class="pt-10 pb-16 bg-white"><div class="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8">
  <p class="section-label">Puerto Limón decision</p>
  <h1 class="text-3xl font-display font-bold text-gray-900 mb-4">Canals vs inland nature</h1>
  <p class="text-gray-600 leading-relaxed mb-6">Boat safari pacing suits guests who want seated habitat time. Inland rainforest days trade the boat for trails, tram segments or rescue-centre routes. Both can be wildlife-focused without promising animals.</p>
  <div class="grid sm:grid-cols-2 gap-6 mb-10">
    <div class="decision-card"><h2 class="font-display font-bold text-gray-900 mb-2">Canals</h2><p>Waterway routes where you scan banks and canopy from a boat. Sightings vary with season, light and luck.</p><a href="tortuguero-canals-shore-excursion-puerto-limon.html" class="text-ocean-600 font-semibold text-sm">Canal guide →</a></div>
    <div class="decision-card"><h2 class="font-display font-bold text-gray-900 mb-2">Inland nature</h2><p>Veragua, Cahuita and rescue centres lean on trails, canopy structure and conservation storytelling.</p><a href="veragua-rainforest-shore-excursion-puerto-limon.html" class="text-ocean-600 font-semibold text-sm">Veragua →</a> · <a href="cahuita-national-park-shore-excursion-puerto-limon.html" class="text-ocean-600 font-semibold text-sm">Cahuita →</a></div>
  </div>
</div></section>"""


def content_legal(kind: str) -> str:
    if kind == "about":
        return f"""<section class="pt-10 pb-16 bg-white"><div class="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8">
  <h1 class="text-3xl font-display font-bold text-gray-900 mb-4">About {SITE}</h1>
  <p class="text-gray-600 leading-relaxed mb-4">We publish independent cruise planning guidance for Puerto Limón, Costa Rica. Schedule data is synced from the Caribbean Shore Excursions authority dataset for this port. We do not invent booking inventory or wildlife guarantees.</p>
</div></section>"""
    if kind == "contact":
        return """<section class="pt-10 pb-16 bg-white"><div class="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8">
  <h1 class="text-3xl font-display font-bold text-gray-900 mb-4">Contact</h1>
  <div class="concierge-panel mb-8">
    <p class="text-white/90 mb-3">Concierge email:</p>
    <p class="text-xl font-semibold"><a class="text-white underline" href="mailto:hello@puertolimonshoreexcursion.com">hello@puertolimonshoreexcursion.com</a></p>
    <p class="text-white/80 text-sm mt-3">Your message will be sent to our planning team.</p>
  </div>
  <p class="text-gray-600">This is a planning guide, not a booking desk. For reservations, contact licensed operators directly.</p>
</div></section>"""
    if kind == "privacy":
        return """<section class="pt-10 pb-16 bg-white"><div class="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8">
  <h1 class="text-3xl font-display font-bold text-gray-900 mb-4">Privacy</h1>
  <p class="text-gray-600 leading-relaxed">If you email hello@puertolimonshoreexcursion.com after activation, we use your message only to respond about Puerto Limón port-day planning. We do not sell contact details. This static site does not run a booking database.</p>
</div></section>"""
    if kind == "terms":
        return """<section class="pt-10 pb-16 bg-white"><div class="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8">
  <h1 class="text-3xl font-display font-bold text-gray-900 mb-4">Terms</h1>
  <p class="text-gray-600 leading-relaxed">Content is general planning information. Schedules change. Operators set prices, inclusions and return policies. Wildlife sightings are never guaranteed. Confirm all details before you travel.</p>
</div></section>"""
    return """<section class="pt-10 pb-16 bg-white"><div class="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8">
  <h1 class="text-3xl font-display font-bold text-gray-900 mb-4">Methodology</h1>
  <p class="text-gray-600 leading-relaxed mb-4">Ship calls are generated from Caribbean authority imported JSON for Puerto Limón only. We reconcile date, ship, cruise line, arrival and departure at record level. Editorial pages preserve historical URLs and avoid fabricated ratings, prices or animal guarantees.</p>
</div></section>"""


def merge_sitemap(extra):
    sitemap_path = ROOT / "sitemap.xml"
    by_path = {}
    if sitemap_path.exists():
        text = sitemap_path.read_text(encoding="utf-8")
        locs = re.findall(r"<loc>(.*?)</loc>", text)
        freqs = re.findall(r"<changefreq>(.*?)</changefreq>", text)
        pris = re.findall(r"<priority>(.*?)</priority>", text)
        for i, loc in enumerate(locs):
            path = loc.replace(DOMAIN + "/", "").replace(DOMAIN, "")
            if path == "/":
                path = ""
            by_path[path] = (pris[i] if i < len(pris) else "0.5", freqs[i] if i < len(freqs) else "monthly")
    for path, pri, freq in extra:
        by_path[path] = (pri, freq)
    frag = ROOT / "data" / "generated" / "schedule-sitemap.json"
    if frag.exists():
        for path, pri, freq in json.loads(frag.read_text(encoding="utf-8")):
            by_path[path] = (pri, freq)
    lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for path, (pri, freq) in sorted(by_path.items(), key=lambda x: (x[0] != "", x[0])):
        url = f"{DOMAIN}/{path}" if path else f"{DOMAIN}/"
        lines += ["  <url>", f"    <loc>{url}</loc>", f"    <lastmod>{DATE}</lastmod>",
                  f"    <changefreq>{freq}</changefreq>", f"    <priority>{pri}</priority>", "  </url>"]
    lines.append("</urlset>")
    write("sitemap.xml", "\n".join(lines) + "\n")


def fix_port_image_contamination() -> None:
    """puerto-limon-port.png hashed identical to Puerto Plata catamaran - replace usage with local unique asset."""
    bad = ROOT / "images" / "puerto-limon-port.png"
    good = ROOT / "images" / "cahuita-national-park.png"
    if bad.exists() and good.exists() and bad.read_bytes() != good.read_bytes():
        # Keep file but stop using it as "port" in heroes we control; rewrite hero-port if present
        hero = ROOT / "partials" / "hero-port-guide.html"
        if hero.exists():
            t = hero.read_text(encoding="utf-8")
            t2 = t.replace("puerto-limon-port.png", "cahuita-national-park.png")
            if t2 != t:
                hero.write_text(t2, encoding="utf-8")
                print("  remapped port hero image away from contaminated binary")


def main() -> None:
    print("World 2.0 extending Puerto Limon Shore Excursion…")
    ensure_css()
    write_nav()
    write_footer()
    write("partials/hero-home.html", hero(
        eyebrow="Puerto Limón · Costa Rica Caribbean",
        title_html='Puerto Limón<br/><span class="text-emerald-200">Shore Excursion</span>',
        lead="Rainforest canals, sanctuary visits and inland canopy days for cruise passengers - plan the habitat, never a guaranteed animal checklist.",
        image="tortuguero-canals.png",
        aria="Rainforest canal near Puerto Limón Costa Rica for cruise shore excursions",
        actions='<a href="puerto-limon-rainforest-vs-cultural.html" class="btn-primary inline-flex items-center justify-center gap-2 text-white font-semibold px-7 py-3 rounded-full text-sm shadow-xl">Nature or culture?</a><a href="ship-schedule/" class="btn-outline inline-flex items-center justify-center gap-2 text-white font-semibold px-7 py-3 rounded-full text-sm">Find your ship</a>',
        tags='<span class="inline-flex items-center bg-white/10 border border-white/25 rounded-full px-3.5 py-1.5 text-xs font-semibold text-white">Canals</span><span class="inline-flex items-center bg-white/10 border border-white/25 rounded-full px-3.5 py-1.5 text-xs font-semibold text-white">Sanctuaries</span><span class="inline-flex items-center bg-white/10 border border-white/25 rounded-full px-3.5 py-1.5 text-xs font-semibold text-white">No wildlife guarantees</span>',
    ))
    write("partials/hero-rainforest-vs-cultural.html", hero(
        breadcrumb="Nature vs Culture", eyebrow="Decision",
        title_html='Rainforest day vs<br/><span class="text-emerald-200">cultural day</span>',
        lead="Choose habitat intensity versus a lighter Limón cultural pace for your call length.",
        image="veragua-rainforest.png", aria="Rainforest canopy near Puerto Limón",
    ))
    write("partials/hero-canals-vs-inland.html", hero(
        breadcrumb="Canals vs Inland", eyebrow="Decision",
        title_html='Canals vs<br/><span class="text-emerald-200">inland nature</span>',
        lead="Boat safari pacing versus trails, canopy and rescue-centre days.",
        image="tortuguero-canals.png", aria="Canal boat day from Puerto Limón",
    ))
    write("content/home.html", content_home())
    write("content/puerto-limon-rainforest-vs-cultural.html", content_rainforest_vs_cultural())
    write("content/puerto-limon-canals-vs-inland.html", content_canals_vs_inland())
    write("content/about.html", content_legal("about"))
    write("content/contact.html", content_legal("contact"))
    write("content/privacy.html", content_legal("privacy"))
    write("content/terms.html", content_legal("terms"))
    write("content/methodology.html", content_legal("methodology"))
    soft_all_content()
    fix_port_image_contamination()

    pages = [
        dict(filename="puerto-limon-rainforest-vs-cultural.html", title="Rainforest vs Cultural Day | Puerto Limon Shore Excursion",
             description="Choose a rainforest/wildlife-focused Puerto Limón cruise day or a lighter cultural port day - without guaranteed animal sightings.",
             keywords="Puerto Limon rainforest vs cultural, Costa Rica cruise day", canonical=f"{DOMAIN}/puerto-limon-rainforest-vs-cultural.html",
             preload="veragua-rainforest.png", page="decision", hero_file="partials/hero-rainforest-vs-cultural.html",
             content_file="content/puerto-limon-rainforest-vs-cultural.html",
             ld_json={"@context":"https://schema.org","@type":"Article","headline":"Rainforest vs cultural day in Puerto Limón","author":{"@type":"Organization","name":SITE}}),
        dict(filename="puerto-limon-canals-vs-inland.html", title="Canals vs Inland Nature | Puerto Limon Shore Excursion",
             description="Compare Tortuguero-style canal boat days with inland rainforest and rescue-centre options from Puerto Limón.",
             keywords="Puerto Limon canals vs inland, Tortuguero cruise excursion", canonical=f"{DOMAIN}/puerto-limon-canals-vs-inland.html",
             preload="tortuguero-canals.png", page="decision", hero_file="partials/hero-canals-vs-inland.html",
             content_file="content/puerto-limon-canals-vs-inland.html",
             ld_json={"@context":"https://schema.org","@type":"Article","headline":"Canals vs inland nature from Puerto Limón"}),
        dict(filename="about.html", title=f"About | {SITE}", description="About the Puerto Limón shore excursion planning guide.",
             keywords="about Puerto Limon Shore Excursion", canonical=f"{DOMAIN}/about.html", preload="tortuguero-canals.png",
             page="about", hero_file="partials/hero-home.html", content_file="content/about.html",
             ld_json={"@context":"https://schema.org","@type":"AboutPage","name":f"About {SITE}"}),
        dict(filename="contact.html", title=f"Contact | {SITE}", description="live contact for Puerto Limón port-day planning at hello@puertolimonshoreexcursion.com.",
             keywords="contact Puerto Limon shore excursions", canonical=f"{DOMAIN}/contact.html", preload="tortuguero-canals.png",
             page="contact", hero_file="partials/hero-home.html", content_file="content/contact.html",
             ld_json={"@context":"https://schema.org","@type":"ContactPage","name":f"Contact {SITE}"}),
        dict(filename="privacy.html", title=f"Privacy | {SITE}", description="Privacy policy for Puerto Limón shore excursion planning site.",
             keywords="privacy Puerto Limon", canonical=f"{DOMAIN}/privacy.html", preload="tortuguero-canals.png",
             page="legal", hero_file="partials/hero-home.html", content_file="content/privacy.html",
             ld_json={"@context":"https://schema.org","@type":"WebPage","name":"Privacy"}),
        dict(filename="terms.html", title=f"Terms | {SITE}", description="Terms for using the Puerto Limón shore excursion planning guide.",
             keywords="terms Puerto Limon", canonical=f"{DOMAIN}/terms.html", preload="tortuguero-canals.png",
             page="legal", hero_file="partials/hero-home.html", content_file="content/terms.html",
             ld_json={"@context":"https://schema.org","@type":"WebPage","name":"Terms"}),
        dict(filename="methodology.html", title=f"Methodology | {SITE}", description="How Puerto Limón schedules and editorial guidance are produced.",
             keywords="methodology Puerto Limon schedule", canonical=f"{DOMAIN}/methodology.html", preload="tortuguero-canals.png",
             page="legal", hero_file="partials/hero-home.html", content_file="content/methodology.html",
             ld_json={"@context":"https://schema.org","@type":"WebPage","name":"Methodology"}),
    ]
    for pg in pages:
        shell(**pg)

    shell(
        filename="index.html",
        title=f"{SITE} | Rainforest Canals &amp; Costa Rica Cruise Days",
        description="Independent Puerto Limón shore excursion planning - rainforest canals, sanctuaries and inland nature days without wildlife guarantees.",
        keywords="Puerto Limon shore excursions, Tortuguero canals cruise, Costa Rica Caribbean cruise port",
        canonical=f"{DOMAIN}/",
        preload="tortuguero-canals.png",
        page="home",
        hero_file="partials/hero-home.html",
        content_file="content/home.html",
        ld_json={"@context":"https://schema.org","@type":"WebSite","name":SITE,"url":f"{DOMAIN}/",
                 "description":"Planning guide for Puerto Limón cruise shore excursions in Costa Rica"},
    )

    merge_sitemap([
        ("puerto-limon-rainforest-vs-cultural.html", "0.8", "monthly"),
        ("puerto-limon-canals-vs-inland.html", "0.8", "monthly"),
        ("about.html", "0.5", "yearly"),
        ("contact.html", "0.5", "yearly"),
        ("privacy.html", "0.3", "yearly"),
        ("terms.html", "0.3", "yearly"),
        ("methodology.html", "0.5", "yearly"),
    ])
    write("package.json", """{
  "name": "puerto-limon-shore-excursions",
  "private": true,
  "scripts": {
    "sync:schedules": "node scripts/sync-schedules.mjs",
    "qa:schedules": "node scripts/qa-schedules.mjs",
    "build:schedules": "python3 scripts/generate_schedule_pages.py",
    "build": "python3 scripts/build-puerto-limon-site.py && python3 scripts/world2_extend_puerto_limon.py && python3 scripts/generate_schedule_pages.py && python3 scripts/assemble-puerto-limon-pages.py",
    "build:all": "npm run sync:schedules && npm run qa:schedules && npm run build",
    "deploy": "npm run build && wrangler pages deploy dist --project-name=puerto-limon-shore-excursions --branch=main --commit-dirty=true",
    "preview": "python3 -m http.server 8904 --directory dist"
  },
  "devDependencies": { "wrangler": "^4.94.0" }
}
""")
    print("World 2.0 extend done.")


if __name__ == "__main__":
    main()
