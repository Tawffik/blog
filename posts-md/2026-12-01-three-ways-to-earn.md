# Three ways to earn from security work, and what each one needs first

*Published December 1, 2026 · Labels: `CAREER`, `SECURITY_RESEARCH`*

There are three realistic ways to earn from security work from Egypt right now: freelance testing for small businesses, bug bounty programmes, and teaching what you learn. They look like alternatives. They are a chain, and the order matters more than the effort.

[![Freelance, bounties and teaching, with the dependencies between them.](../static/img/04-income-path-dark.png)](../static/img/04-income-path-dark.png)

## Freelance needs case studies, not tools

Small shops in Egypt and the Gulf need someone to test whether one customer can reach another customer's data. That is a real, narrow, sellable service, and it is sold in Arabic on platforms like Mostaql, where the competition is loud and the budgets are small.

What it needs is not a scanner. It needs two case studies a buyer can read in five minutes: here is the system, here is what I tested with permission, here is what I found, here is what I did not test. The proposal kit exists. The case studies do not, because a case study requires a system and a permission, and both take longer to arrange than the writing does.

Pola Furniture is the closest thing I have to that first case: a live system with real customers, built and hardened end to end, with server-enforced permissions and an audit log. It is a build, not a test, so turning it into a security case study means doing an actual review of it with the owner's permission and publishing the parts that are safe to publish.

## Bounties need one confirmed finding

Bounty programmes pay for verified bugs, and the entry cost is a single confirmed finding, not a portfolio.

I checked the programmes that are actually open to someone in Egypt, on their own pages, on December 1, 2026. Wordfence publishes a public hall of fame and pays out twice a month; its all-time total is $1,105,006, with recent awards of $15,600, $5,761 and $3,900. [documented: programme page] Kagi runs a smaller programme with a $50 to $1,000 matrix and pays by PayPal, Wise or bank transfer, though the Egypt payout route is unverified. Reddit pays from $500 to $15,000 by severity but requires a HackerOne Signal reputation of 1.0 or better before a report counts. Goldman Sachs pays $50 to $15,000 with an average around $250, and its rules forbid pasting its hostnames, URLs or responses into AI tools at all. Mozilla's client programme pays up to $20,000 but needs memory-safety level skill; its web programme is paused until the first quarter of 2027.

The pattern is clear. The programmes with the lowest bar pay the least, and the ones that pay well want either a reputation you do not have yet or a skill you have not built. The first confirmed finding is therefore not a payday. It is the key that unlocks the rest.

## The harness is what turns time into attempts

The harness does not earn money. What it does is make each attempt cheaper: scope checked before a request leaves, evidence hashed, a falsifier that kills weak findings before they reach a triager, and a coverage ledger so the same dead end is not hunted twice.

That matters most for someone with limited hours, because the expensive part of bounty work is not the tooling. It is the unbroken attention. A harness that keeps state between sessions is what lets two hours on a Tuesday add up to something instead of starting over.

## Teaching needs an audience, which needs the first two

Articles and paid templates are the third track, and they are downstream of the other two. Nobody buys a methodology from someone with no findings and no clients. The writing is worth doing now because it forces the thinking to be precise, but it is not a revenue plan yet, and pretending otherwise would be the same mistake as inventing a number.

## What is not solved

No track has produced income yet. The Kagi payout route to Egypt is unverified. One programme is on hold pending a policy question. There is no confirmed finding, so the bounty track is currently a well-prepared queue with nothing in it. The freelance track has a kit and no client.

The diagram is a dependency map, not a forecast. It says what has to exist before money can, and it puts the cheapest unlock first: one real case study, one confirmed finding, then the audience that follows from having both.

*Limits: programme figures come from each programme's own page, fetched December 1, 2026, and are quoted as published. Payout rails, eligibility and Signal requirements can change without notice and should be re-checked before relying on them. No earnings are claimed.*
