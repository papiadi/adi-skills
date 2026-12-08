# Short-drama format (from the Tailo drama work)

> **Drafted from her chats on 2026-11-23, for her to confirm.** The sources are two chats. The first is "Drama AI video" (Oct 2026, the Margaret and Bear ad, 380 messages). The second is "Batch 145 QuietLab hooks" (Nov 2026, the whole-scene drama hook). The project memory supplied some detail. The method below is written brand-neutral. Lines marked **[Tailo]** are specific to the harness product and should be swapped for the product in hand.

---

## What the format is

It is a scripted, multi-act story ad played as a short film. The characters are recurring, the dialogue is spoken on camera, the scenes stay continuous, and the product enters late as the turning point. The model was a Facebook drama reel (8.5 minutes, about 160 frames read). The assistant summed up its read in one line: "everything needs to be connected like the connected scenes and everything. IT NEEDS TO BE CONSISTENT OKAY?" (her words, Drama AI video). The look is cinematic drama rather than phone UGC.

### Structure (as built for Margaret and Bear)

| Part | What happens | Shape |
|---|---|---|
| **Hooks 1–3** (alternates; one is used per edit) | Each hook is a cold-open emergency. In Hook 1 the dog lunges at a squirrel, she falls, and her daughter finds her. In Hook 2 she falls while walking with her granddaughter. In Hook 3 she slips on ice, hits her head, and a neighbour runs over. | All three end on the same injury so any of them cuts into the same body. **[Tailo]** In every fall the dog wears a worn, generic back-clip harness. |
| **Act 2: The Conversation** | It is the kitchen that evening. The daughter suggests rehoming the dog, and the mother says she has tried everything. The daughter answers "Not everything" and shows the fix on her phone. | Shot-reverse-shot dialogue. |
| **Act 3: The Reveal** | The product arrives. She studies it, clips it on, and they step outside. A squirrel crosses, the dog lunges, and the product works. She says "What— what just happened?" | **[Tailo]** The turn demo is isolated as its own clip. |
| **Act 4: The Call** | That night the mother phones her daughter. "He pulled. I didn't move." | Two rooms, intercut. |
| **Act 5: Resolution** | Weeks later they walk past the exact spot where she fell. Her shoulder is fine and her grip is loose. | Mirrors the Hook 1 opening frame, so the before-and-after is carried by framing. |
| **Voiceover** | The mother speaks direct to camera on the porch, then gives the offer, the guarantee and the scarcity line. | One porch frame repeated across the VO clips so they cut as a single sitting. |

The first build had 89 beats and 12 reference plates. Over the chat the beats were consolidated into multi-angle scene clips, as described below.

### Cast continuity method

1. **Build plates before anything else.** There were 12 in all: one per person, extra wardrobe plates where a costume changes (`margaret-plate` for outdoors, `margaret-home-plate`, `claire-plate`, `claire-run-plate`), and a plate per *place* (`fall-spot-plate`, `kitchen-plate`, `porch-plate`, `street-plate`). Plates are written in positive language only.
2. **The hero animal gets three plates:** a bare base dog, the dog in its "before" gear, and the dog in the product. **[Tailo]** The base was `bear-plate`, the before plate `bear-old-plate` (worn black back-clip harness), and the product plates `bear-tailo-plate` and `bear-tailo-leashed-plate`.
3. **Lock wardrobe per location**, as the inspiration ad did. She checks it in every render: "b-03 onward on the kitchen scene margaret is only wearing the gray top"; "b23 she has no gloves on the earlier shots".
4. **Change an outfit in the prompt text instead of making a new plate:** "can we make clair in the call have different clothes maybe you just add on the prompt so i wont have to do another plate".
5. **Keep a voice lock per speaker,** repeated word for word in every clip that speaker talks in. She asked for this directly: "as for the voice for the video prompts please make it consistent from the beginning to the end". The Margaret lock read: *"a 63-year-old American woman, warm mid-low register, a little husky and dry with age, soft General American accent, unhurried measured pace with small natural pauses, steady and gentle even when she is frightened or in pain."*
6. **Use characters saved as elements by @handle** where available (the B145 method, for example `@b145-grandma`), not attached images.

