# Two implementations, one auth pipeline: a check-by-check comparison

*Published December 1, 2026 · Labels: `SECURITY_RESEARCH`, `EVIDENCE_REVIEW`*

Rewriting a service in another language is the easy part. Knowing the rewrite behaves the same is the hard part. The usual answer is to shadow real traffic: send the same requests to the old and the new code, compare the answers, and chase every mismatch until the differences are explained. That works, and it needs production traffic that I do not have.

I spent part of one night looking at LiteLLM, an open-source LLM proxy, whose JWT authentication was just ported from Python to Rust. I was hoping for an access-control bug and did not find one. With nothing to shadow, the only instrument left was reading both implementations side by side and comparing them check by check. What came out is a table, with a verdict on each row.

## Why ports are where bugs live

LiteLLM's JWT auth used to be Python. In late November 2026 it was ported to a Rust crate called `gateway-auth-core`, and the Python module now only builds a request and calls into it. Python code accumulates checks over years: a missing claim here, an odd string format there, a fix for a bug report from two summers ago. Whoever writes the second version has to find every one of those. A check that exists in the old code and not the new code does not fail any test, because nobody wrote a test for a check they did not know about.

So the question I asked was narrow. For each thing the Python version refuses, does the Rust version refuse it too?

## The method

The repository no longer contains the Python original, so I took the last released one. I downloaded the `litellm` 1.111.1 wheel from PyPI and read `proxy/auth/handle_jwt.py` (3,149 lines). I read the Rust side from a clone of the main branch at commit `dce974f` (30 November 2026).

Then I did three things for each area:

1. List every place the Python code can refuse a request.
2. Find the matching refusal in Rust, by message text and by logic.
3. Read both bodies, not just the names, and write down any difference.

Nothing was run against anyone's server. This is source reading only.

## The table

| Check | Python 1.111.1 | Rust | Verdict |
| --- | --- | --- | --- |
| ID-JAG token refused as a bearer token | `auth_jwt` | `verify.rs` | Equivalent |
| `exp`, `nbf`, `iat`, integer checks, leeway | PyJWT defaults | Rewritten to follow PyJWT's order and quirks, with tests | Equivalent |
| `aud` and `iss` from environment, off when unset | `_build_decode_kwargs` | `verify.rs`, test `unscoped_ignores_aud` | Equivalent |
| Per-issuer audience required unless explicitly disabled | `_get_decode_options` | `verify.rs`, test `an_issuer_without_audience_needs_the_opt_out` | Equivalent |
| Internal `_litellm_*` claims stripped from the token | Both decode paths | `without_internal_claims` on both paths | Equivalent |
| `crit` and `b64` header handling | PyJWT | `reject_unprocessed_extensions` | Equivalent or stricter |
| Signing algorithm whitelist | RS/PS/ES 256-512 and EdDSA, no HS | Chosen from the key type and curve | Not equivalent, fails closed |
| Set of refusals (role/route, role/model, scope/model, no team, header team, email domain, agent routes, and so on) | `JWTAuthManager` raises | One error variant per raise, same message text | Every Python refusal has a Rust counterpart |
| `email_verified` as a bool or the text "true"/"false" | `read_email_verified` | Same match in the gateway host | Equivalent |
| Email fallback links only a not-explicitly-unverified email, and only to an unlinked row when an SSO id exists | `_get_fuzzy_user_object` | `email_match` in the user repository | Equivalent |

The email fallback row is worth a note. A fix for exactly that behaviour was published as an advisory on 24 November. The Rust side carries the same rule, so the fix did not get lost in the move.

## The one real divergence

Python accepts tokens signed with `ES512`. It lists it in its supported algorithms, and a P-521 key works. The Rust code picks the algorithm from the key itself: an RSA key allows the RS and PS families, a P-256 key allows `ES256` only, a P-384 key allows `ES384` only, an Ed25519 key allows `EdDSA`. A P-521 key, or a secp256k1 key, is refused with the message that the gateway cannot verify it.

That is a difference, and I am marking it "not equivalent". It is also the safe kind of difference. The Rust side rejects something the Python side allowed. An identity provider that signs with ES512 would see logins fail after the switch. That is an availability problem for those operators, not a way into anyone's account. The same logic covers the stricter curve binding: only the identity provider holds the private key, so accepting a few more algorithm and curve pairings, as Python does, does not let an attacker mint a token.

## One behaviour that is the same in both

If the `email_verified` claim is something other than a boolean or the text "true" or "false", both versions read it as unknown, and unknown is treated as acceptable for the email fallback. That only matters if an identity provider sends values like `0` or `"no"`. It is identical in both languages, so it is not a porting gap, and I would not report it. It is the maintainers' documented behaviour.

## The limits

I want these to be as visible as the table.

- **The baseline is a release.** PyPI 1.111.1 is not the exact commit before the port. Anything changed between that release and the port is not in my baseline.
- **Several areas are not compared yet.** I did not compare team resolution and the `x-litellm-team-id` header logic, the route and model checks for role-based access, the mapping from a JWT to a virtual key, the managed-agent paths, or the operator's custom validation hook. Team resolution is the largest of these: its Rust file alone is about 1,300 lines. A missing check is more likely to hide there than in token verification, which the Rust authors tested heavily.
- **Nothing was executed.** I could not run the proxy. It needs a database and an enterprise package that pip could not fetch in my sandbox. The Rust crate has its own tests, and the next step is to run them and then feed identical tokens to both implementations.

## What the table cannot catch

A table built from reading code finds differences in logic. It cannot find anything that only shows up under real data and real concurrency: a token shape no test thought of, a race between two requests, a cache that behaves differently under load. Shadowing real traffic finds those, and I cannot do it.

## Why a table of "equivalent" is better than a guess

Shadowing tells you that behaviour differs. A check table tells you where it will differ and why, before anyone sends a request. It is the cheaper instrument, and the one available to a single person with no production traffic. It also has a second use: the rows it cannot settle tell you what the real traffic should be asked about.

When you hunt for a bug and come back empty, there is a pull to dress up a weak candidate. I looked at one that night, a budget-increase endpoint that any plain API key can reach. The tests showed the maintainers had made exactly that choice on purpose. If I had reported it, I would have spent a maintainer's time and some of my own credibility.

A comparison table does not have that problem. Each row says what I read, what I found, and how sure I am. A row that says "equivalent" is a small claim that someone else can check in minutes. A row that says "not equivalent" points at an exact place. The rows I did not fill in are listed as not done, not left out. If a real gap turns up in them, it will arrive with its evidence attached: the Python check, the missing Rust counterpart, and the case that separates them.
