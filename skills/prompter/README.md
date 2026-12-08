# prompter — how to use it

One file does the work: **`prompter.md`**. Everything else in this folder is optional help.

## Set it up once (pick the one that fits you)

- **Claude app, as a Project (closest to how Adi works).** Make a new Project. Add `prompter.md` (and the `formats/` and `brands/` files) as project files. Set the project instructions to one line: `Follow prompter.md.` Every chat in that project now works the same way.
- **Claude app or Claude Code, as a skill.** Upload this whole folder as a custom skill (Claude app), or copy it into `~/.claude/skills/prompter/` (Claude Code). It then loads by itself; in Claude Code you can also type `/prompter`.
- **Any other AI tool** (ChatGPT, Gemini…). Attach `prompter.md` at the start of a chat (plus the `formats/` file for a hard format, the day you need it).

## Use it

1. Send your brief (script lines, your comments per line, reference images or Element ids). New brand? It asks you a few questions first and remembers the answers for that chat or project.
2. It replies with an outline or beat map. Cut or change by number.
3. Say **go**. You get a numbered prompts `.md`. Attach that file to a new Higgsfield Canvas board together with `canvas_build_guide.md`. A big batch comes in parts (`_part1.md`, `_part2.md` …): attach part 1, say "place everything in this file", send "continue" whenever the agent stops, then attach the next part.
4. Fixes: send the frame and one line on what's wrong; you get the full corrected prompt back.

Other words it knows: **textify** (brief screenshots → pure copy-paste text), **gen / desc / ref / anim / tbr / aroll** (how to treat a reference), **STITCH**.

## Updates

The first line of `prompter.md` carries its version. When you get a newer file, replace the old one.
