import sys, json
from faster_whisper import WhisperModel
model = WhisperModel(sys.argv[1], device="cpu", compute_type="int8")
prompt = "I don't blame you. Nobody told you. But three lies came inside that box. Lie one: if it moves, it's clean. But it's the same old water, Mom. The loop, the loop, goes round and round, the same old water, up and down. Aqua One. Biscuit."
out = {}
for path in sys.argv[2:]:
    segs, info = model.transcribe(path, word_timestamps=True, initial_prompt=prompt, vad_filter=False, condition_on_previous_text=False)
    out[path.split('/')[-1]] = [{"s": round(s.start,2), "e": round(s.end,2), "t": s.text.strip(), "w": [[round(w.start,2), round(w.end,2), w.word] for w in s.words]} for s in segs]
json.dump(out, open(sys.argv[0].replace("tx.py","tx_out.json"), "w"), indent=1)
for f, segs in out.items():
    print("==", f)
    for s in segs: print(f"{s['s']:7.2f}-{s['e']:7.2f}  {s['t']}")