### How scenes were kept consistent

- **One season across every part,** so any hook cuts into the same body.
- **A fixed landmark:** the fall spot (red mailbox, white post, kerb dip, bare maple). All three hooks fall there and Act 5 walks past it. She enforced it: "they passed the red mail box and why on the h1 03 bear running towards it?"; "male box is different".
- **Blocking that never flips:** in the kitchen, the mother is camera-left, the daughter camera-right and the dog floor-right. Mirrored renders are rejected: "the start frame is like okay and the end is like mirrored not same".
- **Set-up objects that pay off later:** the squirrel from Hook 1 returns in Act 3, the three old harnesses on the back-door hooks sit behind the "I've bought three" line, and the lake photo sets up the final line.
- **End frame to next clip.** The last frame of one clip is exported and attached as `@image 1` on the next. The positions are then stated as fixed: "THEIR POSITIONS ARE FIXED AND THEY ARE EXACTLY THE ONES IN @image 1".
- **"Continuing this scene in @image 1."** This opening goes on every end-frame or continuation prompt (her request).
- **Count who is in frame.** After a stranger appeared she asked to "remove that". The fix was a count: "ONLY THREE LIVING THINGS APPEAR ANYWHERE IN THIS CLIP ... THE STREET IS OTHERWISE COMPLETELY EMPTY." In B145: "on screen, it should only be the grandma, the grandson, and the dog".
- **Match light across re-rolls:** "i need you to match the lighting of the 2nd video for margaret".
- **References guide; they do not frame.** "you dont have to exactly copy the reference images its just there to be the reference you can make new angles to make the scene better but make it consistent". Video prompts use the stills as *reference images*, not start frames: "instead of start frame on the video prompt can you just make it reference image".
- **Directions follow physics.** "Since the leash on the photo is in the left side, bear should be turned or redirected on the left side." The prompt states the physical reason, not only the direction.

### Shot language

- **Each scene runs one loop,** taken from the inspiration: a wide establishing shot, then an over-the-shoulder medium, alternating eye-level close-ups, a prop macro, and back to the wide.
- **Several angles in one prompt** (the breakthrough). One video prompt holds three or four camera angles joined by hard cuts: `ANGLE 1, guided by @image 1 … HARD CUT to ANGLE 2 …`. Each angle says who speaks which line and what the face and hands are doing. She asked for it this way: "okay what i mean in multiple angle is multiple angle in one prompt". Her verdict on it: "okay you did a good job on multiple angle so lets try it again".
- **POV angles** sell emotion and disorientation. One example is the fallen mother's view up at her daughter: "Are you okay? Mom, look at me—". Another is a "world tilting" view where "we see what she is seeing", lying on her back looking at the sky with the dog at the edge of frame.
- **Slow motion only where it earns it.** The lunge plays slow, then ramps to real time for the payoff. She rejected slow motion on the violent beats: "can you not make this slowmotion? bear has to lunge hard".
- **Camera.** Deliberate, eased moves (dolly or gimbal) or locked off. Never a searching handheld wobble in drama: "i want a cinematic ai drama style on the video prompts". Deep depth of field is kept.
- **Grade line** used on every drama video: *"Cinematic drama, shot on a full-frame camera on a prime lens at 24fps with natural motion blur on movement, rich filmic contrast with deep shadows that keep their detail, restrained true-to-life colour, fine 35mm grain, one continuous take with no cuts, N seconds, every part of the frame sharp and readable with deep depth of field."*

### Durations

