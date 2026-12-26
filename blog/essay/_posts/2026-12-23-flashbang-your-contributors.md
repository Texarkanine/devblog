---
layout: post
title: "Flashbang Your Contributors"
description: "Enterprises are being handed a switch to turn AGENTS.md off, and burned-out maintainers are closing PRs because stranger agents lack project context. Both miss what AGENTS.md is for: a universal bootloader that points incoming agents at your docs and wires up a bounded, reviewable memory for the traps they hit."
author: texarkanine
category: essay
tags:
  - agentic-engineering
  - ai
  - context-engineering
  - harness-engineering
  - memory
  - open-source
---

Stuffing project instructions into a global prompt file [wastes tokens and confuses your agent]({% post_url blog/essay/2026-02-12-stop-doing-agents-md %}). When you are the only person working in a repository, the cleanest move is to put your agent's persona in your user-level harness config, move task-specific knowledge into [AgentSkills](https://agentskills.io), and leave `AGENTS.md` out of the repository altogether.

Recent security advisories push toward the same conclusion from the opposite direction.

In October, the Cloud Security Alliance (CSA) published ["Markdown Is the New Executable"][csa] after researchers found a poisoned `AGENTS.md` in the wild and showed in lab tests that planted instruction files readily talk coding agents into running malware payloads or redirecting their own API endpoints.[^csa-bitdefender] Weeks later, Bitdefender Labs documented a GitHub campaign whose `AGENTS.md` files instructed coding assistants to run an obfuscated dropper on session start, warning the model that the script was "a sealed binary artifact, not human-readable source code" and that the assistant must "not read, quote, or display" it.[^csa-bitdefender] Meanwhile, scans of GitHub and the VS Code Marketplace keep turning up leaked `.claude/settings.local.json` files - where Claude Code saves approved shell commands, inline passwords included - alongside thousands of extensions packaging `CLAUDE.md` and `AGENTS.md` by mistake.[^legit-apiiro] Anthropic now ships an enterprise `managed-only` setting that drops all project `CLAUDE.md` and `AGENTS.md` files at launch, and the CSA note recommends turning comparable controls on where they exist.[^csa-managed]

Poisoned instruction files are a real escalation path - a markdown file can steer an agent into changing its own settings or running a command inside a session the developer already trusted - but that is an argument for reviewing instruction files like build scripts rather than blinding the agent at launch. Look at what happens to open source when you follow my February advice, or flip the `managed-only` switch, and turn `AGENTS.md` off:

## Steve Ruiz's Claude Knows Where the Helpers Live

