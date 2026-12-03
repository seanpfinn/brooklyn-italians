#!/usr/bin/env python3
"""Build index.html from template.html: images (Squarespace CDN srcsets), trophy SVGs, JSON-LD, deploy URL."""
import json, re, sys, pathlib
HERE = pathlib.Path(__file__).parent
URL = (sys.argv[1] if len(sys.argv) > 1 else 'https://brooklyn-italians.vercel.app').rstrip('/')
B = 'https://images.squarespace-cdn.com/content/v1/5e8f500a4cf532032c6e8505/'
IM = {
 'hero': '4cc20367-5ff0-48ad-a7dd-6124a34e1f2b/photo_2025-12-17_18-19-42.jpg',
 'team': 'e14d8eb8-88eb-4266-a9e9-6354f181cffa/DSC06563.jpg',
 'celebrate': '635e7b29-cc8d-4468-bb3c-1a31a2aa8f7a/0acd87c5-f0c6-4e67-b390-9d7c5f1c63f3.jpeg',
 'dribble': '4994ae6f-be85-49ff-b3b4-d711db33c4bb/fd091ba8-fadd-4127-a33c-dc193fe831c5.jpeg',
 'kids': '97d2682a-9f7c-48f5-ace4-07202b3fb117/1e05f1f3-177d-4b02-a713-2f578db89577.jpeg',
 'p_scuola': 'a6a00f45-6d8e-4e0e-af7e-df299a331a9a/photo_2026-01-09_12-29-39.jpg',
 'p_nyrb': '12ab34df-e810-42d2-a79c-ec1e34fb9b25/photo_2026-01-09_10-55-35+%282%29.jpg',
 'p_elite': '8f909430-755a-44bf-b320-642f6464813e/photo_2026-01-09_10-55-35.jpg',
 'p_college': '5e1b7e8e-0890-4396-82ed-00b92a89ba9f/College+Pathway.jpg',
 'c1': '35d51f78-13e3-4eb0-9cbe-2103b999ed63/04360809-64A6-47A2-B862-4D4C22A0577B.jpg',
 'c2': '23e94f4b-e10e-437d-a51e-f7d70305b897/362F4AAF-3980-4971-AF06-BE2A3BD52602.jpg',
 'c3': '16bca7ee-441c-4520-8475-bcee045c01e2/45BC9D10-410F-44C6-8DC5-245479D00B9C.jpg',
 'c4': '5d38de63-396f-4509-87f9-8bea8f189438/52E51956-0CC4-4779-8B63-972813D38773.jpg',
 'g_try': '8c1de075-16ff-4253-815c-69251400b37e/754C5F6F-C438-480A-8DB3-F57744A4E14F.jpg',
 'g_scuola': 'a0e3f6cf-7f56-4963-885a-197778ec77f8/scuola-calcio-1.jpg',
 'g_cup': '5e943963-8cf7-431e-8480-cfbc54245916/columbus+cup.png',
 'g_coach': '34427d25-fd17-46aa-972f-62b725506f12/512A1380-8688-4627-A02E-B38CE0BD23D0.jpg',
 'g_gala': '8cb4d7fb-0984-4d81-b963-b6f4b8e20b5b/1b97b9df-9897-451c-b3e0-448901080ca2.jpg',
 'h_1949': 'bada5381-7c62-4082-8118-e4586866199c/imgi_92_62cc81ba8186b46942b718117072eeb039d8c130-2880x1162.jpg',
 'h_1979': '20fa2188-a9e3-4946-8141-0dee0daf4011/imgi_87_94ee69e97926a7b9800ef5ef59970449a0448159-400x287.jpg',
 'h_1991': '55f8dc7b-9ca5-48e1-820a-d17ba9038fd3/imgi_34_7b9d604471ed11f9858eb4d6432e47946cbeca96-1440x554.jpg',
 'n1': 'bada5381-7c62-4082-8118-e4586866199c/imgi_92_62cc81ba8186b46942b718117072eeb039d8c130-2880x1162.jpg',
 'n2': '5e1b7e8e-0890-4396-82ed-00b92a89ba9f/College+Pathway.jpg',
 'n3': '1628348872452-VFJD68MF1C5AQ9BLDPY7/Brooklyn-Italians-1991-OCFinal-80621b.jpg',
}
WIDTHS = [300, 500, 750, 1000, 1500, 2500]

