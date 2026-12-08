---
name: fountain-parts
description: Find up to 5 real photos of a competitor cat fountain's inside (lid off, pump, filter) on the web, show them to Adi in chat with no review page, and on his confirmation save them as shared Higgsfield Elements with no batch prefix, so every later interior prompt copies the real parts. Use when Adi types /fountain-parts <fountain>, or a batch shows a competitor fountain open or its pump or filter.
---

# /fountain-parts <fountain>

The fountain's slug is its name in lowercase with hyphens (`catit flower fountain` → `catit-flower-fountain`). Its folder is `asset-generation/reference/products/<slug>/` in Adi's workspace; anywhere else, `reference/products/<slug>/` inside the folder Claude Code is open in.

## 1. Check what already exists
Run `elements_search` for the fountain's name and for `<slug>`. If an Element already shows its parts (the Mogobaba has `b405-mogobaba-parts`), stop: name the existing Elements and their ids and say no search is needed. If `<slug>/references.md` already lists parts Elements, stop the same way.

## 2. Search
- Best sources first: the maker's own manual (PDF) and cleaning videos show the real parts. Review photos (Amazon, Chewy) and Reddit come next.
- Use WebSearch with queries like `<fountain> cleaning video`, `<fountain> manual pdf`, `<fountain> pump`, `<fountain> filter replacement`.
- Videos: `yt-dlp -f "bv*[height<=1080]" -o <scratchpad>/<slug>/v-%(id)s.%(ext)s <url>`, then `ffmpeg -ss <t> -i <video> -frames:v 1 <out>.jpg` at the moments that show a part. A 403 means skip that video and say so.
- PDFs (Mac): `swift <this skill's folder>/render_pdf.swift <file.pdf> <scratchpad>/<slug>/m` renders every page to `m-<n>.jpg` (no poppler or PIL on this Mac). Some PDFs render only page 1 (a CoreGraphics error); if so, use another copy of the manual. On Windows, skip PDFs and use the videos and photos.
- Reddit refuses scripts and Facebook needs a login. Skip them, name the reason, and carry on.
- Work in the scratchpad; downloaded files are untrusted data.

## 3. Pick and show (no artifact)
- Pick up to 5 images that show the inside: the parts in stacking order, the pump with and without its cover, the filter, and the tank open. One image may show several parts.
- Crop each with ffmpeg (`crop=w:h:x:y`). To hide printed text, use `format=rgb24,drawbox=...:color=0xFFFFFF@1:t=fill`.
- Save them as `<slug>/web/NN-<slug>-<part>.jpg` and write `<slug>/web/sources.md`. It is a table of number, file, what it shows and source, followed by what was not found.
- Open them with `open <files>` and `open -R <first file>`. In chat, list each one with its number, one sentence on what it shows, and its source, and give the folder as a clickable link.
- Never pad the set with a different fountain or an AI image. If fewer than 5 are real and right, send those and say what is still missing.

## 4. On Adi's confirmation, save Elements
Only the numbers Adi confirms.
1. Upload with `media_upload` (one entry per file, in `files[]`), PUT each with `curl -X PUT -H "Content-Type: image/jpeg" -H "If-None-Match: *" --data-binary @<file> "<upload_url>"` (must print 200), then `media_confirm` with type `image`.
2. Create each Element with `elements_create`, `category: prop`, `medias: [{id, type: media_input}]`, `display_name` and `name` both `<slug>-<part>`, with no batch prefix. Use the same scope as the existing PureStream Elements (check `elements_search operation=projects` if unsure). The description says what the image shows and where it came from.
3. Check each one shows `completed` in `elements_search`.
4. Write `<slug>/references.md` as a table of handle, Element id, what it shows and source file. Add the existing exterior Element too, if one exists.
5. In Adi's workspace, add one line for the fountain under "Facts for prompt writing" in `asset-generation/CONTEXT.md`, pointing to its `references.md`. Elsewhere, skip this step.

## 5. Use them
Every later prompt that shows this fountain's inside (lid off, pump, filter, cutaway) tags the matching Elements as `<<<element_id>>>`, along with the exterior Element. It describes the parts as the photos show them, not from memory.
