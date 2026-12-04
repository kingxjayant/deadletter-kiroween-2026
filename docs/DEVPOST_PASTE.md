# DEVPOST — paste-ready submission

Fill only the three URLs marked `<<…>>`. Everything else is final copy.
Deadline: **5 Dec 2026, 3:30 AM IST**. Submitted projects can be edited until then.

---

## Project name

```
THE DEAD LETTER OFFICE
```

## Elevator pitch (one line, ≤200 chars)

```
Send a message where the internet cannot go. Print it on paper, tear half of it away, and any 8 of the 14 strips still resurrect the exact message — verified, not guessed.
```

## Category

```
Resurrection
```

## Links

| Field | Value |
| --- | --- |
| GitHub repo | `https://github.com/kingxjayant/deadletter-kiroween-2026` |
| Live app | `https://kingxjayant.github.io/deadletter-kiroween-2026/` |
| Demo video (public YouTube, <3 min) | `<<YOUTUBE_URL>>` |
| Blog post (optional bonus) | `<<BLOG_URL>>` |
| Social post (optional bonus) | `<<SOCIAL_URL>>` |

## Built with

```
javascript, html, css, node.js, kiro, reed-solomon, erasure-coding, gf-256, qr-code, service-worker, github-pages, github-actions, property-based-testing, fast-check, esbuild, playwright
```

---

## Inspiration

I live in Jharkhand. When a flood or a network shutdown hits, the reliable way to
move information is still a person carrying paper — forms, prescriptions,
attendance sheets, exam notices. A message on a phone is only as good as the
tower it happens to be near.

So I asked a narrower, testable question: can paper carry a message **and prove
it arrived intact**, even after it has been torn, folded, rained on, or split
between three people? The paper telegram isn't a nostalgic costume here — it is
the transport that still works. The engineering problem is making it survivable,
not merely printable.

## What it does

DEAD LETTER takes any Unicode message and turns it into a printable **paper tape
of 14 strips**. Each strip carries a QR code *and* the same payload as grouped
telegram letters, so a strip with a ruined QR can still be typed in by hand.

The payload is encoded with a **systematic Cauchy Reed–Solomon code over GF(2⁸)**,
so the tape is not a copy — it is a redundant set of equations. Any **8 of the 14
strips** reconstruct everything. Tear six away at random and the message still
comes back, byte-for-byte, with a `VERIFIED · SHA-256` stamp. Drop below 8 and it
refuses and tells you exactly how many more strips it needs. It never guesses.

Everything runs in the browser tab. **No server, no account, no API key, no
network call, no AI at runtime.** After the first load a service worker makes it
work fully offline, so it functions on the device and in the place it was built
for: a disconnected one.

## How we built it

- **Codec** — `web/src/gf256.mjs` and `web/src/codec.mjs`: GF(2⁸) arithmetic
  (AES polynomial `0x11d`), a Cauchy matrix `C[i][j] = 1/(xᵢ ⊕ yⱼ)` whose every
  square submatrix is invertible, systematic encoding, and decoding by
  inverting the k×k submatrix built from whichever strips survived.
- **Integrity** — CRC-32 per strip rejects unreadable characters; a SHA-256
  fingerprint in every strip header proves the resurrected bytes are the
  original. A wrong tape fails loudly instead of producing plausible garbage.
- **Intake** — four independent paths so no single one can break the demo: paste,
  `.deadletter` file, QR image upload, and live camera (jsQR). The camera path
  needs HTTPS and permission; the other three need neither.
- **Verification** — 27 tests including a `fast-check` property suite covering
  the six correctness properties, plus real-browser checks in headless Chromium
  on desktop and mobile.
- **Delivery** — a static bundle, GitHub Actions CI, and GitHub Pages. The app is
  live and the deploy is reproducible.

## Challenges we ran into

- **"Usually decodes" is not a guarantee.** An early XOR-based scheme recovered
  *most* random subsets — which is exactly the kind of bug that survives testing
  and dies in a live demo. Writing the requirement as *any* k of n forced a
  genuine MDS construction.
- **Silent corruption.** Without checks, a torn strip that still parses produces a
  confidently wrong message. CRC-32 plus SHA-256 turned that into a refusal.
- **QR density.** Long messages pushed the strips past what a phone camera can
  read. The planner now raises k automatically so each strip stays under 900
  bytes and stays printable.
