# B422 · Where-The-Slime-Actually-Goes

> **How it works:** One page on the whole batch. Read this first; every other file in this folder goes deeper on one part.

**One page on the whole batch.** A photoreal 3D model of a normal cat fountain, cut open on a stand, shows each fix an owner tries failing: the toothbrush, the new filter, the steel fountain. The same water keeps going round through a pink, slimy pump. Then the AquaOne's two sealed tanks, and a hard cut to an owner at home who shows the tray emptying and refilling. Imitates Slivor's 3D model demo. PureStream · editor Adi.

| | |
|---|---|
| **Status** | launched in the ad account (Adi, 2026-12-07) · day-14 verdict: not yet (see `5_verdict.md`) |
| **Ad names** | not recorded here yet; hooks are H1, H2, H3 until the ad names are added |
| **Delivered** | 3 hooks on 1 body (blocks 2 to 13) · 41 approved b-roll clips in `broll-in-order` and 2 owner a-rolls plus the closing-line POV in `aroll`, on Adi's SSD (`1. ASSETS/30. B422 · Where-The-Slime-Actually-Goes`) |
| **References** | 3 product groups (Catit: 6 shared interior Elements; Mogobaba: 3 Elements; AquaOne: the 5 original renders) · owner Element `b422-owner` · the stage, the kitchen and the cat as approved jobs · slime look D (see `anchors/`) |
| **Cost** | about **3,238 credits ≈ $211**, plus about 1,615 ElevenLabs credits for the transcription and the owner voice · `4_log.csv` |
| **Jobs** | 408 jobs in this session (226 stills, 182 clips) plus about 60 in the reference round · 51 stills and 34 clips approved on the board |
| **Re-makes** | about 4.4 clip jobs per approved clip (182 for about 41 delivered), against 1.4 re-makes per frame on B419. The clips, not the stills, drove the cost |
| **Mistakes** | 17 logged in `3_mistakes.md` · 2 already shared rules (graphics in the edit; every line mapped to a shot) · 5 proposed as new shared rules |
| **Brief** | [Miro board](https://miro.com/app/board/uXjVEJPhwZs=/) · script word for word in `../strategy/brief.md` |

## How it was made

```mermaid
flowchart LR
  A["Brief<br/>Miro board"] --> B["References<br/>stage, kitchen, cat, owner"]
  B --> C["Foundations<br/>F1-F10: each fountain solid and see-through"]
  C --> D["Frames<br/>every block an edit of a foundation"]
  D --> E["Videos<br/>long clips, rounds 1-5"]
  E --> F["Short shots<br/>5 s or less from approved stills, rounds 6-11"]
  F --> G["Delivery<br/>broll-in-order + New Clips"]
  G --> H["Batch record<br/>this folder"]
```

## The hooks

| Hook | Opening line | Caption |
|---|---|---|
| H1 | "You change the filter in your cat's fountain every month. Nobody told you the pink slime in the pump is making her sick." | New Filter. The Pump Is Making Her Sick. |
| H2 | "Have you ever wondered where the pink slime goes when you clean your cat's fountain, and whether it is making her sick?" | Where Does The Pink Slime Actually Go? |
| H3 | "That pink slime in your cat's fountain pump is bacteria, and it's making her sick." | The Pink Slime In The Pump Is Bacteria |

## What cost the most

| Mistake | Cost | The rule it left |
|---|---|---|
| Long clips (9 to 15 s) with parts that must hold still | about 900 credits of re-runs in video rounds 2, 4 and 5 | Clips of 5 s or less from approved stills, cut together like film coverage |
| B4's climb up the fountain stretched it into a jug | 32 clips, about 430 credits, none used | Start and end stills must agree on size, or use a start frame only, or rethink the shot (B4 became two macro shots) |
| Slime described in words: confetti, candy, bacon, smoke, fish | most slime re-makes in rounds 1 to 7 | A reference still first; the editor picks one look and everything copies it |
| B8's lid lift stretched the pump pipe | 14 clips, about 320 credits | Two shots cut on the moment the stills disagree |

## The files

| File | For | What's in it |
|---|---|---|
| `2_guideline.md` | the editor | how it was made, the principles to keep, every shot in order |
| `video_rules.md` | Claude and the editor | every rule each clip was checked against, gathered from Adi's notes |
| `prompts/all_prompts.md` | Claude | every prompt sent, by round, with the approved versions marked |
| `anchors/` | Claude | each reference as a card with its Element id or job id |
| `3_mistakes.md` | Claude | what went wrong, what it cost, the rule it left |
| `4_log.csv` | Claude and ops | credits and $ per round |
| `5_verdict.md` | everyone | the day-14 verdict and the editing-side note |

Images live on Adi's SSD and in the batch folder `asset-generation/batches/B422/` (`img/` in each round folder), not in the repo. They are not in Frame.io yet.
