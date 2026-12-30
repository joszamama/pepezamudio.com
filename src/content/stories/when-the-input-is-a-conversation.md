---
title: "Eight minutes or three hours for the same coverage"
description: "Two ways of choosing the next message covered the same FTP interactions. The faster one remembered what the client and server had already said."
date: "2026-11-04"
share: "Eight minutes or three hours for the same coverage"
story: "Protocols"
order: 5
paper: "protocols"
---

Suppose I send you a test for a program that lists the files in a folder. The folder contains ten files, so the test checks that ten names come back. On my machine it fails. You run the same test and it fails on yours too.

My program got all ten names from the server and dropped the last one when it read the list. Yours never got a list in the first place. How can we end up investigating two different problems if we sent exactly the same messages?

## Where did the server send the list?

FTP is a protocol for transferring files. In one common mode, the client uses one connection to ask for a directory listing and a second connection to collect it. The server tells the client which *port* to use for the second connection. Think of the port as part of the address.

Suppose the server gives me port 4102. When you run the same test, it offers you port 5137. If your client follows my original steps exactly, it still tries to connect to 4102.

| Port | My run | Your replay |
| --- | ---: | ---: |
| Offered by the server | 4102 | 5137 |
| Used by the client | 4102 | 4102 |

The first run gave me an address I could use once. What I need to repeat the test is a rule that holds across runs. **Use the port the server just offered.**

## How do we describe a conversation that has yet to happen?

With [Fandango](/projects/#fandango) we could already describe how to build a single message. In [Language-Based Protocol Testing](/research/#protocols) we extended that idea to several parties taking turns. Alexander Liggesmeyer led the work, and Andreas Zeller and I coauthored the preprint with him.

We call the description an *interaction grammar*. It tells us who speaks next, what they can say and which parts of an earlier message constrain a later one. We can make some choices as we generate a request. Others have to wait until the server replies.

Suppose I replace the server with another one that offers a different port every time. The client should keep finding the list. If the server refuses the request altogether, the grammar can describe what to do next in that case too. I would count that as a test of the refusal and keep looking for a conversation that lets me check all ten names.

## What should the generator remember?

There is a useful distinction between the last reply and the history of the entire experiment. The reply tells us what we can do now. The history tells us which of those choices would take us somewhere new.

In FTP, one of the hardest cases to reach was asking for a directory listing in passive mode after selecting binary transfer. We could already have tried each of those operations separately. To recognize what we were missing we kept track of short paths through our grammar, so the context of a request counted too.

When we gave priority to paths we had yet to try, we covered all the interactions we measured for FTP in **about eight minutes**. Choosing at random among permitted messages took [about three hours](/papers/language-based-protocol-testing.pdf#page=22) to reach the same point.

## What does 100% leave out?

That percentage describes how much of our model of FTP we exercised. It tells us nothing about whether the client displayed the tenth name. We still have to check the answer.

DNS, the protocol used to look up network addresses, taught us something else. We exhausted the choices on the client’s side, but [coverage of the full interaction stopped at 81.92%](/papers/language-based-protocol-testing.pdf#page=21). Our rules allowed replies that the server we tested never sent.

If I need to test how a client handles one of those replies, I would change the experiment. I would let the generator play the server’s part and have the real client talk to it. The [protocol guide](https://fandango-fuzzer.github.io/Protocols.html) shows how to describe the parts each side plays.
