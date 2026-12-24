"""Draws the static level images. Edit the text here, then run: python scripts/generate_levels.py"""
SPR=["......ddd.....","d....ddddd....","dd..cwccwcc...","ddd.cwccwcccc.",".ddccwccwcckwc","ddd.cwccwcccc.","dd..cwccwcc...","d.....ddd....."]
def fish(x,y,s=4,c="#ff9f43",d="#e2562f",flip=False):
    pal={'c':c,'d':d,'w':'#fff','k':'#102a2a'}
    g=''.join(f'<path fill="{col}" d="'+''.join(f'M{i} {j}h1v1h-1z' for j,r in enumerate(SPR) for i,ch in enumerate(r) if ch==k)+'"/>' for k,col in pal.items())
    t=f'translate({x+14*s} {y}) scale({-s} {s})' if flip else f'translate({x} {y}) scale({s})'
    return f'<g transform="{t}" shape-rendering="crispEdges">{g}</g>'
def T(x,y,t,sz=14,c="#fff",w=400,f="Arial,sans-serif",a="start"):
    return f'<text x="{x}" y="{y}" font-size="{sz}" fill="{c}" font-weight="{w}" font-family="{f}" text-anchor="{a}">{t}</text>'
def R(x,y,w,h,c,r=0,st="none"): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" stroke="{st}"/>'
def grass(y,cols,n=60):
    return ''.join(R(14+i*(850//n),y-h,6,h,cols[i%len(cols)])+R(20+i*(850//n),y-h-6,6,12,cols[i%len(cols)]) for i in range(n) for h in [12+(i*37)%34])
P=[("Aura","Figma-to-React converter","Python"),("RideMatch","Ride dispatch service","Go"),("SyncUp","Campus club portal","MERN · JWT"),("LL(1) Visualizer","Compiler parser visualizer","C++")]
def cards(y,bg,line,fg,sub,acc,r=10,f="Arial,sans-serif"):
    o=''
    for i,(n,d,s) in enumerate(P):
        x=32+(i%2)*416; yy=y+(i//2)*96
        o+=R(x,yy,400,84,bg,r,line)+T(x+18,yy+28,n,17,fg,700,f)+T(x+18,yy+50,d,13,sub,400,f)+T(x+18,yy+70,s,12,acc,700,f)
    return o
MONO="Consolas,Menlo,monospace";ROLE="Final-year CSE · AI/ML and backend engineering"
G=["#2ec4b6","#5ddc7a","#b5e655","#ffd166","#ff6f91"]

def save(name,h,body,bg,alt,w=880,swim=None):
    if swim:
        y,s,c,c2,dur=swim
        body+=f'<g>{fish(0,y,s,c,c2)}<animateTransform attributeName="transform" type="translate" values="-90 0;{w+40} 0" dur="{dur}s" repeatCount="indefinite"/></g>'
    open(name,"w",encoding="utf-8").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{alt}">{R(0,0,w,h,bg)}{body}</svg>')
M=MONO
def lvl(n,t,m): return T(32,34,f"LEVEL {n} · {t}",18,"#ff6fae",700,M)+T(848,34,m,13,"#9fd8ff",700,M,"end")+R(32,46,816,3,"#5eead4")
save("level-0.svg",210,T(440,70,"KUMUD MISHRA",42,"#ffd166",700,M,"middle")+T(440,106,"CSE FINAL YEAR · AI/ML + BACKEND",16,"#5eead4",700,M,"middle")+T(440,186,"▼ DIVE ▼",14,"#fff",700,M,"middle"),"#140c33","Kumud Mishra, final year CSE, AI/ML and backend",swim=(136,4,"#ff9f43","#e2562f",14))
b=lvl(1,"QUESTS COMPLETED","10 M")
for i,(a,c) in enumerate([("IRDE, DRDO · Intern","Worked on a RAG pipeline"),("TBI, Graphic Era · Intern","Internship at my college incubator")]):
    b+=R(32+i*416,68,400,90,"#1f1547",0,"#6d5bd0")+T(50+i*416,104,a,16,"#ffd166",700,M)+T(50+i*416,134,c,13,"#e4deff",400,M)
save("level-1.svg",210,b,"#12275c","Internships at IRDE DRDO (RAG pipeline) and TBI Graphic Era",swim=(182,2.5,"#5eead4","#2a9d8f",18))
save("level-2.svg",64,lvl(2,"SELECT PROJECT","30 M"),"#0d3a63","Projects")
for i,(n,desc,s) in enumerate(P):
    save(f"card-{i+1}.svg",100,R(8,6,424,88,"#1f1547",0,"#6d5bd0")+T(26,36,n,19,"#ffd166",700,M)+T(26,60,desc,13,"#e4deff",400,M)+T(26,82,s,12,"#5eead4",700,M)+fish(370,36,3),"#0d3a63",f"{n}: {desc}",w=440)
b=lvl(3,"POWER-UPS","60 M")
for i,(a,c) in enumerate([("LANGUAGES","Python · C++ · C · Java · JavaScript · SQL"),("WEB","React · Node.js · Express · Flask"),("ML / AI","PyTorch · TensorFlow · Scikit-learn"),("DATA","MySQL · MongoDB · PostgreSQL")]):
    b+=T(32,84+i*30,a,14,"#ffd166",700,M)+T(180,84+i*30,c,14,"#fff",400,M)
save("level-3.svg",210,b,"#07283f","Skills",swim=(190,2,"#ffe066","#f4b400",22))
