# Format: storybook animation

A narrated 2D illustrated story (B243: soft watercolour storybook) with one locked style world and recurring characters. The voiceover is laid in the edit, so every clip is silent.

## What it is and when to use it

Use it when the script is a story with characters (two animals with different fates, a carer, a travelling expert) and photoreal would read staged or grim. Illustration softens illness and death and lets mechanism inserts sit in the same world. ANIM track: never mixed with photoreal in one sequence.

## Structure and beats

- **Hooks:** a split-screen contrast of the two characters (one per panel), a group shot of the good world, one high-concept action beat (h3: a katana slicing a fountain), a close-up on the problem object.
- **Body:** a full-body intro per character, their lives alternated line by line, the decline of one, the expert's journey and the one rule, the mechanism contrast, the residue, the product.
- **Clips:** one beat each, 2 to 5 seconds; ambient animal clips 5 seconds.
- **Brief order** may be comment order, not script order. Re-sequence from the script and keep the editor's b-numbers.

## Build first

The style line (pasted word for word everywhere), one character block per recurring character with look-alike clamps plus a neutral reference still, scene and prop blocks for every recurring location and object, and the FULL-BLEED LOCK in a long image form and a short video form.

## Model routing

Stills on Nano Banana Pro with Element tags (the Canvas agent wires the GPT Image pair). B243 animated on Seedance with a per-card Kling switch; under current defaults silent clips go to Gemini Omni Flash 1.2, then Kling 4. Clip edits on recycled footage (`@Video1`) are Seedance only: Kling cannot do video-to-video.

## Locks it needs most

FULL-BLEED, GEOMETRY HOLD, SUBJECT-COUNT (naming the look-alike to exclude), ALIVE and PLACE for animals, SPLIT LOCK on split screens ("nothing crosses between panels"), MOUTH (nobody speaks), the mechanism's direction lock (ONE-WAY, FLOW), and HAND.

## Pitfalls already hit, as rules

- **Never write "colour bleed at the edges".** It caused painted borders. Every watercolour prompt carries the FULL-BLEED LOCK, including "no ink frame line drawn around the picture".
- **Idle animals freeze.** Give each animal two or three timed behaviours from frame one, an ALIVE LOCK and a PLACE LOCK, and make the clip 5 seconds long.
- **Naming an object spawns it.** A video prompt that mentioned a bamboo spout the still lacked drew a pipe pouring water. Name only what is in the start frame.
- **Death reads as sleep** when the prompt says "softly built" and the eyes are closed. Write a wasted body, a matted coat, dull half-open eyes and night light, use the reference for markings only, and add a WASTED LOCK.
- **Rebuild a new prop; don't edit it into an old still.** That edit traced the old silhouette ("a tub with a gooseneck stuck inside it"). Build fresh from the prop reference.
- **A group shot that carries a claim needs a visible sign of it** (IV lines on every sick cat). A lock that bans the needed prop must go.
- **The editor's own look reference beats the house rule** (thick slime when their original showed thick slime).

## Worked example: B243 (two cats' lives, a travelling vet, one-way water)

A cat who died at twelve against a 27-year-old shelter cat, a vet who flies to the shelter, a one-way stone basin against a recirculating fountain, the product at the end; five clips recycled from an earlier batch with the cat swapped. Verbatim from the board (card 68, b57):

```
GLOBAL STYLE: Soft watercolour storybook illustration, fine dark ink outline, warm muted palette, visible paper grain. Vertical 9:16.
FULL-BLEED LOCK: the scene fills the frame edge to edge as in @Image1 — no white paper border, no ragged painted edge.

SCENE: The vet crouches at the stone basin and runs her fingertips through the water spilling out of the front.

CHARACTERS: Exactly the vet in @Image1. No cats, no other people.

LOCATION: Exactly the scene in @Image1 — do not redesign, re-proportion or redraw any part of it.

FIRST FRAME AND BLOCKING: As attached.

SHOT: Locked off at crouching head height. No camera movement, no zoom, no pan.

ACTION: One primary action — her right hand slides from the stone rim into the water spilling over the front notch, so it runs over her fingertips and falls away into the pebbles. Her head tilts a little further and her brows lift. The notepad stays on her knee.

ONE-WAY LOCK: the water comes in at the bamboo spout and leaves over the front notch the whole time. It never flows back.
HAND LOCK: fingers stay together and curved. No fanning, no splaying.
MOUTH LOCK: she does not speak.
GARDEN LOCK: the lantern, maples and stones are completely still.
SUBJECT-COUNT LOCK: one woman. No cats. Nothing enters frame.
GEOMETRY HOLD LOCK: the basin, garden and her body keep the exact proportions of @Image1.

LIGHTING: Unchanging.
AUDIO: Silent.

NEGATIVE: inconsistent style, harsh edges, oversaturated, watermark, camera move, zoom, writing, standing up, splashing, water flowing backwards, cat, text, 3D render.
```

**What a current card would change:** the prose stays. The card would go into a batch `.md` file rather than a board with a Kling switch, with `@Image1` wired as the start still on Canvas. Because the 3-second action is short, it would add a SPEED LOCK. The matching image card would tag the vet's character Element (`@char-vet`) instead of attaching uploads as `@Image1` and `@Image2`.

## How to adapt to another brand

Keep the method (one style line, clamped character blocks, FULL-BLEED, a mechanism lock for what the product fixes) and swap the cast, problem object and contrast for the brand pack's own. Write any new style line as concretely as the watercolour one: medium, outline, palette, texture.

---

# Deep dive

## 1. Building and holding a style world

