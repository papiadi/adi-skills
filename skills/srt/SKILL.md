---
name: srt
description: Fix an auto-generated .srt (CapCut, Premiere, Whisper) so every caption matches the script word for word, keeping every timing exactly as it is, and save it as a new file next to the original. Use when Adi types /srt, or asks to fix, tweak or match captions or subtitles to a script.
---

# /srt

Corrects an auto-made subtitle file so its words match the script, without moving a single timing. The new file sits beside the original as `<name> (script).srt`; the original is never changed.

## 1. Check for the script first
The script is a screenshot or pasted text Adi has already given in this conversation, or a file he points to. **If there is none, stop and reply in one line:** "There's no script in this chat yet. Paste it or send a screenshot, and I'll fix the captions." Do nothing else until it arrives. Never correct captions from memory or from a guess at the lyrics.

## 2. Find the .srt
Use, in order: the path Adi gives, the .srt open in his editor (the IDE's "opened the file" note), or the newest `.srt` in the batch's render folder (on Adi's machine, his SSD). If more than one could be meant, ask which.

## 3. Extract, correct, apply
Tool: `srt_retext.py`, in this skill's folder when it came in the editor zip, otherwise `editing-automations/tools/srt/srt_retext.py` in Adi's workspace (tests: `python3 test_srt_retext.py`). Use the full path to whichever exists.
1. `python3 srt_retext.py extract "<file.srt>" <scratchpad>/texts.json`
2. Read every caption in order beside the script and rewrite its text in the JSON:
   - **Words come from the script**, in the script's spelling, numbers and punctuation ("Forty dollars", not "$40"; "Two hundred million", not "200 million"; the brand as the brand writes it, such as "AquaOne"). Phonetic spellings written for a voice tool ("you-tee-eyes", "ee-coal-eye") become the real word ("UTIs", "E. coli").
   - **Keep the caption boundaries.** Each caption keeps the script words that were sung in its time slot. A word the script has that the auto-captions dropped ("Lie three:") goes into the caption where it's sung. Line breaks inside a caption stay where they were.
   - **The edit can repeat or splice the audio** (hook variants, a section played twice, a fragment like "Lie one" left at a cut). Caption what is in the audio, with the script's words: keep repeats and fragments, never collapse them into one.
   - A continuing line starts lower case, as in the script.
3. `python3 srt_retext.py apply "<file.srt>" <scratchpad>/texts.json`. It refuses if a caption is missing or empty, checks the timings are unchanged, and never overwrites the original.

## 4. Report
Give the new file's path, the number of captions changed, and every judgement call in one line each (a spliced fragment kept, a dropped word restored, a caption whose audio couldn't be matched to the script). Reveal the file in Finder with `open -R`.
