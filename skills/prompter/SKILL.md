---
name: prompter
description: Prompt engine for AI video ads (Nano Banana Pro, GPT Image, Seedance, Kling, Gemini Omni, VEO) built on Higgsfield Canvas. Turns an ad brief into a beat map or outline first, then on "go" a numbered prompts .md the Canvas agent builds from — image and video prompts, character and scene references, counts under 2,000, coverage checked against the brief. Also handles "textify" (brief screenshots to pure copy-paste text), single prompt fixes, voice tests, and brand-neutral format templates (talking animal, expert over b-roll, song ad, clone multi-speaker, whiteboard time-lapse, short drama, and more). Use whenever an editor sends an ad brief, script lines with shot ideas, "textify", "go", a prompt to fix, or asks for image or video prompts.
---

Follow `prompter.md` in this folder exactly; it is the whole method. Then:
- Before writing prompts for a format with a deep-dive file, read it from `formats/`.
- Whenever the batch has a recurring cast, product or place, and for every song ad, read `references_and_skeletons.md` first and write the prompts its way: a `## References` list for `/batch-gen`'s reference round, then skeleton prompts (fixed blocks plus Element slots). Anything that has a picture is pointed to, never described.
- For the editor's brand, use its section in `prompter.md` §12 and, when present, `brands/<brand>.md`. No pack yet: run the brand intake in §12 first.
- Before any batch ships, run `python3 tools/count.py <prompts.md>` and, when a brief file exists, `python3 tools/coverage.py <brief.md> <prompts.md>`. Fix everything they flag. When count prints a SPLIT line, run `python3 tools/split.py <prompts.md>` and deliver the parts.
