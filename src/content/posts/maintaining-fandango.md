---
title: "What happens when you maintain your own research software?"
description: "The code I replaced in 2024 printed “Hello, World!” and stopped. A year later, a colleague gave Fandango the option to keep going."
date: "2026-12-30"
group: "blog"
---

On 30 September 2024 I [deleted six lines of Python](https://github.com/fandango-fuzzer/fandango/commit/7df806a653f9d4a840edd864290edc0b02d0c76a). The program I replaced did two things. It printed `Hello, World!` and it stopped. The second one turned out to be surprisingly tricky.

I was writing the command-line interface for [Fandango](/projects/#fandango). You gave it a set of rules describing what a program would accept as input. Fandango would generate a batch of candidates, check how many rules each one satisfied and combine parts of the most promising ones to make the next batch. We call each batch a generation.

One of the decisions I made that day was how long to let it try. If you didn’t say, I gave it a hundred generations.

## What if I want to leave it running?

In June 2025, the month Marius Smytzek, Andreas Zeller and I published [our first paper on Fandango](/research/#fandango), I merged [a change by Valentin Huber](https://github.com/fandango-fuzzer/fandango/pull/459). You could now ask Fandango to keep generating tests until you stopped it.

Suppose I’m testing a program that reads lists. I’d like to start with short lists because they’re cheap to generate and easy to inspect. At some point I’d quite like to try a long one too. So as the search went on, our algorithm gradually raised the limit on how many times it could repeat something.

How long is the longest list I’m willing to try if I leave Fandango running all weekend?

I’d have been quite happy for it to spend the weekend generating millions of short lists. I’d have been less happy for it to spend the weekend trying to fit one enormous list into memory. In August I [opened an issue](https://github.com/fandango-fuzzer/fandango/issues/649) because letting those limits keep growing could cause Fandango to run out of memory.

Back in February I’d [split up the search algorithm](https://github.com/fandango-fuzzer/fandango/commit/1f8dd556d08ed8b6f916eb4cb28cca83f73024f2). One part kept track of the candidates, another scored them and a third adjusted the settings as the search went on. In that last part I [put a ceiling on how far the limits could grow](https://github.com/fandango-fuzzer/fandango/pull/650). Now I could leave Fandango running all weekend and still have a say in how long a list it could try.

## Does that apply to us too?

I’ve spent a fair amount of time [reporting bugs to other open-source projects](/impact/#fixes). Every so often I come across something in the way somebody else runs their project that I’d like to borrow for ours.

For instance, when you open a pull request to propose a change to Fandango, we now ask you to explain why it’s worth making and how you tested it. There’s also [a little box to tick](https://github.com/fandango-fuzzer/fandango/blob/v1.3.2/.github/PULL_REQUEST_TEMPLATE.md) to say your change does one thing.

When I proposed the new guidelines, [Valentin asked me](https://github.com/fandango-fuzzer/fandango/pull/978#discussion_r3708040250) a very reasonable question.

> Are we going to expect these things to hold for ourselves as well? :D

We had a habit of sending each other an entire feature to review in one go. It’s quite easy to convince yourself that a change does one thing when you’re the person who spent the last few months writing it.

As I write this, I have [a rather large pull request open](https://github.com/fandango-fuzzer/fandango/pull/1089).

## What if you leave the command exactly as it is?

I’m working on bringing [Tablao](/projects/#tablao) into Fandango. With the same rules you already use, Tablao can work out which kinds of inputs are possible and give each kind a turn. That matters if you only have time to run a handful of tests.

I tried Tablao with all 159 sets of rules in [Fanbase](/projects/#fanbase). It generated valid files with every one of them. There’s another test you could run that I think is just as interesting.

Take a script you wrote last year, install the proposed version of Fandango and run the script without changing a single line. Which algorithm should you get?

My answer is the one you were using last year. In the version I’ve proposed, you have to ask for Tablao.

In September 2024 I could sit down and decide what would happen if you left an option out of a command. Two years later, there’s a good chance somebody’s experiment depends on what I decided that afternoon.
