# Install or update these skills (for Claude)

The editor asked you to install Adi's skills, or to update them. The latest versions are always in the `skills/` folder of the team repo, **https://github.com/papiadi/batch-dna-test** (private; if it won't open, the editor asks Adi to add their GitHub username). Some skills may already be installed in an older version, possibly with the editor's own changes. Follow these steps in order and report at the end.

1. **Get the latest.** If `~/batch-dna` holds a clone of the repo, run `git -C ~/batch-dna pull`. If not, clone it there: `gh repo clone papiadi/batch-dna-test ~/batch-dna` (or `git clone`). The skills are in `~/batch-dna/skills/`.
2. **Back up.** Copy each skill folder that already exists in `~/.claude/skills/` (batch-gen, prompter, srt, fountain-parts, caption, batch-dna) to `~/.claude/skills/_backup-<today's date>/` before you touch it.
3. **Add the missing skills.** Any skill folder in `skills/` that is not in `~/.claude/skills/` is copied there as it is.
4. **Patch the ones she already has.** For each skill that exists:
   - Compare her installed files with the new ones (`diff -r`).
   - The new version wins wherever it differs from the old one.
   - Keep everything she added herself that the new version doesn't have, such as her own rules in SKILL.md, her own formats, brands or presets, and her `settings.json`. Put each kept addition in the right section of the new file.
   - If one of her changes contradicts the new version, keep the new version and list the conflict in your report so she can decide.
   - Files the repo no longer ships are deleted from her copy too, not kept as her own: `prompter/brands/tailo.md` (PureStream is `prompter/brands/purestream.md`).
   - Never overwrite `settings.json`. If there is none, copy `settings.example.json` and ask for the missing values when the skill first runs.
5. **Credits.** If she doesn't use /batch-gen to generate, add the block in `skills/credit-logging.md` to her `~/.claude/CLAUDE.md` (skip it if it's already there).
6. **Batch-dna.** Add this line to `~/.claude/CLAUDE.md` if it isn't there: "When a new ad batch starts, run `/batch-dna read` before writing any prompt. When a batch is finished, offer `/batch-dna save <batch>`." Then run the first-time setup in `batch-dna/SKILL.md`; the records live in the same clone, `~/batch-dna`.
7. **Caption.** /caption needs ffmpeg and its own Python; its SKILL.md says how to set them up the first time it runs.
8. **Check.** Run the tests that ship with the skills, each from inside `~/.claude/skills/`: `python3 batch-gen/test_batch_gen.py`, `python3 srt/test_srt_retext.py`, `python3 prompter/tools/test_tools.py`.
9. **Report.** List what was added, what was patched, what of hers was kept, any conflicts, and the test results. Tell her to restart Claude Code. Most skill folders have a guide PDF; batch-dna and caption are explained in their SKILL.md.
