---
title: "Same tool, same program. Why did coverage jump from 11% to 27%?"
description: "I tried six ways of describing the same file format. If you wanted to repeat my experiment, which version would you use?"
share: "Same tool, same program. 11% or 27% coverage?"
story: "Fanbase"
project: "fanbase"
order: 4
---

Imagine reading a paper where a new tool reaches 27% of a program’s code and the previous tool reaches 11%. Before I even get to the authors’ explanation, I would like to know who wrote the instructions that both tools used to generate their tests.

I got **11% and 27% with the same tool**. I gave it six different descriptions of how to build a PNG image. Each time I kept the number of images and the starting point for the generator’s random choices the same. Those were the lowest and highest percentages of lines that ran in libpng, the program I used to read the images.

A description like that is often just a text file. You might find it in an examples folder, copy it into your experiment and spend the next six months improving it. What happens when someone tries to repeat the experiment using the copy you started with?

## What can you learn from one failing test?

Say I am importing a guest list into a spreadsheet. Each row has two fields, a name and a city. A shortcut for reading a row is to start a new column at every comma. I tried three ways of writing my name.

| Row | <span class="wide-heading">Columns expected</span><span class="compact-heading" aria-hidden="true">Expected</span> | <span class="wide-heading">Splitting at every comma</span><span class="compact-heading" aria-hidden="true">By comma</span> |
| --- | ---: | ---: |
| `José Zamudio,Madrid` | 2 | 2 |
| `"José Zamudio",Madrid` | 2 | 2 |
| `"Zamudio, José",Madrid` | 2 | 3 |

If all I send you is that last row, you can reproduce the mistake. What you cannot tell is how much credit to give my generator for finding it.

Here is a small experiment you can repeat with Fandango 1.3.2. The first version of the rules allows Ana or José for the name and Seville or Madrid for the city. The second version also allows the two quoted names in the table. Each run generates four rows. Both versions use the same 20 starting numbers, or *seeds*, from 1 to 20.

## What did a passing run mean?

With the first version, **none of the 20 runs** produced a row that split into three columns. With the second, **16 of the 20** did. Python’s CSV reader counted two fields in every row.

Look at the four runs that still passed. If you have only the generated rows, all you can see is that each row has two columns. If you have the rules too, you can distinguish two reasons for missing a bug. In the first version, a comma inside the name was impossible. In the second, it was possible and the generator happened to miss it in four attempts.

That distinction changes my next experiment. With the new rules I might try more rows. With the old ones, I could generate rows for the rest of my life.

## How I would compare two generators

I would run both tools with the original rules and then run both with the revised ones. If the advantage followed the rules when I swapped them between tools, I would know where to look for the explanation. The PNG results alone cannot tell me which generator to use.

I built [Fanbase](/projects/#fanbase) to give each version of those rules a version number. A paper can cite the exact version used in the experiment. You can [install it and check the file](https://github.com/fandango-fuzzer/fanbase-cli) even if I have since corrected an omission. That omission might be the most interesting thing about the whole experiment.
