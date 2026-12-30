# Guest list experiment

In this directory run `python3 run.py fandango > repeat.csv` with Fandango 1.3.2 available on PATH. The two grammars use identical cities and differ in the two extra names allowed by v2. Each run requests four validated rows. A failure here means that splitting at every comma gives a different number of fields from Python’s CSV reader. The check only counts columns.

The original run and an independent rerun produced identical CSV files. Group the rows by version and seed. In v1 all 20 seeds gave zero differences. In v2 four seeds gave zero, ten gave one and six gave two. That makes 16 of 20 runs with at least one difference. This small example is separate from the libpng experiment.
