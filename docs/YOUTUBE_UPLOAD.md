# YouTube upload — copy-paste

Thumbnail: `docs/evidence/youtube-thumbnail.png` (1280×720, 389 KB — within
YouTube's 2 MB limit).

## Title (61 chars)

```
DEAD LETTER — a paper telegram that survives being torn (Kiroween 2026)
```

## Visibility

**Public.** "Unlisted" is not public and the rules require a public video.

## Description (paste as-is)

```
Send a message where the internet cannot go. Print it on paper, tear half of it
away, and any 8 of the 14 strips still resurrect the exact message — verified,
not guessed.

DEAD LETTER turns any Unicode message into a printable paper tape of 14 strips.
Each strip carries a QR code AND the same payload as human-readable telegram
letters, so a strip with a ruined QR can still be typed in by hand. The payload
is encoded with a systematic Cauchy Reed–Solomon code over GF(2^8), so the tape
is not a copy — it is a set of redundant equations. Any 8 strips rebuild
everything. Drop below 8 and it refuses and tells you how many more it needs.

Everything runs in the browser tab: no server, no account, no API key, no
network call, and no AI at runtime. A service worker makes it work fully
offline after the first load.

▶ Try it (one click, no signup): https://kingxjayant.github.io/deadletter-kiroween-2026/
Code: https://github.com/kingxjayant/deadletter-kiroween-2026
Built spec-driven, with tests: npm test → 27/27

Kiroween 2026 — Resurrection category.

0:00 What it is and who it's for
0:20 Committing a message to the tape
0:45 Tearing strips away
1:10 Resurrecting — VERIFIED · SHA-256
1:30 What happens when it's too damaged
1:45 How the codec works

#KiroweenHackathon26
```

## Tags

```
kiroween, kiroween 2026, kiro, hackathon, reed solomon, erasure coding, offline first, qr code, paper telegram, devpost
```

## After upload

1. Confirm it plays in a private window while signed out (that is "public").
2. Copy the URL, paste into Devpost → **Demo video**.
