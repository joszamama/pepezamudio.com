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
- Publications, projects, contributions, and impact records are in `src/lib/data.js`. For projects, supply `what` and `whatEs` and add a finding in `Projects.astro`. Pair new reports with Spanish copy in `src/lib/es-data.js`. Publication types and source notes have complete Spanish labels in `PublicationRow.astro`. The build flags missing translations for these records.
- In `TeachingService.astro`, reuse the bilingual role labels for all committee appointments. List separate roles at the same venue in the same record. Keep the 2025 RIO audience distinct from the FSE 2026 tutorial and the accepted ICSE 2027 tutorial.
- Enter bilingual news in `src/lib/news.js` using ISO dates. The homepage sorts the newest five first and adds the archive control when earlier items exist.
- About, Papers, Projects, Impact, Talks and Blog share `src/components/PageIntro.astro`. Pair each section ID with its localized heading in the section menu. For an introduction, pass one paragraph under the title. Papers keeps the old `#areas` link on that paragraph and lists all papers by track. The method tags stay in the data.
- Edit the two CV links and date in `src/components/CVLinks.astro` for both the header menu and About.
- About uses `src/components/ProfileTimeline.astro`. Give each degree its own timeline segment. Nest dated milestones and visits in the degree’s events list, newest first. Group student research with the degree in progress when the role began. Give visits their own dates, city and host institution. Only the visit uses a dashed segment in the color of the degree. Store start and end dates in their normal order. The timeline displays the most recent date first. Edit both languages in the same entry. Teaching, reviewing and courses live in `src/components/TeachingService.astro`.
- Each arXiv entry in `src/lib/data.js` has a stable ID, version number and version date matching its local PDF. The paper list orders preprints by this date. Check the timeline, news and linked copy together when revising a preprint.
- Talk locations and events are in `src/lib/talks.js`.
- Shareable paper PDFs are in `public/papers/`.
- Page layouts and components are in `src/pages/` and `src/components/`.
- English pages use the root URLs. Spanish pages live under `src/pages/es/` and are published at `/es/`. Keep both versions' page titles and descriptions updated when editing shared content.

## Project stories

Keep matching slugs, order, project IDs and paper IDs in `src/content/stories/` and `src/content/stories-es/`. The `story` label, question and description are localized. Only dated entries appear in RSS. The original Spanish-only essay has no English alternate. Unpublished writing stays outside the content directories.

Set `project` to the project ID to link the story from Projects and its paper. A story about a paper without a project uses `paper` instead. For the three PhD questions set `thesis: true`. The homepage uses the story title and a static illustration from `public/media/stories/`. Each link opens the full story. Keep the site text and illustration based. Leave recordings, production files and scripts outside the site.

For an interactive example, set `example` in the front matter and put one horizontal rule at its position in the Markdown. The experiment is rendered on the server in `Post.astro`. The 90-file PNG illustration uses the simulation in Figure 1a of *Language-Based Partition Testing*. Keep those counts distinct from the measured results. See [evidence notes](docs/website-evidence.md).

## Maintaining the public record

- Use `src/components/ResourceLinks.astro` for direct actions below an entry. Use descriptive inline links for sources in running prose. The Media section shows every outlet in source order, grouped by story.
- Add grants and distinctions as individual records in the `honorsAndFunding` array in `src/lib/data.js`. Use `url` with a bilingual `link` label for an announcement, and `source` with `sourceLabel` for supporting documentation. Only funded entries need amounts, currency and period. The section sorts by year automatically.
- Downloads are dated events. The first-party total combines the saved PyPI, GitHub Packages and GitHub release asset counts across personal and Fandango projects. Show download counts for third-party packages only under the corresponding project. A total across the available package histories would misrepresent the extent of the data. Each package source and period is attached to that project’s details. See `src/lib/impact.js`. Update the date together with the counts.
- Impact groups public records by project and orders them by the dated GitHub star snapshot. Keep bilingual previews in `src/lib/contribution-summaries.js` tied to the evidence URLs. A record without a separate preview uses its own title. A resolved issue is counted once even when several patches landed. Preserve the distinction between authored fixes, maintainer fixes, pending reports, notices, advisories and regression tests.
- The coauthor count is calculated from paper, tutorial and preprint bylines in `src/lib/impact.js`. Check spelling variants when adding publications. Refresh the Fandango organization repository count alongside the download snapshot.
- The publication groups and venue ranks are separate. See `src/lib/publication-groups.js`, `src/lib/venues.js` and [the evidence notes](docs/website-evidence.md). Check the original conference entry before changing a ranking or edition. Verify the article’s track against the publication record.
- Use independent announcements as funding links. The existing CVs and research PDFs can still contain the email address. Writing [at] in page content is only an obstacle for basic scrapers.
