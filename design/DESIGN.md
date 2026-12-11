# DESIGN.md: ePortfolio design & content spec

> **For AI assistants (Claude Code etc.):** This file is the source of truth for how this site looks, reads, and is structured. Read it before any change to layout, styling, content, images, or links. If a request conflicts with this file, point out the conflict and ask; don't guess. When a decision here changes, update this file in the same commit.
>
> **How to fill this in:** values already set are decided. `‹TBD›` marks an open decision. Replace it with a value, or with "AI's choice: <constraint>" to delegate.

---

## 1. Identity & purpose

| Field | Value |
|---|---|
| Owner | Kiefer Fallin |
| One-line purpose | Using Earth observation and data analysis to better understand large-scale ecosystem dynamics and their impacts on the climate. |
| Focus areas | Large-scale ecosystem dynamics · ecosystem–climate interactions · wetlands and forests · disturbance and land-use change. Carbon is an interest, not a specialty: don't present it as expertise. |
| Primary audience | 1) CDE ePortfolio assessors 2) internship/job recruiters (EO, carbon, ecology) 3) PhD supervisors |
| What a visitor should know in 60 s | Who I am, what I work on, my best projects, how to contact me |
| Programme | Copernicus Master in Digital Earth (EMJM): Univ. Salzburg Y1 → Université Bretagne Sud (GeoData Science / AI4EO) Y2 |
| Site URL | `https://kiefer-f.github.io` (repo `kiefer-f/kiefer-f.github.io`) |

**Every artifact must connect back to the one-line purpose.** If it doesn't, it needs a sentence explaining the connection, or it doesn't belong.

---

## 2. Style direction: the blend

The site combines two references, with my own spin. **Borrow the ideas, never the assets:** no copied logos, images, text, code, or commercial font files.

### Reference A: CDE ePortfolio by T. Simons, https://modiius.github.io/eportfolio/
Take the **structure**:
- One-scroll home page that tells the whole story: hero → about → selected work → experience → education → skills → footer.
- Hero = a full-width visual made from the owner's own geodata, behind a round portrait, name, and title.
- Coursework as **2-column media cards**: real EO imagery or short video on top, then title, a small course label, 2 short paragraphs, and "View project →".
- Unfinished work shown honestly with an **"In progress"** badge.
- Programme/university logos in the header area.

