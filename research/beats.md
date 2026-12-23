# Who Needs to Remember? Five Possible Posts

Working alternatives for one post. The titles and closing lines are pitches. The links at the end go to the evidence.

## A. I Forgot to Ask Who Should Remember

**Fable.** For the reader who took my advice in August and gave an agent a memory. What did I leave out?

1. **The agent knew where the engine lived.** Open on two commands from one August 20 session in a16n, a repository containing several packages. The agent ran `summem wake --path packages/engine`. Later it recorded which two plugins have to be built before the engine tests will even load. Let the reader see the second command, `summem note "Engine package tests import …"`, and spot the missing path.
2. **So did everybody else.** Explain just enough SumMem: every session starts with the repository's notes; a session working on the engine also asks for the engine's notes. The bare write went to the nearest store from the working directory, in this case the root. Even a session fixing a typo in the docs would get a briefing on how to run the engine tests.
3. **I checked the other packages.** Nine package stores, six empty. Of the twenty notes at the root, we moved eight into packages. Show the diff: eight renames, zero lines changed. Tempting remedy: default to the project or package at hand.
4. **I'd tried that, too.** In October my personal agent memory, OptMem-Split, recorded that Docker wasn't installed on my machine alongside a workaround for one project's demo. In November, working on this blog, an agent checked Docker and searched both the blog's memory and my global memory. The October note was safe and sound in the demo project.
5. **Two defaults, two directions.** One tool had given a fact too many readers; the other had left out a reader. Show the new choice in one line apiece. I made it impossible to leave the destination blank. An agent can still type `--here` every time.
6. **Amend August.** I wrote that the perishable judgment was *this matters*. I left off the end of the sentence. *This matters to whom?*

**Why pick it:** The second story overturns the obvious fix to the first. Cut Make and the full memory taxonomy. The risk is letting the symmetry sound cleaner than the evidence: these are two incidents, not a measurement of default bias.

## B. Some Flags Should Be Mandatory

**Essay.** For people who design tools other people and agents have to call. Who gets to answer a question by leaving an argument out?

1. **Prosecute me.** In November I published a defense of Make with a section called “Targets Take No Flags.” In December I broke two command lines to make flags compulsory. Put `make test`, `memo note "…"` and `summem note "…"` side by side. I went to bat for the first and made the other two errors.
2. **Ask the platform engineer.** What has to pass before this change ships? I can answer once, in the repository, for the developer, the agent and CI. If I make each one decide whether to include integration tests, I get three potentially different definitions of ready.
3. **Now ask the same engineer where to put a note.** Give me the same checkout, the same working directory and the same task. I just learned that the demo assumes Docker, and that this machine lacks it. Which destination should I bake into `note`? Whichever I choose, one of the two facts loses.
4. **Let the objection land.** I've charged the caller exactly the discovery tax I complained about. Show the old a16n instructions: I supplied the full command for a scoped read and a bare example for a write. The shortest example worked. The agent could finish without discovering that there was a question.
5. **Put the two commands next to each other.** Even after the change, bare `memo wake` still works. I know in advance that I want both personal stores read at startup. I can't know in advance which one should receive the next sentence. The distinction survives inside one tool. The `DEPLOY_ENV` footnote in the Make essay was already halfway there.
6. **Try writing the default down in English.** “All callers run the release gate.” Fine. “If I forget to say who needs to know, assume nobody outside this project does.” I wouldn't put that in the manual. I had put it in the program.

**Why pick it:** Widest audience. The strongest comparison is `wake` versus `note`; Make earns the opening, not a second trial. Concede that a required argument costs something and can become a reflex. The case for paying is strongest when omission silently produces a plausible success.

## C. Two Unused Imports, Four Memories

**Archaeological Record with a Fable's ending.** For anyone curious what an agent actually puts in long-term memory when nobody is watching. One commit supplies the entire exhibit.

1. **Read the patch before the statistics.** In one file I dropped `dirname` and kept `join`. In the other I dropped `HookInput` and kept `HookOutput`. That's the code change. Why does the commit touch seven files?
2. **Account for the fifth extra file first.** One task archive. Fine, now I can look up what we did. Then open the other four files in timestamp order. They're all memories.
3. **Play back four minutes and twenty-five seconds.** At 20:04:42 UTC the agent described both imports at the repository root. At 20:08:55 it described both again, adding why there were no new tests. At 20:09:07 it wrote one note apiece in the two packages, down to which imports survived.
4. **Read my instructions into the record.** I told it to remember what another contributor would still need after a fresh clone. I also wrote “Do not register redundant memories.” It knew how to select a package. It did so twice.
5. **Give the defense a hearing.** The two root notes contain something the package notes don't: the lint autofix left these imports behind. Someone finishing that cleanup could use that information. Once the cleanup was over, who needed an unsolicited reminder that `join` survived?
6. **Replay the writes under the new rules.** Add `--path :/` to the first two. Leave the package writes alone. All four have a legal destination. I fixed the missing argument. I still owe an answer to *why remember this at all?*

**Why pick it:** Best cold open and the strongest challenge to my proposed fix. This one ends up being about what deserves a memory. Pick it if we're happy to let OptMem and the release story go. Don't claim the notes were identical or that nobody ever used them.

## D. Where Would You File This?

**Guide, played as a blind filing exercise.** For someone with a screenful of agent memories who wants to know which ones to move. The reader gets the facts before seeing my filing decisions.