- **Real-browser testing caught what unit tests could not.** Devanagari rendered
  as tofu boxes until a font subset was bundled locally (no CDN, so it works
  offline); a placeholder panel lingered over the result because `[hidden]` was
  being overridden; an emoji had no glyph. All three were found by screenshotting
  the actual page, not by asserting on the DOM.

## Accomplishments that we're proud of

- A mathematically honest codec: **any** 8 of 14, verified with property-based
  testing over random subsets rather than one lucky example.
- It refuses to lie. Corrupt a strip and it says `REFUSED`, not something plausible.
- Paper that is genuinely dual-channel: machine-readable QR *and* human-readable
  telegram letters, both real.
- Hindi/Nagpuri survives the round trip byte-for-byte, on a phone, offline.
- `npm test` → 27/27, `npm run audit:submission` → 12/12, CI and Pages green.
- Every screenshot in `docs/evidence/` is a real rendering of the deployed app.

## What we learned

The word **"any"** is the whole design. Writing the requirement as an EARS clause
before writing code is what turned "probably works" into a construction with a
proof. And the most useful defect I found came from reading the diff of a test
rather than running it: my own test kept only the eight systematic strips, which
needs no matrix inversion at all — the easy path dressed up as the worst case. I
added a 4-source + 4-parity case that actually forces the solve. Both pass.

## What's next

- Multiple tapes chained for messages over 8 KB.
- A real print-to-A4 imposition so one sheet holds a full tape.
- Field test with a school or health worker in Ranchi, where the offline path is
  not hypothetical.
- Feeding damaged strips back in as *erasures* rather than dropping them, which
  would push usable redundancy past the current 8-of-14.

---

## Kiro usage (required write-up)

Kiro and a general coding agent were both used, and the split is stated plainly
rather than blurred:

- **Kiro IDE (Free plan)** — session on 23 Nov 2026, 12:16, **0.76 credits, 1m 16s,
  1 file changed**. Kiro reviewed the codec implementation and the
  `.kiro/specs/deadletter-codec` spec, verified that the `sha16` fingerprint is
  computed over the **pre-padding** message bytes (so two messages differing only
  in trailing zeros cannot collide), and authored an edge-case test that round-trips
  a Nagpuri + emoji message through 8 of 14 strips. Evidence screenshots are
  committed in `docs/evidence/kiro-01-chat-and-credits.png`, `kiro-02-diff.png`
  and `kiro-03-settings.png`; the session log is `docs/KIRO_EVIDENCE.md`.
- **Committed `.kiro/` configuration** — two specs with EARS requirements,
  designs and task breakdowns; five steering docs; four hooks; a local stdio
  **MCP server** (`encode_message`, `decode_tiles`, `gf_explain`,
  `audit_submission`, `list_correctness_properties`) that CI smoke-tests on every
  push; and two custom read-only agents.
- **Honest limits, also documented:** that Kiro session ran on a lab PC with the
  `.kiro` folder not loaded (visible in the settings screenshot), no shell access
  (host policy blocked `execute_pwsh`), and no git, so no Kiro PR exists. The
  hooks, Correctness view, powers and Crew starter have **not** been observed
  running, and `docs/KIRO_EVIDENCE.md` lists them as unproven instead of claiming
  them. The initial scaffold and codec were built with an AI agent under human
  review; `docs/PROVENANCE.md` records the exact split.

## Try it out (judge instructions)

No account, credentials, API key or install needed:

1. Open `https://kingxjayant.github.io/deadletter-kiroween-2026/`
2. Press **▶ One-click demo** (top right). It composes a message, commits it to a
   tape, tears 6 of the 14 strips, and resurrects it — ending on
   `VERIFIED · SHA-256`.
3. To drive it yourself: write a message → *Commit to the paper tape* → click
   strips to tear them → *Resurrect from surviving strips* → *Resurrect*.
4. Optional: `samples/hello.deadletter` in the repo is a real tape you can load
   through the file input.
5. Locally: `npm ci && npm run build && npm run serve`, or just open
   `public/index.html`. Tests: `npm test` (27) and `npm run test:pbt`.

## Bonus prizes to tick

- ☑ **Best Student Project — Resurrection** ($1,500 + 1-year Kiro Pro Max)
- ☑ Best Demo (automatic)
- ☐ Blog Prize / Social Blitz — only if those URLs above are real and public
- ☐ **NOT** Ghost of Kiroween Past — you did not register for 2025
- ☐ **NOT** Best Kiro Crew App — `crew-app/` is a starter, not a published repo
- ☐ **NOT** Best Startup — no company, no site