- **Per-angle clips** started at 4 s or more. The minimum Seedance 2.5 clip is 4 s.
- **Multi-angle dialogue clips** ran 11–16 s. Examples: H3 became three clips of 12 s, 12 s and 16 s (14 angles in 40 s of footage); Act 4 became two clips of 11 s and 15 s; Act 3 got a 13 s lead-in and a 15 s clip. The assistant's rule was that five dialogue lines need about 21 s, which is too long for one clip, so such a scene is split into two.
- **The isolated turn demo** was 6 s, one still, with a speed ramp.
- **B145 whole-scene drama** ran 30 s, Seedance's maximum. Her note: "The maximum seconds of generations on sedans is like 30 seconds, so maybe we can uh stretch it out for 30 seconds."
- She always wants the length stated: "tell me how many seconds i will do".

### Models used

- **Image:** stills were generated on her own tools on Higgsfield, from the plates.
- **Video:** Seedance 2.5 was the main model, with Seedance edit for fixes such as "make me edit prompt for seedance the car should be on the other side".
- **Higgsfield Short Studio** was tried for B145 and rejected because it renders one scene at a time: "I am actually not using the short studio because it is per scene".
- **Cinema Studio** was asked about but not used ("idk how to use that").
- **Sound effects and music** came from Epidemic and Pixabay searches, and once she asked whether Higgsfield could prompt the sound effects.

### Audio and dialogue handling

- **Dialogue is performed on camera with lip-sync.** Every quoted line is spoken aloud in the clip. Her repeated warning was "there are parts with dialogues so careful on using no dialogues prompt like the last time". After a render dropped the lines ("dialogues are missing"), each dialogue clip carried this block: *"THIS CLIP HAS SPOKEN DIALOGUE. Every line written in quotation marks in the description above is said out loud by the character it belongs to, on camera, with their lips moving in precise sync with the words. The lines are not subtitles, not thoughts and not implied — they are performed audible speech, and the clip is wrong if any of them is missing. Each line is spoken at the point in the action where it is written, not spread evenly across the clip, and nobody speaks over anybody else."*
- **Lines open with the speaker named:** "The woman in the kitchen — '…'".
- **An inner thought is spoken quietly, not left as a voiceover:** "lets just make her say it the 'This can't keep happening...' but she said it quietly, almost to herself only".
- **Non-verbal sound** replaces dialogue where none is scripted: "no dialogues maybe just screaming or like calling bear but make it natural". Dialogue that is barked must match the visuals: "theres barking but the dog is not barking".
- **Music, by drama type:**
  - *Per-angle and multi-angle drama clips (Margaret and Bear):* location sound and action sounds only, with no music: "for the future video prompts there should be no background music". She scores the edit herself, and she still treats sound as essential: "the sound background music is also a big factor to give this ai drama a life".
  - *Whole-scene single-prompt drama (B145):* dramatic score and sound effects are baked in. This overrides the no-music rule for that method only: "make sure to add dramatic and cinematic background music and sound effects ... It really plays an important role". After the first render: "the sound effects, it's not enough".
- **Generator wording.** Prompts avoid words that trip moderation: "video prompt on h1 11 do not use words that is explicit to avoid error in generating". In Hook 2 she also asked to "soften the word" on clips H2 06, 08, 09, 10 and 11.

### Two build methods (pick per scene)

1. **Multi-angle scene clip** (Margaret and Bear). One fully specified prompt per scene, with 3–4 angles, hard cuts, every line in order, voice locks, references as guides, and 11–16 s. Use this when the dialogue and continuity must be exact.
2. **Whole-scene single prompt** (B145). One long cinematic sentence covering the whole scene, up to 30 s, with saved elements by @handle, score and SFX included, and Seedance left to choose the coverage. Her description: "we only used a one prompt and then let Sidance generate whatever it is or whatever is good on the scene". Use this for emotional hooks where performance matters more than exact blocking.

With either method, pull the hard physical beat (a fall, or the product demo) out as its own short clip so it can be re-rolled alone: "the turn demo is actually pretty trickey thats the part we are always spending most time so please separate that."

---

