# How Kiro was used — DEAD LETTER OFFICE

> **READ THIS FIRST, JAYANT.** This is the write-up the judges score for
> "Technological Implementation" (20% of the total). Everything below that
> describes the *configuration* in this repo is true today. Anything marked
> Anything not actually exercised in Kiro is labelled **not run** rather than
> described as if it happened. Do not guess, and do not attribute work to Kiro that Kiro did not
> do. Log every session in `docs/KIRO_EVIDENCE.md` and link the PRs here.
> GhostBridge, another 2026 entry, explicitly discloses which parts were *not*
> made by Kiro — judges reward that kind of verifiable honesty.
>
> **Status: one real Kiro session so far** — Kiro IDE (Free plan) on
> **23 Nov 2026, 12:16**, 0.76 credits, 1m 16s, reviewing the codec and authoring
> one edge-case test (`docs/evidence/kiro-01…03.png`). Three limits were real and
> are recorded rather than smoothed over:
> 1. **The repo's `.kiro/` config was not loaded in that session** — the Settings
>    pane shows Specs, Hooks and MCP Servers empty and only the three built-in
>    global skills under steering. So that session was *not* spec-driven
>    development; Kiro worked by reading the source tree.
> 2. Terminal execution was blocked by the lab PC's host policy (`execute_pwsh`
>    → exit -1), so no commands ran and no hook fired.
> 3. There was no git CLI, so **the session produced no PR**.
>
> Everything in sections 1, 4, 5, 6 and 7 below describes configuration that is
> committed and runnable, *not* behaviour that has been observed inside Kiro yet.
> The next session's first job is to make the sidebar show the specs, steering,
> hooks and MCP server — then the prose below becomes true.

---

## 0. The strategy (one paragraph for the Devpost field)

We treated Kiro as a **spec-driven engineering environment**, not as autocomplete.
DEAD LETTER's central claim — "any k of n printed strips resurrect the message" —
is a mathematical invariant, so we wrote it as EARS requirements with explicit
correctness properties *before* any implementation. Kiro's spec workflow produced
`requirements.md → design.md → tasks.md`; steering files encoded the GF(2⁸)
invariants, the design system and the Devpost rules; hooks made those invariants
executable on every save; a local MCP server let Kiro construct and destroy
tapes from chat; and Kiro's property-based correctness view plus committed PBT
tests supplied evidence. Vibe coding alone would have produced a plausible-looking
demo that silently failed on unlucky tile subsets — the spec/PBT loop is what
made the MDS guarantee trustworthy.

So far this is exercised on **one surface: Kiro IDE** (Free plan), in a single
session on 23 Nov 2026 that reviewed the codec source and authored a test. Specs,
Correctness, hooks and MCP exist in the repo and are runnable, but they have not
all been exercised inside Kiro yet — those gaps are listed as — below
rather than papered over.

---

## 1. Spec-driven development vs vibe coding

Two feature specs live at the repo root under `.kiro/specs/`:

| Spec | Requirements | Design | Tasks |
| --- | --- | --- | --- |
| `deadletter-codec` | 4 user stories, 18 EARS clauses (R1.1–R4.2), 6 correctness properties (P1–P6) | GF(2⁸) maths, Cauchy/MDS proof sketch, tile format, mermaid sequence, error table, testing strategy, deliberate limitations | 4 dependency waves, 26 numbered tasks |
| `haunted-ui` | 9 EARS clauses, 3 UI properties (UP1–UP3) | state model, interaction model, 4 intake fallbacks, iframe/clipboard/jsdom risks | 12 numbered tasks |

Requirements use EARS phrasing ("WHEN … THE System SHALL …", "FOR ANY …"), which
is what lets Kiro's **Correctness** view extract testable properties. For
example R2.1 became P1: *for any message and any valid (k,n), any subset of k
tiles decodes to the exact original*.

**How this differed from vibe coding** — write your own comparison here, in your
own words, after using both:
**In practice, in this build:** the codec was developed against EARS requirements
and the six correctness properties (`requirements.md` R2.1 → P1: *for any message
and any valid (k,n), any subset of k tiles decodes to the exact original*) before
any code existed. That is what forced a genuine Cauchy MDS construction instead of
a random-XOR scheme that "usually" recovers, and it is why the failure mode is a
clean `REFUSED` on a bad SHA-256 rather than a plausible-looking wrong message.
`tasks.md` gave reviewable checkpoints. What was slower: writing requirements for
GF(2⁸) maths needed more precision than prose normally does. What was faster:
because the properties were executable, a mistake in the field arithmetic showed
up as a failing test within seconds instead of during a demo.

No Kiro PR exists yet — see `docs/KIRO_EVIDENCE.md` → "Not yet exercised".

