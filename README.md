# ePortfolio: Kiefer Fallin

Quarto website for the Copernicus Master in Digital Earth ePortfolio, deployed to GitHub Pages at <https://kiefer-f.github.io>.

**Design and content rules live in [`design/DESIGN.md`](design/DESIGN.md).** Read it before changing layout, styling, or content.

```
_quarto.yml                 site config: navbar, EU funding footer, theme
styles.scss                 design tokens + all component styles
_partials/title-block.html  adds the mono eyebrow (course: / eyebrow: field) above page titles
_includes/rail.html         the vertical section rail (on every page)
index.qmd                   the whole site: hero → 01 about → 02 projects → 03 experience (timeline) → 04 skills → 05 contact
404.qmd                     not-found page
projects/
  _card.ejs                 media-card listing template (course, status badge, optional video)
  _template.qmd             copy this for every new project (never published)
  <slug>/index.qmd          one page per project
assets/                     img/ (profile, favicon, placeholder, experience-map.svg, exp/ photos) · logos/ · js/site.js
tools/                      make_map.py (base map) · experience_photos.py (web-size photos, strips GPS) · web_cv.py (CV without phone number; not used on the site now) · hero_image.py (hero background crops) · export_slide.ps1 (poster/map slide → PNG, PowerPoint) · project_images.py (project figures + card thumbnails)
.github/workflows/publish.yml   auto-deploy on every push to main

design/                     DESIGN.md (not rendered)
resume/ assignment_instructions/ images/ logos/   raw source material: git-ignored, never published
```

## Preview

```bash
quarto preview
```

Drafts (`draft: true`) appear in the preview with a banner. They are **not** published, and are left out of listings on the live site.

## One-time publishing setup

1. Create a **public** GitHub repo named exactly `kiefer-f.github.io`.
2. From this folder:
   ```bash
   git init && git add . && git commit -m "Initial ePortfolio"
   git branch -M main
   git remote add origin https://github.com/kiefer-f/kiefer-f.github.io.git
   git push -u origin main
   quarto publish gh-pages        # run once: creates the gh-pages branch
   ```
3. On GitHub: **Settings → Pages → Deploy from a branch → `gh-pages` / `(root)`**.

After that, every push to `main` re-renders and publishes (see the Actions tab).

## Adding a project

1. `mkdir projects/my-project` and copy `projects/_template.qmd` into it as `index.qmd`.
2. Put the thumbnail (16:10, 1200×750, ≤ 300 KB) and figures in the same folder.
3. Fill it in. When it's ready, set `draft: false` and it appears in 02 · Projects on the home page.

## Adding experience photos

1. Put the original in `images/` (any JPG/HEIC; git-ignored).
2. Run `python tools/experience_photos.py images assets/img/exp contact-sheet.jpg` (needs `pip install pillow pillow-heif`).
3. Add a `<button class="tl-photo cN is-l|is-p" data-depth=… data-full=… data-caption=…>` to that chapter's `.xp-collage` in `index.qmd`, with alt text and a caption (slots `c1`–`c5`; see DESIGN.md §7).

## CV

The site has no CV download on purpose: CVs are tailored to each role and sent on request (the Contact strip says "CV available on request"). If you ever want a public copy again, make a web copy without the phone number:

```
python tools/web_cv.py resume/Kiefer_Fallin_CV.pdf assets/cv/Kiefer-Fallin-CV.pdf
```

(needs `pip install pymupdf`), check it for client names first, then link it from `index.qmd`.

## Posters and maps from PowerPoint

Source decks live in `projects/` and their slide exports in `projects/_src/`; both are git-ignored. Export with PowerPoint (Windows), then build the web images:

```
powershell -File tools/export_slide.ps1 -File "projects/QM Poster.pptx" -Slide 1 -Out projects/_src/uhi-poster -NoPdf
python tools/project_images.py
```

`-Hide "<shape name>"` leaves out shapes you may not publish, such as someone else's photo; the full commands are in the header of `tools/project_images.py`. PowerPoint's own PDF export shrinks the images, so pages link the full-size JPG instead.

## Pages with R or Python code

`freeze: auto` means code runs **on your machine only**. Run `quarto render` locally, then commit `_freeze/`. GitHub Actions reuses those results.

## Before submitting: rubric self-check

- [ ] Every artifact fits the purpose (EO and data analysis for ecosystem dynamics and climate)
- [ ] Every artifact has title, author/team, date, and why it matters (meta strip)
- [ ] Every reflection covers growth, a critique with a practical alternative, and short- and long-term goals
- [ ] All data, papers, images, and others' text are cited; no exam content or reusable solutions
- [ ] Teammates credited, and named only with their OK
- [ ] Every image has alt text
- [ ] No broken links
- [ ] Spell-checked (US English)
- [ ] EU funding statement, logos, partner universities, and EU disclaimer in the footer
