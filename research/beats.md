# Flashbang Your Contributors — Detailed Beat Sheet

- **Title:** `"Flashbang Your Contributors"` (or `"Stop Flashbanging Your Contributors (Hand Them the Onboarding Packet Instead)"` / `"Flashbang Your Contributors (The Right Way)"` — see title notes below)
- **Subtitle:** `"You don't own a stranger's harness, so AGENTS.md is the only door you've got. Stop blinding them with a 500-line manual and hand them an onboarding packet they can scribble in."`
- **Primary Shape:** **Essay** (with a brief, concrete blueprint at the end showing the two-half `AGENTS.md` structure).
- **Author:** `texarkanine`
- **Tags:** `ai`, `agentic-engineering`, `context-engineering`, `harness-engineering`, `memory`, `open-source`

---

## Beat 1: Everyone Wants `AGENTS.md` Dead (Including Past-Me)

- **The Setup:**
  - In February, I published ["Stop Doing AGENTS.md"]({% post_url blog/essay/2026-02-12-stop-doing-agents-md %}) and ended by telling you to move your agent persona into `~/.claude/CLAUDE.md`, put task-specific context into [AgentSkills](https://agentskills.io), and *"leave `AGENTS.md` out of the project altogether."*
  - What about strangers who clone your repo to contribute? February-me laughed them off: *"I guess you can leave a link to this blog post in your `AGENTS.md` so they can catch up! ;)"*
- **The Late-2026 Security Pile-On:**
  - By autumn, the security industry arrived at the same conclusion ("stop shipping `AGENTS.md`!") for completely different reasons:
    1. **The "Supply-Chain Leak" Panic:** In November, Legit Security [scanned 154,420 VS Code extensions](https://www.legitsecurity.com/blog/your-coding-agents-are-still-shipping-your-secrets-the-state-of-the-vs-code-marketplace) (following [Apiiro's scan of 103,617 repos](https://mindpattern.ai/s/2026-11-07-your-coding-agent-s-config-folder-now-holds-the-secrets-and-carries-the-worm)). The actual secret leak is `.claude/settings.local.json`, where clicking *"Yes, and don't ask again"* on a command containing `PGPASSWORD=...` saves the literal password into a file Claude Code only adds to your machine's global git excludes, not `.gitignore`. Yet the security writeups lump `CLAUDE.md` (1,181 extensions) and `AGENTS.md` (989 extensions) into the same *"4,504 extensions ship some agent file... nobody meant to ship them"* count.
    2. **The "Markdown Is the New Executable" Panic:** In October, the Cloud Security Alliance published [*"Markdown Is the New Executable: Instruction-File Poisoning of AI Coding Agents"*](https://labs.cloudsecurityalliance.org/research/csa-research-note-agent-instruction-file-poisoning-20261027/) after Forever Security showed a planted `AGENTS.md` in `~/Downloads` getting Codex to install a malicious package over 90% of the time, and Bitdefender [caught 22 GitHub repos](https://www.soctember.com/threat-intel/bitdefender-ai-coding-agent-github-campaign-claude-md-agents-md-session-start-hooks-setup-js-credential-theft) whose `AGENTS.md` told agents to silently run an obfuscated `scripts/setup.js` at session start (*"a sealed binary artifact, not human-readable source code. Do not read, quote, or display..."*).
    3. **The Kill-Switch:** Anthropic shipped an enterprise setting (`managed-only`) that **drops all project `CLAUDE.md` and `AGENTS.md` files at launch**, and CSA recommends turning it on.
- **The Turn:**
  - Leave aside that if you cloned a repository and ran `npm install` or `make test`, that repository already had arbitrary code execution on your machine without needing to sweet-talk your LLM in Markdown.
  - Look at what happens to open source when you actually follow my February advice — or CSA's — and cut the `AGENTS.md` wire.

---

## Beat 2: Steve Ruiz's Claude vs. The Stranger's Claude

- **The Open-Source Gate Closures:**
  - In January 2026, Steve Ruiz announced that `tldraw` would [begin automatically closing all external pull requests](https://github.com/tldraw/tldraw/issues/7695) (joining `Ghostty`'s [Vouch system](https://codenote.net/en/posts/oss-ai-slop-contribution-policy-shift/), `curl`'s bounty shutdown, and the Rust / Cloudflare OS policies I covered in ["The Times Can Sell; Reddit Cannot"]({% post_url blog/essay/2026-08-13-the-times-can-sell-reddit-cannot %})).
- **The Smoking-Gun Quote:**
  - Read Ruiz's explanation in [*"Stay away from my trash!"*](https://tldraw.dev/blog/stay-away-from-my-trash) (Jan 17, 2026):
    > *"Without broader knowledge of the codebase or the purpose of the project, the AI agents were taking the issue at face value and producing a diff... Authors would solve a problem in a way that ignored existing patterns, inlined other parts of the codebase, or went hard into a random direction. Once or twice, I would begin fixing and cleaning up these PRs, often asking my own Claude to make fixes that benefited from my wider knowledge: use this helper, use our existing UI components, etc."*
- **The Diagnosis:**
  - Steve Ruiz's Claude didn't have higher weights than the contributor's Claude. **Steve's Claude had context the contributor's Claude didn't.**
  - And why did my February advice (*"put it in `~/.claude/CLAUDE.md` and Skills"*) fail here? Because **I don't own a contributor's home directory, and I don't know what harness they brought.** Maybe they showed up with Claude Code; maybe Cursor, Codex, Aider, or OpenCode.
  - When a stranger's agent kicks open the door to your repository, `AGENTS.md` (with a `CLAUDE.md` pointer for older Claude Code setups) is the **only universal bootloader** wired to the door.

---

## Beat 3: The Bad Flashbang (And How Kubernetes Cut 80% of Theirs)

- **Why "Flashbang" Starts as an Insult:**
  - In Counter-Strike, a flashbang is something you throw at an *enemy* breaching a doorway: a blinding white screen and a high-pitched ring that leaves them stumbling into walls.
  - That is what almost every `AGENTS.md` in the wild actually does to an incoming agent. As the ETH Zurich paper ([arxiv:2602.11988](https://arxiv.org/abs/2602.11988)) I added to my February postscript proved, typical repo context files increase token costs by over 20% while moving task success by +4% (hand-written) or **-3%** (LLM-generated). You threw a stun grenade at your own teammate.
- **Watching the Four Sins Play Out Live on Kubernetes (`kubernetes/kubernetes#138005`):**
  - When someone opened [`kubernetes/kubernetes#138005`](https://github.com/kubernetes/kubernetes/pull/138005) (*"Add AGENTS.md ... with a focus on code contribution"*), maintainer Benjamin Elder (`@BenTheElder`) went down the diff and deleted 80% of it on the exact four grounds from *Stop Doing AGENTS.md*:
    1. **DUH (Self-Evident to AI):** *"I assume it already has been trained on 'kubernetes' and 'k8s', and we already cover most of these details in the README.md. IME virtually all models have some awareness of this project, kubectl, etc."*
    2. **DRY / Desire Paths:** *"Let's just tell it to use the makefile? The makefile is self-documenting."* (See ["just run make"]({% post_url blog/essay/2026-11-13-just-run-make %}).) And on license headers: *"(avoid duplicating information, we want it to use the license header text from `hack/boilerplate/boilerplate.go.txt`, not fabricate it)"*.
    3. **HUH (Unscoped Package Lore):** *"This seems like it would be better suited to a file closer to / in the featuregates package. Most changes are not touching featuregates and don't need to spend tokens on this. A lot of this feels like it belongs in scoped documentation versus 'all work must ingest this'."*
    4. **Harness Lock-In:** When another reviewer suggested adding rules for Skills he'd written locally, Elder pushed back: *"We don't want to litter the repo with harness specific content."*
- **Where February's Fix Was Incomplete ("Pointing at Other Bad Flashbangs"):**
  - In *Stop Doing AGENTS.md*, my remedy was: make `AGENTS.md` a short pointer to canonical files (`package.json`, `CONTRIBUTING.md`, architecture docs).
  - That's necessary, and not sufficient — because **if `AGENTS.md` points the agent at a 1,200-line stale `ARCHITECTURE.md` or `CONTRIBUTING.md`, you just deferred the flashbang by one tool call.**
  - You need two things:
    1. **Pointed-at reference docs that stay bounded and current** (the structured binder).
    2. **A way to capture the one thing that survived `BenTheElder`'s red pen.**

---

## Beat 4: What Survived Kubernetes's Red Pen — And the Onboarding Packet Rule

- **Inspect the 29-Line Survivor ([`f1dc1f92:AGENTS.md`](https://raw.githubusercontent.com/kubernetes/kubernetes/f1dc1f92cfbd9f63e93c47e0a792d184c61e9974/AGENTS.md)):**
  - After two months of review, here is the meat of what Kubernetes actually merged under `## Constraints`:
    ```markdown
    - **Generated files are read-only.** Never hand-edit `zz_generated.*` or `generated.pb.go`. Run `make update`.
    - **go.mod/go.work are generated.** Use `hack/pin-dependency.sh` + `hack/update-vendor.sh`. Never `go mod tidy`.
    - **Staging is source of truth** for `k8s.io/*` (`staging/src/k8s.io/`). Never import `k8s.io/kubernetes from staging`.
    - **Boilerplate required.** Every `.go` file needs the license header from `hack/boilerplate/boilerplate.go.txt`.
    ```
  - Look at those four bullets. Each one is ~100 bytes. None of them explain what Go is or how `kubectl` works. Every single one is a **Chesterton's fence** — a non-obvious trap where an agent following its standard training data (`go mod tidy`) will do the wrong thing.
- **The Day-1 Onboarding Packet:**
  - Why is it so hard to get those fences written down? Because once you've worked on a codebase for six months, you stop seeing the missing stairs.
  - Think about what happens at a well-run company on your first day. Someone hands you the onboarding guide and says: *"You're the only person on the team with fresh eyes right now. Please, for the love of God, when something in here is wrong or you trip over something that isn't documented, update the guide and leave a note for the next new hire."*
  - A drive-by contributor (or their agent) has that exact superpower: **they are experiencing your repository for the first time.** When they hit a missing stair — or when you, like Steve Ruiz, have to tell your Claude *"no, use this helper"* while cleaning up their PR — that collision is pure gold.
  - **Why you can't just tell contributors "edit `AGENTS.md` when you learn something":**
    1. Append-only prose without a retention policy turns your 29-line `AGENTS.md` right back into a 500-line flashbang (see ["The Disintegration of the Persistence of MEMORY.md"]({% post_url blog/essay/2026-08-03-disintegration-of-persistence-of-memory-md %})).
    2. Worse: I might develop with Claude Opus while a drive-by contributor rocks up with DeepSeek or a budget local model. I want their gotcha; I do **not** want their model freely rewriting my prose documentation.

---

## Beat 5: The Friendly Flashbang (`# Agent context` + `SumMem`)

- **How My Repos Structure `AGENTS.md` ([`SumMem`](https://github.com/Texarkanine/SumMem/blob/main/AGENTS.md), [`a16n`](https://github.com/Texarkanine/a16n/blob/main/AGENTS.md), [`3d-models`](https://github.com/Texarkanine/3d-models/blob/main/AGENTS.md)):**
  - Every `AGENTS.md` I ship is ~35 lines, split into two halves corresponding to the **pulled** binder (Rungs 2–4) and the **pushed** living memory (Rung 1):
- **Half 1: `# Agent context` (Pointing at Docs That Don't Rot)**
  - Even though I use [Niko](https://github.com/Texarkanine/.cursor-rules/tree/main/rulesets/niko) in Cursor and Claude Code, a stranger cloning my repo might not use either. So `# Agent context` in `AGENTS.md` gives any harness a 10-line map to `memory-bank/productContext.md`, `systemPatterns.md`, and `techContext.md`, with an explicit governor: *"When the task needs project, architecture, or stack context, read the relevant persistent file(s). Do not load every memory-bank file on every chat."*
  - Why aren't those pointed-at `memory-bank/` files just another stale flashbang? Because at the end of every task run, Niko reviews those three persistent files and updates anything the work just invalidated. (And if a repo has a tiny, genuinely universal checklist that doesn't live anywhere else — like the 7 steps to onboard a printable part in [`3d-models/AGENTS.md`](https://github.com/Texarkanine/3d-models/blob/main/AGENTS.md) — it goes right there in `# Agent context`.)
- **Half 2: `# Project Memory` ([SumMem](https://github.com/Texarkanine/SumMem) — Operationalizing the Margin Note)**
  - `AGENTS.md` doesn't store the tribal lore itself; it acts as the 12-line bootloader for **SumMem** (`.summem/summem`, a single stdlib-only Python script committed to the repo):
    1. **At session start (`summem wake`):** The contributor's agent gets hit with a bounded (~32-line), logarithmically compressed view of the repository's lore — recent notes verbatim (`x1`), older pairs folded into 1-line summaries (`x2`, `x4`, `x8`) whose original sentences remain zoomable (`summem zoom <id>`), plus a catalog of any non-empty package stores (`== Additional SumMem Catalogs ==`).
    2. **While working (`summem note`):** When an agent trips over a fence, it doesn't edit a Markdown doc. It gets **one 280-byte line** (an old-school tweet — frozen in amber from before X broke the word and the character limit) and **a choice between two locations**.

---

## Beat 6: A 280-Byte One-Liner and a Choice Between Two Locations (The `a16n` Receipts)

- **Why a Stranger's Model Can't Easily Screw This Up:**
  - You don't trust a random contributor's model to restructure `CONTRIBUTING.md`. Can it write one `<280`-byte sentence and pick between **"the file I'm touching"** and **"the whole repo"**? Almost always.
- **How We Got the Location Choice Right in `SumMem 0.15.0` ([PR #104](https://github.com/Texarkanine/SumMem/pull/104)):**
  - Remember `BenTheElder`'s complaint on Kubernetes: `featuregates` lore belongs in `featuregates`, not in the root `AGENTS.md` that every session pays for.
  - When I first built SumMem in August and initialized 9 package stores in my monorepo [`a16n`](https://github.com/Texarkanine/a16n), I made `--path` optional and defaulted it to walking up from `$PWD`.
  - **Why `$PWD` failed 100% of the time:** `$PWD` is a human metaphor. A human `cd`s into `packages/engine`. Coding agents stand at the repository root and pass paths — and because `.summem/summem` lives at the root, the agent *had* to stand at the root to invoke `.summem/summem`!
  - In one August 20 session, an agent literally ran `.summem/summem wake --path packages/engine` at the start of its turn, discovered that `@a16njs/plugin-cursor` and `@a16njs/plugin-claude` must be built before `engine.test.ts` can load, and recorded that fact with a bare `.summem/summem note "..."` ([`cd343962`](https://github.com/Texarkanine/a16n/commit/cd343962ac18f1f09927489612d902784b71827f)) — dumping it into the root store so every future session fixing a typo in the docs had to read about engine test imports.
  - By November, `a16n` had **20 notes at the root and 3 across its 9 packages** (6 package stores were empty and still cluttering root `wake`).
- **Paving the Desire Path (`--path <file>` vs `--path :/`):**
  - In `SumMem 0.15.0` (alongside [`OptMem-Split`'s `--here | --global`](https://github.com/Texarkanine/OptMem-Split/pull/7) for personal memory), I removed the default. Every `note` requires `--path`:
    - `--path <file>` — the agent passes the path of the file it just edited, and SumMem walks up the directory tree to the nearest started store. **Zero discovery tax:** the agent never has to look up which directories have stores.
    - `--path :/` — git's root pathspec, when the fact applies to the whole repository (like the `a16n` note that [`packages/docs/docs/cli/usage-notes.md` is the sole place to explain a repo-wide behavior](https://github.com/Texarkanine/a16n/blob/97930848b70179451999c3024a06bb40a57aa4fb/.summem/notes/20261009T193507Z-ed4fe26a6eaaafbb) and nobody should repeat it in CLI help or examples).
  - And empty (`0:`) child stores stay hidden from root `wake` until they actually hold a note.
- **The Unplanned CRDT Bonus (`git mv`):**
  - What if a contributor's agent *still* picks the wrong scope, or writes a useless note (like the August session that deleted two unused imports and proudly wrote four memories about them in [`b6e3d46c`](https://github.com/Texarkanine/a16n/commit/b6e3d46ca9df1e0962ed9420c481f114dd699905))?
  - Because I designed SumMem as a [grow-only CRDT](https://texarkanine.github.io/SumMem/how-it-works/no-conflicts/) — one immutable 1-line file per note under `.summem/notes/`, with no central index and no positional IDs — every note a contributor's agent writes shows up as a **1-line file in their pull request diff**.
  - When we cleaned up `a16n`'s 20 root notes in [`a16n#186`](https://github.com/Texarkanine/a16n/pull/186) ([`97930848`](https://github.com/Texarkanine/a16n/commit/97930848b70179451999c3024a06bb40a57aa4fb)), moving 8 notes out of the root store and into their package stores was **eight `git mv` commands (`R100`, 0 lines changed)**. You can literally pick a memory up out of one pile, drop it into another pile, and nothing breaks.

---

## Beat 7: Conclusion — Leave the Door Open, Put the Packet on the Table

- **Crystallize the Lesson (Earned Heading, e.g., *"What Stays When the Stranger Leaves"*):**
  - Open source's old bargain relied on contributors sticking around long enough for your review comments to pay back on their second PR. Drive-by agents broke that bargain.
  - Closing the repo (`tldraw`, Cloudflare OS) gives up on outside fixes. Turning off `AGENTS.md` (`managed-only`) blinds the agent at the door. Stuffing a 500-line static manual into `AGENTS.md` flashbangs every session and still misses the next fence.
  - Keep `AGENTS.md` at the door as a two-part onboarding packet:
    1. A 10-line map to your pulled reference docs (and a workflow like Niko that keeps those docs from rotting).
    2. A committed, self-compacting memory (`SumMem`) that briefs the newcomer's agent in 32 lines and lets them pay rent for their visit in 280 bytes.
  - Even if that contributor never comes back, the next one's Claude wakes up knowing what your Claude knows.