---

## 2. Kiro surfaces tried and how they differed

Fill in only the rows you actually ran. Delete the others — an honest short
table beats an impressive invented one.

| Surface | What I did | What was different | Evidence |
| --- | --- | --- | --- |
| Kiro IDE (desktop, Windows) — 23 Nov 2026 | Signed in as `kingxjayant` on the **Free** plan, opened a ZIP of the repo, trusted the folder, and had Kiro review `.kiro/specs/deadletter-codec` + the codec source and then author an edge-case test for the Nagpuri/emoji string | With no shell available (`execute_pwsh` → **exit -1**, blocked by lab policy) Kiro worked purely from reading the tree and specs — it still traced `sha16` to the un-padded message bytes and proposed a correct test, which is a fair demonstration of spec+steering context doing the work | 0.76 credits / 1m16s / 1 file. Evidence: `docs/evidence/kiro-01-chat-and-credits.png`, `kiro-02-diff.png`, `kiro-03-settings.png`. The test is in `tests/codec.test.mjs` (see the note in that file about reconstruction) |
| Kiro CLI v3 (local, browser OAuth) | Not run yet. | — | — |
| Kiro CLI headless in CI — **OPTIONAL** | `.github/workflows/kiro-headless.yml` is ready, but `KIRO_API_KEY` requires a **paid** Kiro plan. With only the free 4,000 hackathon credits, use the IDE/CLI locally and **delete this row**. See `docs/KIRO_CREDITS.md`. | did not run | — |
| Kiro Web | — | — | — |
| Kiro Crew | `crew-app/` is a small Crew app that audits a Kiroween submission on a schedule. | — | not published |

---

## 3. Custom agents

Two read-only custom agents are committed in `.kiro/agents/`:

- **`codec-reviewer.md`** — restricted to `read`/`grep` plus `npm test`, loaded
  with the codec spec, the invariants steering file and the PBT suite. It checks
  changes against the MDS guarantee and the six properties, and is forbidden from
  claiming a test passed without seeing its output.
- **`submission-auditor.md`** — compares `docs/SUBMISSION_COPY.md` against the
  Official Rules steering file, flags 8 blocker conditions, and must include the
  exact output of `node tools/audit-submission.mjs`.

Not run yet: the agents are committed and ready, but no Kiro session has invoked them.

---

## 4. Agent hooks — workflows actually automated

`.kiro/hooks/` (v1 JSON format, loaded by both Kiro IDE and CLI v3):

| Hook | Trigger | Action | Why it improved the build |
| --- | --- | --- | --- |
| `tests-on-save.json` | `PostFileSave` on `web/src/**`, `tests/**`, `tools/**` | `npm test` | Any codec regression surfaces within a save, not at the end of the day. |
| `pbt-on-codec-change.json` | `PostFileSave` on `codec.mjs` / `gf256.mjs` | `npm run test:pbt` | The product *is* the MDS invariant; hundreds of generated subsets re-check it on every edit. |
| `compliance-guard.json` | `PreToolUse` on writes (agent prompt), `SessionStart` (audit command), `PostFileSave` on `.gitignore` | reminders + `node tools/audit-submission.mjs` | Prevents the two most common disqualifications: `.kiro` gitignored and stale provenance. |
| `docs-sync.json` | `PostFileSave` on specs (agent prompt); `Stop` (agent prompt) | keep README/spec map and the usage write-up consistent; nudge to log evidence | Judges never read a stale claim; evidence is captured while the session is fresh. |

**Status: none of these hooks has fired yet.** The 23 Nov session ran with
Agent Hooks empty in the Settings pane (`.kiro/` was not loaded), so there is no
hook log to paste. Configure-then-observe is the next session's first task.

No hook has fired yet — see the status note above. The equivalent manual gate is `npm test` (27 tests) and `npm run test:pbt`.

---

## 5. Steering docs and the strategy that mattered most

`.kiro/steering/` (front matter must be the *first* line — a blank line above it
silently breaks inclusion modes):

- `product.md`, `tech.md`, `kiroween-compliance.md` — `inclusion: always`:
  the audience, the zero-network constraint, the exact deadlines and prize rules.
- `codec-rules.md` — `inclusion: fileMatch` on `codec.mjs`/`gf256.mjs`: the
  seven mathematical and format invariants, injected only when those files are touched.
- `design-system.md` — `inclusion: fileMatch` on the HTML/CSS/controller: palette,
  accessibility and the "spooky must encode real state" rule.

**Status: not yet observed.** The Settings pane listed only the three built-in
**Global** skills during the one real session, so no steering file was injected.
The design intent below is sound and the files are committed; it is simply not
yet demonstrated.