def img(m):
    key, sizes = m.group(1), m.group(2)
    u = B + IM[key]
    big = 2500 if key == 'hero' else 1500
    ws = [w for w in WIDTHS if w <= big]
    src = f'{u}?format={1500 if key=="hero" else 750}w'
    return f'src="{src}" srcset="{", ".join(f"{u}?format={w}w {w}w" for w in ws)}" sizes="{sizes}"'

def gold(i):
    return (f'<defs><linearGradient id="g{i}" x1="0" x2="1"><stop offset="0" stop-color="#8A6418"/>'
            f'<stop offset=".35" stop-color="#F6DD8A"/><stop offset=".55" stop-color="#D9A93A"/><stop offset="1" stop-color="#7A5512"/></linearGradient></defs>')
BASE = lambda i: f'<rect x="28" y="150" width="64" height="14" rx="2" fill="#2A1A0E"/><rect x="34" y="138" width="52" height="14" rx="2" fill="#3E2716"/><rect x="40" y="142" width="40" height="6" rx="1" fill="url(#g{i})" opacity=".8"/>'
T = {
 # founding shield (crest-like plaque)
 'T_SHIELD': lambda i: f'<svg viewBox="0 0 120 170" aria-hidden="true">{gold(i)}<path d="M60 22 L98 34 V78 C98 104 82 122 60 132 C38 122 22 104 22 78 V34 Z" fill="url(#g{i})" stroke="#6E4E14" stroke-width="2"/><path d="M60 34 L88 43 V78 C88 98 76 112 60 120 C44 112 32 98 32 78 V43 Z" fill="#0B4EA2"/><path d="M46 104V62h6v42M68 104V62h6v42M40 66h40" stroke="#fff" stroke-width="4" fill="none"/><text x="60" y="100" text-anchor="middle" font-family="Big Shoulders Display,Arial Narrow,sans-serif" font-weight="800" font-size="13" fill="#fff">1949</text>{BASE(i)}</svg>',
 # big two-handled Open Cup (Dewar-style)
 'T_CUP': lambda i: f'<svg viewBox="0 0 120 170" aria-hidden="true">{gold(i)}<path d="M30 14h60v6c0 30-12 50-30 56C42 70 30 50 30 20z" fill="url(#g{i})" stroke="#6E4E14" stroke-width="1.5"/><path d="M30 24C12 24 10 52 34 56M90 24c18 0 20 28-4 32" stroke="url(#g{i})" stroke-width="6" fill="none"/><rect x="54" y="76" width="12" height="30" fill="url(#g{i})"/><path d="M40 106h40l6 32H34z" fill="url(#g{i})" stroke="#6E4E14" stroke-width="1.5"/><path d="M40 20c2 20 8 34 16 42" stroke="#FFF6D6" stroke-width="3" fill="none" opacity=".7"/>{BASE(i)}</svg>',
 'T_CUP2': lambda i: f'<svg viewBox="0 0 120 170" aria-hidden="true">{gold(i)}<ellipse cx="60" cy="16" rx="26" ry="6" fill="url(#g{i})"/><path d="M34 16c0 34 10 52 26 56 16-4 26-22 26-56z" fill="url(#g{i})" stroke="#6E4E14" stroke-width="1.5"/><path d="M34 22C16 18 14 50 38 54M86 22c18-4 20 28-4 32" stroke="url(#g{i})" stroke-width="5" fill="none"/><path d="M56 72h8v20h-8z" fill="url(#g{i})"/><circle cx="60" cy="98" r="9" fill="url(#g{i})"/><path d="M44 108h32l4 30H40z" fill="url(#g{i})" stroke="#6E4E14" stroke-width="1.5"/><path d="M42 22c1 18 6 32 12 40" stroke="#FFF6D6" stroke-width="3" fill="none" opacity=".7"/>{BASE(i)}</svg>',
 # Maranello: tall chalice
 'T_PLATE': lambda i: f'<svg viewBox="0 0 120 170" aria-hidden="true">{gold(i)}<path d="M42 10h36l-4 38c-2 12-8 18-14 20-6-2-12-8-14-20z" fill="url(#g{i})" stroke="#6E4E14" stroke-width="1.5"/><path d="M57 68h6v40h-6z" fill="url(#g{i})"/><path d="M50 30l4-4M60 30l4-4" stroke="#FFF6D6" stroke-width="2" opacity=".6"/><path d="M38 108h44v8H38z" fill="url(#g{i})"/><path d="M42 116h36l4 22H38z" fill="#1F7A3A"/><path d="M52 116h16v22H52z" fill="#fff"/><path d="M68 116h10l4 22H68z" fill="#CD212A"/>{BASE(i)}</svg>',
 # NPSL: star on column (two stars)
 'T_STAR': lambda i: f'<svg viewBox="0 0 120 170" aria-hidden="true">{gold(i)}<path d="M60 8l9 19 21 3-15 14 4 21-19-10-19 10 4-21-15-14 21-3z" fill="url(#g{i})" stroke="#6E4E14" stroke-width="1.5"/><path d="M52 66h16l-2 46H54z" fill="url(#g{i})"/><path d="M40 112h40l4 26H36z" fill="#0B4EA2" stroke="#6E4E14" stroke-width="1.5"/><path d="M50 120l3 6 6 1-4 4 1 6-6-3-6 3 1-6-4-4 6-1zM70 120l3 6 6 1-4 4 1 6-6-3-6 3 1-6-4-4 6-1z" fill="#F6DD8A"/>{BASE(i)}</svg>',
}

