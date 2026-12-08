# B420 · The look: rough handmade clay

> **How it works:** One card for a reference this batch used (a look, character, location or product), with its Higgsfield Element id. A prompt points at the Element instead of describing it.

- **Slot:** `LOOK_CLAY` (written in words on every still; no look image is attached)
- **Source:** DIRTS' clay-look story ad, saved on Adi's SSD in `mats/example-ad/dirts-clay-story-1800964324448239.mp4`. Adi's two texture screenshots (the sofa cloth with holes and cracks, the kitchen wall molded from clay) are in `mats/adi-notes/`.
- **The block word for word** is `LOOK_CLAY` in the batch's `ref_prompts.py`, and it is repeated in every frame prompt in `prompts/all_prompts.md`.

Pictures: the approved takes are on the B420 review board (https://claude.ai/artifact/7bPC3eRKDjfhKJw7sqtSaq) and in the batch folder `asset-generation/batches/B420/` in Adi's workspace, not in Frame.io yet.

## What it is
A photograph of a real handmade clay miniature set, like a stop-motion claymation diorama shot with a macro lens: fingerprints and thumb dents, tiny pinholes, fine hairline cracks, lumpy hand-pressed edges, walls and floors molded from clay, fabrics as flattened clay sheets with stamped patterns, people with natural proportions and small simple eyes. Warm practical light, soft shadows, shallow depth of field. "NOT Pixar, NOT Disney, NOT Inside Out or Toy Story."

## Why it exists
Round 1's look asked for "a soft clay-look 3D animated short" with "big glossy expressive eyes", and every reference came back as Pixar-style CG. Adi: "everything from E1 until the last looks kind of Disney Pixar-like … versus the reference rough clay look." Round 3 restyled every reference with this block.

## Motion
DIRTS' slightly low frame rate: a light stop-motion feel, never real stop-motion, slow camera moves. FLUX ignores frame-rate words, so a clip that must feel stop-motion is re-timed to 12 fps with each frame held twice in ffmpeg (B14).
