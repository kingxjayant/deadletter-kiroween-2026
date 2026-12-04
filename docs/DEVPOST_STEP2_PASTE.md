# Devpost — step 2 "Project details": paste-ready

Page order on Devpost: **About the project → Built with → Try it out links →
Image gallery → Demo video URL**. Fill down the page in that order.

Everything below is final copy. No placeholders except the YouTube URL, which
only you can create.

---

## 1. About the project

Paste this whole block. It is Markdown and Devpost will render the headings,
lists and the one LaTeX formula.

```markdown
### Inspiration

I live in Jharkhand. When a flood or a network shutdown hits, the reliable way to
move information is still a person carrying paper — forms, prescriptions,
attendance sheets, exam notices. A message on a phone is only as good as the
tower it happens to be near.

So I asked a narrower, testable question: **can paper carry a message *and prove
it arrived intact*, even after it has been torn, folded, rained on, or split
between three people?** The paper telegram is not a nostalgic costume here — it
is the transport that still works. The engineering problem is making it
survivable, not merely printable.

### What it does

DEAD LETTER takes any Unicode message and turns it into a printable **paper tape
of 14 strips**. Each strip carries a QR code *and* the same payload as grouped
telegram letters, so a strip with a ruined QR can still be typed in by hand.

The payload is encoded with a **systematic Cauchy Reed–Solomon code over
GF(2⁸)**, so the tape is not a copy — it is a redundant set of equations. The
coefficient matrix is $C[i][j] = \frac{1}{x_i \oplus y_j}$ over GF(2⁸), whose
every square submatrix is invertible. Any **8 of the 14 strips** reconstruct
everything. Tear six away at random and the message comes back byte-for-byte,
stamped `VERIFIED · SHA-256`. Drop below 8 and it refuses, and tells you exactly
how many more strips it needs. It never guesses.

Everything runs in the browser tab. **No server, no account, no API key, no
network call, no AI at runtime.** A service worker makes it work fully offline
after the first load — on the device and in the place it was built for: a
disconnected one.

### How I built it

- **Codec** — `web/src/gf256.mjs` and `web/src/codec.mjs`: GF(2⁸) arithmetic
  (AES polynomial `0x11d`), systematic Cauchy encoding, and decoding by
  inverting the k×k submatrix built from whichever strips survived.
- **Integrity** — CRC-32 per strip rejects unreadable characters; a SHA-256
  fingerprint carried in every strip header proves the resurrected bytes are the
  original. A wrong tape fails loudly instead of producing plausible garbage.
- **Intake** — four independent paths so no single one can break the demo: paste,
  `.deadletter` file, QR image upload, and live camera (jsQR). The camera needs
  HTTPS and permission; the other three need neither.
- **Verification** — 27 tests, including a `fast-check` property suite for the
  six correctness properties, plus real-browser checks in headless Chromium on
  desktop and mobile.
- **Delivery** — static bundle, GitHub Actions CI, GitHub Pages. The deploy is
  reproducible from the repo.

### Challenges I ran into

- **"Usually decodes" is not a guarantee.** An early XOR-based scheme recovered
  *most* random subsets — exactly the bug that survives unit testing and dies in
  a live demo. Writing the requirement as *any* k of n forced a genuine MDS
  construction.
- **Silent corruption.** Without checks, a torn strip that still parses produces
  a confidently wrong message. CRC-32 plus SHA-256 turned that into a refusal.
- **QR density.** Long messages pushed strips past what a phone camera can read.
  The planner now raises k automatically so every strip stays under 900 bytes.
- **Real-browser testing caught what unit tests could not.** Devanagari rendered
  as tofu boxes until I bundled a font subset locally (no CDN, so it still works
  offline); a placeholder panel lingered because `[hidden]` was being overridden;
  an emoji had no glyph. All three came from screenshotting the actual page.

### What I'm proud of

- A mathematically honest codec: **any** 8 of 14, checked with property-based
  testing over random subsets instead of one lucky example.
- It refuses to lie. Corrupt a strip and it says `REFUSED`, not something plausible.
- Paper that is genuinely dual-channel: machine-readable QR *and* human-readable
  telegram letters, both real.
- Hindi/Nagpuri survives the round trip byte-for-byte, on a phone, offline.
- `npm test` → 27/27, `npm run audit:submission` → 12/12, CI and Pages green.

### What I learned

The word **"any"** is the whole design. Writing the requirement as an EARS clause
before writing code turned "probably works" into a construction with a proof.

And the most useful defect I found came from reading a diff rather than running
it: my own test kept only the eight *systematic* strips, which needs no matrix
inversion at all — the easy path dressed up as the worst case. I added a
4-source + 4-parity case that actually forces the solve. Both pass.

### How Kiro was used

Built spec-driven, and honest about the split:

- **Kiro IDE (Free plan)**, 23 Nov 2026, **0.76 credits / 1m 16s / 1 file
  changed**: Kiro reviewed the codec against `.kiro/specs/deadletter-codec`,
  verified that the fingerprint function hashes the message **before**
  zero-padding (so two messages differing only in trailing zeros cannot
  collide), and authored an edge-case test that round-trips a Nagpuri + emoji
  message through 8 of 14 strips. Screenshots of that session are committed in
  `docs/evidence/kiro-01…03.png`, logged in `docs/KIRO_EVIDENCE.md`.
- **Committed `.kiro/` configuration**: two specs with EARS requirements, designs
  and task breakdowns; five steering docs; four hooks; a local stdio **MCP
  server** (`encode_message`, `decode_tiles`, `gf_explain`, `audit_submission`,
  `list_correctness_properties`) smoke-tested in CI on every push; and two
  custom read-only agents.
- **Stated plainly rather than hidden:** that session ran on a lab PC where the
  `.kiro` folder was not loaded (visible in the settings screenshot), with no
  shell access and no git, so there is no Kiro PR. The hooks, Correctness view,
  powers and Crew starter are listed in `docs/KIRO_EVIDENCE.md` as **not yet
  observed** instead of being claimed.

### What's next

- Chain multiple tapes for messages over 8 KB.
- Real A4 imposition so one sheet holds a complete tape.
- Feed damaged strips back in as *erasures* rather than dropping them — that
  pushes usable redundancy past today's 8-of-14.
- Field test with a school or health worker in Ranchi, where the offline path is
  not hypothetical.
```

