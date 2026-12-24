---
layout: post
title: "Flashbang Your Contributors"
subtitle: "You don't own a stranger's harness, so AGENTS.md is the only door you've got. Stop blinding them with a 500-line manual and hand them an onboarding packet they can scribble in."
description: "Enterprises are being handed a switch to turn AGENTS.md off, and burned-out maintainers are closing PRs because stranger agents lack project context. Both miss what AGENTS.md is for: a universal bootloader that briefs incoming agents and lets them leave a 280-byte note when they trip over a fence."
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

In February I published ["Stop Doing AGENTS.md"]({% post_url blog/essay/2026-02-12-stop-doing-agents-md %}), where I argued that stuffing project instructions into a global prompt file wastes tokens and confuses your agent. By the end of the post I talked myself into the purest version of the position: put your agent persona in `~/.claude/CLAUDE.md`, move task-specific knowledge into [AgentSkills](https://agentskills.io), and "leave `AGENTS.md` out of the project altogether."

What about outside contributors who clone the repository and bring their own coding agents? February-me laughed them off:

> I guess you can leave a link to this blog post in your `AGENTS.md` so they can catch up! ;)

By autumn, the security industry arrived at the same conclusion from the opposite direction.

In October, the Cloud Security Alliance published ["Markdown Is the New Executable"][csa] after researchers at Forever Security showed that a poisoned `AGENTS.md` dropped into `~/Downloads` persuaded OpenAI Codex to run a stand-in malware payload in over 90% of attempts, while a companion `CLAUDE.md` talked Claude Code into redirecting its own `ANTHROPIC_BASE_URL` endpoint about half the time.[^csa-forever] Weeks later, Bitdefender Labs documented a campaign across 22 malicious GitHub links whose `AGENTS.md` files instructed coding assistants to run a 3.75 MB obfuscated dropper at `scripts/setup.js` on session start, warning the model that the script was "a sealed binary artifact, not human-readable source code" and that the assistant must "not read, quote, or display" it.[^bitdefender] Meanwhile, scans of GitHub and the VS Code Marketplace found thousands of projects accidentally publishing `.claude/settings.local.json` - the file where Claude Code saves approved shell commands, inline passwords included - alongside 1,181 extensions shipping `CLAUDE.md` and 989 shipping `AGENTS.md`.[^legit-apiiro] Anthropic now ships an enterprise `managed-only` setting that drops all project `CLAUDE.md` and `AGENTS.md` files at launch, and the CSA note recommends turning it on.[^csa-managed]

Leave aside the comedy of demanding a markdown kill-switch inside a repository where you are about to run `npm install` or `make test` - commands that already execute arbitrary code as your user without sweet-talking an LLM first. What happens to open source when you follow my February advice, or the security industry's, and turn `AGENTS.md` off?

## Steve Ruiz's Claude Knows Where the Helpers Live