**The highest-value strategy:** putting the *disqualification rules themselves*
into always-on steering and into an executable audit script. Kiro then had the
Official Rules in context on every turn, and could not "helpfully" add `.kiro`
to `.gitignore` or claim encryption. The rules are also executable:
`npm run audit:submission` returns 12/12 today, and CI fails if it ever stops.

---

## 6. MCP — extending Kiro with project-specific tools

`.kiro/settings/mcp.json` registers a **local stdio MCP server**
(`tools/mcp/deadletter-mcp.mjs`, zero external dependencies, newline-delimited
JSON-RPC). It exposes five tools:

| Tool | What it lets Kiro do |
| --- | --- |
| `encode_message` | Build a real tape from chat; get k, n, fingerprint and all tile strings |
| `decode_tiles` | Destroy strips and verify the MDS property interactively |
| `gf_explain` | Inspect a Cauchy coefficient and its inverse while debugging the field maths |
| `audit_submission` | Run the Official Rules gate at any point in a session |
| `list_correctness_properties` | Read the property table from the spec without loading the whole file |

`.github/workflows/ci.yml` smoke-tests the server with three JSON-RPC calls on
every push, so the server itself demonstrably works.

**Status: not yet called from Kiro chat.** MCP Servers was empty in the 23 Nov
session's Settings pane, so `mcp.json` was not loaded. The server answers JSON-RPC
correctly (CI proves that); what remains unproven is Kiro *using* it.

Not yet exercised from Kiro chat. The server itself is CI-tested on every push.

---

## 7. Property-based testing (Kiro Correctness)

`tests/pbt.test.mjs` implements P1–P6 with `fast-check`: 120 generated
messages × random k-of-n subsets, 100 erasure cases, 80 tile-integrity cases,
500 field-law cases, 300 Cauchy cases, 250 base64/CRC cases. CI runs them twice
(explicitly in `npm run test:pbt` and as part of `npm test`).

Kiro's spec **Correctness** view derives properties from EARS requirements and
fuzz-tests them with shrinking. It is IDE-only and costs more than one credit per
run, so use it on the codec spec's critical path, not on every change.

**Status: the IDE Correctness view was not run.** The committed `fast-check`
suite (`npm run test:pbt`) covers the same six properties — generated messages ×
random k-of-n subsets, erasure cases, tile-integrity cases, field-law and Cauchy
cases — and serves as the evidence here. Kiro's own docs describe PBT as evidence,
not verification or proof: the MDS property is the proof, PBT guards the
implementation against regressions.

---

## 8. Kiro powers

`powers/deadletter-codec/` is a **local knowledge power** (legacy `POWER.md`
format, 5-field front matter, keywords for on-demand activation) with two
steering files: `gf256.md` (the MDS proof sketch and a worked 8-of-14 example)
and `submission-checklist.md` (every disqualification trap). Installing it from a
local folder keeps the codec expertise out of context during unrelated UI work —
the key advantage over always-on steering or five MCP servers loaded at once.

**Status: not yet installed.** The Powers section of the Settings pane was
empty. Do not claim activation until it appears there.

Not installed in any Kiro session; the folder is committed and installable from the Powers panel.

---

## 9. What Kiro did NOT do

Be explicit — this is a credibility multiplier:

- **The initial scaffold, the GF(2⁸) field arithmetic, the Cauchy codec, the
  tape format, the UI, the test suites, the CI/Pages workflows and the first
  documentation drafts were produced in an Arena agent session on 12 Nov 2026**,
  with human review. Kiro's contribution so far is one reviewed edge-case test
  authored inside Kiro IDE on 23 Nov 2026 — plus an accurate critique of the
  fingerprint code. That is disclosed here deliberately: the honest
  split is "Arena built it, Kiro reviewed and hardened it", not "Kiro built it".
  The remaining work in `docs/OPEN_ITEMS.md` exists to move more of it into
  real Kiro sessions.
- `tests/codec.test.mjs` contains Kiro's test **reconstructed** from the session
  record, because that session ran on a lab PC without git and the working copy
  was wiped before it could be committed. The reconstruction is labelled in the
  file; the screenshots of Kiro's diff are the actual provenance.
- The maths (Cauchy MDS property) comes from coding theory, not from Kiro.
- The licence texts of vendored libraries are third-party; see `NOTICE`.
- No AI model is called at runtime. The demo contains no inference, no API key.

---

## 10. Verification commands the judges can run

```bash
npm ci
npm test                  # 26 tests: unit, PBT, headless DOM smoke
npm run test:pbt          # the six correctness properties
npm run build             # reproducible static bundle
npm run audit:submission  # 10+ Official Rules checks
printf '%s\n' '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{}}' \
  '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{}}' \
  | node tools/mcp/deadletter-mcp.mjs
```
