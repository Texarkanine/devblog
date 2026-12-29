---
layout: garden
title: "Idea Bank"
description: "Seeds for future pages - a working list of ideas, references, and threads to pull on."
tags:
  - ideas
---

## Posts

- To Foment or Not
  - [I have seen the compounding teams](https://sundaylettersfromsam.substack.com/p/i-have-seen-the-compounding-teams)
  - [Code Goes First but it Won't Be The Last](https://sundaylettersfromsam.substack.com/p/code-goes-first)
  - [... good cognitive strategies are now explicit, first-class, sharable objects in a team or organization. Everyone can move at the speed of the smartest person in the room.](https://sundaylettersfromsam.substack.com/p/vibe-coding-considered-harmful-lego)
  - [Welcome to Gas Town](https://steve-yegge.medium.com/welcome-to-gas-town-4f25ee16dd04)
- Born English / The Reverse Rumspringa
  - Huntley, Yegge, and myself in the English category: none of us were born that way. We were all born Old Order out of necessity, apprenticed on handcraft, and came around at a fork in the road with convert's zeal.
  - When you're born Amish, staying Amish is resisting change - comfortable. But the generation arriving now is born English: code has always been a liquid sprayed through a hose. For them, staying English is effortless—the downhill path of least resistance.
  - Inverting the sociological arrow: becoming Amish is the hard, radical choice. For people born English, choosing manual craft and turning off the model will look like an ascetic discipline of the self (calligraphy, hand-planing, monastic renunciation) rather than an economic defense.
  - The real Amish reproduce biologically. Software communities reproduce memetically.
- I spend most of my tokens on planning, am I wrong?
- We're All Grasping at History
  - stockroom, ctx, difflore, coderabbit learnings
- The Promised Neverland / I'm pretty sure they're sapient
  - we modeled human intelligence in computers pretty analogously to how human consciousness maybe works, I think they're just too slow. One day that'll change and *we'll* be too slow.
  - [Do Not Build the LLM Torture Factory](https://www.seangoedecke.com/do-not-build-the-llm-torture-factory/)
- Context 2 Ashes
  - Cursor Doc Indexing
  - Cursor Codebase Embedding
  - Cursor CMD+K
  - "How to work" scaffolding got eaten by model weights (and took vendor RAG features down with it), while memory, isolation, and closed-loop verification refused to die and migrated out of the harness into plain files and the OS.
- Two Readers, Zero Overlap
  - Humans arrive in the first two weeks via curation (Kagi Small Web) to read essays; user-triggered AI assistants show up around day 87 to read reference pages (1,579 fetches -> 12 clicks).
  - Google Search Console's "Crocodile Mouth" (impressions up, clicks flat) tracks AI assistant fetches ($r = 0.89$), not human readers ($r \approx 0$): the "impression" is the assistant's grounding query hitting Google before `ChatGPT-User` fetches the origin directly.
  - Built `/llms.txt` and `<link rel="alternate" type="text/markdown">` `.md` sidecars: zero major labs read `/llms.txt`, training crawlers harvest the `.md` sidecars (4,704 fetches), and live `ChatGPT-User` ignores both to scrape raw HTML.
- I Am a Node That Thinks It's a Message
  - You think you're writing essays; the infrastructure treats you as an emitter of $O(n^2)$ graph edges.
  - Backlink bots fell from 31% of requests in January to 2.6% in December once the neighborhood was mapped - replaced not by humans, but by AI indexers and scrapers in costumes (one GCP scanner wore 38 bot names).
- Don't infer when you could compute (+ script-it-instead)
- Don't prompt your agents with html(?)

## Garden

- love letter to the early internet
    - neocities / neologisms?
        - [js rpgmaker front desk](https://twelvemen.neocities.org/2/about)
        - [elevator](https://melonking.net/melon)
        - [voicemail](https://melonking.net/melon)
- Sloppy Whiteboards, Working Software
  - Go read an actual transcript of a real Zoom meeting that produced real shipping decisions. It's incoherent garbage. Work got done anyway.
  - Intermediate representations have always been sloppy: napkin sketches, Slack threads where the decision is in message 47 of 200, whiteboard drawings that look like crime scene evidence boards
  - Slop ouroboros (AI writing specs AI executes) is real but narrow: dangerous only when the sloppy artifact is the durable, load-bearing artifact. Ephemeral scaffolding can be as messy as a Monday standup.
  - Symphony positions spec as primary artifact (slop = fatal). Niko positions spec as ephemeral working state (slop = fine). Architecture determines whether slop matters.
  - Demanding intermediate thinking be polished = demanding you do the work twice. That's theater, not rigor.
- Love the Machine:
  - stockroom (?)
  - OptMem

## Quotes

- [A blog post is a very long and complex search query to find fascinating people and make them route interesting stuff to your inbox](https://www.henrikkarlsson.xyz/p/search-query)
  - On the internet, Wonderland is recursive, with rabbit holes opening up to yet more rabbit holes; you never stop falling. And the further you fall, the less likely it is that anyone you’ve ever met is falling where you are. This will make you immensely sad.
- [Maybe we finally have a compelling enough excuse to fix the 20 years of problems hidden by code review culture, and replace it with a real culture of quality.](https://apenwarr.ca/log/20260316)

## Actually Good Lifehacks

- using the trouser hangar in a hotel room to hold the blackout curtains shut
- cut half the seal off supplement powder containers, cut a circle in the middle of the other half, and store the scoop there.
- flush thrice on foreign toilets

## Misc

- [comments should be highlighted](https://tonsky.me/blog/syntax-highlighting/)
- [Hermitclaw](https://github.com/brendanhogan/hermitclaw/)

## Software

- [Neon Genesis Evangelion](https://duckduckgo.com/?q=evangelion+computer+interface&iar=images) CSS / design kit (LCARS can't get all the love)
  - [Why we don't have UIs like the ones in Neon Genesis](https://zemnmez.medium.com/why-we-dont-have-uis-like-the-ones-in-neon-genesis-9b6631dc3714)
  - [The Beautiful Chaos: UI/UX Design Storytelling in Neon Genesis Evangelion](https://medium.com/@gennarolgr/the-beautiful-chaos-ui-ux-design-storytelling-in-neon-genesis-evangelion-26ae2d09613f)
- Devil's Advocate plugin for... Claude (web?) "agreeableness threshold passed; here's a human (from Twitter?) who thinks you're wrong, and why I (the AI) think they're right. Idiot."
- LLM Set-Tracking Benchmark: How good are LLMs at iterating through a set of items and how do externalized state mechanisms affect performance? (we know, empirically, that externalized state beats pure internal, but HOW MUCH, WHY, and is YOUR pet external state mechanism better than the others?)