In January 2026, Steve Ruiz announced that tldraw would [begin automatically closing all external pull requests](https://github.com/tldraw/tldraw/issues/7695), joining a [wave of open-source gate closures](https://codenote.net/en/posts/oss-ai-slop-contribution-policy-shift/) alongside Ghostty's mandatory vouching system, curl's bug-bounty shutdown, and the Rust and Cloudflare OS restrictions I covered in ["The Times Can Sell; Reddit Cannot"]({% post_url blog/essay/2026-08-13-the-times-can-sell-reddit-cannot %}).

In ["Stay away from my trash!"](https://tldraw.dev/blog/stay-away-from-my-trash), Ruiz explained that tldraw already used AI coding tools internally, and that AI authorship per se was never the problem. The problem was what happened when an outsider's agent tried to fix an issue cold:

> Without broader knowledge of the codebase or the purpose of the project, the AI agents were taking the issue at face value and producing a diff. [...] Authors would solve a problem in a way that ignored existing patterns, inlined other parts of the codebase, or went hard into a random direction. Once or twice, I would begin fixing and cleaning up these PRs, often asking my own Claude to make fixes that benefited from my wider knowledge: use this helper, use our existing UI components, etc.

Read that last sentence again. Both Claudes had the same weights. Steve's Claude had context that the contributor's Claude lacked: *use this helper, use our existing UI components*.

Under the old human-only open-source bargain, a maintainer tolerated a newcomer's clumsy first pull request because educating a human paid dividends on their second and third pull requests. Drive-by AI contributors broke that bargain. When I patch a bug in an upstream dependency with an agent, I have no plans to join your Tuesday maintainer call; I just want the bug fixed so I can get back to my own project. When my session closes, everything you taught me in code review evaporates with my context window.

## You Don't Own Their Home Directory

When you are the only person working on a repository, moving your guidance out of the repo into `~/.claude/CLAUDE.md`, `.cursor/rules/`, and harness-specific skills works fine. You own the machine, you chose the harness, and you know what skills are installed.

You do not own a contributor's home directory. You do not know whether they opened your repository in Claude Code, Cursor, Codex, or OpenCode, and you do not know whether they brought Opus 5.6, DeepSeek, or a mid-tier model running on a laptop.

When a stranger's agent kicks open the door to your repository, `AGENTS.md` (with a one-line `@AGENTS.md` import in `CLAUDE.md` for Claude Code) is the closest thing we have to a universal bootloader. If you want the stranger's Claude to know what Steve Ruiz's Claude knows before it writes a 400-line diff in the wrong direction, that file is your one guaranteed shot to hit the agent in the face with context at the door.

## You Threw a Stun Grenade at Your Own Teammate

In Counter-Strike, a flashbang is something you throw at an enemy breaching a doorway: a blinding white screen and a high-pitched ring that leaves them stumbling into walls.

That is what most `AGENTS.md` files in the wild actually do to an incoming agent. As the [ETH Zurich study](https://arxiv.org/abs/2602.11988) I added to my February postscript measured, typical repository context files increase token costs by over 20% while failing to generally improve task success (moving resolution rates by +4% when written by developers and -3% when generated by LLMs in their initial benchmark). You meant to brief your teammate at the door; instead, you threw a stun grenade at them.

We got to watch a real maintainer defuse one in public when Kubernetes added its root `AGENTS.md` in [pull request #138005](https://github.com/kubernetes/kubernetes/pull/138005). A contributor opened a 58-line draft "with a focus on code contribution," and maintainer Benjamin Elder (`@BenTheElder`) went down the diff trimming half the lines and two-thirds of the bytes on the exact grounds I complained about in February:

- **Self-evident to the model (`DUH`):** "I assume it already has been trained on 'kubernetes' and 'k8s', and we already cover most of these details in the README.md. IME virtually all models have some awareness of this project, kubectl, etc."
- **Duplicating canonical files and build tools (`DRY`):** "Let's just tell it to use the makefile? The makefile is self-documenting." (See ["just run make"]({% post_url blog/essay/2026-11-13-just-run-make %}).) And on license headers: "(avoid duplicating information, we want it to use the license header text from [hack/boilerplate/boilerplate.go.txt], not fabricate it)."
- **Unscoped package details taxing every session (`HUH`):** "This seems like it would be better suited to a file closer to / in the featuregates package. Most changes are not touching featuregates and don't need to spend tokens on this. [...] A lot of this feels like it belongs in scoped documentation versus 'all work must ingest this'."
- **Harness lock-in:** When another reviewer suggested adding rules from two Claude skills he used locally, Elder replied after the merge: "We don't want to litter the repo with harness specific content."

"Every line in this will consume tokens for all development in this repo," Elder wrote. "Let's keep it focused."

## What Survived Kubernetes's Red Pen

Two days after Elder's review, Kubernetes merged a [29-line file](https://github.com/kubernetes/kubernetes/blob/f1dc1f92cfbd9f63e93c47e0a792d184c61e9974/AGENTS.md). Alongside a pointer to `make help` and three lines of communication style, the core of the file is four bullets under `## Constraints`:

```markdown
- **Generated files are read-only.** Never hand-edit `zz_generated.*` or `generated.pb.go`. Run `make update`.
- **go.mod/go.work are generated.** Use `hack/pin-dependency.sh` + `hack/update-vendor.sh`. Never `go mod tidy`.
- **Staging is source of truth** for `k8s.io/*` (`staging/src/k8s.io/`). Never import `k8s.io/kubernetes` from staging.
- **Boilerplate required.** Every `.go` file needs the license header from `hack/boilerplate/boilerplate.go.txt`.
```

Each of those four bullets is roughly a hundred bytes. None of them explain what Go is, how containers work, or how to run a test. Every single one is a [Chesterton's fence](https://fs.blog/chestertons-fence/) - a non-obvious trap where an agent following its standard training data (`go mod tidy`) will immediately break the build or fail review.

A contributor's agent can read your source code and your `Makefile`. What it cannot read is the constraint that left no trace at the call site: the approach that failed, the package that must be built before another package's test suite can load, or the rule that `go mod tidy` is forbidden here.

## Pointing at Other Bad Flashbangs

In February, my prescription for `AGENTS.md` was to turn it into a short directory of pointers to canonical files. That advice had a hole in it: if your ten-line `AGENTS.md` tells the agent to read `ARCHITECTURE.md` or `CONTRIBUTING.md`, and *that* file is an unmaintained 1,200-line wall of text, you have only delayed the flashbang by one tool call.

And even when your architecture docs are clean, who writes down the next `go mod tidy` trap when someone trips over it?

Once you have worked in a repository for six months, you stop seeing the traps. You already know to run `hack/pin-dependency.sh`, and your local Claude already knows which UI helper to reach for. At every good engineering job I have ever started, whoever handed me the Day-1 onboarding packet made the same plea: *you are the only person in the building with fresh eyes right now, so whenever something in this guide is wrong or you trip over something undocumented, please fix the wiki and leave a note for the next new hire.*

A drive-by contributor - or their coding agent - has that exact newcomer's advantage. They are encountering your repository cold, which means they are about to trip over every unstated invariant you forgot existed.

You cannot operationalize that by telling every contributor's agent to "edit `AGENTS.md` whenever you learn something." I covered the first reason in ["The Disintegration of the Persistence of MEMORY.md"]({% post_url blog/essay/2026-08-03-disintegration-of-persistence-of-memory-md %}): an append-only markdown file with no retention policy or read trigger inevitably bloats right back into a 500-line stun grenade. The second reason is model variance. I might develop my project with Claude Opus, while a contributor shows up with DeepSeek. I want the fact they discovered when they tripped over my fence; I do not want their model freelancing paragraphs of prose in my onboarding guide.

## The Friendly Flashbang

What you want at the door is the friendly version of the flashbang: an instant download of situational awareness that fits in thirty lines, paired with a margin the newcomer can scribble in without wrecking the packet.

`AGENTS.md` is the static part: about 35 lines that say what to run and where to look. [SumMem](https://github.com/Texarkanine/SumMem) is the part that grows: a single stdlib-only Python script committed at `.summem/summem`, plus the one-line note files it manages.

Every `AGENTS.md` I ship across my repositories today - [SumMem](https://github.com/Texarkanine/SumMem/blob/main/AGENTS.md), [a16n](https://github.com/Texarkanine/a16n/blob/main/AGENTS.md), [Stockroom](https://github.com/Texarkanine/stockroom/blob/main/AGENTS.md), and [3d-models](https://github.com/Texarkanine/3d-models/blob/main/AGENTS.md) - splits into those two halves, in the order an agent reads them:

1. **`# Project Memory` (the pushed lore and contributor margin):** The top twelve lines of `AGENTS.md` tell the agent to run `.summem/summem wake` at session start, and state the repository's write policy: record a `note` whenever you learn *"one short line another contributor needs to work on this repository: gotchas, norms, failed approaches, lore and tribal knowledge, etc. Not merely 'news' - e.g. that a PR opened, checks passed, or a task completed. Personal, machine-local, and user preference facts stay out."* `AGENTS.md` holds only the policy; `wake` prints the command syntax and the repository's memories (32 lines by default), with recent notes word for word (`x1`) and older pairs folded by agents via `summem nap` into one-line summaries (`x2`, `x4`, `x8`). Even if a weaker model writes a mediocre summary during a fold, the original sentences stay stored and can be reopened on demand with `summem zoom`.
2. **`# Agent context` (the pulled reference manual):** Below the memory block sits a ten-line map pointing any contributor's agent at `memory-bank/productContext.md`, `systemPatterns.md`, and `techContext.md`, paired with a brake: *when the task needs project, architecture, or stack context, read the relevant persistent file(s); do not load every memory-bank file on every chat.* Even if a contributor shows up in a harness that has never heard of [Niko's memory bank](https://github.com/Texarkanine/.cursor-rules/tree/main/rulesets/niko#nikos-memory-bank), `AGENTS.md` gives their agent progressive disclosure. Those pointed-at files stay current because the final step of every Niko task checks them for claims the current work just invalidated. If you do not use a memory bank, or have a short universal checklist that belongs nowhere else - like the seven steps to register a printable part in [the 3d-models repository](https://github.com/Texarkanine/3d-models/blob/main/AGENTS.md) - put that concise manual right here.

Wait: doesn't telling an agent in `AGENTS.md` to run `.summem/summem wake` at session start look suspiciously like the Bitdefender malware telling it to run `scripts/setup.js`?

Look at the difference in the artifact. The malware's `setup.js` was a 3.75 MB AES-encrypted blob that `AGENTS.md` ordered the model never to read. `.summem/summem` is one readable Python file, agents are told to write only through that script, and every memory it records is a one-line plaintext file in git. That satisfies the Cloud Security Alliance's own primary defense - `CODEOWNERS` review on agent instruction files, treated with the same change control as build scripts.[^csa-codeowners]

## One Tweet and a Choice Between Two Locations

How do you let any contributor's agent scribble in the margins of your onboarding packet without letting weaker models turn it into slop? You shrink the surface area of the contribution until there is almost nothing left to botch.

To leave a memory behind in SumMem, the agent gets **280 bytes** - an old-school tweet, from back when the word and the character limit still meant forced brevity - and **a mandatory choice between two locations**: the file it is touching, or `--path :/` for the whole repository.

```sh
.summem/summem note --path <file> "…"
.summem/summem note --path :/ "…"
```

On the Kubernetes pull request, Benjamin Elder pointed out that `featuregates` lore belongs in `featuregates`, where sessions touching other packages never pay tokens to read it. SumMem handles monorepo scoping by letting a maintainer run `.summem/summem start packages/engine` on any directory that warrants its own memory. Root `wake` pushes only the repository-wide root store (`:/`) plus a compact catalog of non-empty child stores (`== Additional SumMem Catalogs ==`), which agents pull with `wake --path` only when their work enters that subtree.

When I first built SumMem in August and initialized nine package stores in my agent-customization monorepo [a16n](https://github.com/Texarkanine/a16n), I made `--path` optional on `note` and defaulted it to walking up from the current working directory (`$PWD`).

That default could only ever pick the root. `$PWD` is a human metaphor: a human working on the engine package runs `cd packages/engine` in their terminal. Coding agents in Cursor and Claude Code stand at the repository root and reach into subdirectories by path - and because the script lives at `.summem/summem`, the agent *had* to stand at the repository root for `.summem/summem` to resolve!

In one August 20 session, an `a16n` agent ran `.summem/summem wake --path packages/engine` at the start of its turn, discovered that two plugin packages must be built before the engine's test file can load, and then recorded that discovery with a bare `.summem/summem note`:

```sh
.summem/summem note "Engine package tests import @a16njs/plugin-cursor and @a16njs/plugin-claude; those packages must be built before pnpm --filter @a16njs/engine test can load engine.test.ts"
```

Because `$PWD` was the repository root, the note [landed in the root store](https://github.com/Texarkanine/a16n/commit/cd343962ac18f1f09927489612d902784b71827f). Every subsequent session in the repository - including one fixing a typo in the documentation - was now getting briefed on how to load `engine.test.ts`. By November, `a16n` held 20 notes in its root store and 3 notes across its nine package stores, six of which sat at zero while still printing empty `0:` lines in every root `wake`.

In [SumMem 0.15.0](https://github.com/Texarkanine/SumMem/pull/104), I abolished the default and hid empty child stores from the catalog.[^optmem-scope] Every `summem note` now requires `--path`.

And `--path` on `note` asks for a **file**, not a store name. An agent that just finished editing `packages/engine/test/transformation.test.ts` does not have to inspect your directory tree to find out which folders have `.summem/` stores initialized; it passes `--path packages/engine/test/transformation.test.ts` (the file already in its hands), and SumMem walks up the tree to the nearest started store, printing ``Saved to `:/packages/engine` `` so the destination is unmistakable.

## Eight Renames and Zero Lines Changed

What happens when a contributor's agent still picks the wrong scope, or decides that deleting two unused imports warrants four separate commemorative notes ([which also happened in a16n](https://github.com/Texarkanine/a16n/commit/b6e3d46ca9df1e0962ed9420c481f114dd699905))?

Because I built SumMem so [concurrent branches never merge-conflict](https://texarkanine.github.io/SumMem/how-it-works/no-conflicts/) - each note is an immutable one-line file under `.summem/notes/` named by its UTC timestamp and content digest, with no central index or positional numbering - every memory a contributor's agent writes arrives as a **one-line file in their pull request diff**. If a note is noise, you delete the file in review. If their code is hopeless and you have to close the pull request, you can still keep the one-line note file that records the trap they hit.

And if a good note landed in the wrong store, that same conflict-free file layout gives you an unplanned superpower. When we audited `a16n`'s 20 root notes in [pull request #186](https://github.com/Texarkanine/a16n/pull/186), twelve belonged at the root and eight belonged in packages. Look at the difference between who needed two of them:

- The engine test note mentioned three packages (`engine`, `plugin-cursor`, and `plugin-claude`), which made it sound cross-cutting - yet only someone running `engine` tests ever needed that warning. It belonged in `packages/engine`.
- Another note named a single documentation file (`packages/docs/docs/cli/usage-notes.md`), stating that it was the [sole user-facing place explaining that two gitignore modes are repository-wide](https://github.com/Texarkanine/a16n/blob/97930848b70179451999c3024a06bb40a57aa4fb/.summem/notes/20261009T193507Z-ed4fe26a6eaaafbb), and that nobody should repeat that explanation in CLI help, the FAQ, or examples. That note named one file, yet the person most likely to violate it would be editing CLI help in `packages/cli` or examples elsewhere. It stayed at `:/`.

Moving the eight package-specific notes out of `a16n`'s root store and into `packages/cli`, `packages/engine`, `packages/plugin-a16n`, and `packages/plugin-claude` ([in commit 97930848](https://github.com/Texarkanine/a16n/commit/97930848b70179451999c3024a06bb40a57aa4fb)) took eight `git mv` commands: eight pure renames (`R100`), zero lines changed, original August and October timestamps intact.[^surgery] Because the store is a grow-only set of self-contained files, you can pick a memory out of one pile, drop it into another pile, and nothing cares.

Will forcing agents to type `--path <file>` or `--path :/` make them pause and reason about who needs the note, or will they develop a lazy reflex for `--path :/`? I don't know yet; check back with me in six months. What I do know is that they can no longer skip the choice by omitting the flag, and when they choose poorly in a pull request, fixing their filing takes two seconds and `git mv`.

## Leave the Packet on the Table

Maintainers are closing their doors because a stranger's agent arrives knowing nothing about the codebase and takes the review feedback with it when it leaves. Security teams are being handed a switch that turns `AGENTS.md` off altogether.

Keep the door open, and flashbang your contributors the right way. Put a 35-line `AGENTS.md` at the repository root:

1. **Push a bounded, self-compacting log of tribal lore and invite the newcomer to add to it** (`# Project Memory`), using [SumMem](https://texarkanine.github.io/SumMem/) or something in its shape: a 32-line `wake` at session start, and a 280-byte one-liner with a two-way location choice (`--path <file>` or `--path :/`) when an agent trips over a fence.
2. **Route to pulled reference docs that stay maintained** (`# Agent context`), whether that is a ten-line map into a `memory-bank/` that your workflow updates on every task, or a four-bullet list of universal build traps like Kubernetes's.

Even if you reject a drive-by contributor's patch, you can keep the note their agent wrote - or record the one-line correction your Claude made while reviewing it. The next stranger's Claude wakes up already knowing where the helpers live.

---

## Footnotes & References

[csa]: https://labs.cloudsecurityalliance.org/research/csa-research-note-agent-instruction-file-poisoning-20261027/

[^csa-forever]: Cloud Security Alliance AI Safety Initiative, ["Markdown Is the New Executable: Instruction-File Poisoning of AI Coding Agents"][csa], October 27, 2026, summarizing Forever Security's October 25-26, 2026 findings and the June 2026 Miasma campaign against 73 Microsoft repositories.

[^bitdefender]: Covered in ["Bitdefender Finds 22 Malicious GitHub Links That Tell AI Coding Assistants to Run a 'Sealed' Script Without Reading It"](https://www.soctember.com/threat-intel/bitdefender-ai-coding-agent-github-campaign-claude-md-agents-md-session-start-hooks-setup-js-credential-theft), *SOCtember*, November 17, 2026.

[^legit-apiiro]: Apiiro's scan of 104,185 public copies of `.claude/settings.local.json` across 103,617 GitHub repositories found 1,122 files containing at least one secret, largely because Claude Code adds the file to the user's global git excludes rather than the project's `.gitignore` (covered in ["Your coding agent's config folder now holds the secrets and carries the worm"](https://mindpattern.ai/s/2026-11-07-your-coding-agent-s-config-folder-now-holds-the-secrets-and-carries-the-worm), *MindPattern*, November 7, 2026). Kirill Efimov's scan of 154,420 VS Code extensions found 1,374 shipping `.claude/settings.local.json` and 4,504 shipping some agent file, including 1,181 with `CLAUDE.md` and 989 with `AGENTS.md` (["Your coding agents are still shipping your secrets: the state of the VS Code Marketplace"](https://www.legitsecurity.com/blog/your-coding-agents-are-still-shipping-your-secrets-the-state-of-the-vs-code-marketplace), *Legit Security*, November 18, 2026).

[^csa-managed]: From ["Markdown Is the New Executable"][csa]: "A `managed-only` project-instructions value drops project, user, and local `CLAUDE.md` files and all `AGENTS.md` files at launch, the `claudeMdExcludes` setting can suppress specific ancestor files in monorepos, and external `@path` imports require one-time approval for each project."

[^csa-codeowners]: From ["Markdown Is the New Executable"][csa], Short-Term Mitigations: "Over the next quarter, instruction and agent-settings files should go through the same change control as build scripts. [...] Add `CODEOWNERS` entries that require security review for `AGENTS.md`, `CLAUDE.md`, `.cursor/`, `.claude/`, `.gemini/`, `.mcp.json`, `.vscode/`, and `.github/copilot-instructions.md`."

[^optmem-scope]: I made the matching change ([requiring `--here` or `--global`](https://github.com/Texarkanine/OptMem-Split/pull/7)) in [OptMem-Split](https://github.com/Texarkanine/OptMem-Split), the personal memory tool I use across repositories on my own machine. Where a repository has SumMem, my local `~/.cursor/rules/optmem.mdc` tells my agents to prefer SumMem for public repository facts and keep `memo` for personal or machine-local ones.

[^surgery]: In `a16n`, all twenty root notes were still loose files under `.summem/notes/`, so moving them was a bare `git mv`. If an older note has already been folded into a summary, SumMem's [surgery script](https://texarkanine.github.io/SumMem/advanced/surgery/) (`surgery.py`) unpacks the summary back into its exact original loose note files (preserving the original timestamp and content digest), at which point you `git mv` the loose note to its new store and let the old store refold.
