# Adi's skills

> **How it works:** The latest version of every skill Adi uses to make PureStream ads. It updates at the end of each day or batch. To install or update, tell Claude Code: "Install the skills from https://github.com/papiadi/adi-skills, following skills/INSTALL.md". It checks what you already have, shows you a plan, and changes nothing until you say yes. After that, `/update-skills` keeps you current.

## Getting started, step by step

1. **Get access.** Send Adi your GitHub username so he can add you to this repo. For `/batch-dna` you also need access to [Creative-Engine](https://github.com/PureStream-Company/Creative-Engine); ask Victoria or Adi.
2. **Connect the tools** in claude.ai › Settings › Connectors: Higgsfield, Miro, ClickUp and Frame.io. ElevenLabs, HeyGen and Suno are optional.
3. **Tell Claude Code:** "Install the skills from https://github.com/papiadi/adi-skills, following skills/INSTALL.md".
4. **Answer its three questions.** Before it looks at anything, Claude asks:
   - Do you already have any of these skills, maybe an older version from Adi?
   - Do you use a skill, a saved prompt or a Claude project of your own that does the same job as one of these? Which one matches which?
   - Is there anything in your own version you'd never want to lose?
5. **Read its plan.** Claude scans only what you named, compares your version with Adi's feature by feature, and shows one line per skill: add it, update it, fill in what yours is missing, or leave it alone, with what of yours stays.
6. **Say which ones to do.** Nothing changes until you say yes, skill by skill. Everything it touches is backed up first.
7. **Restart Claude Code.** Then open each skill's guide below to see it in action.
8. **From then on, type `/update-skills`** whenever you want Adi's latest. It shows what changed and asks first.

## FAQ

**I already have my own version of one of these. Will it be overwritten?**
No. You tell Claude which of your skills matches which of Adi's. It lists what each one does that the other doesn't, and offers three choices: keep yours and add only the missing pieces, install Adi's next to yours, or switch to Adi's with your extras carried over. It does only what you pick.

**What if I have an older version from Adi's zip?**
Claude updates it to the latest and keeps every change you made yourself. If one of your changes clashes with the new version, it keeps yours and asks you.

**How do I get updates later?**
Type `/update-skills` in Claude Code. It pulls Adi's latest, tells you in plain words what changed since your last update ("/prompter: AquaOne facts corrected"), and asks which ones to take. Your own changes stay. If nothing changed, it says so.

**How often does this repo change?**
At the end of Adi's day or batch, when a skill changed. Not after every small edit.

**Can I pick which skills to install?**
Yes. Claude's plan lists each skill on its own line, and you say which ones to install, for example "just /srt and /caption". The rest are left out, and you can add them any time with `/update-skills`. Updates work the same way: you pick which ones to take.

**Do I have to use all of them?**
No. Install the ones you want. If you generate with your own tool instead of /batch-gen, Claude can add a short credit-logging note to your setup so your credits are still counted the same way.

**Where do my batch records go?**
`/batch-dna` saves them to the team repo, Creative-Engine, in your own batch folders. They post straight away; only a suggested shared rule goes to Adi for a quick look.

**Does it work on Windows?**
Yes, with Claude Code and Python installed. /caption and /draft also need ffmpeg (/draft needs version 7 or newer), and /caption uses Arial Bold where the Mac uses Helvetica. /draft hasn't been tried on Windows yet.

**Something broke or looks wrong.**
Your previous versions are in `~/.claude/skills/_backup-<date>/`. Tell Claude to put a skill back from there, and message Adi.

## The skills

Each skill below says what it does and how it helped on a real PureStream batch. Click a guide's picture for the full PDF.

| Skill | What it's for |
|---|---|
| [/prompter](#prompter) | turns a brief into every prompt, references first |
| [/batch-gen](#batch-gen) | makes the stills and clips, reviewed on one board |
| [/fountain-parts](#fountain-parts) | real photos of a competitor fountain's inside |
| [/srt](#srt) | fixes auto captions to the script's exact words |
| [/caption](#caption) | burns captions into the finished ad in Adi's style |
| [/draft](#draft) | puts a rough cut on a board where you comment by the second |
| [/batch-dna](#batch-dna) | saves each finished batch so the next one learns from it |
| `/update-skills` | gets Adi's latest versions, asks before changing anything |

---

## /prompter

**What it does.** It turns an ad brief into the prompts for every still and clip. First it sends a plan of every line and the shot it needs, so nothing in the brief gets dropped. On "go", it writes one numbered `prompts.md`: the references first (characters, rooms, products), then one prompt per still and per clip that points at those references instead of describing them. It knows 17 ad formats and checks every prompt's length.

**How it helps on PureStream.** It carries the AquaOne facts from the owner's guide, so mechanism shots start right: two separate tanks (2.6 L clean, 1.35 L waste), the pump on the floor of the clean tank, and still water in the tray between refreshes every 6, 9 or 12 hours, never a constant stream. Making the references first cut re-makes per frame by about 40% on B419 compared with B410, where old frames were reused to change the look.

[![The /prompter guide](previews/prompter.png)](skills/prompter/prompter_guide.pdf)

## /batch-gen

**What it does.** It makes a batch's stills and clips on Higgsfield from the prompts, and puts every version on one private review page. You pick versions, write notes, approve and queue videos on the page; say "check" and Claude re-makes what you noted and makes what you queued. Every job's credits go into the batch's `log.csv` (shot, model, first try or redo and why, credits, dollars).

**How it helps on PureStream.** B420's 309 jobs, from the clay references to the last AquaOne clip, were all reviewed on one board, and its log shows exactly where the money went: 2,737 credits, about $178, with B14's tray shot alone costing 429 credits in re-makes. No one has to add up credits by hand.

[![The /batch-gen guide](previews/batch-gen.png)](skills/batch-gen/batch-gen_guide.pdf)

## /fountain-parts

**What it does.** For a competitor fountain that has to be shown open, it finds up to 5 real photos of its inside (lid off, pump, filter) on the web, shows them in chat, and on your yes saves them as shared Higgsfield Elements, so every later prompt copies the real parts instead of guessing.

**How it helps on PureStream.** Comparison ads open the competitor up to show where slime grows. With the Catit Flower Fountain's real parts saved as Elements, its insides come out right (the black slotted pump, the round filter disc in its spoked holder) instead of a made-up pump, and every editor uses the same parts.

[![The /fountain-parts guide](previews/fountain-parts.png)](skills/fountain-parts/fountain-parts_guide.pdf)

## /srt

**What it does.** It fixes auto-made captions (CapCut, Premiere, Whisper) so every word matches the script, without moving a single timing, and saves a new file next to the original.

**How it helps on PureStream.** Auto captions mishear product words and the voice tool's phonetic spellings. On B419, all 54 captions were corrected to the script ("AquaOne", "UTIs") with every timing untouched, so the corrected file drops straight back into the edit.

[![The /srt guide](previews/srt.png)](skills/srt/srt_guide.pdf)

## /caption

**What it does.** It burns captions into a finished 9:16 ad in Adi's style (bold black Helvetica on a white rounded box), word for word from the script. It times every word from the audio, can turn each word gold as it is sung (karaoke style), gives each hook the brief's one static caption, and places every caption shot by shot inside the safe zone so it never covers a face, the product or the thing the line is about.

**How it helps on PureStream.** B420's three hooks got their brief's captions with "Sick" and "Pink Film" in red, and every body caption was kept off the cat's face, the pink slime and the AquaOne. Notes like "cap 12 higher" are a re-render, not an hour in Premiere.

[![The /caption guide](previews/caption.png)](skills/caption/caption_guide.pdf)

## /draft

**What it does.** It cuts a batch's clips in order onto the song or voiceover and puts that rough cut on a private board, like Frame.io. You pause at any second and leave a comment, draw on the picture, type on it or paste an image. Say "check" and Claude reads every comment, applies it, and puts the new cut on the same board with an answer under each comment.

**How it helps on PureStream.** The Country Vet song ad had to be re-cut to a new song. Its 62 body clips went onto the song in one pass, three comments on the board became the next cut, and the shots nobody commented on stayed as they were. How to use it is in its [SKILL.md](skills/draft/SKILL.md).

## /batch-dna

**What it does.** When a batch is finished, it saves a record of it to the team repo, [Creative-Engine](https://github.com/PureStream-Company/Creative-Engine): the brief, how it was made, every prompt, the references with their Element ids, the mistakes and what they cost, the credit log, and later how the ads did. Before the next batch, your Claude reads the shared rules and the mistakes of similar batches, so a mistake is paid for once. A record is posted straight in; only a suggested shared rule goes to Adi for a quick look.

**How it helps on PureStream.** B420's record shows the B14 tray shot cost 429 credits because its start still showed water pouring, while the AquaOne holds still water between refreshes. The rule it suggests (a clip's start still shows the state the clip starts in) is read before every AquaOne mechanism shot after it. Across B419, B420 and B422, four mistakes have already repeated enough to become shared rules.

[![The /batch-dna guide](previews/batch-dna.png)](skills/batch-dna/batch-dna_guide.pdf)
