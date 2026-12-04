# Devpost — step 3 "Additional info": answer sheet

Work down the page. Short answers first, then the two essays to paste.

---

## Fields

| Field | Answer |
| --- | --- |
| **Sponsor / Special Prizes** | ✅ **Best Student Project: Resurrection** — *only that one*. Not Best Startup, not Ghost of Kiroween Past, not Kiro Crew App, not the Frankenstein / Skeleton Crew / Costume Contest student prizes (wrong category). |
| **Submitter Country of Residence** | **India** — eligible; it is not on the excluded list |
| **Age of majority** | ✅ tick. You are 20; majority in India is 18 |
| **Eligible jurisdiction** | ✅ tick |
| **Category** | **Resurrection** |
| **Public GitHub repo URL** | `https://github.com/kingxjayant/deadletter-kiroween-2026` |
| **Working demo URL** | `https://kingxjayant.github.io/deadletter-kiroween-2026/` |
| **Were you registered for Kiroween 2025?** | **No** — answering "yes" to chase $2,000 and failing verification is far worse than skipping it |
| **Submitter Type** | **Individual** (student) |
| **Employee of AWS (sponsor)?** | **No** — "yes" = disqualified |
| **How much did this hackathon help you develop new skills?** | Answer honestly. If the spec-driven work and Reed–Solomon maths were new to you — which the repo shows — "a great deal" is accurate |
| **How likely to use Kiro again?** | Your honest call |

### Bonus Prizes ("Which Bonus Prizes are you entering?")

- ✅ **Best Student**
- ☐ Startup — no company, no site
- ☐ Best Kiro Crew App — `crew-app/` is a starter, not a published repo
- ☐ Social Blitz — only after the post exists and starts with `#KiroweenHackathon26`
- ☐ Blog Prize — only after a public post exists

You can come back and tick Social Blitz / Blog later, right up to the deadline.

---

## ⚠️ The one problem on this page: "student email"

The rule reads: *"must provide LinkedIn profiles, student emails, year and degree, and
school name — all items are required to qualify."*

**Your college issues no student email.** So "Best Student" as literally written is
not fully satisfiable. Do not fake an email — that is worse than not qualifying.

**Best play:** still tick the bonus, and in the confirmation box state the
situation plainly and offer the proof you actually have. Organisers can then
decide; a transparent near-miss costs nothing, whereas a fake `@marwari…`
address is a credibility risk that can taint the whole entry.

Paste this in the Best Student confirmation box:

```
I am a full-time student attending classes at Marwari College, Ranchi (Ranchi
University), Jharkhand, India — B.Sc. Artificial Intelligence & Machine Learning,
1st year, Semester 2, session 2025–2028. LinkedIn:
https://in.linkedin.com/in/jayant-kumar-a180a6362

Marwari College does not issue institutional email addresses to students, so
there is no student email address I can provide — my contact address is
jayant.explains.ai@gmail.com, the same one on my Devpost account. I can supply a
scan of my college ID card and my admission receipt as enrolment proof whenever
the organisers request it. I would rather flag this limitation than invent an
address.
```

Keep `IDCARD.jpg` private; upload only if asked.

---

## Testing instructions (judges only — paste as-is)

```
No account, credentials, API key or installation is needed.

1. Open https://kingxjayant.github.io/deadletter-kiroween-2026/
2. Press "▶ One-click demo" (top right). It composes a message, commits it to a
   14-strip tape, tears 6 of the 14 strips, then resurrects the message and ends
   on "VERIFIED · SHA-256".
3. To drive it manually: write a message → "Commit to the paper tape" → click
   strips to tear them → "Resurrect from surviving strips" → "Resurrect".
4. Optional: samples/hello.deadletter in the repo is a real tape you can load
   through the ".deadletter file" input.
5. Anything below 8 surviving strips returns "UNRECOVERABLE" with the exact
   number of additional strips needed — this is intended behaviour, not a bug.
6. Works offline after the first load (service worker). No network calls, no
   analytics, no external fonts at runtime.
```

---

## ESSAY 1 — "Explain how your project meets the main technology requirement"

Paste as-is. It names every Kiro surface **and** separates what was observed from
what is configured — which is what the question is asking for, and which is
verifiable in the repo.

