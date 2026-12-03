# Brooklyn Italians Soccer Club — redesign proposal

[![Brooklyn Italians social preview: a neon clubhouse sign buzzes on and relights "Forza Brooklyn" in several languages over a night match photo.](og/og-preview.gif)](og/og-video.mp4)

<sub>Social preview video, 1200×630 at 60 fps. Click for the full-quality mp4.</sub>

A single-file concept homepage for **brooklynitalians.org**, the Squarespace site of the Brooklyn Italians Soccer Club (founded 1949; U.S. Open Cup champions 1979 and 1991; official New York Red Bulls academy club).

**Live preview:** https://brooklyn-italians.vercel.app

## Concept

**The clubhouse sign, relit in every language.** The club began in 1949 as a social club for immigrant families, and the sign over the clubhouse door on 18th Avenue still reads *U.S. Open Champions 1979 & 1991 · Founded 1949*. The live site's own headline is a rallying cry in eight languages (Forza · We Are · Vamos · Πάμε · Вперёд · 加油 · يلا يا · Força — Brooklyn). So the hero is a neon social-club sign over the club's own night-match photo: **BROOKLYN** stays lit in red, and the word above it buzzes off and on in each language, with green and red tubes on either side taken from the crest's tricolor arcs. A gold plaque under it carries the line from the clubhouse door. There's a Pause control, and with reduced motion it stays on "Forza."

Further down, the **trophy case** turns the club's honors into an interactive set piece: a lit vitrine with five pieces (1949, 1979, 1991, 1997, 2011·13). The spotlights flick on one by one when it scrolls into view, and each piece opens its story with the score, taken from the history page and the "More than a Club" article.

