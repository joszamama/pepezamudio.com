---
title: "A hundred shopping lists and still no tenth item"
description: "My generator can make a list of any length. So why is there an 82% chance that none of the first hundred lists will reach ten items?"
date: "2026-11-04"
share: "A hundred lists and still no tenth item"
story: "UniFuzz"
order: 6
paper: "unifuzz"
example: "lengths"
---

I have 90 shopping lists for you to test, with ten items per list on average. You have just changed what the program does when someone adds the tenth item. How many times will my tests run your new code?

If every list has ten items, all 90 will. If half have one item and the other half have 19, only 45 will. Both sets have the same average, and neither has a list that ends at eleven. What if the customer adds **one more item after the tenth**, saves the list and opens it again?

Suppose the first nine items fit in a small block of memory. When I add the tenth, the program moves everything to a larger block. I would like to check what the list contains just before the move, immediately afterwards and after the next addition. How do I get enough examples of each?

## How I made the lists

I start with one item and toss a fair coin. Heads, I add another item and toss again. Tails, I finish the list. I can generate a list of any length this way.

To reach item ten, I need nine heads in a row. That happens once in 512 attempts on average. What happens on the next toss doesn’t matter. A list of eleven also goes through ten.

The probability of stopping short is 511/512. For a hundred independent lists, I multiply that fraction by itself a hundred times. There’s an **82% chance that I never test the move**.

---

Set the minimum length to eight, then twelve. Each extra item requires another heads. Only one in sixteen lists that reach eight will make it to twelve, on average.

## Could I just change the coin?

Suppose I want to run ninety tests. I’d like thirty lists with nine items, thirty with ten and thirty with eleven. That would let me look at what happens just before the move, during it and immediately afterwards.

I can make heads more likely. But as long as I use the same probability at every step, a list of exactly nine items is more likely than a list of exactly ten. And I’ll keep getting lists of lengths I never asked for.

I could write a loop for each length. What interested me was how to make a request about the **whole set of tests** when I have several properties to control at once.

## Giving the generator a goal for the whole experiment

At the ISSTA 2024 doctoral symposium I presented [UniFuzz](/research/#unifuzz), a prototype for expressing a requirement on a whole collection of tests. I used a web application that accepts a name, an age and a budget. A budget between zero and 10,000 was allowed. For this experiment I wanted most budgets near 5,000, tapering off towards 2,000 and 8,000. I wanted ages spread evenly between 18 and 80.

The generator built a thousand records with blanks for the values. A search then filled in those blanks and tried changing the values. I evaluated each change at two levels. Each record had to obey the rules of the application, and the collection had to come close to the two distributions I had asked for.

If I already have too many people aged 25 and almost nobody aged 60, changing a single age from 25 to 60 helps. Both records are equally valid on their own. I have to look at the other 999 to decide which one I prefer.

[Figures 5 and 6](/papers/shaping-test-inputs-grammar-based-fuzzing.pdf#page=4) show the budgets settling into a bell curve over a thousand rounds of the search and the final spread of ages. I supplied the rules myself. The [prototype](https://github.com/joszamama/unifuzz) demonstrated that we could shape the distributions. Whether that would uncover more bugs was still an open question.

## What can two good-looking plots hide?

Here are two ways to assign exactly the same four budgets to the same four people.

| Age | First set | Second set |
| --- | ---: | ---: |
| 20 | 2,500 | 7,500 |
| 35 | 4,500 | 4,500 |
| 50 | 5,500 | 5,500 |
| 70 | 7,500 | 2,500 |

If I plot ages and budgets separately, the two sets look identical. Suppose the application asks people under 25 for extra information when their budget exceeds 7,000. Only the second set ever shows me that part of the form.

I can get both distributions right and leave a whole part of a program untouched. That question of [which combinations to test together](/blog/the-empty-square/) came back in my PhD work on Tablao.