## Three final prompts (verbatim)

### 1. Isolated product-payoff clip, C-ACT3-TURN, 6 s. She approved it: "THIS IS PERFECT!" **[Tailo]**

This is the full re-roll text the assistant gave after her one fix (the name changing). Attach `@image 1` = the front-angle still generated for B-25.

```
@image 1 = the reference image for this clip.

Animate @image 1. There are no cuts and no second frame. Nobody speaks. Camera: locked off, dead still, no move at all.

THE NAME ON THE HARNESS IS BEAR AND IT NEVER CHANGES. The flat black name patch on the side of the harness reads BEAR — four white capital letters, B, E, A, R — in EVERY SINGLE FRAME. The word does not change, morph, re-spell itself, gain or lose letters, swap to any other name, or go blurred and unreadable at any point, including while he is moving and the patch travels across the frame. It is the same four letters from the first frame to the last. There is no phone number and no other text, numbers or symbols anywhere on the harness.

THE SNAP HOOK NEVER MOVES. The silver snap hook of the olive leash is clipped to the SILVER D-RING AT THE CENTRE FRONT OF HIS CHEST and it STAYS THERE on that chest ring for every single frame of this clip. It does not slide, travel along the harness, jump to his back, detach, re-clip anywhere else or change position at any point. IN THIS SHOT THE LEASH RUNS FROM THAT CHEST RING OUT TO THE LEFT SIDE OF THE FRAME, where the woman's hand is, exactly as it does in the reference image. The leash is on his LEFT. That is the only connection between them, and the side it runs off to never changes.

THE CLIP HAS TWO SPEEDS AND RAMPS SMOOTHLY FROM ONE INTO THE OTHER, with no cut.

FIRST PART, SLOW MOTION — filmed at high frame rate and played back slow, so the lunge is drawn out and heavy. The dog drives forward hard after the squirrel, head low, chest punched out, front legs reaching, his whole weight thrown into it. Behind him and above him, the woman is clearly visible and SHE IS ALMOST PANICKING — her eyes going wide, her mouth opening, her shoulders coming up, her free hand starting to fly out, bracing for what she thinks is about to happen to her. The leash lifts off the slack and draws tight toward her.

THEN THE SPEED RAMPS BACK UP TO REAL TIME, and everything from here runs at normal full speed.

THE MOMENT THE LEASH GOES TIGHT, THE CHEST RING TURNS HIM. The pull comes onto the centre of his chest FROM THE LEFT, because that is the side the leash runs off to, so HE IS TURNED TOWARD THE LEFT — the same side as the leash. His chest and shoulders swing round TOWARD THE LEFT SIDE OF THE FRAME, following the leash, and his body follows them in one smooth continuous arc until he is BROADSIDE, standing side-on across the frame, and his head comes round over his own shoulder to look back up at the woman. He is redirected sideways, not stopped dead and not jerked backward. He turns to the LEFT and only to the left, because the leash is on his left and a chest clip always turns a dog toward the side the lead pulls from. It is easy and almost gentle and it is over in about a second.

HE DOES NOT PULL THE WOMAN ANYWHERE. Her feet do not move, she is not dragged, she does not stumble and she does not lean back. Her leash arm stays where it is and does not straighten or get yanked. The panic drops off her face as it happens.

It ends with him standing side-on, calm, looking back at her, the leash slack between her hand and the ring on his chest.

Audio: location sound only — cold outdoor ambience, his claws on the frosted grass, the nylon leash shifting, one short huff of breath from him. The slow-motion part is dulled and stretched, and the sound snaps back to normal as the speed does. No music track, no score and no soundtrack of any kind.

Performance: real weight in every movement — people and animals start and stop like real ones, with the small hesitations and settling that come after a real action.

Camera craft: the shot is locked off and stays dead still.

Cinematic drama, shot on a full-frame camera on a prime lens at 24fps with natural motion blur on movement, rich filmic contrast with deep shadows that keep their detail, restrained true-to-life colour, fine 35mm grain, one continuous take with no cuts, 6 seconds, every part of the frame sharp and readable with deep depth of field.
```