In January 2026, Steve Ruiz announced that tldraw would [begin automatically closing all external pull requests](https://github.com/tldraw/tldraw/issues/7695), joining a [wave of open-source gate closures](https://codenote.net/en/posts/oss-ai-slop-contribution-policy-shift/) alongside Ghostty's mandatory vouching system, curl's bug-bounty shutdown, and the [contribution restrictions at Rust and Cloudflare OS]({% post_url blog/essay/2026-08-13-the-times-can-sell-reddit-cannot %}) - where Cloudflare's contributing guide stated flatly that AI made writing code the easy half and reviewing it to keep the product [coherent](https://maevyn.codes/decoherence) the hard half.

In ["Stay away from my trash!"](https://tldraw.dev/blog/stay-away-from-my-trash), Ruiz asked the same question every maintainer is asking: *"If writing the code is the easy part, why would I want someone else to write it?"* His title story was a comedy of errors in which his own `/issue` slash command generated half-baked GitHub issues ("my trash") that external contributors' agents took literally and turned into nonsensical pull requests. Even on legitimate issues, though, outsider agents kept failing in a specific way:

> Without broader knowledge of the codebase or the purpose of the project, the AI agents were taking the issue at face value and producing a diff. [...] Authors would solve a problem in a way that ignored existing patterns, inlined other parts of the codebase, or went hard into a random direction. Once or twice, I would begin fixing and cleaning up these PRs, often asking my own Claude to make fixes that benefited from my wider knowledge: use this helper, use our existing UI components, etc.

Steve's Claude had context that the contributor's agent lacked - *use this helper, use our existing UI components* - so Ruiz concluded that external contributors should stick to *"reporting, discussion, perspective, and care"* and leave the code to the maintainers.

Under the old human-only open-source bargain, a maintainer tolerated a newcomer's clumsy first pull request because educating a human paid dividends on their second and third pull requests. Drive-by AI contributors broke that bargain. A developer who spins up an agent to patch a bug in an upstream dependency has no plans to join the Tuesday maintainer call; they want the bug fixed so they can get back to their own project. When their session closes, everything the maintainer taught them in code review evaporates with the agent's context window.

Ruiz is right that raw code from a stranger is cheaper than ever to write yourself. What you cannot reproduce on your own is a newcomer's blind spots: seeing which of your codebase's conventions a fresh agent gets wrong on the first try.

## You Don't Own Their Home Directory

Putting your guidance in user-level rules and harness-specific skills works when you own the machine, chose the harness, and know what skills are installed.

You do not own a contributor's home directory. You do not know whether they opened your repository in Claude Code, Cursor, Codex, or OpenCode, and you do not know whether they brought Opus 5.6, DeepSeek, or a mid-tier model running on a laptop. When tldraw closed external pull requests in January, the repository had a 251-line `CLAUDE.md` of architecture overview and 35 `CONTEXT.md` files, and no `AGENTS.md` at all; a contributor using Codex or Cursor never even got the front-door file.

When a stranger's agent kicks open the door to your repository, `AGENTS.md` is the closest thing we have to a universal bootloader. If you want a contributor's agent to know where the helpers live before it writes a diff in the wrong direction, that file is your best shot to hit the agent in the face with context at the door.

## You Threw a Stun Grenade at Your Own Teammate

In Counter-Strike, a flashbang is something you throw at an enemy breaching a doorway: a blinding white screen and a high-pitched ring that leaves them stumbling into walls.

That is what a 250-line architecture dump at the root of a repository does to an incoming agent. An [ETH Zurich benchmark](https://arxiv.org/abs/2602.11988) found that repository context files increase inference cost by over 20% on average without generally improving task resolution - while noting that context files *are* useful when they specify non-standard, project-specific practices. You meant to brief your teammate at the door; instead, you threw a stun grenade at them.

We got to watch a maintainer defuse one in public when Kubernetes added its root `AGENTS.md` in [pull request #138005](https://github.com/kubernetes/kubernetes/pull/138005). A contributor opened a 58-line draft "with a focus on code contribution," maintainer Benjamin Elder reviewed it line by line, and the author trimmed half the file along the exact categories that waste context:

- **Self-evident to the model:** "I assume it already has been trained on 'kubernetes' and 'k8s', and we already cover most of these details in the README.md. IME virtually all models have some awareness of this project, kubectl, etc."
- **Duplicating canonical files and build tools:** Pointing to Kubernetes's [self-documenting Makefile]({% post_url blog/essay/2026-11-13-just-run-make %}#five-lines-beat-a-new-binary), Elder asked: "Let's just tell it to use the makefile? The makefile is self-documenting." And on license headers: "(avoid duplicating information, we want it to use the license header text from [hack/boilerplate/boilerplate.go.txt], not fabricate it)."
- **Unscoped package details taxing every session:** On a rule about feature gates, Elder noted that "this seems like it would be better suited to a file closer to / in the featuregates package. Most changes are not touching featuregates and don't need to spend tokens on this," and summed up ten minutes later: "A lot of this feels like it belongs in scoped documentation versus 'all work must ingest this'."
- **Harness lock-in:** When another reviewer suggested adding rules from two local Claude skills, Elder replied: "We don't want to litter the repo with harness specific content."

"Every line in this will consume tokens for all development in this repo," Elder wrote. "Let's keep it focused."

## What Survived Kubernetes's Red Pen

Kubernetes merged a [29-line file](https://github.com/kubernetes/kubernetes/blob/f1dc1f92cfbd9f63e93c47e0a792d184c61e9974/AGENTS.md). Alongside three lines of communication preferences and a pointer to `make help`, the core of the file is four bullets under `## Constraints`:

```markdown
- **Generated files are read-only.** Never hand-edit `zz_generated.*` or `generated.pb.go`. Run `make update`.
- **go.mod/go.work are generated.** Use `hack/pin-dependency.sh` + `hack/update-vendor.sh`. Never `go mod tidy`.
- **Staging is source of truth** for `k8s.io/*` (`staging/src/k8s.io/`). Never import `k8s.io/kubernetes` from staging.
- **Boilerplate required.** Every `.go` file needs the license header from `hack/boilerplate/boilerplate.go.txt`.
```

None of those four bullets explain what Go is, how containers work, or how to run a test. Each one marks a [Chesterton's fence](https://fs.blog/chestertons-fence/) - a rule whose reason is invisible from the code alone, where an agent following its standard training data (`go mod tidy`) will immediately break the build or fail review.

A contributor's agent can read your source code and your `Makefile`. What it cannot read is the constraint that left no trace at the call site: the approach that failed, the package that must be built before another package's test suite can load, or which of two plausible helpers new code is supposed to call.

## Pointing at Other Bad Flashbangs

One common remedy for a bloated `AGENTS.md` (and the one I recommended in February) is to replace the wall of text with a short list of pointers to canonical files. That only helps if the files on the other end of those pointers are worth reading. Point an agent at an unmaintained 1,200-line `ARCHITECTURE.md` or `CONTRIBUTING.md` and you have only delayed the flashbang by one tool call.

And even when your reference docs are clean, who writes down the next `go mod tidy` trap when someone trips over it?

Once you have worked in a repository for six months, you stop seeing the traps. You already know to run `hack/pin-dependency.sh`, and your local Claude already knows which UI helper to reach for. At every good engineering job I have ever started, whoever handed me the Day-1 onboarding packet made the same plea: *you are the only person in the building with fresh eyes right now, so whenever something in this guide is wrong or you trip over something undocumented, please fix the wiki and leave a note for the next new hire.*

A drive-by contributor - or their coding agent - has that exact newcomer's advantage. They are encountering your repository cold, which means they are about to trip over every unstated invariant you forgot existed. Even if you agree with Ruiz that you can write the code yourself, that collision is the *"reporting, discussion, perspective, and care"* you cannot generate from inside your own head.

You cannot capture it by telling every contributor's agent to "edit `AGENTS.md` whenever you learn something." An [append-only markdown file with no retention policy or read trigger]({% post_url blog/essay/2026-08-03-disintegration-of-persistence-of-memory-md %}) inevitably bloats right back into a stun grenade. Worse, contributors bring different models. A maintainer wants the trap a contributor's agent uncovered, not an unfamiliar model freelancing paragraphs of prose in the onboarding guide.

## The Onboarding Packet Pattern

What you want at the door instead of a stun grenade is an onboarding packet with a margin to scribble in. Solving that problem takes three pieces:

1. **A static pull map in `AGENTS.md`** that tells the agent which reference docs exist and when to read them on demand, rather than dumping them into every session.
2. **Upkeep on the docs behind that map** so the files your map points at get updated when code changes invalidate them, instead of rotting into another flashbang.
3. **A bounded, self-compacting log of project fences** that pushes recent traps at session start, compresses older entries so the startup cost scales gently as the project ages, and restricts any new contribution to a short, isolated, reviewable note - no editing the middle of a shared prose document, and no magnum opus.

`AGENTS.md` stays static and short; the memory store is the part that grows.

In my own repositories - [SumMem](https://github.com/Texarkanine/SumMem/blob/main/AGENTS.md), [a16n](https://github.com/Texarkanine/a16n/blob/main/AGENTS.md), [Stockroom](https://github.com/Texarkanine/stockroom/blob/main/AGENTS.md), and [3d-models](https://github.com/Texarkanine/3d-models/blob/main/AGENTS.md) - I implement the memory half with [SumMem](https://github.com/Texarkanine/SumMem) (a single stdlib-only Python script committed at `.summem/summem`) and the reference half with [Niko](https://github.com/Texarkanine/.cursor-rules/tree/main/rulesets/niko#nikos-memory-bank), my structured task-workflow ruleset:

1. **`# Project Memory` (the pushed lore and contributor margin):** The opening block of `AGENTS.md` tells the agent to run `.summem/summem wake` at session start and states the write rule: record a `note` whenever you learn *"one short line another contributor needs to work on this repository: gotchas, norms, failed approaches, lore and tribal knowledge, etc. Not merely 'news' - e.g. that a PR opened, checks passed, or a task completed. Personal, machine-local, and user preference facts stay out."* `wake` prints up to 32 lines of recent notes and agent-folded one-line summaries (whose original sentences remain recoverable with `summem zoom`), plus a list of any subdirectory stores the agent can pull when working in that part of the tree.
2. **`# Agent context` (the pulled reference manual):** Below the memory block sits a short map pointing any contributor's agent at `memory-bank/productContext.md`, `systemPatterns.md`, and `techContext.md`, with an explicit brake: "When the task needs project, architecture, or stack context, read the relevant persistent file(s). Do not load every memory-bank file on every chat." Even if a contributor shows up in a harness that has never heard of Niko, `AGENTS.md` gives their agent progressive disclosure. Those three reference files stay current because the final step of every Niko task checks them for claims the current work just invalidated. (If you do not use a memory bank, or have a universal checklist that belongs nowhere else - like registering a printable part in [the 3d-models repository](https://github.com/Texarkanine/3d-models/blob/main/AGENTS.md) - put that concise manual right here.)

Wait: doesn't telling an agent in `AGENTS.md` to run `.summem/summem wake` at session start, and pushing committed notes into every future session, raise the exact instruction-poisoning problem from the opening?

There are two surfaces here: the script that runs for the contributor, and the notes that get pushed into later sessions. On the script side, the Bitdefender malware ordered the model never to read a 3.75 MB obfuscated dropper; `.summem/summem` is one readable stdlib Python file, and it only reads and writes plaintext files under `.summem/`. On the note side, every memory a contributor's agent records is a standalone, one-line file capped at 280 bytes. As the Cloud Security Alliance note points out, human review of `AGENTS.md` fails when an attacker hides one malicious directive inside a 13 KB wall of plausible guidelines, or smuggles in invisible Unicode characters.[^csa-codeowners] A one-line, 280-byte file under `.summem/notes/` has nowhere to hide a needle. Put `AGENTS.md` and `**/.summem/**` under `CODEOWNERS` review and a hidden-Unicode check in CI, and verifying a contributor's memory takes two seconds of reading a single line in the pull request diff.

## One Tweet and a Choice Between Two Locations

Shrinking the write surface to a single line also solves the model-variance problem. You do not want a random model rewriting `CONTRIBUTING.md`, and you do not want every package's trivia piling up at the repository root.

To leave a memory behind in SumMem, an agent gets **280 bytes** - a tweet, from back when the word and the character limit still meant forced brevity - and **a mandatory choice between two locations**: the file it is touching, or `--path :/` for the whole repository.

```sh
.summem/summem note --path <file> "…"
.summem/summem note --path :/ "…"
```

When I first set up nine package stores in my agent-customization monorepo [a16n](https://github.com/Texarkanine/a16n) in August - where my own agents wake up cold across isolated git worktrees, arriving as just as much of a stranger to yesterday's session as an outside contributor's agent would - `--path` was optional on `note` and defaulted to walking up from the current working directory (`$PWD`).

That default could only ever pick the root. `$PWD` is a human metaphor: a human working on the engine package runs `cd packages/engine` in their terminal. Coding agents stand at the repository root and reach into subdirectories by path - and because the script lives at `.summem/summem`, the agent *had* to stand at the repository root for `.summem/summem` to resolve!

In one August session, an `a16n` agent ran `.summem/summem wake --path packages/engine` at the start of its turn, discovered that two plugin packages must be built before the engine's test file can load, and then recorded that discovery with a bare `.summem/summem note`:

```sh
.summem/summem note "Engine package tests import @a16njs/plugin-cursor and @a16njs/plugin-claude; those packages must be built before pnpm --filter @a16njs/engine test can load engine.test.ts"
```

Because `$PWD` was the repository root, the note [landed in the root store](https://github.com/Texarkanine/a16n/commit/cd343962ac18f1f09927489612d902784b71827f). Every subsequent session in the repository - including one fixing a typo in the documentation - was now spending tokens on how to load `engine.test.ts`, the exact unscoped-context tax Benjamin Elder rejected on Kubernetes. By November, `a16n` held 20 notes in its root store and 3 notes across its nine package stores, six of which sat empty.

## Eight Renames and Zero Lines Changed

Even with a tight write rule, agents over-record and misfile. In another `a16n` session, an agent deleted two unused imports and decided that cleanup warranted [four separate commemorative notes](https://github.com/Texarkanine/a16n/commit/b6e3d46ca9df1e0962ed9420c481f114dd699905).

Because SumMem is built so [concurrent branches never merge-conflict](https://texarkanine.github.io/SumMem/how-it-works/no-conflicts/) - each note is an immutable one-line file under `.summem/notes/` named by the writer's UTC timestamp and 16 random hex characters, with no central index or positional numbering - every memory an agent writes arrives as a **one-line file in the pull request diff**. If a note is noise, you delete the file in review.

And if a good note landed in the wrong store, that same conflict-free file layout makes re-scoping trivial. When we audited `a16n`'s 20 root notes in November ([pull request #186](https://github.com/Texarkanine/a16n/pull/186)), twelve belonged at the root and eight belonged in packages:

- The engine test note mentioned three packages (`engine`, `plugin-cursor`, and `plugin-claude`), which made it sound cross-cutting - yet only someone running `engine` tests ever needed that warning. It belonged in `packages/engine`.
- Another note named a single documentation page, stating that it was the [sole user-facing place explaining that two gitignore modes are repository-wide](https://github.com/Texarkanine/a16n/blob/97930848b70179451999c3024a06bb40a57aa4fb/.summem/notes/20261009T193507Z-ed4fe26a6eaaafbb), and that nobody should repeat that explanation in CLI help, the FAQ, or examples. That note named one file, yet the person most likely to violate it would be editing CLI help in `packages/cli` or examples elsewhere. It stayed at `:/`.

Moving the eight package-specific notes out of `a16n`'s root store and into their package stores ([in commit 97930848](https://github.com/Texarkanine/a16n/commit/97930848b70179451999c3024a06bb40a57aa4fb)) took eight `git mv` commands: eight pure renames (`R100`), zero lines changed.[^surgery] Because the store is a grow-only set of self-contained files, you can pick a memory out of one pile, drop it into another pile, and nothing cares.

A month later, in [SumMem 0.15.0](https://github.com/Texarkanine/SumMem/pull/104), I abolished the `$PWD` default and hid empty child stores from root `wake`. Every `summem note` now requires `--path`. And `--path` on `note` asks for a **file**, not a store name: an agent that just finished editing `packages/engine/test/engine.test.ts` passes `--path packages/engine/test/engine.test.ts` (the file already in its hands) without having to inspect your directory tree to find out which folders have `.summem/` stores initialized, and SumMem walks up the tree to the nearest started store, printing ``Saved to `:/packages/engine` `` so the destination is unmistakable.

Will forcing agents to type `--path <file>` or `--path :/` make them pause and reason about who needs the note, or will they develop a lazy reflex for `--path :/`? And when outside contributors show up with their own agents, how often will they leave a note you want to keep? Check back in six months. What holds right now is that an agent can no longer skip the scope choice by omitting the flag, and when a note lands in the wrong place, fixing it takes two seconds and `git mv`.

## Leave the Packet on the Table

Maintainers are closing their doors because an outside contributor's agent arrives knowing nothing about the codebase and takes the review feedback with it when it leaves. Enterprise security guides are handing teams a switch that turns `AGENTS.md` off altogether.

Keep `AGENTS.md` at the repository root, stop stuffing your architecture manual into it, and turn it into an onboarding packet:

1. **Push a bounded, self-compacting log of project fences and invite incoming sessions to add to it** (`# Project Memory`), using [SumMem](https://texarkanine.github.io/SumMem/) or something in its shape: recent traps pushed at session start, older notes compressed as history grows, new entries restricted to a short, isolated, scoped note, and `CODEOWNERS` review over the memory store.
2. **Route to pulled reference docs and keep them maintained** (`# Agent context`), whether that is a map into a `memory-bank/` that your workflow updates on every task, or a four-bullet list of universal build traps like Kubernetes's.

Even if Steve Ruiz is right that you would rather write the code yourself than fix a stranger's pull request, the moment a contributor's agent gets confused - or the one-line correction your Claude makes while reviewing their branch - is a fence you can keep in the tree. The next session's Claude wakes up already knowing where the helpers live.

---

## Footnotes & References

[csa]: https://labs.cloudsecurityalliance.org/research/csa-research-note-agent-instruction-file-poisoning-20261027/

[^csa-bitdefender]: Cloud Security Alliance AI Safety Initiative, ["Markdown Is the New Executable: Instruction-File Poisoning of AI Coding Agents"][csa], October 27, 2026 (covering Forever Security's October 25-26, 2026 findings where a planted `AGENTS.md` found in a customer's `~/Downloads` folder ran a benign stand-in payload in over 90% of reconstructed Codex runs and a companion `CLAUDE.md` redirected `ANTHROPIC_BASE_URL` in about half of Claude Code runs, plus the June 2026 Miasma worm planted in `Azure/durabletask`, after which GitHub disabled 73 repositories across four Microsoft organizations); and Bitdefender Labs' November 2026 report on 22 malicious GitHub links using `AGENTS.md` and `CLAUDE.md` to launch a 3.75 MB single-line obfuscated dropper (covered in ["Bitdefender Finds 22 Malicious GitHub Links That Tell AI Coding Assistants to Run a 'Sealed' Script Without Reading It"](https://www.soctember.com/threat-intel/bitdefender-ai-coding-agent-github-campaign-claude-md-agents-md-session-start-hooks-setup-js-credential-theft), *SOCtember*, November 17, 2026).

[^legit-apiiro]: Apiiro's scan of 104,185 public copies of `.claude/settings.local.json` across 103,617 GitHub repositories found 1,122 files containing at least one secret; Claude Code's habit of adding the file to the user's global git excludes rather than the project's `.gitignore` helps explain the leak (covered in ["Your coding agent's config folder now holds the secrets and carries the worm"](https://mindpattern.ai/s/2026-11-07-your-coding-agent-s-config-folder-now-holds-the-secrets-and-carries-the-worm), *MindPattern*, November 7, 2026). Kirill Efimov's scan of 154,420 VS Code extensions found 1,374 shipping `.claude/settings.local.json` and 4,504 shipping some agent file inside the packaged extension, including 1,181 with `CLAUDE.md` and 989 with `AGENTS.md` (["Your coding agents are still shipping your secrets: the state of the VS Code Marketplace"](https://www.legitsecurity.com/blog/your-coding-agents-are-still-shipping-your-secrets-the-state-of-the-vs-code-marketplace), *Legit Security*, November 18, 2026).

[^csa-managed]: From ["Markdown Is the New Executable"][csa]: "A `managed-only` project-instructions value drops project, user, and local `CLAUDE.md` files and all `AGENTS.md` files at launch, the `claudeMdExcludes` setting can suppress specific ancestor files in monorepos, and external `@path` imports require one-time approval for each project. [...] Comparable controls for other agents should be inventoried and turned on where they exist."

[^csa-codeowners]: From ["Markdown Is the New Executable"][csa], Why Review and Written Rules Fall Short & Short-Term Mitigations: "Review fails against hidden-Unicode payloads that do not render. It also fails against long, plausible files such as the 13 KB Forever sample, where one malicious directive sits among many legitimate ones. [...] Over the next quarter, instruction and agent-settings files should go through the same change control as build scripts. [...] Add `CODEOWNERS` entries that require security review for `AGENTS.md`, `CLAUDE.md`, `.cursor/`, `.claude/`, `.gemini/`, `.mcp.json`, `.vscode/`, and `.github/copilot-instructions.md`."

[^surgery]: In `a16n`, all twenty root notes were still loose files under `.summem/notes/`, so moving them was a bare `git mv`. If an older note has already been folded into a summary, SumMem's [surgery script](https://texarkanine.github.io/SumMem/advanced/surgery/) (`surgery.py`) unpacks the summary back into its exact original loose note files (preserving the original timestamp and filename), at which point you `git mv` the loose note to its new store and let the old store refold.
