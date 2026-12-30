# Website evidence and editing notes

## Open source

The homepage and Impact use the same calculation in `src/lib/impact.js`. In the 29 December 2026 snapshot, 122 distinct issues across 72 projects have a report or patch. The homepage rounds this to over 100 issues and links to the full Impact summary. Keep the 32 authored fixes within the breakdown. Use the issue URL as the key, falling back to the patch or fix URL where necessary. Count a project only once across the pending and resolved groups, even if it has several repositories. Three pending patches address issues opened by others. One pending change has a patch link alone. The total cannot be described as 122 confirmed defects or 122 reports filed personally.

The public record groups the 53 resolved issues into 29 projects. Thirty-two have an author patch across 17 projects and 21 have a maintainer fix. The 69 pending records, nine advisories, two informational records and two regression tests are separate. A backport does not add another issue.

The full list has 135 records across 83 projects including advisory, informational and test records. It shows ten projects initially. The search and filters apply to all 83. For visibility, sort by the sum of the saved GitHub star counts of the repositories assigned to each project, breaking ties by name. This covers 82 projects on 29 December 2026. Go x/image uses the Go repository, FFmpeg and file use mirrors, and FlamaPy uses multiple repositories. The GitLab project bfj has no equivalent measurement here and follows projects with zero stars. Neither the number of reports nor their status influences project order. Within a project, show resolved work first and update the preview to the first record matching the filters.

Keep third-party download figures in the evidence files and out of the public patch descriptions. The available package data cover a subset of projects with different reporting periods. See [the underlying snapshot](external-reach-evidence.md). Count each package once. parse5, sax and tar have npm data since 2015 and multitars since 2025, through 28 December 2026. TensorFlow and pypdf use cumulative PyPI counts. The lopdf estimate is rounded. Omit an aggregate across third-party packages. Never describe these counts as unique users, installations of a patch or downloads of José’s software. The separate 249,081 figure includes the six PyPI and GitHub counts in [the first-party snapshot](software-reach-evidence.md) across personal and Fandango projects. It counts download events including automated and repeat downloads. The 13 public non-fork repositories belong to the Fandango organization alone.

## Selected examples