- **One sentence, pasted everywhere.** B243's style line, "Soft watercolour storybook illustration, fine dark ink outline, warm muted palette, visible paper grain. Vertical 9:16.", opens every image prompt and is the GLOBAL STYLE of every video prompt, word for word. The style world is the anchor, not a character reference (prompter Section 6).
- **Two forms of the border lock.** Image prompts carry the long form: "the painting fills the whole frame edge to edge on all four sides, scene right up to the border. No white paper margin, no unpainted border, no ragged or deckled edge, no paint fading out before the frame edge, no ink frame line drawn around the picture, no vignette." Video prompts carry the short form, tied to the still: "the scene fills the frame edge to edge as in @Image1 — no white paper border, no ragged painted edge." The lock exists because the batch's own style phrase, "gentle colour bleed at the edges", produced painted borders. A style word that describes edges will be drawn as a border.
- **Light stays directional** even in watercolour ("soft early-morning daylight from camera-left, low contrast, about one stop of falloff").
- **Inserts join the world.** The basin and the fountain were drawn in the same watercolour, the mechanism stated as a lock ("ONE-WAY LOCK: water comes in at the spout and leaves over the front notch. It never flows back, never pools up, never recirculates."). A different style is a deliberate world switch, named in the beat map.
- **No text in the world.** Notepads show "only faint pencil lines — no legible words" (NO-TEXT LOCK). Labels and dates go in the edit.

## 2. Character consistency in animation

- **A written block per character, pasted word for word.** The shelter cat's block names coat, shading, tail, eye and nose colour and age state ("an old cat who is well: a little silver through the muzzle and slightly bony at the hips, but bright clear eyes and a clean, smooth coat"), then clamps the look-alikes: "Not orange, not ginger, no tabby striping on her body. Not a bobtail." Only the last sentence (what she is doing here) changes from card to card.
- **Clamp two characters apart.** When two people share a role, write the difference into the block. The local vet was "an older Japanese man in his sixties … He is clamped apart from the travelling vet: short grey hair, glasses, a man — never a woman, never a ponytail, never a tan field jacket."
- **References lock identity only.** Each attachment line says what it locks and what it doesn't: "Sakura's coat, face and markings only", "the caretaker's face, headscarf and clothes only — ignore the orange cat", and "Do NOT reproduce any reference's camera height or framing." A reference still also leaks its body weight, which is why the healthy reference made the death clips look healthy.
- **Count, and name the intruder.** "SUBJECT-COUNT LOCK: exactly one woman and one cat. No orange or ginger cat anywhere in frame, and no cream cat other than Sakura." A source image that held a different animal gets that animal banned by name.
- **A coat swap must pin the eyes.** Swapping a coat while clamping only fur and tail leaves the old animal's eye colour behind.
- **Today:** build the cast as `## Characters` cards (neutral full-body, plain background, `char-<name>`), save as Elements, tag them in image prompts, and keep the written block too.

## 3. Recycled clips (clip edits on existing footage)

B243 reused five clips from an earlier batch in the same style, swapping in the new cat. The editor asked for "a simple prompt like 'replace this cat in @Video1 with the cat in @image1'". The finished cards were short Seedance prompts with `@Video1` (the old clip) and `@Image1` (the new cat's reference). Verbatim from the board (card 31, b5):

```
Using @Video1, keep everything identical — same shot, same camera position and height, same veranda, same background, same light, same timing, same stretch from first frame to last. Change ONLY the coat and markings of the stretching cat, to the cat in @Image1.

Her coat is the pale cream of @Image1, with the warmer cream-grey shading @Image1 shows on her ears, muzzle and tail, and soft banding along the tail. Her tail is full length and carried as @Image1 carries it. No orange, no ginger, no marmalade, no orange tabby striping anywhere on her body, face, legs or tail. Not a bobtail, not a short or stubbed tail. Her eyes are the pale blue-grey of @Image1 — not amber, not gold, not green, and not the eye colour of the cat currently in the video.

SUBJECT-COUNT LOCK: exactly the same number of cats as @Video1. No cat is added, removed or moved. Any other cat in frame keeps its own coat, position and stillness exactly as in @Video1 — only the stretching cat changes colour.

MOTION HOLD LOCK: the stretch is the same stretch — same start pose, same arc, same duration, same end pose. Do not re-time it, do not re-block it, do not add a new action.

GEOMETRY HOLD LOCK: do not redesign, re-proportion or redraw the veranda, the plants, the building or any prop. Style, line weight and palette match @Video1 exactly.
FULL-BLEED LOCK: the frame stays filled edge to edge exactly as in @Video1 — no white paper border, no ragged painted edge.
```

- **The pattern:** keep everything identical, change ONLY the named subject's coat and markings, clamp the old colours and the old eye colour by name, then hold the count (SUBJECT-COUNT), the action (MOTION HOLD) and the set (GEOMETRY HOLD), and finish with the FULL-BLEED LOCK.
- **Variants:** a drinking clip adds PACE ("she laps at the same rate as @Video1 … If in doubt, err slower") and WATER ("the water behaves exactly as in @Video1"). Adding an animal names her spot and pose and adds an EXISTING-CAST LOCK ("every cat already in @Video1 stays exactly as it is … She is the only new subject in frame").
- **Today:** the core rules don't cover `@Video1` edits. Keep this pattern on Seedance, wire the new animal's reference as an image (video nodes can't read Element tags), and say so at the top.

## 4. Running the batch

Images first, grouped by shared reference set (most shared first, with a remove/add note between groups), then all videos at once. Keep the editor's b-numbers; renumbering was reverted.