```
Kiro was used as the engineering environment for a spec-driven build, and the
repository carries the configuration to prove it. I am separating what Kiro
actually did in a session from what is committed and runnable but not yet
exercised, because the difference is checkable by a judge.

KIRO PRODUCTS USED IN A REAL SESSION

- Kiro IDE (Free plan) — session on 23 Nov 2026, 0.76 credits, 1m 16s, one file
  changed. I asked Kiro to review the Cauchy Reed–Solomon codec against
  .kiro/specs/deadletter-codec. It verified that the sha16 fingerprint function
  hashes the message BEFORE zero-padding, so two messages differing only in
  trailing zero bytes cannot collide — a real integrity gap it identified from
  reading the code and the spec. It then authored an edge-case test in
  tests/codec.test.mjs that round-trips a Nagpuri + emoji message using only 8 of
  14 strips, asserting exact text recovery, SHA-256 verification, 6 lost tiles
  and UTF-8 byte equality.
  Evidence: docs/evidence/kiro-01-chat-and-credits.png (chat + credit meter),
  kiro-02-diff.png (the one-file diff), kiro-03-settings.png (Kiro Settings
  pane), logged in docs/KIRO_EVIDENCE.md.

KIRO ARTIFACTS COMMITTED AT REPO ROOT (/.kiro, not gitignored)

- Specs (2) — .kiro/specs/deadletter-codec and .kiro/specs/haunted-ui, each with
  requirements.md (EARS — "WHEN … THE System SHALL …", "FOR ANY …"), design.md and
  tasks.md. The 18 EARS clauses produced six correctness properties P1–P6; P1 is
  literally "for any message and any valid (k,n), any subset of k tiles decodes to
  the exact original", which is what forced an MDS construction instead of a
  "usually works" scheme.
- Steering (5) — .kiro/steering/: product.md, tech.md, kiroween-compliance.md
  (always-on), codec-rules.md and design-system.md (fileMatch on the codec and
  UI). codec-rules.md encodes the GF(2^8) invariants and the tile format;
  kiroween-compliance.md puts the Official Rules in context every turn so the
  agent cannot "helpfully" gitignore /.kiro or claim encryption.
- Hooks (4) — .kiro/hooks/: npm test after saves on source/tests/tools;
  npm run test:pbt on codec changes; a PreToolUse compliance reminder plus a
  SessionStart audit; and a Stop-time docs-sync nudge.
- MCP — .kiro/settings/mcp.json registers a local stdio server
  (tools/mcp/deadletter-mcp.mjs, zero dependencies) exposing encode_message,
  decode_tiles, gf_explain, audit_submission and list_correctness_properties, so
  the agent can build and destroy a tape and verify the k-of-n property from chat
  instead of reasoning about it. .github/workflows/ci.yml smoke-tests that server
  on every push, so the integration is executed, not just declared.
- Custom agents (2) — .kiro/agents/codec-reviewer.md (read-only, spec + invariants
  + PBT, forbidden from claiming a test passed without its output) and
  submission-auditor.md (checks the submission against the rules).
- PBT — tests/pbt.test.mjs implements P1–P6 with fast-check: generated messages ×
  random k-of-n subsets, erasure cases, tile-integrity cases, field-law and
  Cauchy cases. Kiro's own docs describe PBT as evidence rather than proof, which
  matches how it is used here: the MDS theorem is the proof, the property tests
  guard the implementation.
- Power — powers/deadletter-codec/ is a local knowledge power (POWER.md plus GF
  steering and a submission checklist) so the codec expertise loads on demand
  instead of occupying context during UI work.

WHAT WAS NOT EXERCISED — disclosed rather than claimed

The session above ran on a college lab PC where the workspace .kiro folder did not
load (visible in kiro-03-settings.png: Specs, Agent Hooks and MCP Servers empty,
Agent Steering showing only the built-in global skills), with no shell access
(host policy blocked the terminal) and no git installed, so no Kiro-authored
commit or PR exists yet. Consequently the hooks have not been observed firing,
Kiro's Correctness view was not run, the MCP server has not been called from Kiro
chat, the powers package was not installed, and the Crew starter was not
published. docs/KIRO_EVIDENCE.md lists each of these as "not yet exercised"
rather than asserting them. The committed fast-check suite is the evidence used
for the six properties, and it runs in CI on every push.

Manual equivalent of the hooks, which a judge can run in one command: npm test
(27 tests) and npm run test:pbt. The rules gate is executable too: npm run
audit:submission (12/12).
```

---

## ESSAY 2 — "Disclose any pre-existing code or work you used"

```
No boilerplate, starter kit, scaffold generator or template was used. Every file
in the repository was written for this project during the submission period.

Third-party libraries (standard dependencies, listed with licences in NOTICE):
- qrcode-generator 2.0.4 (MIT) — QR SVG generation, bundled at build time.
- jsQR 1.4.0 (Apache-2.0) — optional camera / QR-image decoding, vendored
  verbatim with its licence.
- fast-check ^4.3.0 (MIT), esbuild (MIT), jsdom (MIT) — development and test
  tooling only, not shipped to users.
- Noto Sans Devanagari, subset to a 61 KB WOFF2 (SIL OFL 1.1) — self-hosted so
  Hindi/Nagpuri renders offline with no remote font fetch. Licence text is in
  web/assets/Noto-LICENSE.txt.

AI assistance, disclosed in docs/PROVENANCE.md: the initial scaffold, GF(2^8)
arithmetic, Cauchy codec, tape format, UI, test suites and CI/Pages workflows were
produced in an AI coding-agent session with human review on 12 Nov 2026; Kiro IDE
then reviewed the codec and authored one edge-case test on 23 Nov 2026. No code,
design or writing from Kiroween 2025 or from any earlier personal project was
reused. The Devanagari/Nagpuri message text is my own writing.

Mathematical basis: the systematic Cauchy Reed–Solomon construction and its
super-regularity (MDS) property are standard coding theory; the implementation is
original. Kiro's documentation informed the workflow, not the maths.
```

---

## After "Save & continue"

Step 5 is **Submit**. A saved draft is not an entry — press Submit, then you can
still edit until 3:30 AM IST. Once submitted, double-check on your public project
page that the gallery, video and links render.