The DoGFuzz preprint on [page 27](../public/papers/leveraging-api-documentation-constraint-aware-fuzzing.pdf#page=27) identifies [the TensorFlow patch](https://github.com/tensorflow/tensorflow/pull/129560) in the public record. The test is a team result. The OpenCV changes cover two branches for one resolved issue. The parse5 comparison describes a single file and a maintainer fix after a report. The [full CV](../public/Pepe-Zamudio-Full-CV-EN.pdf) records the technical lead role and research collaborations with Bosch and Volkswagen on page 1. The names do not imply production adoption.

The naming note comes from [Compás, p. 2](../public/papers/feature-focused-test-generation.pdf#page=2) and [Tablao, p. 1](../public/papers/language-based-partition-testing.pdf#page=1).

## Coauthors

There are 26 distinct coauthors in the bylines of the listed papers, tutorial and preprints. Exclude José Antonio Zamudio Amaya and José A. Zamudio, his MATCOM byline. Exclude the guide from this calculation. Counting everyone in the broader collaborator directory would include people without a shared publication listed here. Cross-check abbreviated names and institutional affiliations when updating entries. The collaboration directory covers 11 institutions in 5 countries. It includes the Luxembourg collaboration on XatkitSPL. Listed coauthor affiliations cover Germany, Spain, Austria and Switzerland. These are institutional locations, separate from nationality.

## Fandango credit

Compare the [public repository directory](https://github.com/orgs/fandango-fuzzer/repositories) and each public repo’s contributors with the [website timeline](https://pepezamudio.com/about/#path-title), paper bylines and project metadata. The page lists roles instead of raw commit counts.

- Fandango creator, Fanbase creator, Fanbase CLI author, Compás and Tablao first author. The respective public contributor lists also contain joszamama.
- [GitHub Action diagnostics](https://github.com/fandango-fuzzer/fandango-action/commit/db769a16d9), [documentation site](https://github.com/fandango-fuzzer/fandango-fuzzer.github.io/commit/7c81d0f34e), initial commits to [Specs](https://github.com/fandango-fuzzer/fandango-specs/commit/1bc4431a78) and [Learn](https://github.com/fandango-fuzzer/fandango-learn/commit/0fbe047deb). Initial repository setup alone does not establish tool authorship.
- [GNSS materials](https://github.com/fandango-fuzzer/gnss-fuzzing/commit/70af7693ab) and [workshop paper](https://doi.org/10.1145/3713081.3731722). The [Fandango-RS preprint](https://arxiv.org/abs/2511.05987) supports coauthorship. No implementation credit is implied there. The current directory also includes fcc and fandango-spec-coverage. Neither is attributed to José without evidence.

### Building Fandango

The About section and the dated essay `maintaining-fandango` use the [first command-line interface](https://github.com/fandango-fuzzer/fandango/commit/7df806a653f9d4a840edd864290edc0b02d0c76a), [search algorithm](https://github.com/fandango-fuzzer/fandango/commit/f5ce7844ae340c72a4cda18126138cd3a56806ae) and [February 2025 refactor](https://github.com/fandango-fuzzer/fandango/commit/1f8dd556d08ed8b6f916eb4cb28cca83f73024f2). Valentin Huber contributed [continuous generation](https://github.com/fandango-fuzzer/fandango/pull/459). José merged it, [reported the memory risk](https://github.com/fandango-fuzzer/fandango/issues/649) and [capped two search parameters](https://github.com/fandango-fuzzer/fandango/pull/650). The weekend list is an illustration. The [guidelines exchange](https://github.com/fandango-fuzzer/fandango/pull/978#discussion_r3708040250) is translated in the Spanish post.

[Fanbase support in Fandango](https://github.com/fandango-fuzzer/fandango/pull/1013) lets a user name a format and override rules. [Fanbase locks](https://github.com/fandango-fuzzer/fanbase-cli/commit/78e4f187ad2f15cd83d18ee3e813a3d4949c65a0) record which versions to use. Fetching an older specification requires an available copy such as a tagged release. The [Fandango 1.4 proposal](https://github.com/fandango-fuzzer/fandango/pull/1089) was open on 30 December 2026. Its author reports valid files for all 159 specifications tested. The essay describes the proposed default and poses the old script as a question.

## Venue rankings and tracks

In `src/lib/venues.js`, show ICORE 2026 beside full conference research papers. MATCOM is a journal. The [SCImago entry](https://www.scimagojr.com/journalsearch.php?clean=0&q=12166&tip=sid) gives Q1 in all five categories for 2025, the article’s issue year. Q1 means the first quartile. This record supplies no basis to claim first place.

The [SPLC 2023 programme](https://2023.splc.net/program/accepted-papers/) lists “Analysis Operations on the Run” under short research papers with an earlier subtitle. Keep the proceedings title and DOI. Leave short papers, demos, workshops, tutorials, doctoral symposium papers, guides and preprints unranked.

## Project stories

- The booking story uses the two local Fandango 1.3.2 specifications in `examples/`. They differ by one constraint. The sample uses the first 28 days of each month to keep all dates valid, with births in 2014 and trips in 2026. Run `fandango fuzz -f booking.fan --random-seed 11 --validate -n 84 --stop-after-seconds 2` and repeat for seeds 11 to 23 for each file. The time limit can change the results. The saved CSVs are two independently checked samples of 1,000 distinct records each, with columns in birth, departure, return order. Only dates are generated. Never infer actual railway pricing, measured performance or defects from this example.
- Join the two samples on birth and departure date. The 75 matches in `src/lib/booking-pairs.json` let readers switch between the two recorded return dates for each pair. The browser computes the expected fare under the fictional per-journey rule. The search did not run in the browser or contact a booking service. Use [the paper](../public/papers/fandango-evolving-language-based-testing.pdf#page=3) for the general method and [Table 1](../public/papers/fandango-evolving-language-based-testing.pdf#page=15) for the throughput comparison with ISLa and the TAR grammar coverage figures (paths of length four, 74% and 87.42%).
- Compás uses [Tables 2 and 3](../public/papers/feature-focused-test-generation.pdf#page=7) for aggregate line coverage and per-region hit rates. [Table 4](../public/papers/feature-focused-test-generation.pdf#page=8) compares lines unique to the transparent and opaque slices within the same feature group. Table 5 covers a different comparison. The animation group matched the union of line coverage across all 18 GIF groups.
- Tablao separates the simulated PNG draw from [Table II](../public/papers/language-based-partition-testing.pdf#page=6) and [Table III](../public/papers/language-based-partition-testing.pdf#page=7). On PNG, the first 30 valid files or all valid files if fewer yielded medians of 30 groups and 832.5 branches for Tablao, 7 and 345 for Peach, and 0 and 0 for Fandango. The median for Fandango reflects no valid PNG files in the median ten-minute run. Keeping the groups and dropping turns reduced the median group count from 30 to 19.5. Without grouping, the median was 3 groups. Section IV-C reports the 12 and 1,496 valid PNGs in ten minutes. Section IV-D separates the 90 bugs with grouping alone from the 93 with turns. Both variants exposed all 14 vulnerabilities. [Table IV](../public/papers/language-based-partition-testing.pdf#page=8) records study-wide defect counts for five configurations. They are distinct from the public contribution archive and should never be added to its total.
- The guest list is a separate, local teaching example. See `examples/csv/`. Only the six-specification experiment below supplied the libpng range.
- The two FTP port numbers are invented examples. The [protocol preprint, sections 5.3 and 5.4](../public/papers/language-based-protocol-testing.pdf#page=21) concerns interaction coverage, which is distinct from code coverage.
- The UniFuzz slider calculates the chance of missing a minimum length n in 100 independent lists with no length limit, given a fair coin. The JSON distribution experiment in [section 6](../public/papers/shaping-test-inputs-grammar-based-fuzzing.pdf#page=4) is a proof of concept in a doctoral symposium paper.

## Checking the research findings

The booking, GIF and spreadsheet rows illustrate the same examples as the articles. The PNG grid uses the exact simulation data from the story. Keep benchmark results separate from examples.

- [Fandango, Table 1](../public/papers/fandango-evolving-language-based-testing.pdf) reports a speed ratio of 183 on XML and 99.27% to 100% precision across five benchmarks.
- [Compás, Table 3](../public/papers/feature-focused-test-generation.pdf) reports mean target hit rates for 41 feature values across ten formats. A target hit does not establish correctness.
- [Tablao, Table II](../public/papers/language-based-partition-testing.pdf) gives parser branch coverage medians over 30 runs. The 59.8% figure is the mean gain against the stronger comparator in each of eight formats, not a pooled branch count. The full and research CVs include the two ICST acceptances and the 93 bugs and 14 vulnerabilities reported in Table IV. The engineering and full CVs use the December 29 public contribution totals.
- [Fanbase experiment](https://pepezamudio.com/blog/same-tool-different-tests/) describes six PNG grammars, with generator, seed and budget held fixed.

## AI research and engineering CVs

- The [AI results](https://pepezamudio.com/#ai) cover separate experiments. The 51 bugs across 27 OSS-Fuzz projects reflect all methods in the 182-format study. The 83.7% result refers to SWT-bench Lite. Both projects are ongoing.
- [DoGFuzz, Table 13](../public/papers/leveraging-api-documentation-constraint-aware-fuzzing.pdf#page=25) reports successful grammar generation for 2,043 of 2,048 APIs. This measures how often the tool produced a grammar. It does not measure the correctness of every rule.
- The engineering CVs draw on the public contributions archive and the development history linked in the [Fandango article](../src/content/posts/maintaining-fandango.md). The opt-in Tablao integration is a proposal. The 159 specifications refer to the compatibility check described in that article.