def jsonld():
    g = [
     {"@type": "WebSite", "@id": URL + "/#website", "url": URL + "/", "name": "Brooklyn Italians Soccer Club", "inLanguage": "en-US"},
     {"@type": "WebPage", "@id": URL + "/#webpage", "url": URL + "/", "name": "Brooklyn Italians Soccer Club | Youth Soccer Academy in Brooklyn since 1949",
      "isPartOf": {"@id": URL + "/#website"}, "about": {"@id": URL + "/#club"},
      "primaryImageOfPage": {"@id": URL + "/#ogimage"}, "video": {"@id": URL + "/#ogvideo"}},
     {"@type": "ImageObject", "@id": URL + "/#ogimage", "url": URL + "/og/og-image.jpg", "contentUrl": URL + "/og/og-image.jpg", "width": 1200, "height": 630},
     {"@type": "VideoObject", "@id": URL + "/#ogvideo", "name": "Forza Brooklyn: the Brooklyn Italians clubhouse sign",
      "description": "A neon clubhouse sign relights the Brooklyn Italians rallying cry in eight languages over a night match.",
      "thumbnailUrl": URL + "/og/og-image.jpg", "contentUrl": URL + "/og/og-video.mp4", "uploadDate": "2026-12-03", "duration": "PT8S", "width": 1200, "height": 630},
     {"@type": "SportsClub", "@id": URL + "/#club", "name": "The Brooklyn Italians Soccer Club", "alternateName": "Brooklyn Italians",
      "url": URL + "/", "logo": URL + "/img/crest-512.png", "image": URL + "/og/og-image.jpg", "sport": "Soccer", "foundingDate": "1949",
      "description": "Youth soccer academy in Brooklyn and official New York Red Bulls academy club. Two-time U.S. Open Cup champions (1979, 1991).",
      "address": {"@type": "PostalAddress", "addressLocality": "Brooklyn", "addressRegion": "NY", "addressCountry": "US"},
      "areaServed": {"@type": "City", "name": "Brooklyn, New York"},
      "award": ["U.S. Open Cup champions 1979", "U.S. Open Cup champions 1991", "Enzo Ferrari International Youth Tournament 1997 (U-14)", "NPSL Atlantic Division champions 2011 and 2013"],
      "sameAs": ["https://www.instagram.com/bklynitalians/", "https://www.facebook.com/BrooklynItalians/", "https://www.youtube.com/channel/UCNDLLFfEyfoO_v02qWpf3cg", "https://twitter.com/bklynitalians", "https://www.brooklynitalians.org/"],
      "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Programs", "itemListElement": [
        {"@type": "Offer", "itemOffered": {"@type": "Service", "name": n}} for n in
        ["Scuola Calcio & Pre-Travel Program", "New York Red Bulls Academy Program (U7–U12)", "Brooklyn Italians Academy Elite Pathway (U13–U19)", "USL Academy League", "FirstPoint USA college pathway", "Columbus Cup youth tournament"]]}},
    ]
    return json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False, separators=(',', ':'))

t = (HERE / 'template.html').read_text()
t = re.sub(r'\{\{IMG:(\w+)\|([^}]*)\}\}', img, t)
for i, (k, f) in enumerate(T.items()):
    t = t.replace('{{' + k + '}}', f(i))
t = t.replace('{{HERO}}', B + IM['hero']).replace('{{JSONLD}}', jsonld()).replace('{{URL}}', URL)
assert '{{' not in t, re.findall(r'\{\{[^}]+\}\}', t)
json.loads(jsonld())
(HERE.parent / 'index.html').write_text(t)
print('built', len(t), 'bytes ->', URL)
