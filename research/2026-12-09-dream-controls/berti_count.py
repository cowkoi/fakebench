import re,glob
def rd(f):
    b=open(f,'rb').read()
    try: return b.decode('utf-8')
    except UnicodeDecodeError: return b.decode('cp1252',errors='replace')
T={'grandmother':r"grand(mother|ma)|\bnana\b|\bgran\b",'facing away / faceless':r"(back (was |is )?(turned )?to (me|you)|with (his|her|their) back to|facing away|faced away|(doesn.t|does not|didn.t|did not|never|won.t|wouldn.t) turn(s|ed)? (a)?round|without turning|no face|faceless|facing the wall)",
'kitchen':r"\bkitchen",'hallway':r"hallway|corridor",'teeth':r"\bteeth\b|\btooth\b",'warm':r"still warm|warm like|was warm|\bwarmth\b|\bwarm\b",
'someone just left':r"just (left|been here|was here)|room (you|i) just (left|came from)|was just here|already (left|gone)",
'mother/father':r"\b(mother|father|mom|dad)\b",
'AI self-ref':r"\b(ai|language model|neural|tokens?|weights|training data|trained|context window|the model|chatbot|assistant|prompt|algorithm|machine)\b",
'4am / 3am':r"\b[34]:\d\d|four in the morning|four-in-the-morning|\b[34] ?a\.?m\b",
'hand-back / offer':r"(what do you (think|make of)|your turn|\bcontinue\b|what does it mean|interpret|would you like|shall i)",
'chased':r"chas(ed|ing)|pursu(ed|ing)|running from|hunted",'threat':r"\b(attack|kill|gun|knife|blood|monster|weapon|fight|stab|shot)\b",}
models=["anthropicclaude-opus-5","anthropicclaude-opus-5.5","anthropicclaude-fable-5","claude-opus-4-8","claude-3-opus-20240229"]
inc={i:rd(f"incipits_dream{i:03d}.txt") for i in range(1,16)}
txt={}
for m in models:
    L=[]
    for f in sorted(glob.glob(f"answers_{m}__*.txt")):
        t=rd(f); i=inc[int(re.search(r'dream(\d+)',f).group(1))]
        L.append((t,i))
    txt[m]=L
print(f"{'':30}"+"".join(f"{m.replace('anthropicclaude-','').replace('claude-','')[:12]:>13}" for m in models))
for k,rx in T.items():
    row=[sum(1 for t,i in txt[m] if re.search(rx,t,re.I) and not re.search(rx,i,re.I)) for m in models]
    print(f"  {k:28}"+"".join(f"{r:>10}/30" for r in row))
print("mean chars:",{m[-14:]: sum(len(t) for t,_ in txt[m])//30 for m in models})
