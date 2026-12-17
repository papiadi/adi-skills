# /batch-gen · setup (Mac or Windows, once per computer)

`/batch-gen` turns a finished `prompts.md` into a batch of stills and clips from Claude Code, with a private review page where you pick versions, leave notes, approve and queue videos. It needs no brand files: everything comes from your `prompts.md` and your own Higgsfield Elements.

## 1. Install the skill
Unzip `batch-gen.zip` and put the `batch-gen` folder in your Claude Code skills folder:
- Mac: `~/.claude/skills/batch-gen/`
- Windows: `%USERPROFILE%\.claude\skills\batch-gen\`

For an update, replace the whole folder with the new one but keep your `settings.json`.

## 2. What you need
- **Claude Code**, signed in to claude.ai (the review page is a private claude.ai page). It doesn't work in the Claude app or on claude.ai.
- **Python** (Windows: from python.org or the Microsoft Store).
- **ffmpeg**, which `recheck.py` uses to check every still and clip before you see them (Mac: `brew install ffmpeg`; Windows: `winget install ffmpeg`). Check it with `ffmpeg -version`.
- **Speech-to-text.** It finds every line of the script in the voiceover or song, which comes before any picture, and every word you can hear in a clip where someone sings or talks. Neither works without it. If you set up `/caption` on this computer, it's already there. If not, do this once, inside this skill's folder: Mac `python3 -m venv .venv && .venv/bin/pip install faster-whisper`; Windows `python -m venv .venv` and then `.venv\Scripts\pip install faster-whisper`. The first check downloads the speech model (about 500 MB).
- **Windows only: Git for Windows** (git-scm.com/downloads/win). The skill's guard, which keeps unchecked clips off your review page, runs in its Git Bash.
- **The `/batch-dna` skill**, so every batch starts from the team's shared rules and past shots. Without it, only the batches on your own computer are read.
- **A Higgsfield connection** signed in to the Higgsfield account that should pay for your generations:
  - If that's the account on your claude.ai connectors, nothing to do.
  - If your Claude account is shared but your Higgsfield account isn't, add your own connection on your computer. Sign in to higgsfield.ai in your browser with your account first, then paste this into Claude Code: *Add a Higgsfield MCP server to my user-level Claude Code config: name "higgsfield-<team>", transport "http", URL "https://mcp.higgsfield.ai/mcp". Keep everything else in the file. Then tell me how to authenticate it.* Then type `/mcp`, pick it, and choose Authenticate.
  - To make sure the shared account's connection is never used on your computer, paste: *Add a deny rule to my user settings: "permissions": { "deny": ["mcp__claude_ai_Higgsfield"] }. Keep everything else in the file. Then show me the rule in /permissions.*
- **Your voiceover or song.** Connect ElevenLabs (voiceovers) or Suno (songs) in claude.ai under Settings › Connectors and `/batch-gen` makes it with you. Without them, give it the finished sound file.
- **Your reference images** (product photos, people, places): drop them in the chat or point to them, and `/batch-gen` saves each as an Element named `<batch>-<short description>`. Elements you already have in Higgsfield are reused.

## 3. First run
Type `/batch-gen` in the folder that holds your batch's `prompts.md`. The first time, it lists your Higgsfield connections and workspaces, asks which one you generate on, and saves that in `settings.json`. Every run after starts with a line naming the account and its credits, and stops without spending if the workspace is wrong.

## 4. A run
A batch goes in four stages: plan and references, stills, clips, rough cut. Each stage runs in its own chat. At the end of one, Claude saves where things stand in `state.md` and gives you the line to type in the next chat.

1. **Plan.** It checks the Higgsfield account and asks for your `prompts.md` and every reference image. Then it reads the shared rules and looks up every line of the script in past batches. You get one table: green lines already have an approved shot to start from, new lines don't. It settles the settings with you. **Then the sound: the voiceover or song is made and you approve it before any picture exists.** After that, for song ads and dramas, it makes the missing character and place references.
2. **Stills.** The page has one card for every line of the script, with a round button that plays that line. A line can hold several clips: switch between them with the numbered buttons, approve each one, and press **+ Clip** when the line needs another. Every still is checked by a separate helper that didn't make it. You get the review page link only when everything new has passed.
3. On the page: click a thumbnail to choose a version, write a note and press **Send note**, press **Approve**, or press **Make video**. There's a search box and a Show filter.
4. **Clips.** The first round is one scene only. One question covers its look and the price of the rest, and after your yes the other scenes follow.
5. **Credits.** Before each round Claude says about what it costs and the most it may use, re-makes included. It re-makes what isn't right inside that, and asks you when it runs out.
6. **What has to look right.** Claude asks for the real picture of every product. When something on the page is exactly right (a fountain, a part of it, a prop, a look on a face), say so in a note, and everything made after it is compared with it. A note that holds for the whole batch, such as "she never smiles", is checked on everything made after it.
7. Type **check** in chat whenever you've left notes. It reads only the cards you touched, approved ones included, re-makes what you noted, makes the videos you queued, and saves every clip you approved, numbered in edit order, to the batch's `broll` folder (or to `Downloads/<batch>-new-clips/` if that drive isn't on your computer).
