# What a quote-only furniture shop needs from its software

*Published December 1, 2026 · Labels: `ENGINEERING`, `PERSONAL_PROJECT`*

The shop does not show prices. That is not a missing feature. It is the business.

Pola Furniture is a family workshop in Egypt that sells ready-made pieces and made-to-order ones. A price before you know the dimensions, the wood, the fabric and the finish is a guess dressed up as a number. So every piece says the same thing: ask for a quote.

Once you accept that, the software's job changes completely. The storefront is not a shop. It is a form that starts a conversation. The product being sold is the quote, and the thing that has to be right is not the photograph on the card. It is the record of what was promised, to whom, at what price, and whether the money arrived.

[![The storefront, the commerce spine, the back office and the ops plane.](../static/img/02-pola-furniture-dark.png)](../static/img/02-pola-furniture-dark.png)

## The spine

An inquiry comes in with a piece, a size, a material, a colour and where the customer heard about the shop. Sales turns it into a written quote, versioned, with totals computed on the server. When the customer accepts, the order freezes a copy of the specification and the price. Editing a product afterwards does not change what was agreed. Payment is confirmed by finance after a person looks at the actual transaction, because a screenshot of a transfer is not a payment and treating it as one is how a small business loses money quietly. Then the workshop moves the order through manufacturing stages to delivery.

Four rules hold that spine together, and all four live in the server, not the screen: permissions, prices, payment state, and the frozen copy. If any of them lived in the browser, the shop would be trusting the customer's device to be honest about money.

## The part nobody photographs

The storefront is what a customer judges. The ops plane is what the family judges, on the day something goes wrong.

It is built from unglamorous pieces: a snapshot of the database and its images on a fixed schedule, the last 14 kept, with images hard-linked so the copies do not eat the disk. An encrypted copy that leaves the host once a day, because a backup on the same machine is not a backup. A disk budget that refuses uploads at the limit and warns the owner at 80 percent. A CI job that runs the tests and a secret scan on every change. An audit log that records who did what. HTTP and log checks on the live host.

None of that appears on the home page. All of it is the reason a shop can be trusted with a deposit.

## Settings that stay empty

The back office has a settings screen for the business name, the workshops, the service area and the policies. It is deliberately empty in the code. No invented address, no made-up delivery window, no fictional warranty.

This is a discipline, not a gap. A system that fills in plausible business facts produces a page that lies to customers, and the lie is discovered at the worst possible moment, usually by the person who paid.

## What is not solved

Customers get no automatic notification. A quote is sent by a person, by hand, over WhatsApp. Public pages still show no price and no real dimensions, which is the single biggest gap for a buyer deciding whether to bother asking. An SEO pre-render branch exists and is tested but is not deployed. The Docker image has never been built. There is no external uptime monitor, so a failure is noticed by a person, not an alert.

Each of those is written down in the repository's status file with the same label system as the diagram: built, tested, planned, or missing. The point of the label is that nobody has to guess which is which at 11 pm.

## The argument

A quote-only business lives or dies on reconstructability. Six months later, someone will ask what was agreed, and the answer has to be a record, not a memory. That is a software problem, and it is solved by refusing to let the screen decide anything that involves money.

The storefront is the part customers see. The frozen copy, the audit log and the daily backup are the part that makes the quote worth trusting.

*Limits: Pola is live on free hosting with real customers. Login and authenticated flows were verified on a staging copy of the same build, not on production. No revenue, conversion or growth claim is made here, and none was measured.*
