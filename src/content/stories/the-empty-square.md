---
title: "Why the first 30 tests matter"
description: "We stopped taking turns and still found 90 of the 93 bugs. To see what changed, look at the first 30 files we generated."
share: "Why the first 30 tests matter"
story: "Tablao"
project: "tablao"
thesis: true
home: "works out which combinations of features a format allows and tries each one in turn. That way, even rare combinations get tested."
order: 3
example: "png"
---

When we took one of the main ideas out of [Tablao](/projects/#tablao), we still found 90 of the 93 bugs and all 14 security vulnerabilities. I think that result tells you more about how the technique works than the totals alone.

We had made two decisions. Before generating any files, we would work out which combinations of features the format allowed and set up a group for each. Then we would give each group a turn before going back for seconds.

We kept the groups and stopped taking turns. To understand why that made such a small difference to the final bug count, it helps to look at the first few files.

## Which picture is missing?

I can save a picture of a mountain as a PNG that loads from top to bottom. I can also save it so that you see a rough outline of the whole mountain first and the details fill in over several passes. The second option is called *interlacing*.

With just four shades of gray, the reader can fit four pixels in a single byte. If the picture is also interlaced, it has to work out where each of those pixels goes on the current pass. I can test both features separately without ever making the program do those two jobs together.

In this simulation we drew 90 files at random. Look at the empty square that starts out selected. We got three images with four shades of gray that load row by row. How many did we get that load in passes?

---

## Who drew the grid?

The rules for PNG describe five ways of storing color, five choices for the number of bits and two ways of arranging the pixels. That gives us 50 combinations on paper. Only 30 are legal. Two bits can represent four shades of gray, for instance, but PNG requires at least eight bits per channel when red, green and blue are stored separately.

Tablao reads the rules a generator uses to build a file, finds choices that distinguish one kind of file from another and rules out incompatible combinations. That gives us a way to plan the tests before we can see a single line of the program we are testing. We checked the finished PNGs with a separate program that classified them independently.

## What changes when we choose the group first?

Take a PNG that stores its colors in a palette. If each pixel has two bits to identify its color, it can refer to at most four entries. Once the generator knows which group it is working on, it can respect that limit as it builds the palette.

This made a surprisingly large difference. In ten minutes, the version without groups produced a median of **12 valid PNGs**. With groups, even without turns, that rose to **1,496**. We could now generate plenty of images, but the same groups kept coming up.

We compared three versions of the generator over 30 runs. We counted the groups among the first 30 valid images, or as many as each run produced in ten minutes. Here are the [median counts](/papers/language-based-partition-testing.pdf#page=7).

| How we generated the images | Groups out of 30 |
| --- | ---: |
| Without groups | 3 |
| Sampling with the original probabilities | 19.5 |
| Taking turns | 30 |

The half comes from averaging the two middle counts. If I can only afford to open 30 images, the order in which I generate them matters a great deal.

## When does the extra variety pay off?

Across eight formats we measured how many different decisions the programs made as they read our files. We compared Tablao with whichever of Fandango and Peach covered more branches of code for each format, under the same limit on valid files. The [average of the eight gains was 59.8%](/papers/language-based-partition-testing.pdf#page=6).

For the bug search we let each run go much further, up to 300 valid files. We gave several programs the same files, investigated disagreements and checked them against the format rules or the program’s documentation. One reader failed on an interlaced picture so narrow that a whole pass had no pixels to draw.

By then, the version without turns had caught up on most of the bugs. Across [all five approaches we tested](/papers/language-based-partition-testing.pdf#page=8), **five bugs and one vulnerability** surfaced only when we generated files in groups. Taking turns brought more of the disagreements to light early. When each test is expensive, I want the first thirty to tell me as much as possible.
