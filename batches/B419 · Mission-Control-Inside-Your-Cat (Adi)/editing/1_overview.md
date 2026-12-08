# B419 · Mission Control Inside Your Cat

> **How it works:** One page on the whole batch. Read this first; every other file in this folder goes deeper on one part.

**One page on the whole batch.** A 2D cartoon control room inside a cat: four workers (NOSE, THIRST, BLADDER, KIDNEYS) put up with water that keeps coming back, until Mom sets down an AquaOne. Imitates Black Girl Vitamins' ad. PureStream · editor Adi · strategist Leonard.

| | |
|---|---|
| **Status** | 👀 review on the [ClickUp card](https://app.clickup.com/t/14ykpqu2hyv) · day-14 verdict: not yet (see `5_verdict.md`) |
| **Ad names** | not on the card yet (B419's card is on the old board); hooks are H1A, H1B, H1C until Leonard's names exist |
| **Delivered** | 3 hooks on 1 body · 19 blocks · 64 shots ([shot sheet](https://next.frame.io/project/d5cd7ce5-649d-4632-843d-12ce4112e003/view/e71b9756-4770-4293-8fa0-4bf0311592b9)) |
| **References** | 23 Elements: 7 characters, 10 location angles, 6 products ([references sheet](https://next.frame.io/project/d5cd7ce5-649d-4632-843d-12ce4112e003/view/36527601-d10b-4468-a94e-bc4e97c3ba0c)) |
| **Cost** | about 1,781 credits ≈ **$116** (+ voice changes) · `4_log.csv` |
| **Re-makes** | **1.4 per frame** vs 2.4 on B410 (about 40% fewer) · 15 of 38 frames right first time · 23 of 24 talking clips first time |
| **Mistakes** | 21 logged in `3_mistakes.md` · 4 repeat across batches, now in [`rules.md`](../../../rules.md) |
| **Brief** | [Miro board](https://miro.com/app/board/uXjVEJPhwck=/) · script word for word in `../strategy/brief.md` |

## How it was made

```mermaid
flowchart LR
  A["Brief<br/>Miro board"] --> B["References<br/>23 Elements approved"]
  B --> C["Prompts overview<br/>checked before go"]
  C --> D["Frames<br/>38 cards on the board"]
  D --> E["Videos<br/>only from approved stills"]
  E --> F["Delivery<br/>64 shots, broll-in-order"]
  F --> G["Batch record<br/>this folder"]
```

## The hooks

| Hook | Opening line | Caption |
|---|---|---|
| H1A | Mom: "I put a new filter in this fountain last week." NOSE: "And the water is still making us sick." | New Filter Last Week. Still Making Us Sick. |
| H1B | THIRST: "Why do we keep getting sick?" NOSE: "Look at the fountain. The pink slime is back…" | Inside Your Cat: "Why Do We Keep Getting Sick?" |
| H1C | NOSE: "That pink slime in our fountain is bacteria…" | Inside Your Cat: "That Pink Slime Is Bacteria" |

## What cost the most

| Mistake | Cost | The rule it left |
|---|---|---|
| Talking stills started smiling, so sad lines drifted back to smiles | 13 clips re-made | An emotion lock on every problem-half acting prompt |
| The AquaOne cutaway's inside came out wrong | 7 versions | Copy the editor's marked-up picture and change only what was marked |
| Name cards blank, or on the workers' backs | 10 frames | Spell each card in the scene; a "seen from behind" lock on wides |
| Voice-reference clips refused by the safety filter | 15 of 20 jobs | Clone the approved voice and run voice change instead |

## The files

| File | For | What's in it |
|---|---|---|
| `2_guideline.md` | the editor | how it was made, the principles to keep, every shot in order |
| `prompts/` | Claude | every prompt sent, and one skeleton per frame |
| `anchors/` | Claude | each reference as a card with its Element id |
| `3_mistakes.md` | Claude | what went wrong, what it cost, the rule it left |
| `4_log.csv` | Claude and ops | credits and $ per round |
| `5_verdict.md` | everyone | Leonard's day-14 verdict and the editing-side note |

Images live in Frame.io ([B419 folder](https://next.frame.io/project/d5cd7ce5-649d-4632-843d-12ce4112e003/bf3878fa-b09a-40bc-abdd-e92821e40f6e)), not in the repo.