### 2. Multi-angle dialogue clip, D-ACT4-A, 11 s, 3 angles. She approved it: "this is SO good". (Brand-neutral.)

This is the scene body as the assistant wrote it in the board's build script. Attach `@image 1` = the wide kitchen still (B-30), `@image 2` = the Margaret close-up (B-31) and `@image 3` = the Claire close-up (B-32).

Two things were added to the final copy and are **not reproduced word for word here.** First, the build step appended the per-speaker voice locks and the "THIS CLIP HAS SPOKEN DIALOGUE" block. Second, after her note "claire has to be on the phone too", a lock was added that begins *"BOTH WOMEN ARE ON THE PHONE AND BOTH ARE HOLDING A PHONE TO THEIR EAR IN EVERY FRAME THEY APPEAR IN."*

```
This clip is THREE camera angles of one phone call, joined by two straight hard cuts. There are no other cuts and no fades. Real time throughout at full speed, no slow motion. THE REFERENCE IMAGES ARE GUIDES, NOT FRAMINGS TO COPY EXACTLY. Take the two women, their faces, their wardrobe, their rooms, the time of night and the light from them, and keep all of that consistent with the references in every angle of this clip. THE CAMERA IS YOURS TO CHOOSE — pick whatever angle, height, lens and framing tells each beat best, and move the camera where a move helps. An angle may be different from any reference image as long as the world inside it stays the same. THIS IS A PHONE CALL BETWEEN TWO ROOMS AT NIGHT, and the clip cuts between them. MARGARET is the older woman — silver-grey bob, pearl studs, grey knit top under a cream cable-knit cardigan, navy trousers — standing in her own kitchen at night with a dark phone held to her ear: white shaker cabinets, a brass pendant lamp over the pale oak table, black night windows, and the row of brass hooks on the wall by the white back door with the old leashes and harnesses hanging on them. CLAIRE is her daughter — dark hair tied back, grey waffle-knit jumper, black trousers — sitting on the grey sofa in her own living room at night with a dark phone to her ear: a brass table lamp beside her, a big leafy houseplant behind, warm low lamplight. The two rooms never appear in the same shot and the two women are never in the same room. NEITHER WOMAN IS BLANK OR EXPRESSIONLESS AT ANY POINT, AND NEITHER OF THEM JUST STANDS OR SITS STILL AND TALKS. This is the happiest moment either of them has had in a long time and it is all over both of them — readable in the eyes, the brows, the mouth and the jaw, and shifting the way a real face does rather than holding one look. They both move the whole time, in small real ways. MARGARET cannot keep still: she turns on the spot, takes a step and stops, puts her free hand flat on the back of a chair or the edge of the table, pushes her hair back off her face, presses her fingers to her mouth, gestures with the free hand as she talks, glances over at the hooks on the wall and down at the dog on the floor. CLAIRE moves too: she sits up out of her slouch, swings her legs down, leans forward with her elbow on her knee, puts her free hand over her mouth, grins, laughs, pushes a loose strand of hair back, presses her hand flat on her chest. Everything is small and true, the way people actually behave on the phone, never theatrical and never posed. Every line below is spoken out loud on camera with the speaker's lips moving in precise sync. Let each angle breathe, with a beat before and after each line rather than cutting on the last word, and let the faces keep working in those beats.
TWO lines are spoken out loud in this clip, in this order. 1. The woman in the kitchen — "Claire. You won't believe it." 2. The younger woman on the sofa — "Did it work?"
ANGLE 1, guided by @image 1, the wide of the kitchen at night. Margaret stands by the table with the phone already at her ear, waiting for it to connect. She cannot keep still — she shifts her weight, turns a few degrees on the spot, lays her free hand flat on the back of a chair and lifts it again. Her face is lit up and barely holding it in, the look of someone bursting to tell somebody something, with the breath going in and out of her too fast. Nobody speaks in this angle. Camera eases very slowly in toward her.
HARD CUT to
ANGLE 2, guided by @image 2, close on Margaret's face in the kitchen. She is grinning before she gets a word out, her eyes bright and wet at the edges, her eyebrows right up, a small disbelieving laugh escaping first. She says it fast and warm, almost tumbling over the first word, her free hand coming up as she speaks, her lips moving in precise sync, "Claire. You won't believe it." Then she presses her lips together, waiting, still grinning.
HARD CUT to
ANGLE 3, guided by @image 3, close on Claire on the sofa in her own living room. She hears it in her mother's voice and her whole face opens — her eyebrows go up, she comes up out of her slouch and leans forward with her elbow on her knee, her free hand goes to her mouth and drops away again, and she breaks into a grin. She half laughs the words out, delighted and already knowing the answer, her lips moving in precise sync, "Did it work?" She holds there, leaning in, waiting, smiling.

Camera: slow, smooth, deliberate moves only, each eased in and eased out, or locked off and dead still. Nothing drifts, searches or wobbles.

Audio: continuous across the cuts and never restarting — quiet night room tone in each room, the hum of a fridge in the kitchen, the dog shifting and his collar tags on the kitchen floor, clothing and a chair creaking, a hand moving on a phone. Each woman's voice is close and present in her own room, and the voice on the other end of the line is not heard. The spoken lines are recorded in the room, close and unpolished. No music.
```

