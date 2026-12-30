---
title: "I can check whether a file is valid. How do I generate one?"
description: "A Python function can tell me what’s wrong with a file. With Fandango, I can use that answer to decide what to try next."
share: "Can a check help me generate a valid file?"
story: "Fandango"
project: "fandango"
thesis: true
home: "uses rules written in Python to generate anything from a single file to a whole conversation between programs."
order: 1
example: "ticket"
---

Suppose I want to test the part of an image editor that draws a picture. I can give it a file full of random bytes, but if the editor decides the file is corrupt, I have just tested the part that rejects broken files. How do I get past all the checks that come before the first pixel appears?

One way is to write a program that builds images from scratch. I have to work out which parts depend on each other, in what order to produce them and what to do if a choice I made early on turns out to be impossible later. If I want to test an archive manager tomorrow, much of that work starts again.

Every time a program accepts or rejects a file, it tells me something about the data I gave it. With [Fandango](/projects/#fandango) I wanted to go a step further. **If I can express each requirement as a check in Python, can I use the results of those checks to generate files that satisfy them all?**

## What can a check tell us about a solution?

Take a train booking with three dates of interest to us, the passenger’s date of birth and the dates of the outward and return journeys. Suppose children under twelve pay half price on each journey they make before their birthday. I want a booking for someone who leaves at eleven and turns twelve on the day they travel home.

I can describe the shape of the booking with a *grammar*. It tells Fandango how to write each date and where to put the commas. To express the relationships between dates, I can use ordinary Python functions as *constraints*. Here are two lines from the example below.

`where age(<born>, <outbound>) == 11`

`where turns_twelve(<born>) == day(<inbound>)`

Suppose the first condition holds and the second fails. We know which two dates the failed check used, so we have somewhere to start looking. Changing the return date might do the trick. Changing the date of birth could work too, but it might also change the passenger’s age at departure.

Fandango keeps a collection of candidates and evaluates the constraints on each one. The more conditions a candidate satisfies, the more likely it is to contribute parts to the next generation. We can try different values, combine parts of different candidates and check the result again. We call this *evolutionary search*.

I can use a function from a library in that search without teaching the generator how to undo its calculation. The trade-off is that if the search runs out of time, I still do not know whether a solution exists.

## Which rules come from the program?

The railway needs the dates in the right order. The birthday is my idea. I suspect that someone might use the passenger’s age at departure to price both tickets. Even a million perfectly valid bookings could miss that mistake if nobody turns twelve during the trip.

I generated a thousand bookings with the birthday on the way home, then changed one constraint and generated another thousand with the birthday a day later. The two samples had 75 pairs with matching birth and departure dates. You can compare them here.

---

Only the return date changes within each pair. Coming home on the eve of the birthday should cost half as much as coming home on the birthday itself. If the two return fares came out the same, I would have two concrete examples to send the developer.

## Does this work with real file formats?

In a GIF, the number of colors in a palette has to agree with a value in the header. In an archive, the program may check a number computed from the contents of the header itself. We can express those relationships in Python and use the same search for both. I can then add a condition of my own, such as requiring at least one pixel to use the last color in the palette.

In [our comparison with ISLa](/papers/fandango-evolving-language-based-testing.pdf#page=15), a tool that solves constraints symbolically, we measured how many files real programs accepted per second. Across five benchmarks, Fandango produced **29 to 1,355 times as many accepted inputs per second**. We also measured the variety of structures in those files. In the TAR benchmark, Fandango produced 48 times as many accepted files per second, yet covered only 74% of the combinations of grammar rules we tracked, compared with 87.42% for ISLa.

That result left us with a practical question. If I can generate thousands of files but keep missing one particular feature, [how do I ask for that feature by name](/blog/testing-one-feature/)?
