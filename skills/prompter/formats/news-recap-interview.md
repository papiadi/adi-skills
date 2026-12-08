# Format: news recap with interview

## What it is and when to use it

An investigative-documentary style ad in the grammar of a TV current-affairs programme. A reporter's voiceover recaps a story over drone stills, store POV and inserts, then cuts to a sit-down interview with the maker of the product, filmed as raw news-cameraman footage. Use it when the story is "a big company came for a small maker, and she said no", or any story that sells through an outside reporter's framing. The ad leads to an article-style landing page. The look must read as a real news clip: "if it doesnt look like that then it doesnt belong ... a cameraman is recording it" (B361).

## Structure and beats

1. **Hooks**: reporter voiceover (recorded by the editor) over drone stills of shut shops with a red building highlight, the store car park at dusk, POV walks into the store and down the aisle, and the maker at a meeting table.
2. **Interview (hold)**: the reporter's question on camera, then the maker's answers as a-roll, with inserts (the offer page, the price line, the product in her home).
3. **Close**: the article on a phone. The masthead and all text are added in the edit.

## Cast and references to build first

- **The reporter** and **the maker**, each from her own reference photo. Identity comes from the person reference only; a scene reference can drag age and identity ("she looks 20 years older", B361).
- **The maker's a-roll still first** (the room, the angle, real depth). The reporter's still is then keyed to that approved room so both halves read as the same shoot, filmed from another spot in it.
- **Inserts** are keyed to the approved stills (the same table material and light).

## Model routing

- Stills: the Nano and GPT pair, or an edit of the editor's real photo for a real location.
- Talking clips: Seedance with audio on. Clips up to 30s stay whole; long lines are not split (B361: "we will use seedance its up to 30s").
- Inserts, drone and POV: silent or ambient Seedance, with a Kling switch (B361's board swapped `@Image1` for `@Start Frame` on the Kling variant), about 6s.

## Locks this format needs most

- **Clean plate / NO-TEXT**: no chyrons, lower-thirds, programme chips, logos or captions in any still or clip.
- **Handheld news hold** on interviews and POV: "a clear, natural handheld shake, as if a news cameraman is holding the camera up by hand ... never a gimbal, never a whip", with NO zoom and NO push-in.
- **Drone**: hovers and does one slow side pan; no zoom, no shake.
- **MOUTH** (the listener's mouth stays closed while the off-camera question plays), **CLARITY**, **GEOMETRY HOLD**, **SUBJECT-COUNT** (count highlighted buildings too).

**Voice block pattern:** a regional accent plus lav-mic sound, for example "Australian accent, lavalier mic on her polo — close and present, barely-there garage room tone underneath, only noticeable if you single it out. No music, no studio podcast tone." Each person keeps one voice across the set.

## Pitfalls already hit, as rules

- No text or graphics in any generation; the editor adds all of it. A programme watermark appeared once and had to be removed (B361).
- A location reference gives the vibe only. When the camera faces another way, write the room description-only rather than copying the reference's props (B361).
- Never paste a reference behind a subject. Use a fresh three-quarter angle with real depth and a strongly blurred background (B361).
- Eyelines are written as "toward the right edge of frame (screen-right)", the same in the still and the clip; "camera-right" was read wrong twice (B361).
- No slow zooms on interviews; a handheld hold only (B361).
- Count highlighted objects explicitly ("exactly ONE warehouse shop"); otherwise all of them light up (B361).
- A highlight is a translucent red fill of the whole building shape with a white dashed outline on top, not a thin red line (B361).
- Blur paper text on inserts rather than generate it (B361).
- People are attached as `@Image#`; saved products are called by Element id in the image prompt (B361).
- Build only what is asked, and no unrequested planning artifacts (B361).

## Worked example

**B361 (maker turns down a big retailer).** A reporter and a maker in her garage workshop, with drone stills, store POV, inserts and five a-roll clips. The reporter's second question became an off-camera line over the maker listening. Clip b7, verbatim from the board:

```
GLOBAL STYLE: Four Corners interview, real broadcast-doc footage, vertical 9:16, controlled natural garage light, neutrally white-balanced.
FULL-BLEED LOCK: fills the frame as in @Image1.
SCENE: Bec answers, steady and quiet, the blurred prototype bench behind her.
CHARACTERS: exactly one woman, Bec, as in @Image1. Nobody else.
LOCATION: exactly the garage in @Image1 — do not redesign; bench stays blurred behind her.
FIRST FRAME AND BLOCKING: as attached.
SHOT: medium-close, the camera stays on Bec and HOLDS — NO zoom, NO push-in — with a clear, natural handheld shake, as if a news cameraman is holding the camera up by hand: it shakes noticeably but stays readable, not distracting. A real human hold, never a gimbal, never a whip.
ACTION: 0.0-2.2s the camera holds on Bec as LIZ's voice is heard OFF-CAMERA (never seen) asking: "So you said no over a number." Bec listens intently and nods slowly in agreement as the line is delivered, eyes toward the interviewer off camera-left, mouth closed. 2.2s on, Bec answers, SAYS, quiet and sincere, measured Australian accent: "I said no because I didn't build it for that. I built it after we lost a cat. And after I read the back of every box in that aisle and put every one of them down." Lips match throughout; a small catch before "after we lost a cat", eyes steady off camera-left.
CLARITY LOCK: every word crisply articulated, unhurried; if in doubt, err clearer and slower rather than faster.
MOUTH LOCK: Bec's mouth stays closed while Liz's question is heard; she only speaks from 2.2s. Liz is never seen in frame.
GEOMETRY HOLD: Bec and the bench keep the exact proportions of @Image1.
LIGHTING: natural garage light, unchanging.
AUDIO: first, LIZ's off-camera question "So you said no over a number." in a warm, measured Australian accent with a lavalier-mic feel — the SAME Liz voice as the first interview clip, close but slightly off-mic as the second person. Then Bec's answer, Australian accent, lavalier mic on her polo — close and present, barely-there garage room tone underneath, only noticeable if you single it out. No music, no studio podcast tone.
NEGATIVE: American accent, studio podcast sound, loud background, music, over-emotional delivery, sharp background, smoothed plastic skin, glossy render, gimbal glide, lips out of sync, oversaturated, watermark, on-screen text, second person.
```

Today a current card would drop the real programme name from GLOBAL STYLE (describe the grammar instead, as prompter Section 5 does for famous people), write "camera-left" as "toward the left edge of frame (screen-left)", and report the count. Seedance may not voice the off-camera question cleanly; the fallback is to lay that line in the edit (B361).

## How to adapt to another brand

Replace the retailer story with the brand's own outside-pressure story and real locations, edited from the editor's real photos when they must look real. Cast the reporter and the maker from references, pick the accent the story's country implies, and keep the lav-mic voice block. Keep every frame a clean plate; the masthead, chyrons and names arrive in the edit.