Leave behind: his lack of navigation (we add a section directory in the navbar); generic Bootstrap blue/grey styling; the 3D-terrain hero concept (it's his signature; see §2.3).

### Reference B: Chloris Geospatial, https://www.chloris.earth/
Take the **look and feel**:
- **Palette:** soft grey-green text on white and off-white, one deep color for dark sections, a single warm accent, a quiet secondary. Since 2026-12-01 we use forest greens + ochre instead of Chloris's petrol/coral (exact tokens in §3).
- **Type system:** large *light-weight* serif headlines; small, calm sans body; tiny **uppercase monospace "eyebrow" labels** above sections ("THE DATA", "DATA PRODUCTS").
- **Hairline grid frame:** thin 1 px rules framing the page and dividing sections, with small square markers where the lines cross.
- **Data-as-design motifs:** year-tick timelines ('00 ··· '25), stat readouts, map tiles as hero imagery.
- Generous whitespace; few elements per screen; buttons are small uppercase mono text.

Leave behind: marketing elements (logo strips, "book a demo", testimonials), dark full-screen hero animations that hide content, cookie banners.

### 2.3 My own spin
- **Hero visual: aerial photo → raster, on scroll** (owner's mockup `images/banner_animation_mockup.png`): the background is my own aerial photo of a braided glacial river through forest in Southeast Alaska (USFS, 2023), with faint generated contour lines. As the banner scrolls up (progress = scroll ÷ 65 % of the banner height), 22 px cells (16 px on phones) take over from right to left with a ragged edge: first each cell's average photo color, then a classified green ramp from a simple visible-band greenness index ((G − R)/(G + R)) with pale cells for gravel and water. The photo dims and the contours strengthen. A thin scroll indicator on the right (line + dot + arrow) tracks the progress. Nothing moves on its own; everything follows the scroll position. Meaning: nature observed, quantified, interpreted through EO.
- **Scroll through my path:** the Experience section is a newest-first sequence of chapters on a vertical year spine; scrolling down moves back in time. A pinned map glides to each chapter's place and a mini timeline marks its years, so every entry is seen without clicking. Photo chapters are layered collages.
- **Ecology-first tone:** imagery is landscapes and ecosystems seen from above, not tech-product gloss.
- **No stat readouts / counters** for now: the owner finds them too specific. Never invent stats.

---

## 3. Color tokens

All text must pass WCAG AA (≥ 4.5:1 on its background). Ratios below are against white unless noted.

| Token | Hex | Use | Contrast / notes |
|---|---|---|---|
| `$ink` | `#4A5246` | body text, headings (grey-green) | 8.0:1 ✓ |
| `$forest` | `#17301F` | dark sections, footer bg, primary buttons, link hover | 13.8:1; text on it: white / `$paper` |
| `$ochre` (accent) | `#D49A3A` | one CTA per screen, "In progress" badge, active states, timeline/map highlights, focus ring | ✗ as text on white. Use only as a **fill with `$forest` text** (5.7:1 ✓) or as non-text decoration |
| `$moss` | `#4F6B2E` | links, secondary accents, chart series | 6.0:1 ✓ (5.6 on `$paper`) |
| `$stone` | `#7A8074` | captions, meta labels **≥ 18 px only** | fails at small sizes |
| `$rule` | `#D3D9CC` | hairlines, card borders, grid frame | decorative |
| `$paper` | `#F3F6EC` | alternate section bg, panels (meta strip, reflection box): pale sage | — |
| `$canopy-bg` | `#1A2416` | hero background (deep olive) behind the generated landscape | white text ✓ |
| Hero classified ramp | `#163028` `#1E4432` `#2C5A3A` `#427442` `#649250` `#92B46E`, pale `#C4D4BA` | raster cells in the hero (in `site.js`) | decorative |
| `$leaf` | `#A9D063` | portrait halo: decoration on dark only | — |
| Skill tile 3 | `#2E5E55` | pine teal (water) | white text ✓ |
| White | `#FFFFFF` | page bg | — |

- Links: `$moss`, underlined; hover → `$forest`.
- Focus ring: 2 px `$ochre` outline + 2 px offset.
- Maps & charts: colour-blind-safe only (viridis/cividis for continuous; Okabe–Ito for categories). For a biomass-style green ramp, check it with a CVD simulator. Site-wide figure palette: ‹TBD›.
- Dark mode: none for now.

---

## 4. Typography

Chloris uses commercial fonts (Bureau Serif/Sans, Ribbi Typewriter). **Don't use those.** Use these free Google Fonts stand-ins:

| Role | Font | Weight / size | Style |
|---|---|---|---|
| Display & h1–h2 | **Source Serif 4** | **300**; h1 clamp(2.4rem, 5vw, 3.6rem); h2 2rem | letter-spacing −0.02em, line-height 1.1 |
| h3 / card titles | Source Serif 4 | 400, 1.4rem | |
| Body | **Alegreya Sans** | 400, 1.1rem; line-height 1.6 | colour `$ink`; humanist, field-guide feel |
| Eyebrow labels, buttons, tags, nav, meta, dates (`$font-label`, class `.mono`/`.eyebrow`/`.btn-mono`) | **Alegreya Sans SC** | 500, ~0.9–1.1rem | small caps (type case as written, no `text-transform`), letter-spacing 0.03em |
| Code | system monospace | 400, 0.9rem | |

Rules: max line length ~65 characters. Headlines are short (≤ 8 words) and can break onto 2 lines on purpose ("Three data layers, / one continuous record."). Bold only for inline labels. Italics for titles and species names. Inner pages start with an eyebrow label. Home sections use one large **section title** instead of eyebrow + headline: a small small-caps number with an ochre square ("■ 01") beside a big light serif word ("About"). No subtitle headlines under it.

---

## 5. Layout, grid & motifs

- **Content width:** 1200 px max; text columns ≤ 46rem.
- **Hairline frame:** 1 px `$rule` vertical lines at the content edges, and horizontal rules between home sections. Draw **6 × 6 px `$ink` square markers** where rules intersect (CSS pseudo-elements, decorative, `aria-hidden`).
- **Section pattern:** eyebrow label → serif headline → 1–2 sentence lead → content. Vertical padding 6–8 rem between home sections (whitespace over dividers).
- **Alternating backgrounds:** white / `$paper`; one `$forest` band max per page (the contact strip) plus the footer.
- **Section rail (replaces the navbar):** a fixed vertical rail on the left (`_includes/rail.html`, 13.5rem wide, white, hairline right border), always visible: name (serif) at top, then `01 About … 05 Contact` (mono uppercase) as square markers on a vertical hairline, with a ochre scroll-progress line filling down it; GitHub/LinkedIn icons at the bottom. The current section's marker turns ochre (scrollspy in `site.js`). Below 992 px it becomes a top bar with the name and a MENU button. Links are root-absolute (`/#about`) so they work from project pages too.
- ~~Navbar = section directory:~~ (superseded 2026-12-01) white, hairline bottom border; left: name (serif), then `01 About · 02 Projects · 03 Experience · 04 Skills · 05 Contact` (mono uppercase, small) linking to the home sections; right: GitHub/LinkedIn icons. Sticky. The current section is highlighted (ochre underline, scrollspy in `site.js`) and a 2 px ochre scroll-progress line runs along the navbar's bottom edge on the home page.
- **Footer:** `$forest` bg, white text. Funding block: EU logo (positive version) on a white panel + required funding text + partner-university links; CC BY line on the left.
- **Breakpoints:** check at 390 px and 1280 px. The 2-column grid collapses to 1 column below 768 px. On phones the hero stacks (portrait above name) under an even shade, uses the square crop `hero-tall.jpg`, and hides the scroll indicator.
- **Motion:** subtle only (fade-in on scroll ≤ 300 ms); respect `prefers-reduced-motion`. No auto-playing audio. The hero background changes only with the scroll position (no autoplay, so no pause control is needed).

---

## 6. Page specs

The site is **one scrolling page plus one page per project**. No separate About, Program, Projects-index, or Learning-log pages (removed 2026-11-30: they duplicated the home page).

### Home (`index.qmd`): one-scroll story (Reference A structure, Reference B styling)
Custom layout (`page-layout: custom`). Sections, in order, each opening with a section title (§4):
1. **Hero:** ≈ 62vh (max 560 px). Background per §2.3 over `$canopy-bg`, shaded on the left and bottom for legibility. Overlaid: round portrait (140 px, white ring + faint leaf halo), name (display serif, light), four highlight tags (small caps, each with a small `$ochre` square, never boxed): MSc Copernicus Master in Digital Earth (AI for Earth Observation) · Erasmus Mundus scholar, fully funded · 2 years as an environmental scientist · B.A. University of Virginia, with Distinction (owner decision 2026-12-11: specific, checkable facts over track names). No purpose sentence (About covers it). Buttons: "See my work →" (accent), "Contact" (solid dark fill so they read over the image). Scroll indicator on the right (hidden on phones). No logos, no credit line.
2. **01 About** (`#about`): the owner's own three-paragraph statement (`.about-text`: first paragraph as a larger `$forest` lead, then body size): the program and purpose; the path from field work through regulatory science to geospatial analysis (a bottom-up perspective); where I'm going. No client names, no counters, no keyword pills.
3. **02 Projects** (`#projects`): one-line lead, then the master's projects as 2-column media cards (§7), newest first; below them a second group, **"Before the master's"** (`### … {.cards-heading}` + `.cards-lead`), listing pages with `period: earlier` in their front matter (two Quarto listings, `project-cards` and `earlier-cards`, split with `exclude`/`include` on `period`).
4. **03 Experience** (`#experience`): scroll chapters + pinned map (§7), newest first: Vannes (planned) → Salzburg (now) → ERG → USFS → UVA research → BLM → UVA. Each chapter: dates · role · organization · one or two sentences (no client names). Field jobs get photo collages; the research, Salzburg, and Vannes chapters are short text chapters (their substance lives in Projects). ERG is based in Golden, CO; Hawaii appears as a secondary "project travel" place.
5. **04 Skills** (`#skills`): five colored tiles (§7): Remote sensing · Geospatial · Programming and data · Modeling and statistics · Field methods. No bars, percentages, or chips.
6. **05 Contact** (`#contact`, the `$forest` band): two columns: left, a one-line invitation, LinkedIn / GitHub buttons and "CV available on request." (no CV download); right, the contact form (name, email, message, "Send message →"). No email address shown.
7. Footer (§5, §9).

### Project page (`projects/<slug>/index.qmd`): fixed structure
1. Eyebrow = course label · Title (serif) · description lead
2. Hero figure/video, full content width
3. **Meta strip** (`$paper` panel, mono labels): CONTEXT · TEAM · MY ROLE · TOOLS / DATA · STATUS
4. Question → What I did → Result
5. **Reflection** (`$paper` panel with a `$ochre` 3 px left rule): What I learned · What didn't work + what I'd do instead · Next (short / long term)
6. References
7. "← ALL PROJECTS" (→ `index.qmd#projects`) and prev/next project links

### Program information
No separate page. Partner universities, the funding statement, logos, and the EU disclaimer are in the footer on every page; the CDE path is in the Experience timeline.

### Later: ‹TBD: Thesis, Internship, Talks/Posters›

## 7. Components

| Component | Spec |
|---|---|
| **Eyebrow label** `.eyebrow` | Alegreya Sans SC 500, 1rem, small caps, 0.03em tracking, `$ink`, margin-bottom 0.75rem |
| **Media card** (custom listing template `projects/_card.ejs`) | White bg, 1 px `$rule` border, 2 px radius (squarish, like Chloris). Top: 16:10 media (image, or muted looping `video:` if set). Body: mono course label (`course:` field) → serif title → description (≤ 45 words) → "VIEW PROJECT →" mono link. Hover: border → `$ink`, no heavy shadow |
| **Skill tags** `.card-skills` | Front matter `skills:` (3–5 short skill names, e.g. `["R", "PCA"]`) → a row of small bordered tags (body font 0.85rem, `$ink`, 1 px `$rule`, white) at the bottom of the card body, just above "View project →", so they line up across a row. Cards only, not on project pages |
| **Status badge** | `status: in-progress` → small `$ochre`-fill pill with `$forest` text "IN PROGRESS", top-left over the media. `complete` → no badge |
| **Buttons** | Primary: `$forest` fill, white mono uppercase text, 2 px radius. Accent (max one per screen): `$ochre` fill, `$forest` text. Text button: mono uppercase + "→" |
| **Section title** (home `h2` inside `.home-section` / `.contact-strip`) | `## [01]{.sec-num}About {#about-title}`. Serif 300, clamp(2.6rem, 5.5vw, 4.25rem); `.sec-num` = mono 0.85rem with an 8 px `$ochre` square. Style targets the `h2` (Pandoc moves heading classes onto the wrapping `<section>`, so never put a class on these headings) |
| **Experience chapters** `.xp` > `.xp-chapters` > `li.xp-ch#xp-<slug>` (`.compact` = no photos) | Two columns on ≥ 992 px: chapters (left, 7fr) and `.xp-sticky` (right, 5fr, `position: sticky`). Each chapter: `data-lane`, `data-start`/`data-end` (`YYYY-MM`), `data-places='[[lon, lat, "Label"], …]'` (first = primary), `data-view='[W, S, E, N]'` (the map's zoom box). Inside: `.xp-when` (mono dates), `.xp-body` with an optional `.xp-collage`, and a frosted `.xp-card` (white 86 % + backdrop blur, 3 px `$ochre` left rule) that overlaps the collage. The chapter crossing the viewport middle gets `.is-active` (ochre spine marker; inactive chapters fade to ~50–60 %). Chapters have `scroll-margin-top: 30vh` so `/#xp-erg` deep links land them in the active band |
| **Photo collage** `.xp-collage` (`.n2`, `.n3` for fewer photos) > `button.tl-photo.c1…c5.is-l|is-p[data-depth][data-full][data-caption]` | White-bordered prints at slight angles (`--r`), absolutely placed by slot `c1…c5`, overlapping. `data-depth` sets scroll drift (parallax via `--py`, set in `site.js`). Hover straightens and lifts a print; click opens the `<dialog>` viewer (1400 px image + caption). Thumbnails `assets/img/exp/<name>-sm.jpg`; every photo needs alt text + caption. Built by `tools/experience_photos.py` (re-encoding strips EXIF/GPS) |
| **Pinned map** `.xp-map` (+ `.xp-now`, `.xp-mini`) | Natural Earth 50 m base map (`assets/img/experience-map.svg`, public domain; equirectangular, x scaled by cos 50°; 168°W–24°E, 17–74°N; `tools/make_map.py`), inlined by JS so it stays crisp when zoomed. The projection constants on the `<svg>` must match the script. On activation the viewBox animates (900 ms) to the chapter's `data-view`; markers stay a fixed screen size; a faint `$moss` dashed route joins all places chronologically and the leg into the current place draws in `$ochre`, with dotted spurs to secondary places. Labels flip left near the right edge. Clicking a marker scrolls to its chapter. `.xp-now` = current dates · place; `.xp-mini` = small 3-lane timeline with the active span in `$ochre`. On < 992 px the map pins as a 16:7 strip under the top bar |
| **Skill tiles** `.skill-grid` > `.skill-tile.t1`…`.t5` | 6-column grid (tiles 1–3 span 2, tiles 4–5 span 3; 2 columns < 992 px, 1 < 768 px). Each tile: light tint background + 4 px top rule in its color, mono number, serif title, plain list. Colors: t1 `$forest`, t2 `$moss`, t3 pine teal `#2E5E55`, t4 `$ink`, t5 `$ochre` (forest text). Hover: fills with its color (white text; forest on ochre), lifts 6 px with a soft shadow; no lift with reduced motion |
| **Meta strip** `.meta-strip` | `$paper` bg, small-caps labels, Alegreya Sans values |
| **Reflection box** `.reflection` | `$paper` bg, 3 px `$ochre` left rule, serif h3 subheads |
| **Grid markers** `.frame` | 6 px `$ink` squares at rule intersections, `aria-hidden="true"` |
| **Page eyebrow** (`_partials/title-block.html`) | Front-matter `course:` (projects) or `eyebrow:` (other pages) renders as a mono label above the page title |
| **Home section frame** `.home-section` > `.wrap` | Hairline-framed section with corner markers; `.alt` = `$paper` bg. `.contact-strip` = the one `$forest` band |
| **Button classes** `.btn-mono` (+ `.btn-accent`, `.btn-ghost`), `.text-link` | Implement the Buttons row |

**Project front-matter fields** (template must include them):
`title, description, date, course, categories, image, image-alt, video (optional), status (in-progress | complete), featured, draft`

New components: define them in `styles.scss` and add a row here.

---

## 8. Images & media

**Style:** top-down EO imagery and maps of landscapes and ecosystems: true-colour or false-colour composites, index maps (NDVI, NBR), change maps. Prefer muted, natural tones that sit well with the palette; avoid neon colour ramps unless the data needs them. Field photos of ecosystems are welcome (own photos only).

**Rules:**
- Every image has alt text (`fig-alt` / `image-alt`) that describes the content. Captions say what to notice.
- Card media: 16:10, 1200×750 source, WebP or PNG ≤ 300 KB. Card videos: MP4/WebM ≤ 4 MB, ≤ 10 s loop, muted, with a poster image.
- Hero: 2400 px wide WebP ≤ 600 KB (or a ≤ 6 MB video with a poster and pause control).
- **Attribution is required for EO data**, e.g. "Contains modified Copernicus Sentinel data [year]", "Landsat imagery courtesy of USGS". Put it in the caption.
- Nothing from Chloris or other students' sites. No client data from ERG (§12).

| File | Used on | Alt text | Source / licence | Status |
|---|---|---|---|---|
| `assets/img/hero-wide.jpg` (2000 px, ~2:1), `hero-tall.jpg` (1000 px, ~1:1) | Home hero background (drawn into `canvas.hero-canopy`) | decorative (`aria-hidden`) | own photo `images/plane_view_alaska_usfs.JPG`, cropped (no wing/strut/frame), graded toward the palette, EXIF/GPS stripped by `tools/hero_image.py` | done |
| `assets/img/profile.jpg` | Home hero, social preview | "Portrait of Kiefer Fallin" | own photo (square crop of `images/headshot1.jpg`, 640 px) | done |
| `assets/img/favicon.svg` | all | — | own | done (`$forest`/`$paper`/`$ochre`) |
| `assets/img/placeholder.png` | card thumbnails until real media exist | — | own | placeholder |
| `projects/<slug>/thumbnail.*` | cards | per project | own | placeholder (copies of `placeholder.png`) |
| `assets/img/exp/*.jpg`, `*-sm.jpg` | Experience entries + photo viewer | per photo, in `index.qmd` | own photos (originals in `images/`, git-ignored) | done: UVA 2, BLM 3, USFS 4, ERG 5; none yet for the lab, Salzburg, Vannes |
| `assets/img/experience-map.svg` | Experience map | (decorative; the `<svg>` has an aria-label) | Natural Earth, public domain (credited under the map) | done |

---

## 9. Logos (required; do not alter)

| File | What | Source | Rules |
|---|---|---|---|
| `assets/logos/eu-cofunded.jpg` | "Co-funded by the European Union" (EN, positive) | `logos/EN Co-funded by the EU_POS.jpg`, resized proportionally to 1000 px | Official file only; no recoloring, cropping, or stretching; keep clear space. Sits on a white panel in the `$forest` footer |
| `assets/logos/cde.png` | CDE program logo | Moodle | **Missing**: add it, then show it in the footer next to the EU logo |
| `assets/logos/plus.png`, `ubs.png` | University logos (PLUS SafeZone version; UBS PNG, 218 px) | `logos/` originals, resized proportionally | Used on the Program page. UBS EPS original kept in `logos/` for a higher-res export later |

**Required text** (footer, every page):
> Co-funded by the European Union. Erasmus Mundus Joint Master (EMJM) "Copernicus Master in Digital Earth": www.master-cde.eu

---

## 10. Links

| Label | URL | Where |
|---|---|---|
| GitHub | `https://github.com/kiefer-f` | navbar, contact strip |
| LinkedIn | `https://www.linkedin.com/in/kieferfallin` | navbar, contact strip |
| iNaturalist | `https://www.inaturalist.org/people/5429515` (free-time citizen science) | rail icon only (iNaturalist's bird-and-leaf mark, one color: `assets/img/inaturalist-mark.png` used as a CSS mask so it takes the link color, `.icon-inat`); not in the contact strip |
| Contact form | **Web3Forms** (`https://api.web3forms.com/submit`, public access key) delivering to the site's contact address, a Proton address, never the personal one. Fields: name, email, message; honeypot `botcheck`. `site.js` sends it with `fetch` and shows the result inline (thank-you or error note, button shows "Sending…"); without JS, Web3Forms redirects back to `/?sent=1#contact` | contact strip (left: LinkedIn, GitHub, "CV available on request.") |
| CV | **Not published.** CVs are tailored per role and sent on request (contact strip line). `tools/web_cv.py` can still make a web copy without the phone number if that ever changes | contact strip: "CV available on request." |
| CDE program | https://www.master-cde.eu | program, footer |
| Univ. Salzburg | https://www.plus.ac.at/geoinformatik/?lang=en | program, footer |
| Université Bretagne Sud | https://www.univ-ubs.fr/en/ | program, footer |
| Palacký Univ. Olomouc | https://www.geoinformatics.upol.cz/en/ | program, footer |
| ‹ORCID / Scholar / other› | ‹TBD› | |

Rules: internal links are relative paths to `.qmd` files. External links get an icon. No dead links. Check all of them before each submission.

---

## 11. Voice & writing

- **Action-forward and technically specific.** Lead with verbs and concrete methods/data ("Trained a random forest on 12 terrain derivatives…"), not exposition ("This project was about…").
- Headlines are short and declarative, Chloris-style ("Wetlands, mapped from terrain."). Body is plain and precise.
- First person; past tense for finished work, present tense for current focus.
- Paragraphs ≤ 4 sentences. Card descriptions ≤ 45 words.
- Reflections are honest and specific: a real limitation and a concrete alternative. No "I learned a lot."
- Spelling: **US English**, consistent site-wide ("program", "modeling", "color"). Official names keep their own spelling (e.g. the course "Spatial Thinking and Modelling").
- Avoid: buzzword stacks, "passionate about", unexplained acronyms (spell out on first use per page), decorative keyword chips.
- **Stay broad on the home page.** No client names, no hyper-specific counts ("60+ stream sites…"). Specifics belong in the CV and in individual project pages.

---

## 12. Content rules (CDE regulations)

- Cite all data, papers, images, and others' text. Only quote excerpts from others' text.
- No exam content, and no solutions to assignments that may be reused.
- Credit teammates; name them only with their consent.
- **AI assistance:** vibe-coded personal projects are left off the site (owner decision 2026-12-02). Course projects follow the course's own AI-use rules and keep their AI log.
- ERG/professional work: methods and my role only. No client data, internal maps, or unpublished results unless public or approved.
  - **Levels** (agreed 2026-12-01): **1** = role, the published method, public data sources, no figures/numbers/findings (default; a schematic drawn from random noise is OK as an image). **2** = short case study with a redrawn diagram + general lessons, only with ERG's written OK. **3** = real outputs, only if the client publishes the final report (then link to it).
  - Every client-work page opens with a `.scope-note`: *"Client work. The data, maps, and findings belong to the client and ERG, so this page covers my role and the methods only."* A disclaimer is not permission: check with ERG before setting `draft: false`.
  - Source documents (memos, decks) stay in git-ignored files (`projects/**/*.docx|pptx`, `projects/_src/`) and are never rendered.
- Others' photos or figures on my posters (e.g. a cited species photo) are left out of the web export (`tools/export_slide.ps1 -Hide`).
- Research built on someone else's unpublished data (e.g. a PhD student's sensor network): credit them, and get their OK before the page goes public.
- Reflect respectfully on courses and institutions; criticism must be constructive.
- Funding statement + logos on every page; partner universities referenced.

---

## 13. Tech stack & guardrails

- **Framework:** Quarto website (`_quarto.yml`) → `_site/` → GitHub Actions → `gh-pages` branch.
- **Styling:** tokens in `styles.scss` (`scss:defaults`), rules in `scss:rules`. No inline styles in `.qmd` except one-off image widths. The custom home layout uses Pandoc divs plus two raw-HTML blocks only: the hero and the Experience chapters + map. The section rail is `_includes/rail.html` (included on every page). Quarto sets `#quarto-content > * { padding-top: 14px }` and places included HTML inside `#quarto-content`, so home section padding is restated as `.home #quarto-content > …` and the rail's as `body #quarto-content > .rail`.
- **Listings:** project cards use the custom EJS template `projects/_card.ejs` (supports `course`, `status`, `video`). Front matter `hide-date: true` hides the date line on a project page (`_partials/title-block.html`); `period: earlier` moves the card to "Before the master's".
- **JavaScript:** vanilla only (`assets/js/site.js`): Experience chapters (activation, map flight, route, mini timeline, photo drift), photo viewer, section rail (menu, scrollspy, progress), and the hero background (aerial photo → raster, follows scroll). Scroll is never hijacked or snapped; everything reacts to normal scrolling. With `prefers-reduced-motion`, the map jumps instead of gliding and photos don't drift. No frameworks, no three.js, no analytics or trackers.
- **Fonts:** Source Serif 4, Alegreya Sans, Alegreya Sans SC via Google Fonts with `display=swap`. Nothing else.
- **Code pages:** `execute: freeze: auto`. Render locally and commit `_freeze/`.
- **Drafts:** `draft: true` pages are never published (`draft-mode: gone`). To check drafts locally: `quarto preview`, or `quarto render --profile drafts` (`_quarto-drafts.yml`) followed by a normal `quarto render`; never deploy a drafts build. Don't change draft status unless asked.
- **Render scope:** only `**/*.qmd` is rendered, so `design/`, `README.md` and the raw source folders (`resume/`, `assignment_instructions/`, `images/`, `logos/`, all git-ignored) never reach the site.
- **New projects:** always start from `projects/_template.qmd`.
- **Verify every change:** `quarto render` with no warnings; check at 390 px and 1280 px.
- **Don't invent facts** about me (dates, degrees, results, stats, teammates). Leave a visible `TODO:`.

---

## 14. Accessibility checklist

- [ ] Alt text on every image, logo, and video poster
- [ ] Text contrast ≥ 4.5:1 (no `$ochre` or small `$stone` text on white)
- [ ] Visible keyboard focus (ochre ring); timeline and slider usable by keyboard
- [ ] `prefers-reduced-motion` disables fades and glides; the hero only changes with scroll position (nothing autoplays)
- [ ] Heading levels in order (one h1 per page)
- [ ] Link text describes the destination
- [ ] Maps/charts readable without colour alone; hero text legible over imagery (gradient overlay)

---

## 15. Assessment mapping (CDE rubric → where it's handled)

| Rubric criterion | Handled by |
|---|---|
| Selection of artifacts | §1 purpose test; selected work on home |
| Descriptive text | Course label on cards + meta strip on every project |
| Reflective commentary | Reflection box (growth · critique + alternative · short/long-term goals) |
| Citations | References section; EO data attribution in captions (§8) |
| Navigation | Always-visible vertical section rail (top bar + menu on phones) with scrollspy, project cards → project pages → "← All projects" back to `#projects`, footer, 404 page, no dead links |
| Usability & accessibility | §3–5, §14 |
| Writing conventions | §11; spell-check before submit |
| Multimedia (optional) | Scroll-driven hero (own aerial photo → raster), card videos, interactive scroll map, photo collages; alt text throughout |

---

## 16. Decision log

| Date | Decision | Why |
|---|---|---|
| 2026-11-30 | Quarto + GitHub Pages | renders R/Python directly; free; version-controlled |
| 2026-11-30 | Structure after the T. Simons CDE ePortfolio; look after Chloris Geospatial | one-scroll story with media cards + calm, data-forward forest-carbon aesthetic that matches my focus |
| 2026-11-30 | Palette ink/petrol/coral/olive/paper; Source Serif 4 (300) + Inter + IBM Plex Mono | free stand-ins for Chloris's commercial fonts; all text colours AA |
| 2026-11-30 | Hero = my own EO change visual with a year-tick scrubber (not 3D terrain) | distinct from classmates; shows disturbance focus |
| 2026-11-30 | US spelling; nav label and page "Program" (`program.qmd`) | owner preference |
| 2026-11-30 | Logos in the footer (EU) and on the Program page (PLUS, UBS), not in the hero | keeps the hero clean; regulations only require the reference |
| 2026-11-30 | Path timeline shows all entries (no expand/collapse) | simpler, accessible without JS |
| 2026-11-30 | Site lives in `webpage_development/`; the earlier scaffold in `../eportfolio/eportfolio/` is superseded | assets and spec live here |
| 2026-11-30 | One-page site: hero · about · projects · experience · skills · contact; removed About, Program, Projects index, Learning log | owner feedback: Home/About redundant; Reference A is one scroll |
| 2026-11-30 | New purpose line (ecosystem dynamics and climate); carbon no longer presented as a specialty | owner is not a carbon specialist |
| 2026-11-30 | No client names, counters, or keyword pills on the site | owner: too specific / clunky; the CV carries specifics |
| 2026-11-30 | Experience as an interactive lane timeline | the year-column layout put ERG under UVA, which misread the order |
| 2026-11-30 | Skills as "five layers" rows + isometric layer stack; SNAP added | owner wanted a more visual skills section without boxes |
| 2026-12-01 | Navbar replaced by an always-visible vertical section rail | owner: the bar hid on scroll; the page scrolls vertically, so the directory should too |
| 2026-12-01 | Section titles: big number + word, no subtitle headlines | owner: eyebrow + headline was redundant |
| 2026-12-01 | Experience map linked to the timeline (static Natural Earth SVG, no tiles) + photos per experience | owner request; no third-party tiles or trackers, fits the hairline style |
| 2026-12-01 | Skills as five colored tiles with hover lift (replaces layer stack) | owner: layers were over-engineered |
| 2026-12-01 | Experience as newest-first scroll chapters with a pinned, zooming map and photo collages (replaces the click-to-select lane chart) | owner: visitors shouldn't have to hover/click to see each entry; wanted more flair in the photos |
| 2026-12-01 | Research, Salzburg, Vannes as short text chapters | owner: they're project-oriented and will be covered in Projects |
| 2026-12-01 | Palette moves to forest greens + ochre (`$forest`, `$moss`, `$ochre`; ink/rule/paper tinted green), replacing petrol/coral/olive | owner: cleaner, green, ecology look |
| 2026-12-01 | Hero = dark night-forest band with a simulated pixel canopy (replaces the planned EO change scrubber for now); name + four tags + 3 buttons; no purpose line | owner: signal "digital Earth forests" instantly; About already explains. Dark hero chosen by owner over Reference B's guidance; content stays on top and the animation can be paused |
| 2026-12-01 | CV download (hero + contact) from a web copy with the phone number removed | owner added the CV; privacy rule (§10) |
| 2026-12-01 | Removed the big translucent year numerals from Experience | owner: years already shown elsewhere |
| 2026-12-01 | Labels/buttons/nav: IBM Plex Mono uppercase → Alegreya Sans SC small caps; body Inter → Alegreya Sans | owner: mono caps + Inter looked like a default AI website; chose "field guide" from a 3-way specimen |
| 2026-12-01 | Hero shortened (≈ 62vh, max 560 px), stronger shade behind text, solid ghost buttons; credit line removed (pause button kept) | owner: banner too big, tags/buttons hard to read, extra text unnecessary |
| 2026-12-01 | Hero backdrop: pixel canopy → "observed landscape" (organic overhead terrain → raster cells → classified grid) | owner brief: nature observed, quantified, interpreted through EO; abstract, not corporate-sustainability stock imagery |
| 2026-12-01 | Hero background: own Alaska aerial photo that turns into raster cells and a classified green grid as you scroll (replaces the generated landscape); content unchanged; pause button removed | owner mockup; real fieldwork imagery; scroll-driven, so nothing autoplays |
| 2026-12-01 | About = owner's three-paragraph statement (replaces the two-sentence version) | owner wrote it |
| 2026-12-01 | Projects split into master's projects + "Before the master's" (ERG wetland study, flying-squirrel habitat poster, Arctic urban-heat poster); drafts until ERG and M. Shaban approve | owner has little CDE work yet; pre-CDE work shows the path. ERG page at confidentiality level 1 by owner's choice |
| 2026-12-01 | Dropped the Richmond iNaturalist map; dropped the Landsat LST map from the Arctic page | owner: weak map; LST values (−15 to −4 °C in mid-September) look wrong |
| 2026-12-01 | Arctic page reframed: research-assistant support for M. Shaban (pipelines, figures, stats) → own Landsat LST test (corrected map, 20 July 2023: works in summer, no Landsat coverage in polar night) → class poster as a separate side project. ERG page no longer names a "Hawaii state agency"; next steps mention EO foundation models (AlphaEarth Foundations) | owner: the poster was a one-off class exercise, not the research; client kept unnamed |
| 2026-12-01 | Two more ERG pages at level 1, extra discreet (client unnamed and untraceable): stream network → assessment units pilot (R) and parcel cleaning + land-use QC (ArcPy). Neutral slugs (`stream-assessment-units`, `parcel-land-use`); thumbnails drawn from random numbers; client repos git-ignored. "Before the master's" lead rewritten by owner | owner request; disclosure restrictions |
| 2026-12-01 | Added "Ground truth for a forest-wide vegetation map" (USFS field surveys behind the Tongass Existing Vegetation map; public USFS product, facts from its Hub/report metadata; own photos) | owner: the ground-validation perspective on EO mapping is distinctive |
| 2026-12-01 | Build filter `_filters/strip-comments.lua` strips all HTML comments from output | source comments hold private notes; Pandoc was passing them into the published HTML |
| 2026-12-02 | Card groups chosen by front matter `period` (`masters`, `earlier`). A "Side projects" group with an AI-assisted tag was tried for a vibe-coded Earth Engine app, then removed: vibe-coded projects stay off the site | owner decision |
| 2026-12-02 | iNaturalist profile linked in the rail and contact strip | owner: citizen science in free time |
| 2026-12-01 | Pre-master's pages hide their date (`hide-date: true`); `date` only orders the cards | owner: exact dates don't matter, and the precise ones would be guesses |
| 2026-12-02 | Project cards show skill tags (`skills:` front matter), an exception to "no keyword pills" for cards only | owner request: show the skills each project used |
| 2026-12-02 | iNaturalist: rail icon is now iNaturalist's own bird-and-leaf mark in one color (from iNaturalist's public GitHub repo, `app/assets/images/bird.png`); removed from the contact strip | owner request |
| 2026-12-02 | More space between a project's title and its summary, and below the scope note | owner: too tight on narrower windows. Quarto's own `.description { margin-top: 0 }` needed a matching selector |
| 2026-12-02 | Project pages rewritten by the owner (Tongass, Utqiagvik, flying squirrel, parcels): Context–Status boxes and reflection boxes removed on those pages | owner text |
| 2026-12-02 | Experience map: the ochre route leg is drawn in the direction of travel (from the chapter just left to the new one, several hops if chapters were skipped), drawn over its measured length (`getTotalLength()`, one dash = the path, Web Animations) so every leg fills completely, never part of it or two pieces with a gap. `site.js` is loaded as `site.js?v=N`: bump N after editing it so browsers drop the cached copy | owner: the fill only showed when scrolling up; scrolling down it drew from an off-screen older place |
| 2026-12-02 | CV download removed (hero + contact) and the PDF deleted from `assets/`; contact strip says "CV available on request." | owner: a CV is tailored to each role, not posted for anyone; the generic CV also named clients the project pages keep anonymous |
| 2026-12-02 | In-progress projects hidden from the home page (`exclude: status: in-progress` on both listings); the master's group shows its "being written up" note until a project is complete | owner: take them away for now |
| 2026-12-02 | Email button replaced by a contact form (FormSubmit → Proton contact address); the personal address is removed from the site sources | owner: keep the personal email from being scraped; contact through a form |
| 2026-12-02 | Pre-launch security audit: no third-party scripts (`html-math-method: plain` drops MathJax + polyfill CDNs); `email-obfuscation` removed (no address on the site); client code moved to `projects/_src/client-code/` so `.gitignore` names no client; contact-form script moved out of the hero block. Checked: no GPS/EXIF in any published image, no HTML comments, emails or client names in the build, drafts absent from search, sitemap and listings | before going live |
| 2026-12-02 | Contact form moved from FormSubmit to Web3Forms, sent in the background with an inline result | owner: FormSubmit's slow pages and CAPTCHA step would make visitors give up |
| ‹date› | ‹decision› | ‹why› |