### 3. Whole-scene single prompt, B145 QuietLab Lead 1 Part A, v6, 30 s

This is the last version in the sheet. It was written after her notes that the boy keeps hold of the leash, the woman does not cry, and the boy says "Grandma". The chat ends before she reports on the v6 render, so this one is **not confirmed as final**. The characters are saved Higgsfield elements. **[Tailo]** No product appears in this hook, because the product reveal belongs to the body.

```
A 30-second, achingly emotional and overly dramatic cinematic suburban drama — full Netflix tear-jerker intensity — paced slowly so every beat lands, in warm golden late-afternoon light on a quiet tree-lined sidewalk, shot with deep focus throughout, rich filmic colour, soft natural lens flare and sweeping, heartfelt cinematic framing: the opening belongs only to @b145-grandma, her nine-year-old grandson @b145-grandson, and their young yellow Labrador @b145-grandson's-dog — no one else is in frame, and the boy is the only one holding the leash — the three of them walking together, laughing, radiant and carefree, the boy beaming up at her — "He's getting so strong, Grandma!" — and @b145-grandma smiling warmly, "He sure is, sweetheart — hold on tight now," the camera lingering lovingly on their bond and the dog trotting happily ahead; only then, a little further down the path, does @b145-woman come walking toward them from the opposite direction with her calm Border Collie @b145-woman's-dog, and as the two groups meet and begin to pass each other side by side, the grandson's Labrador suddenly explodes into a hard, aggressive lunge straight at the woman's Border Collie — barking and snapping — and in a sharp close-up that drops into dramatic slow-motion the boy refuses to let go, both hands clamped tight on the leash as he's yanked off his feet and dragged hard along the pavement, the world falling quiet as he's hauled forward and tumbles down in agonising slow-motion, then snapping back to real time on a long, devastating close-up of his little face crumpling as he bursts into loud, heaving, heartbroken sobs with tears pouring down his cheeks, while @b145-woman hurries over and kneels beside him — calm, composed and gently concerned, not crying, with no tears on her face — "Are you okay, honey?" — and @b145-grandma rushes in and kneels too, held in a trembling, emotional close-up as her voice cracks and breaks, "This happened to me seven days ago… we just can't stop him from pulling, and I can't tell my grandson no to walking the dog he loves so much," her eyes glistening, before a calm, confident close-up of @b145-woman meeting her gaze with a reassuring, self-assured half-smile, "Oh… I'm so sorry — I actually faced the same problem, but the fix is a lot simpler than you think," every emotional beat held and milked for maximum drama, driven by a huge, soaring, overly dramatic cinematic orchestral score — a fragile solo piano swelling into full, sweeping, heart-wrenching strings that crescendo then fall to a tender hush — layered under rich, dramatic, highly detailed sound design: warm suburban ambience, birdsong and the boy's happy laughter in the opening, soft paw-steps and jingling collars, then the sudden sharp snap of the leash tearing free, the heavy thud of the boy hitting the pavement, his loud broken crying, and a sudden breath-held emotional silence as the music lifts on that final line of hope.
```

