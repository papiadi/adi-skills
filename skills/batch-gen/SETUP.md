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
- **A Higgsfield connection** signed in to the Higgsfield account that should pay for your generations:
  - If that's the account on your claude.ai connectors, nothing to do.
  - If your Claude account is shared but your Higgsfield account isn't, add your own connection on your computer. Sign in to higgsfield.ai in your browser with your account first, then paste this into Claude Code: *Add a Higgsfield MCP server to my user-level Claude Code config: name "higgsfield-<team>", transport "http", URL "https://mcp.higgsfield.ai/mcp". Keep everything else in the file. Then tell me how to authenticate it.* Then type `/mcp`, pick it, and choose Authenticate.
  - To make sure the shared account's connection is never used on your computer, paste: *Add a deny rule to my user settings: "permissions": { "deny": ["mcp__claude_ai_Higgsfield"] }. Keep everything else in the file. Then show me the rule in /permissions.*
- **Your reference images** (product photos, people, places): drop them in the chat or point to them, and `/batch-gen` saves each as an Element named `<batch>-<short description>`. Elements you already have in Higgsfield are reused.

## 3. First run
Type `/batch-gen` in the folder that holds your batch's `prompts.md`. The first time, it lists your Higgsfield connections and workspaces, asks which one you generate on, and saves that in `settings.json`. Every run after starts with a line naming the account and its credits, and stops without spending if the workspace is wrong.

## 4. A run
Every run goes in the same order: it checks the Higgsfield account, asks for your `prompts.md` and every reference image, saves the images as Elements and matches the prompts to them, settles the settings, makes any missing character or location references, and only then makes the frames.

1. It asks for the batch's settings (still model, video model, clip lengths) with a recommendation.
2. If the batch uses character or scene references (song ads, dramas), it asks whether to make the missing ones first. On yes, the review page shows only the references; approve them, type **check**, and each approved reference is saved as an Element and in the batch's `references/` folder. When they're all done, it says so, and the next **check** starts the frames, which use those references.
3. It makes the stills, checks every one with `recheck.py` and re-makes the ones that fail, then gives you the review page link.
4. On the page: click a thumbnail to choose a version, write a note and press **Send note**, press **Approve**, or press **Make video**. There's a search box and a Show filter.
5. Type **check** in chat. It re-makes what you noted, makes the videos you queued, and saves every finished file to `Downloads/<batch>-new-clips/`.
