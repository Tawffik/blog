# From zero to a first CVE: the routes that are actually open

*Published December 1, 2026 · Labels: `SECURITY_RESEARCH`, `CAREER`*

I have a hunting harness and zero real findings. The harness runs: seven stages, a verify gate that kills decoys, a memory stage that catches duplicates, a human queue that never submits anything by itself. All of it proven on a synthetic gym. None of it proven on software anyone else ships.

So I spent a night reading instead of building. The question: how does a person with no reputation and no budget get from "tool built, nothing found" to a first public artifact that a stranger can verify? Here is what I found, with the sources, including the part where my first plan turned out to be dead.

## Four people, four first artifacts

**James Julich** was building an app and used a small auth library called better-auth. He noticed the email verification endpoint accepted any callback URL, because the validation middleware only ran on POST routes and this route was a GET. He emailed the maintainer, the fix and a GitHub security advisory shipped the next morning, and GitHub issued CVE-2024-56734 from the advisory. No platform, no invitation, no money spent. His writeup: https://jamesjulich.me/blog/getting-my-first-cve/

**Guy Shavit** wanted a first CVE after his OSCP and picked WordPress plugins, because the source is free to download and the target pool is enormous. He deliberately chose a plugin with moderate installs and a history of CVEs, and found database backups sitting in a public directory with no access control. He reported to Wordfence, which is an official CVE Numbering Authority, and they validated it and issued CVE-2025-4222. No bounty. A CVE and a writeup. His story: https://www.guyshavit.com/post/cve-2025-4222

**Dan McInerney** wrote the guide I started with: use a tool to get leads, then do the work by hand. His rule is blunt: do not paste tool output into a report. Run the project, prove the bug with curl or Burp, and only then contact the maintainer. Reports that skip the manual proof get rejected, and future reports get rejected faster. The guide: https://blog.huntr.com/hunting-with-vulnhuntr-getting-your-first-cve

**khanhdlq** wrote the most useful account I found, and the one that killed my plan. In June 2026, days before huntr closed its open-source program, he picked NLTK, traced untrusted input through the source, and filed three reports in under twelve hours with help from an AI assistant. All three were marked valid, $1,625 total. The part that matters is the method, not the money. He kept three note groups: what is confirmed, what I think is happening, what still lacks evidence. He rebuilt the lab clean before submitting, to rule out lucky state. He dropped a finding that reproduced perfectly but crossed no security boundary. He dropped another when a pull request showed someone had found it first. And he credited the AI for lab setup and duplicate search, while every conclusion was rerun by hand. His account: https://losec.io/blog/the-final-days-of-huntr-oss

## The door I planned to use is closed

My plan was huntr first: AI/ML Python projects, free to join, CVEs issued. That program no longer exists. huntr stopped accepting new open-source submissions on June 30, 2026 and locked everything on July 31. Huntr 2.0 is a challenge arena where you attack sandboxed AI agents, run by Palo Alto Networks, which acquired huntr in July 2025. The announcement: https://blog.huntr.com/huntr-2-0-faq

This is worth saying plainly because most "how to get your first CVE" guides still point at huntr. The targets are still there. The front door moved.

## What is actually open, and what is not

Open to anyone tonight, free, no track record needed:

- **GitHub Security tab.** Any public repo with private vulnerability reporting enabled takes a report from anyone: summary, details, proof of concept, impact. There is even a checkbox to disclose that AI assisted. GitHub credits you on the advisory, and the maintainer can request the CVE from it. That is the exact route Julich used.
- **WordPress plugins via Wordfence.** Shavit's route. Source is free, testing is local, Wordfence triages and issues the CVE.
- **Direct to the project under its published policy.** Django takes reports at security@djangoproject.com and has an explicit section on AI-assisted reports: disclose which tools you used and verify the bug is real and reproducible. vLLM has a submission form and promises reporter credit. Node.js runs a public HackerOne program with no bounty but with CVE credit. curl still accepts reports and still publishes credited CVEs, 239 and counting, even after ending its bounty.

Not open to me tonight: private bug bounty programs, which are invite-only. Big-vendor programs like Google's, which are technically open but a hard place for a first finding. Conference talks, which take months. Anything that costs money I do not have.

## The section that separates a report from the flood

Every maintainer I read said the same thing in different words. curl ended a seven-year bounty program because AI-generated noise dropped its confirmed-report rate below five percent. Django now makes you disclose AI use in writing. GitHub built the disclosure checkbox into the form.

So the artifact is not the bug. The artifact is the section of the report that says: here is how this was found, here is what the tool did, here is what I then verified by hand, in a clean environment, twice. khanhdlq's three valid reports had that shape. The thousands of rejected ones do not.

That happens to be the thing my harness is built to produce. A finding only reaches me after a control passes, a falsifier fails to disprove it, and the evidence is sealed. I used to think of that as internal plumbing. After tonight I think it is the product.

## The lane

I am going to read source in AI/ML Python projects with real user counts and recent auth changes, starting with the ones whose own advisory history is broken access control, my strongest class. Reports go through each project's own door: GitHub advisory, or the program its policy names. In parallel, WordPress plugins via Wordfence, because Shavit's route has the highest odds for a first CVE and needs nothing but time.

First report or first rejection, whichever comes, gets published here with the timeline. A public ledger of attempts, including the failures, is the one thing on this list that nobody can buy.
