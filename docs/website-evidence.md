# Website evidence and editing notes

## Open source

The homepage and Impact use the same calculation in `src/lib/impact.js`. In the 29 December 2026 snapshot, 122 distinct issues across 72 projects have a report or patch. The homepage rounds down to “over 100”. Use the issue URL as the key, falling back to the patch or fix URL where necessary. Count a project only once across the pending and resolved groups, even if it has several repositories. Three pending patches address issues opened by others. One pending change has a patch link alone. The total cannot be described as 122 confirmed defects or 122 reports filed personally.

The public record groups the 53 resolved issues into 29 projects. Thirty-two have an author patch and 21 a maintainer fix. The 69 pending records, nine advisories, two informational records and two regression tests are separate. A backport does not add another issue.

The full list has 135 records across 83 projects including advisory, informational and test records. It shows ten projects initially. The search and filters apply to all 83. For visibility, sort by the sum of the saved GitHub star counts of the repositories assigned to each project, breaking ties by name. This covers 82 projects on 29 December 2026. Go x/image uses the Go repository, FFmpeg and file use mirrors, and FlamaPy uses multiple repositories. The GitLab project bfj has no equivalent measurement here and follows projects with zero stars. Neither the number of reports nor their status influences project order. Within a project, show resolved work first and update the preview to the first record matching the filters.

Show download counts and reporting periods only in the relevant project rows. The available package data cover a subset of projects with different reporting periods. See [the underlying snapshot](external-reach-evidence.md). Count each package once. parse5, sax and tar have npm data since 2015 and multitars since 2025, through 28 December 2026. TensorFlow and pypdf use cumulative PyPI counts. The lopdf estimate is rounded. Omit an aggregate across third-party packages. Never describe these counts as unique users, installations of a patch or downloads of José’s software. The separate 249,081 figure includes the six PyPI and GitHub counts in [the first-party snapshot](software-reach-evidence.md) across personal and Fandango projects. It counts download events including automated and repeat downloads. The 13 public non-fork repositories belong to the Fandango organization alone.

## Coauthors

There are 26 distinct coauthors in the bylines of the listed papers, tutorial and preprints. Exclude José Antonio Zamudio Amaya and José A. Zamudio, his MATCOM byline. Exclude the guide from this calculation. Counting everyone in the broader collaborator directory would include people without a shared publication listed here. Cross-check abbreviated names and institutional affiliations when updating entries.

## Fandango credit

Compare the [public repository directory](https://github.com/orgs/fandango-fuzzer/repositories) and each public repo’s contributors with the [full CV](../public/cv-december-2026.pdf), paper bylines and project metadata. The page lists roles instead of raw commit counts.

- Fandango creator, Fanbase creator, Fanbase CLI author, Compás and Tablao first author. The respective public contributor lists also contain joszamama.
- [GitHub Action diagnostics](https://github.com/fandango-fuzzer/fandango-action/commit/db769a16d9), [documentation site](https://github.com/fandango-fuzzer/fandango-fuzzer.github.io/commit/7c81d0f34e), initial commits to [Specs](https://github.com/fandango-fuzzer/fandango-specs/commit/1bc4431a78) and [Learn](https://github.com/fandango-fuzzer/fandango-learn/commit/0fbe047deb). Initial repository setup alone does not establish tool authorship.
- [GNSS materials](https://github.com/fandango-fuzzer/gnss-fuzzing/commit/70af7693ab) and [workshop paper](https://doi.org/10.1145/3713081.3731722). The [Fandango-RS preprint](https://arxiv.org/abs/2511.05987) supports coauthorship. No implementation credit is implied there. The current directory also includes fcc and fandango-spec-coverage. Neither is attributed to José without evidence.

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
- [Tablao, Table II](../public/papers/language-based-partition-testing.pdf) gives parser branch coverage medians over 30 runs. The 59.8% figure is the mean gain against the stronger comparator in each of eight formats, not a pooled branch count. The current CV has an older number. Do not silently change a supplied PDF.
- [Fanbase experiment](../public/cv-december-2026.pdf#page=2) describes six PNG grammars, with generator, seed and budget held fixed.