---

## 2. Built with

Add as individual tags (order roughly as they matter):

```
javascript, html, css, node.js, kiro, reed-solomon, erasure-coding, galois-field, qr-code, jsqr, qrcode-generator, service-worker, github-pages, github-actions, property-based-testing, fast-check, esbuild, playwright, jsdom, web-crypto-api, mcp, spec-driven-development
```

That's 22 — inside the 25 limit.

## 3. "Try it out" links

Add exactly two:

| Label | URL |
| --- | --- |
| Try the live app | `https://kingxjayant.github.io/deadletter-kiroween-2026/` |
| Source code (GitHub) | `https://github.com/kingxjayant/deadletter-kiroween-2026` |

Do not add the GitHub Pages repo URL twice — Devpost shows these as separate
buttons and a duplicate looks sloppy.

## 4. Image gallery — upload in this order

Files are in `docs/devpost-gallery/`, already **3:2 (1500×1000)** and under 5 MB.
Or download `docs/devpost-upload-kit.zip` once and unzip.

| # | File | What it shows | Suggested caption |
| --- | --- | --- | --- |
| 1 | `01-hero.png` | The app, `NO SIGNAL REQUIRED`, compose desk | The telegraph is dead. Long live the telegram. |
| 2 | `02-torn-tape.png` | Committed tape, 6 strips torn, `8/14 ALIVE · 6 LOST` | Any 8 of 14 strips survive |
| 3 | `03-verified.png` | `VERIFIED · SHA-256` + the recovered message | Byte-for-byte, or refused |
| 4 | `04-live-pages.png` | The result on the live GitHub Pages URL | Live and offline-capable |
| 5 | `05-kiro-diff.png` | Kiro IDE: review + test diff + 0.76 credits | Built spec-driven with Kiro |
| 6 | `06-mobile.png` | Phone viewport, verified | Works on the device it was built for |

## 5. Demo video URL

YouTube only, **public**, first 3 minutes reviewed. Paste the URL once uploaded.
Thumbnail ready at `docs/evidence/youtube-thumbnail.png`; title/description/tags
in `docs/YOUTUBE_UPLOAD.md`.

---

## Next step (3/5 — "Additional info")

Expect questions about submitter type, country and eligibility. Answer:

- Submitter: **individual / student**
- Country: **India**
- Team: **solo**
- Category: **Resurrection**
- Student bonus: yes — **B.Sc. AI & ML, 1st year Sem 2, 2025–2028, Marwari
  College, Ranchi**; LinkedIn `https://in.linkedin.com/in/jayant-kumar-a180a6362`
- **Do not** tick Ghost of Kiroween Past (you did not register in 2025), Best
  Kiro Crew App (`crew-app/` is a starter, not a published repo), or Best
  Startup (no company).
- Have `IDCARD.jpg` ready privately if proof is requested. **Never** upload it to
  the public repo.
