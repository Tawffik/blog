# A portfolio is a set of claims. Label every one.

*Published December 1, 2026 · Labels: `CAREER`, `PERSONAL_PROJECT`*

A stranger gives your site about two minutes. In that time they are not reading, they are checking. Does this person actually do the thing the page says, or did they learn the vocabulary and stop there?

Most junior security portfolios fail that check for a reason that has nothing to do with ability. The claims cannot be verified. "Experienced in web application security." Experienced compared to what, verified by whom, visible where? A reader with no way to check has only two options: believe it or discount it. Most discount it.

So the rule I built the site around is simple. A page may only claim what a reader can check in one click. Where the check does not exist yet, the page says so, in the same size type as everything else.

[![Pages, writing, repos and the knowledge base underneath them.](../static/img/03-personal-site-dark.png)](../static/img/03-personal-site-dark.png)

## Three layers, not one

The pages are the front. Home says what I do in one sentence and links to the piece of work that shows it. Work lists projects with one line each on what they are. Casebook is where a real engagement would go. Gym is the test application I built to practise against, and it says so. Process explains how I work. Contact is an email address, nothing else.

The writing is the second layer, and it is where the checking actually happens. Every post carries evidence tags: `[tested]` for something I ran myself, with the date, and `[documented]` for something I read in an external record, with the locator. A number without a tag does not go in. That rule is annoying and it is the reason the posts are worth reading.

The repositories are the third layer, and they are the only layer that cannot be argued with. A test suite either passes or it does not. A demo either runs offline or it does not.

## What "labelled" looks like in practice

One repo is a runnable authorization bench: four cases, a control that must pass first, a verdict per case, and a CI job that checks the bench against itself. Clone it and it runs. That is a claim a reader can settle in five minutes.

Another is a showcase skeleton, and the README says skeleton. It is a sanitized public subset of a private pipeline, not the pipeline. Saying that out loud is worth more than the extra credibility a vaguer description would buy, because the reader who knows the difference is exactly the reader I want.

The knowledge base is 333 standalone hunting skills exported from my notes. It proves coverage of a topic, not skill at it. So it is labelled as coverage, and it sits under the writing rather than in the list of projects.

## Live, built, planned

The diagram has three states and the site uses the same three. Live means a stranger can open it now. Built means the work exists and has not shipped. Planned means it is an intention.

Today the site is honest in an uncomfortable way: the new version is live, 55 pages and 21,605 words with zero broken links, with the knowledge base linked underneath it. The blog and the portfolio page are live. The proof layer is still partial, because the bench is staged and not yet published.

A site that admits "built, not yet published" reads as more credible than one that quietly implies everything is finished, and it is also easier to keep true. The label changes when the work changes, not when the writing gets ambitious.

## Why honesty is a rendering rule

It is tempting to treat this as a personality trait, something you either have or do not. It is not. It is a rule in the build: every block on every page has a status, and a status has to be one of the three, and a claim without a link has to say what it is instead.

That rule survives a bad week. When there is no finding to show, the page does not need to invent one, because the label for "not yet" already exists and looks normal.

## What is not solved

There is no case study from a live engagement, because there has not been one. The casebook section is a shell waiting for its first entry, and the first entry has to come from real work with permission, not from a writeup of a lab. The knowledge base is not mapped to published articles yet, so the promise that it feeds the writing is only half true. And the new site still needs a push.

Those are the three honest gaps. Naming them is not modesty. It is the same rule as the evidence tags, applied to the person rather than the post.

*Limits: page counts and word counts come from the site build on December 1, 2026. The deployment state was checked the same day. No client, engagement or professional experience is claimed anywhere in this post.*
