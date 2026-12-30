# Pepe Zamudio

Source for [pepezamudio.com](https://pepezamudio.com), a personal site for research, software, and writing. Built with [Astro](https://astro.build/) and deployed through GitHub Pages.

## Run locally

```sh
npm ci
npm run dev
```

Run `PAGES_BASE_PATH=/ npm run build:pages` to build the static site as it appears on GitHub Pages.

## Edit content

- English blog posts are Markdown files in `src/content/posts/`. Spanish versions with matching filenames are in `src/content/posts-es/`.
- Publications, projects, contributions, and impact records are in `src/lib/data.js`. For each visible project, pair `problem` and `problemEs` with `what` and `whatEs` to explain the question and how the tool addresses it. Put study results beside the corresponding papers in `PublicationRow.astro`. Pair new reports with Spanish copy in `src/lib/es-data.js`. Publication types and source notes have complete Spanish labels in `PublicationRow.astro`. The build flags missing translations for these records.
- In `TeachingService.astro`, reuse the bilingual role labels for all committee appointments. List separate roles at the same venue in the same record. The ICSE 2027 tutorial is scheduled. FSE 2026 has already taken place.
- Enter bilingual news in `src/lib/news.js` using ISO dates. The homepage shows the three newest items and keeps the rest in the expandable news archive.
- About, Papers, Projects, Impact, Talks and Blog share `src/components/PageIntro.astro`. Pair each section ID with its localized heading in the section menu. For an introduction, pass one paragraph under the title. Papers keeps the old `#areas` link on that paragraph and lists all papers by track. The method tags stay in the data.
- The homepage groups three areas under `#questions` in `src/components/ResearchQuestions.astro`. Keep `#generation`, `#ai` and `#security` stable across languages for links from About, Papers and the CVs. The AI column uses `src/components/AIResearch.astro`. Each column has one heading with its illustration, an introduction and three examples. These rows align across the desktop grid. Check the line breaks in both languages after editing. The story behind Fandango, Compás and Tablao lives in the bilingual essay `why-flamenco.md` and is linked from Projects.
- Edit the CV menu in `src/components/CVLinks.astro`. The header and About use the same three links. The order is Full CV, Short Research, Short Engineering. Labels follow the current language and page counts come from the rendered PDFs through `src/lib/cv-pages.json`.
- The six PDFs are prebuilt. To update the template or text, see [Rebuilding the CVs](#rebuilding-the-cvs).
- About uses `src/components/ProfileTimeline.astro`. Give each degree its own timeline segment. Nest dated milestones and visits in the degree’s events list, newest first. Group student research with the degree in progress when the role began. Give visits their own dates, city and host institution. Only the visit uses a dashed segment in the color of the degree. Store start and end dates in their normal order. List entries newest first and display each range from its start to its end. Teaching precedes the timeline. Edit both languages in the same entry. Teaching, reviewing and courses live in `src/components/TeachingService.astro`.
- Each arXiv entry in `src/lib/data.js` has a stable ID, version number and version date matching its local PDF. The paper list orders preprints by this date. Check the timeline, news and linked copy together when revising a preprint.
- Talk locations and events are in `src/lib/talks.js`.
- Shareable paper PDFs are in `public/papers/`.
- Page layouts and components are in `src/pages/` and `src/components/`.
- English pages use the root URLs. Spanish pages live under `src/pages/es/` and are published at `/es/`. Keep both versions' page titles and descriptions updated when editing shared content.

## Project stories

Keep matching slugs, order, project IDs and paper IDs in `src/content/stories/` and `src/content/stories-es/`. The `story` label, title and description are localized. The blog header links directly to the project stories and personal essays. Only dated entries appear in RSS. The original Spanish-only essay has no English alternate. Unpublished writing stays outside the content directories.

Set `project` to the project ID to link the story from Projects and its paper. A story about a paper without a project uses `paper` instead. For the three featured research tools set `thesis: true`. In the test generation column, the linked tool name precedes its localized `home` text. Write the text as the continuation of that sentence. Projects retains each tool’s diagram. Keep examples in the linked articles. Keep the site text and illustration based. Leave recordings, production files and scripts outside the site.

For an interactive example, set `example` in the front matter and put one horizontal rule at its position in the Markdown. The experiment is rendered on the server in `Post.astro`. The 90-file PNG illustration uses the simulation in Figure 1a of *Language-Based Partition Testing*. Keep those counts distinct from the measured results. See [evidence notes](docs/website-evidence.md).

## Link previews and interaction checks

The six project stories use the `share` line in their localized front matter. The two rendered cards for each story are kept under `public/media/share/`. Run `python3 scripts/share/render.py` with Python Playwright and Chromium after changing the share copy, story artwork or slugs. If needed, set `CHROMIUM_PATH` to the browser executable. The regular site build uses the saved PNGs and requires no browser. Personal essays use the profile image in the matching language.

Follow the three homepage cards to the matching sections on Projects. Switch languages on a filtered Impact page and test the examples within each article.

## Maintaining the public record

- Use `src/components/ResourceLinks.astro` for direct actions below an entry. Use descriptive inline links for sources in running prose. The Media section shows every outlet in source order, grouped by story.
- Add grants and distinctions as individual records in the `honorsAndFunding` array in `src/lib/data.js`. Use `url` with a bilingual `link` label for an announcement, and `source` with `sourceLabel` for supporting documentation. Only funded entries need amounts, currency and period. The section sorts by year automatically.
- Downloads are dated events. The first-party total combines the saved PyPI, GitHub Packages and GitHub release asset counts across personal and Fandango projects. Keep the third-party package snapshot for reference in the source. It does not measure the reach of a patch and is omitted from the contribution list. See `src/lib/impact.js`. Update the date together with the counts.
- Impact groups public records by project and orders them by the dated GitHub star snapshot. Keep bilingual previews in `src/lib/contribution-summaries.js` tied to the evidence URLs. A record without a separate preview uses its own title. A resolved issue is counted once even when several patches landed. Filtered results count matching records by type and the distinct projects containing them. Preserve the distinction between authored fixes, maintainer fixes, pending reports, notices, advisories and regression tests.
- The coauthor count is calculated from paper, tutorial and preprint bylines in `src/lib/impact.js`. Check spelling variants when adding publications. Refresh the Fandango organization repository count alongside the download snapshot.
- The publication groups and venue ranks are separate. See `src/lib/publication-groups.js`, `src/lib/venues.js` and [the evidence notes](docs/website-evidence.md). Check the original conference entry before changing a ranking or edition. Verify the article’s track against the publication record.
- Use independent announcements as funding links. The header in `src/layouts/Base.astro` shows the contact address as plain text with `[at]`. Keep the full address out of HTML, scripts, metadata and mail links.

## Rebuilding the CVs

The PDF generator reads the website’s Inter font, PZ logo, publication list, open-source records, talks, press links and fellowship data. The abbreviated CVs use `scripts/cv/profiles.py`. The full CV uses `scripts/cv/full.py`. All use `scripts/cv/layout.py`. Use a Python environment with ReportLab, fontTools, Brotli and pypdf, and the same Node installation as the site.

```sh
python3 -m pip install -r scripts/cv/requirements.txt
python3 -B scripts/cv/build.py
PAGES_BASE_PATH=/ npm run build:pages
python3 -B scripts/cv/verify.py
```

Use the [website source map](scripts/cv/SOURCES.md) for claims, dates and status. Both short editions have a two-page maximum. Open the English and Spanish PDFs in `public/` to review their wording and spacing. Check the publication records and dates whenever you update an entry. Each document has a language suffix. The generator also refreshes the previous December URLs for the English full and research editions. Update the issue date in the footer, PDF metadata and CV menu for a new edition.