**Carried over from the live brand:** the real crest (the club's own PNG, no tracing), navy `#13152C`, blue `#013370`, red `#CD212A` (all sampled from computed styles), the multilingual chant, the "We are Brooklyn" sign-off and the club's own photos.

## Audit summary (live site, December 2026)

1. **Four live pages are still named "Demo."** `/tryouts-demo`, `/scuola-calcio-development-program-demo`, `/columbus-cup-demo` and `/gala-demo` are titled "Tryouts Demo — …", "Gala Demo — …" in Google results and link previews. The "Coaches Wanted" card's title links to `/coaches-wanted-demo` while its image links to `/coachingpositions`. → Rename the slugs and titles, add redirects.
2. **A parent can't find when, where or how much.** Tryouts, Scuola Calcio and Contact pages are a photo plus a "Send us a message" form. There's no tryout date, age group, field address, fee, phone or email anywhere on the site. → Put dates, ages, locations and a reply contact on each program page and in the footer.
3. **The Donate page doesn't take donations.** It only says "THANK YOU FOR YOUR DONATION," with no form or payment link. The homepage still promotes a "Save the date 3.6.2026" gala nine months after it happened. → Connect a donation form; replace the gala card with the next date.
4. **Inner pages have no meta descriptions and no share image.** Only the homepage has a description; its og:image is the 500×500 crest over `http://`, with `twitter:card` set to `summary`. The Columbus Cup description still says "2022 Columbus Cup." → Unique descriptions and a 1200×630 image per page.
5. **News is messy.** Slugs like `/news/034hu1uejg4gfzh55zqbtdxhefa2bb`, one card titled with a raw URL (`/news/v413nbb5…`) and another with a filename ("Brooklyn Italians MLS Affiliate.png"), the author shown as "Alpha Webexpert", the same post under `/news/` and `/blogs/`, and an article whose og:latitude points to Manhattan.
6. **Accessibility.** The homepage hero slideshow has 25 photos whose alt text is the filename (`DSC06563.jpg`, `photo_2025-12-17_18-19-42.jpg`), loaded twice; the history page images have empty alt; there are two H1s (the chant and the footer "we are brooklyn"); 25 unlabeled slider dots.
7. **Small errors.** "England Revolution" for Antonio Superbia Jr. (New England Revolution); "Forca" missing its cedilla (Força); an empty cart link ("0") in the header with no store; no copyright or address in the footer.
8. **Rights and privacy (raise on a call, not in writing).** Notable-player headshots appear to be agency and press photos (one filename is a Getty-style ID). Some older news posts name youth players in full.

## What's in the redesign

- **Hero:** the neon sign (an H1 with a screen-reader label "Forza Brooklyn"), the clubhouse plaque, a lede in the club's voice, "Where's your player?" chips that open the matching pathway stage, and two proof cards.
- **Proof band:** 1949 · 2× Open Cup · NYRB academy club · USL Academy · FirstPoint.
- **More than a club:** the social-club origin, a quote from club director Ludo Masucci (from the club's own article) and a photo mosaic.
- **Pathway:** five accessible tabs (Scuola Calcio & Pre-Travel → Red Bulls Academy U7–U12 → Elite U13–U19 → USL Academy → College & pro), copy from the Programming page, each with a CTA that pre-fills the contact form.
- **College:** Brooklyn Italians × FirstPoint USA and the four benefits.
- **Programs:** Tryouts, Scuola Calcio, Columbus Cup, Coach with us, Annual Gala (linked to the existing pages until new ones exist).
- **Trophy case + names on the wall:** five honors with stories and scores, runners-up line, and twelve alumni as text plaques (no player headshots).
- **News** (the three latest posts), **Support** (donate / sponsor), **Contact** (short form with age group and topic chips; demo submit) and the clubhouse corner.
- **Mobile tab bar** (≤980px): crest · Path · Story · News · **Book a tryout** pill ("Tryout" under 430px), scroll-spy on Path, Story and News. It rises after the sign lights, stays visible through the footer, and the footer is padded so it's never covered.

## Spacing, type, accessibility & performance

- Spacing tokens 8/12/16/24/32/48/64px and fluid section padding `clamp(64px,9vw,112px)`; `--lh-body:1.65`, `--lh-tight:1.04`, `--track-label:.12em`; `text-wrap: balance` on headings, `pretty` on paragraphs.
- **Type:** **Big Shoulders Display** 800 (stand-in for the live site's Druk, a heavy condensed sports face) for headings and BROOKLYN; **Hanken Grotesk** 400–700 for body (stand-in for GT America); **Noto Serif** italic 600 for accents and the chant, because it covers Latin, Greek and Cyrillic in one face; Noto Serif SC and Noto Naskh Arabic, loaded with `text=` for only 加油 and يلا يا. The live site's Adobe Garamond Pro body is replaced for legibility. No Playfair, no hairline faces.
- **Color:** red text uses `#AE1B23` on paper; blue text `#0A3F86`; muted gray `#545666` passes 4.5:1 on both paper tones; translucent white on navy at ≥.72.
- **axe-core (WCAG 2.2 AA + best practice): 0 violations at 1440 and 390.** Skip link is the first Tab stop; landmarks throughout; the menu moves focus in and returns it on Escape; tabs use arrow/Home/End and switch `aria-orientation` to horizontal on phones; no targets under 24px; the neon cycle has a Pause button (WCAG 2.2.2) and is hidden from screen readers.
- **No layout shift:** the pathway panels and trophy readout reserve the height of their tallest state (measured on load, fonts ready and resize). Verified at 1440 and 390: switching never moves the next section.
- **Load sequence:** header slides down → eyebrow → the sign board springs in → the side tubes draw → BROOKLYN buzzes on → "Forza" flickers on → plaque, lede, chips → tab bar rises last. Gated on `load` + `document.fonts.ready` + 250ms with a 4s fallback; reduced motion shows the lit sign at once; without JS everything is visible.
- One `backdrop-filter` (sticky header), one rAF-throttled scroll handler using `getBoundingClientRect()` (header, scroll-spy, trophy-case trigger), no blend modes, only the font weights used. Photos use Squarespace's size variants (`?format=300w…2500w`) with `srcset`, lazy loading below the fold and a preloaded hero.
- Verified at 1440, 390 and 360px: no horizontal overflow, no console errors, tab bar visible at hero/mid-page/footer (with and without reduced motion) and hidden on desktop, exactly one selected tab-bar item in Pathway, Story and News and none elsewhere.

## Notes before launch

- **Photos are the club's own,** hotlinked from its Squarespace CDN. At launch, move them to the new host and confirm rights. `og/og-hero.jpg` is the night-match photo used in the social video.
- **Crest:** the club's own PNG (`BrooklynItalians_Primary.png`), cropped and resized. Swap in the master vector if one exists and regenerate the favicon and icons.
- **No invented claims.** Every fact, score, name and quote comes from the live homepage, Rich Winning Traditions, Programming and Pathway, College Pathway, and the "More than a Club" article. No prices, dates or ages were added where the site has none.
- **Confirm before launch:** the clubhouse address (18th Ave & 58th St, Borough Park appears only in the January 2026 article); Scuola Calcio ages; tryout dates and locations; the next gala date; whether the club is a registered nonprofit (the site never says); permission to show the alumni list; a public reply email.
- **Form:** demo submit handler. Connect it to the club inbox or Squarespace form endpoint.

## Files

- `index.html` — the page (inline CSS/JS; Google Fonts and the club's CDN are the only external requests)
- `img/crest-128.png`, `crest-256.png`, `crest-512.png`, `crest-256.webp`; `favicon.svg`, `apple-touch-icon.png`, `icon-192.png`, `icon-512.png`, `site.webmanifest`
- `og/og-video.html` — 1200×630 composition driven by a deterministic `render(t)`; `og/og-video.mp4` (8 s, 60 fps H.264); `og/og-image.jpg` (final frame); `og/og-preview.gif`
- `build/` — `template.html` + `build.py` (image srcsets, trophy SVGs, JSON-LD, deploy URL → `index.html`), `render.py`, `harness.py`, `shoot.py`, `tests.py`

## Social preview & metadata

Beats: the night photo pushes in → crest and wordmark → the sign board springs up and the green and red tubes draw → BROOKLYN buzzes on → the top word flickers through Forza, Vamos, Πάμε, 加油, يلا يا, Força and back to Forza → the gold plaque → a ticker of club facts scrolls at exactly 1px per frame → the mobile tab bar rises last.

- `og:url` and the canonical point at the deploy URL until launch, so Facebook and LinkedIn don't re-scrape the old site.
- Full Open Graph image + video tags, Twitter large card, `robots` with large previews, `geo` tags, icons and manifest.
- JSON-LD `@graph`: `WebSite`, `WebPage`, `ImageObject`, `VideoObject` (PT8S), `SportsClub` (founding date, awards, programs, socials). No FAQ markup because the page has no FAQ; no review markup.
- **At launch:** find-and-replace `https://brooklyn-italians.vercel.app` with `https://www.brooklynitalians.org` in `index.html` (or rebuild with `python3 build/build.py https://www.brooklynitalians.org`), then run the URL through the Facebook Sharing Debugger.
