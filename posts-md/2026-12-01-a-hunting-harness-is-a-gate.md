# A hunting harness is a gate, not a hunter

*Published December 1, 2026 · Labels: `SECURITY_RESEARCH`, `PERSONAL_PROJECT`*

Every demo of an AI bug hunter shows the same moment: the agent finds something. The moment that decides whether the tool is worth anything comes later, and almost nobody shows it. It is the moment the agent decides not to report.

I have been building a harness around that second moment for the last month. It has seven stages: radar, scope and pacing, recon, hunt, verify, memory, human queue. Six of them exist to make the seventh honest.

[![The seven stages, each labelled by what it can prove today.](../static/img/01-bounty-harness-dark.png)](../static/img/01-bounty-harness-dark.png)

## The problem is not finding. It is believing.

When you point an automated hunter at a real programme, it produces leads by the dozen. Most of them are noise: a page that looks like an admin panel, a response that looks like another user's data, a header that looks like a leak. A junior researcher with no reputation to spend cannot afford to send those in. One report that turns out to be a misunderstanding costs more than ten missed bugs, because the triager remembers the name attached to it.

So the harness is built around refusal. Stage five, verify, has four rules and none of them is about cleverness.

The first rule is that scope is a hard boundary, checked in code before a request leaves the machine. The second is that every claim in a report must appear in the evidence file, byte for byte, with a hash. The third is that a control run has to pass first: if I claim I can read someone else's order, I have to prove the same request fails for an order that is mine, on the same build, in the same session. The fourth is a falsifier step whose only job is to kill the finding. It is rewarded for killing, not for confirming.

That last rule came from reading how a real team cut its false positive rate roughly in half: they stopped asking one model to both find and judge, and gave a second pass the job of destroying the first one's work.

## What the memory stage is for

Duplicates are the quiet killer. A hunter that re-reports the same dead end every week looks busy and produces nothing. So the memory stage keeps a coverage ledger: what was tried, against which host, with which payload class, and what the verdict was. Before a lead moves forward, it is checked against that ledger. If it has been killed before, it stays dead unless the new evidence says something the old evidence did not.

This is the least glamorous part of the system and the one I would keep if I had to throw the rest away.

## What is actually built

As of today, on the code at commit d777267: the gate has processed 26 radar leads from a local fixture, killed two planted decoys with written reasons, and passed 14 of 14 authorization cases on a twin application I built specifically to be tested. The test suite reports 482 passing and 8 skipped. A live passive pass against a three-host scope sent 10 requests at a peak of 4 per second under a 5 per second cap, and returned zero leads. [tested, December 1, 2026]

That zero is the honest number and I am not going to dress it up. The machinery works. It has not yet found anything real.

## What is not solved

The recall figure comes from synthetic cases. It measures whether the gate can tell a good finding from a bad one when both are constructed, not whether the hunter can find a bug in software nobody prepared for it. Those are different skills and only one of them has been tested.

The duplicate guard is half wired. The radar stage reads output from a separate feed tool rather than running the feeds itself. And the gate cannot judge impact. It can tell you the evidence is intact and in scope. It cannot tell you the bug matters, which is still a human call, which is why the last stage is a person reading a queue.

## Why the shape matters more than the result

A harness that finds nothing is a bad week. A harness that reports something that is not real is a bad reputation, and reputation is the only capital a new researcher has.

So I would rather ship the boring version: scope checked in code, evidence hashed, control first, falsifier second, duplicates remembered, and a human who presses send. When the first real finding comes, it will come through that gate or it will not come at all.

*Limits: everything above was executed offline on December 1, 2026, except the passive pass, which ran against a three-host scope with permission and returned no leads. No live vulnerability has been confirmed by this system yet. The 14/14 figure is on a test application I wrote, not on a third-party target.*
