import json, math
rows=json.load(open("lines.json"))
SONG_END=209.84
body=[r for r in rows if r[0]!="Hook 1"]
# group: same section, add lines while span < 3.0s, stop before span would pass 6.5s
clips=[]; cur=[]
def span(c, nxt): return (nxt if nxt else c[-1][3]) - c[0][2]
for i,r in enumerate(body):
    if cur and (r[0]!=cur[0][0] or (r[2]-cur[0][2])>=3.0):
        clips.append(cur); cur=[]
    cur.append(r)
clips.append(cur)
out=[]
for k,c in enumerate(clips):
    s=c[0][2]; nxt=clips[k+1][0][2] if k+1<len(clips) else None
    e=nxt if nxt else c[-1][3]
    sp=e-s
    gen=max(3, math.ceil(sp+0.5))
    out.append((f"b{k+1}", c[0][0], s, e, sp, gen, " / ".join(x[1] for x in c)))
for o in out: print(f"{o[0]:4} {o[1]:15} {o[2]:6.2f}-{o[3]:6.2f} span {o[4]:4.1f}s gen {o[5]}s  {o[6]}")
print("clips:",len(out),"total gen s:",sum(o[5] for o in out))
json.dump(out,open("clips.json","w"),indent=1)
