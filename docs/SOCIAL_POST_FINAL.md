# Social Blitz post — paste and publish

**Rule:** the post must **start** with `#KiroweenHackathon26`, mention your
favourite Kiro feature and how it changed development. Keep the hashtag first,
literally.

---

## X / Twitter (fits in one post)

```
#KiroweenHackathon26 My favourite Kiro feature was specs: writing "ANY 8 of 14
strips must decode" as an EARS requirement before coding is what forced a real
Cauchy Reed–Solomon code instead of an XOR scheme that "usually" works.

Kiro also caught that my fingerprint hashed the message after zero-padding, and
that my own test only kept the 8 systematic strips — the easy path dressed up as
the worst case. So I added a 4-source + 4-parity case that actually forces the
matrix solve. Both pass, 27/27.

Paper telegram. Any 8 of 14 strips. Verified, or refused.
Try it: https://kingxjayant.github.io/deadletter-kiroween-2026/
Code: https://github.com/kingxjayant/deadletter-kiroween-2026
```

## LinkedIn (if you prefer longer)

```
#KiroweenHackathon26

I built THE DEAD LETTER OFFICE: a paper telegram that survives being torn.

You type a message, it prints as 14 QR strips. Tear six away and any 8 still
resurrect the exact message — byte-for-byte, checked with SHA-256. Drop below 8
and it refuses instead of guessing. No server, no account, no network at runtime.

My favourite Kiro feature was spec-driven development. Writing the requirement as
"for ANY message and ANY valid (k,n), ANY k tiles decode to the exact original"
before writing code is what forced a genuine Cauchy Reed–Solomon construction
over GF(2^8) instead of a scheme that merely usually works. The six correctness
properties then became executable, so a mistake in the field arithmetic failed a
test in seconds rather than surfacing live in a demo.

The most useful thing Kiro did was disagree with my framing: it showed my
fingerprint hashed the message after zero-padding, and reviewing my own diff
showed the test only kept the 8 systematic strips — no matrix inversion at all.
I added a mixed source+parity case that forces the solve. 27/27.

Try it: https://kingxjayant.github.io/deadletter-kiroween-2026/
Code: https://github.com/kingxjayant/deadletter-kiroween-2026

Built for the places the cloud forgot — Jharkhand, where a flood or an outage
still makes paper the most reliable channel.
```

## After posting

1. Copy the post URL.
2. Devpost → your project → **Edit project** → Additional info → tick
   **Social Blitz** → paste the URL → save → **re-submit/update**.
3. Make sure the post's first characters really are `#KiroweenHackathon26`.