1. **Deal the reader in.** Take three recent notes, hide their filenames, and write down the next task each one ought to change. I'll do mine alongside you. For mine, a repository-wide note greets everyone; a package note waits for work in that package. My personal notes can follow me into one project or all of them.
2. **Three packages.** The engine's tests need the Cursor and Claude plugins built first. Root, engine, or both plugins? Reveal the move to the engine. The person running those tests needs the warning. The person fixing an unrelated problem in either plugin needn't hear it.
3. **One file.** A particular documentation page is the sole place to explain a behavior. Don't repeat the explanation in CLI help, the FAQ or examples. Surely this goes with the page? I left it at the root. The person most likely to break the rule is editing a different file, possibly in a different package.
4. **One note, two answers.** Give the reader the Docker note. A colleague cloning the project on another machine inherits the demo's dependency. I inherit the machine's missing dependency when I open another project. Split the note at the period. Keep the machine observation dated; an installation tomorrow could invalidate it.
5. **Allow a blank answer.** Try the note about removing `dirname`. If the next task is “find out what we removed,” the diff already answers it. No need to brief the next session. If there's a lesson about the limits of autofix, say which cleanup it affected and keep it only as long as it helps.
6. **Check the delivery.** Uncover the filenames. For each mismatch, inspect what a fresh session on the intended task would actually see and what an unrelated one would see. Move, split or retire one note, then repeat the check. A distribution of notes across folders can't tell you whether the right person got one.

**Why pick it:** Most immediately useful. The three-package fact goes down; the one-file rule stays up. A reader who gets both wrong has discovered why filing by subject fails before I've told them. Keep the flags to a closing aside. The exercise must work with a plain text file.

## E. What Eight Renames Couldn't Fix

**Essay.** For the reader who remembers my claim that you can't backfill experience and has a pretty good objection.

1. **Exhibit A against my August essay.** In November we went back to August's memories, changed who would read them and preserved every byte. If the judgment has to happen in the moment, what exactly did we just do?
2. **Separate the two dates on one note.** On August 20 somebody noticed the engine's test prerequisites and wrote them down. On November 20 we decided who should hear about them. The second judgment could wait three months because the first one left us something to judge.
3. **Make the best case for a periodic sort.** A later editor can compare twenty notes side by side, see overlaps and put a cross-package rule where it belongs. Why bother the writer with any of this?
4. **Find a reader who arrived between sorts.** October's Docker observation lived in one project's memory. On November 10 the Make session searched two other stores. That day it also wrote the machine fact globally. Read the dates in order: the global note would be there for the *next* session.
5. **Draw the limit carefully.** A fresh check of installed software was sensible. We can't say what the agent would have done differently. We can say exactly which note those two searches couldn't have returned. Moving it later can't put it in the results of a search that's already happened.
6. **Revise the advice.** Sort old notes; the eight moves were worth making. But if I know who needs a fact next, the deadline for filing it is the day they come looking. I rarely know when that is.

**Why pick it:** Closest intellectual sequel to August. Also the most dependent on a prior argument. If the reader never believed that refiling contradicted the essay, get to the case for postponing the decision immediately or cut this one.

## Editorial Call

I'd draft **A** first, with **D** as the challenger. A gives the reader a reason to change their mind halfway through. Borrow D's one-file rule as the foil to the engine note: the reader gets to see why one note moved and another stayed put. Stop there. D wins outright if the promise is “you can audit your own notes over coffee.”

**B** wins for a general software audience if we're willing to make the memory tools examples in an argument about interface design. **C** has the funniest evidence, but it asks a different question. **E** earns a paragraph in A more easily than it earns a post.

## Evidence for the Draft

- [The August argument about salience](../blog/essay/_posts/2026-08-03-disintegration-of-persistence-of-memory-md.md) and [the Make argument about flags](../blog/essay/_posts/2026-11-13-just-run-make.md), especially the `variable-sin` footnote.
- a16n: [what the agent was told](https://github.com/Texarkanine/a16n/blob/63a696587c40bca5ea8cbc564a60e8b37963aa7d/AGENTS.md#L1-L23), [the original engine note](https://github.com/Texarkanine/a16n/commit/cd343962ac18f1f09927489612d902784b71827f), [the two imports and four notes](https://github.com/Texarkanine/a16n/commit/b6e3d46ca9df1e0962ed9420c481f114dd699905), [the eight moves](https://github.com/Texarkanine/a16n/commit/97930848b70179451999c3024a06bb40a57aa4fb), [the rule that stayed at the root](https://github.com/Texarkanine/a16n/blob/97930848b70179451999c3024a06bb40a57aa4fb/.summem/notes/20261009T193507Z-ed4fe26a6eaaafbb). Count the parent of the move: 20 root notes and 3 package notes. Use UTC for the filenames and commit dates.
- The [SumMem change](https://github.com/Texarkanine/SumMem/commit/a03522eb71d37d259d2e9bed181d11011f82c22d) and the [OptMem-Split change](https://github.com/Texarkanine/OptMem-Split/commit/902dd12fe997b107e207a6562dc5ec6f2b5e0403). Both merged in December. [a16n was already trying the new interface in November](https://github.com/Texarkanine/a16n/commit/43b993b7846b0653fcbecebb2629c4c6ee36c89e). The eight moves were a retrospective review, not results of a trial.
- Private source checks before quoting: Stockroom, August 20, search for `wake --path packages/engine` and `Engine package tests import` in the same session. October 8, search for `Docker is not installed` in the demo project. November 10, search for `shade|docker|qemu` in the Make session. Order matters: the agent checked Docker **before** searching memory. The personal notes confirm both filings. Paraphrase without machine names or local paths.
