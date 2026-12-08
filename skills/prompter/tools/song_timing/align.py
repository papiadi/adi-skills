import json, re, difflib
d = json.load(open("tx_out.json"))
L = [("Hook 1","Mom, stop refilling my fountain."),("Hook 1","It's making me sick."),
("Verse 1","I don't blame you."),("Verse 1","Nobody told you."),("Verse 1","But three lies came inside that box."),
("Verse 2","Lie one: if it moves, it's clean."),("Verse 2","But it's the same old water, Mom."),("Verse 2","Down the pump and round again,"),("Verse 2","all week long, and on and on."),("Verse 2","What's on my paws from the litter tray"),("Verse 2","goes in on Monday, and there it stays."),("Verse 2","They tested cats' water."),("Verse 2","Two in three had litter-box germs."),("Verse 2","And that's for me?"),
("Chorus","The loop, the loop, goes round and round,"),("Chorus","the same old water, up and down."),("Chorus","You scrub and scrub."),("Chorus","In three days' time"),("Chorus","it's back again, the same old slime."),
("Verse 3","Lie two: the filter keeps it clean."),("Verse 3","Go read the box. See what I mean."),("Verse 3","It's hair, and taste, and smell. That's all."),("Verse 3","Not one says germs. Not one at all."),
("Verse 4","Lie three: a steel one sets it right."),("Verse 4","New bowl, old water, day and night."),("Verse 4","Slime grows on steel in hours, not days."),("Verse 4","Just read what their own manual says:"),
("Spoken 1","Clean the slime out of the pump."),
("Chorus (short)","The loop, the loop, goes round and round,"),("Chorus (short)","the same old water, up and down."),
("Bridge 1","So I walk past it to the sink."),("Bridge 1","Not fussy, Mom. I smell my drink."),("Bridge 1","Two hundred million ways to smell."),("Bridge 1","You have five. So you can't tell."),
("Bridge 2","Ten times a day I drink what's there."),("Bridge 2","And this is where it isn't fair:"),("Bridge 2","the top germ behind cat you-tee-eyes"),("Bridge 2","is ee-coal-eye, found in water like mine."),("Bridge 2","A loop gives it days. That's all it needs."),("Bridge 2","A you-tee-eye can climb to my kidneys."),("Bridge 2","Past fifteen, up to four in five of us"),("Bridge 2","have kidney disease."),("Bridge 2","Water's what protects them, Mom."),("Bridge 2","So fix my water. Fix it, please."),
("Verse 5","Then Mom found one that doesn't loop:"),("Verse 5","the Aqua One. Two tanks, sealed tight."),("Verse 5","Every six, or nine, or twelve hours"),("Verse 5","the old goes out, both day and night."),("Verse 5","The old stays out. It can't come back."),("Verse 5","No filter, no pump to unpack."),("Verse 5","A flat steel tray, one rinse, and done."),("Verse 5","Now when it fills, watch how I run."),
("Verse 6","So why did no one fix the loop?"),("Verse 6","Forty dollars for the bowl,"),("Verse 6","a thousand more in filters, Mom."),("Verse 6","The loop is how they earn it all."),
("Verse 7","The ones who fixed it? They are small."),("Verse 7","They can't make many. They sell out."),("Verse 7","That's Biscuit. He drinks out of mine."),("Verse 7","His mom was late. She went without."),
("Spoken 2","Get your own, Biscuit."),
("Outro","So if it's in stock, don't wait, don't think."),("Outro","Each day you wait is ten more drinks."),("Outro","A one-year warranty. Click below."),("Outro","The loop, the loop. Let that loop go.")]
norm=lambda s: re.sub(r"[^a-z0-9]","",s.lower())
words=[(w[0],w[1],norm(w[2])) for s in d["song-master-v1.mp3"] for w in s["w"]]
words=[w for w in words if w[2]]
num={"six":"6","nine":"9","twelve":"12","fifteen":"15","four":"4","five":"5","two":"2","three":"3","one":"1","ten":"10","forty":"40"}
def toks(line):
    t=[norm(x) for x in re.split(r"[\s\-]+",line)]
    return [x for x in t if x]
lt=[]; owner=[]
for i,(sec,line) in enumerate(L):
    for t in toks(line): lt.append(num.get(t,t)); owner.append(i)
wt=[num.get(w[2],w[2]) for w in words]
sm=difflib.SequenceMatcher(None,lt,wt,autojunk=False)
start={};end={}
for a,b,n in sm.get_matching_blocks():
    for k in range(n):
        i=owner[a+k]; w=words[b+k]
        start.setdefault(i,w[0]); end[i]=w[1]
rows=[]
for i,(sec,line) in enumerate(L):
    rows.append((sec,line,start.get(i),end.get(i)))
json.dump(rows,open("lines.json","w"),indent=1)
prev=None
for sec,line,s,e in rows:
    gap="" if prev is None or s is None else f"  (gap {s-prev:.1f})" if s-prev>0.6 else ""
    print(f"{sec:15} {s if s is None else f'{s:6.2f}'}–{e if e is None else f'{e:6.2f}'}  {line}{gap}")
    if e: prev=e