---

## Her corrections, and the lesson in each

1. **Emotion was flat.** "the emotions she is getting dragged and her expressions are neutral"; "make the characters with real expressions and emotions and not just silent and expressionless". *Lesson:* write each face's performance as a physical sequence (eyes, brows, mouth, breath, hands), and give every speaker a task while talking. "dont just make then standing or sitting make them do something while speaking". *Lesson:* make emotion specific per character and keep it restrained where needed: "the woman, don't make her cry ... Just make the grandma and the grandson emotional. And the woman is like calm and confident".
2. **Dialogue went missing.** "dialogues are missing. its okay if it will be a long vid". *Lesson:* never let a "no dialogue" stamp sit on a clip that has lines. Add the spoken-dialogue block and the voice lock, and lengthen the clip rather than drop a line.
3. **Physical action read as fake.** "margarets feet sliding does not look like she was being drag violently shes just like sliding"; "margaret is getting dragged she is NOT JUST STANDING IN ONE PLACE"; "the cat is not running with bear its wrong"; "the dog should lunge after the cat and not on other direction". *Lesson:* spell out cause and direction (what the animal sees, which way it bolts, who is pulled where), and use several angles to sell a violent beat.
4. **Spatial continuity broke.** Mirrored frames, the dog running back toward the mailbox, the car on the wrong side of the road ("NOT ON THE SAME LANE OR SIDE WHERE MARGARET IS"), a car reversing, an extra person behind the fallen woman, the leash running under the dog ("why would a leash be under him he will trip"). *Lesson:* state geography, directions of travel and frame counts in the prompt, and feed the previous end frame forward.
5. **Prop and costume drift.** The harness changed shape, the name on the harness changed, the wrong packaging appeared, gloves came and went, the daughter's phone vanished during a call. *Lesson:* lock every recurring object in its own capitalised paragraph that names each failure mode, and when only one thing is wrong, offer an edit prompt that keeps the render.
6. **Start and end frames failed for the turn demo.** "can we not have start and end frame for b26 because we tried it multiple times before for the turn demo but it wont work". *Lesson:* use one still and animate the whole action. Two-frame still works for falls.
7. **Pacing was too fast** (B145 v1). "it happened so fast ... it would be better if the pacing is a bit slower". *Lesson:* use the full 30 s, open on a happy beat so the fall is earned, and put the trigger on screen ("let's add that scene also" for the dog-on-dog lunge).
8. **Wrong lines from the voice model.** "the grandson is calling the grandma grandpa". *Lesson:* if the generated voice mishears a word, re-voice that one line in ElevenLabs rather than re-rendering the scene.
9. **Opening timing.** For the talking-dog bridge: "Can we make it instant? Like on the first few millisecond, the hand is already on the screen". *Lesson:* in a gag cut, start with the subject already in frame and have the dialogue follow a beat later.

## Tailo-specific parts to swap out for another brand

- The product-payoff clip (turn demo, front chest D-ring, the leash turning the dog toward its side), and the "before" gear rule (a generic back-clip harness in every fall).
- The name-panel lock (the dog's name, no phone number) and the packaging look at the reveal.
- The voiceover offer lines (90-day guarantee, "small company, sell out fast") and the "it was just where the leash clipped" line.
