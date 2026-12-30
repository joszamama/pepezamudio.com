---
title: "Two test suites, identical coverage, different results"
description: "Both ran 39.9% of the code. You’ve just fixed a bug in one feature. Which tests would you run again?"
share: "Same coverage. Which tests would you run again?"
story: "Compás"
project: "compas"
thesis: true
home: "lets me choose a feature to test in depth. I can then generate thousands of different files, knowing that every one will use that feature."
order: 2
---

We tested a GIF reader twice. With the first set of pictures, we ran **39.9% of its lines of code**. We changed how we generated the pictures, ran the experiment again and got exactly 39.9%.

Now suppose you have just fixed a bug in the way the reader plays an animation. I offer to run either set of tests for you. Which one would you pick?

The trouble with that percentage is that a line counts just as much if you run it once as if you run it a thousand times. And if the bug only appears when the colors change halfway through an animation, you might need quite a few attempts to see it.

## What can go wrong in the second frame?

Take a red circle moving across a striped page. In a GIF, each pixel can refer to an entry in a list of colors. The file can tell the reader to leave whatever is behind the image visible wherever it sees a particular entry.

Imagine that entry number three means transparent in the first frame. In the next frame I give the circle a new list of colors. Now entry three means red and entry seven means transparent. If the reader remembers the old setting, a piece of the circle might disappear.

I could draw those two frames by hand. To try the same change with hundreds of animations, I would like to tell a generator what to keep and let it work out the consequences. Some choices are linked. If all the frames share one list, for example, I cannot change the contents of that list from one frame to the next.

## What can I still choose?

In Seville I worked on software that people can configure. When you turn off comments on a website, the option to reply to a comment disappears too. In Bochum we realized that a program that generates files faces much the same problem. Every time it writes a file, it picks a combination of options that have to work together.

[Compás](/projects/#compas) finds those choices in the rules for generating the file. Once I pick an option, Compás removes the alternatives that contradict it, even when they appear elsewhere in the rules. We call the result a *slice*. I can hand it straight back to [the generator](/projects/#fandango).

For instance, when I ask for a grayscale JPEG, [two options disappear](/papers/feature-focused-test-generation.pdf#page=5) for storing color information at a lower resolution. I can make that choice without knowing either option exists.

## Did the program do what we expected?

A file can contain a feature that the reader ignores. So before we generated anything, we went through the programs and marked the code we expected each of 41 choices to exercise. Then we counted how often each file actually took us there.

| Files reaching the chosen code | Original rules | Compás |
| --- | ---: | ---: |
| GIF | 50% | 100% |
| PDF | 20% | 100% |
| TIFF | 11% | 100% |
| Average across ten formats | 26% | 100% |

That resolves the puzzle of the [two identical coverage figures](/papers/feature-focused-test-generation.pdf#page=7). Across the three choices we checked for GIF, the original rules took us to the intended code about half the time. When we selected a choice with Compás, every file in that group reached its target. I can now tell you which group to run after your change.

## How many of those groups would I keep?

We generated 18 groups of GIFs. The transparent images ran 26 lines that the opaque ones missed. The opaque images ran eight that the transparent ones missed. Yet we could [match the total line coverage of all 18 groups with just one](/papers/feature-focused-test-generation.pdf#page=8). We could keep the animations.

How can both results be true? An animation can have a transparent background or an opaque one. When I ask for at least two frames, the generator still gets to make that other choice.

For a quick check after a change, I would start with the animations. To decide whether I had fixed transparency, I would put two versions of the circle over the stripes. In one I should see the stripes through the background. In the other the background should hide them. A fix that made every background transparent would pass the first test beautifully.

I wrote about [how the team came together](/blog/compas-and-room-to-take-risks/) in a separate essay. In [Tablao](/blog/the-empty-square/) we took on the question of how to divide a limited number of tests among combinations of features.
