"""Ocean reef contribution animation. Needs GH_TOKEN; standard library only."""
import argparse,os,sys,json,math,random,datetime,urllib.request

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        weeks {
          contributionDays {
            date
            contributionCount
          }
        }
      }
    }
  }
}
"""



def fetch_contributions(login: str, token: str):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    with urllib.request.urlopen(req) as resp:
        data = json.load(resp)
    return data["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]


def level_for(count: int, thresholds=(0, 2, 5, 10)) -> int:
    if count == 0:
        return 0
    for i, t in enumerate(thresholds[1:], start=1):
        if count < t:
            return i
    return len(thresholds)


W,H,T=850,320,40

def load(weeks):
    global days,dates,NW,step,score,best,X,t_at
    days={(w,d):level_for(c["contributionCount"]) for w,wk in enumerate(weeks) for d,c in enumerate(wk["contributionDays"])}
    dates=[wk["contributionDays"][0]["date"] for wk in weeks]
    NW=len(weeks); step=(W-40)/NW
    score={w:sum(c["contributionCount"] for c in wk["contributionDays"]) for w,wk in enumerate(weeks)}
    best=max(score,key=score.get)
    X=lambda w:20+w*step+step/2
    t_at=lambda x:(x+60)/(W+120)*T*.9

HUE=[["#2ec4b6","#1fa187"],["#5ddc7a","#3cbf6b"],["#b5e655","#8ed14b"],["#ffd166","#ff8c69","#f78fd0","#b79cff"]]
def blades():
    random.seed(7);o=[]
    for w in range(NW):
        x=X(w);o.append(f'<g transform="translate({x:.1f},284)"><g class="eat" style="animation-delay:{t_at(x):.2f}s"><g class="sway" style="animation-delay:-{w%9*.45:.2f}s">')
        for d in range(7):
            l=days.get((w,d),0);dx=(d-3)*2
            if l:
                h=14+l*15+random.randint(-4,6);b=random.randint(-7,7)
                o.append(f'<path d="M{dx} 0Q{dx+b} {-h/2:.0f} {dx+b//2} {-h}" stroke="{random.choice(HUE[l-1])}" stroke-width="2.6" fill="none" stroke-linecap="round"/>')
        o.append('</g></g>')
        for d in range(7):
            if not days.get((w,d),0):o.append(f'<circle cx="{(d-3)*2}" cy="{3+(d*5+w)%9}" r="1.6" fill="#8f7a55"/>')
        o.append('</g>')
    return ''.join(o)
SPR=["......ddd.....","d....ddddd....","dd..cwccwcc...","ddd.cwccwcccc.",".ddccwccwcckwc","ddd.cwccwcccc.","dd..cwccwcc...","d.....ddd....."]
def cartoon(c,c2,s=3):
    pal={"c":c,"d":c2,"w":"#fff","k":"#102a2a"}
    return '<g shape-rendering="crispEdges">'+"".join(f'<rect x="{(i-7)*s}" y="{(j-4)*s}" width="{s}" height="{s}" fill="{pal[ch]}"/>' for j,r in enumerate(SPR) for i,ch in enumerate(r) if ch!=".")+'</g>'
def jelly():
    return '<g opacity=".9"><path d="M-18 4Q-18-20 0-20T18 4Q9 10 0 4T-18 4Z" fill="#d9a6ff"/><path d="M-11 6q-6 9 0 18M0 6q6 10 0 21M11 6q-6 9 0 18" stroke="#e9c8ff" stroke-width="2" fill="none"/><circle cx="-6" cy="-7" r="2.5" fill="#2b1a40"/><circle cx="6" cy="-7" r="2.5" fill="#2b1a40"/></g>'
def build():
    fish=cartoon
    bx=X(best);tp=t_at(bx);p=tp/T*100
    css=f'''.sway{{animation:sw 4s ease-in-out infinite alternate}}@keyframes sw{{from{{transform:skewX(-6deg)}}to{{transform:skewX(6deg)}}}}
.eat{{animation:eat {T}s linear infinite}}@keyframes eat{{0%{{transform:scaleY(1)}}1.5%,35%{{transform:scaleY(.25)}}60%,100%{{transform:scaleY(1)}}}}
.tail{{transform-origin:-18px 0;animation:tl .5s ease-in-out infinite alternate}}@keyframes tl{{from{{transform:scaleY(.75)}}to{{transform:scaleY(1.1)}}}}
.b{{animation:up 7s linear infinite}}@keyframes up{{from{{transform:translateY(0);opacity:.8}}to{{transform:translateY(-280px);opacity:0}}}}'''
    o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Consolas,Menlo,monospace"><style>{css}</style><defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d5c75"/><stop offset="1" stop-color="#06303b"/></linearGradient></defs>',
    f'<rect width="{W}" height="{H}" rx="14" fill="url(#w)"/><path d="M90 0L200 0L130 270L40 270ZM420 0L480 0L400 270L320 270ZM700 0L790 0L760 270L660 270Z" fill="#bfffe0" opacity=".07"/>',
    f'<path d="M0 280Q200 266 420 281T850 276V306Q850 320 836 320H14Q0 320 0 306Z" fill="#d9bd82"/>']
    for i in range(16):
        o.append(f'<circle class="b" style="animation-delay:-{i*1.3%7:.1f}s" cx="{30+i*53}" cy="285" r="{2+i%4}" fill="none" stroke="#d5fff4" stroke-width="1.2"/>')
    o.append("".join(f'<rect x="{12+i*14}" y="{284-12-i*37%30}" width="5" height="{12+i*37%30}" fill="#1f7a6b" opacity=".55"/>' for i in range(60)))
    o.append(blades())
    o.append(f'<g transform="translate({bx:.1f},200)"><circle r="12" fill="#fff6b0" opacity=".3"><animate attributeName="r" values="9;17;9" dur="1.6s" repeatCount="indefinite"/></circle><circle r="6" fill="#fffbe6"/><animate attributeName="opacity" values="1;0;1" keyTimes="0;{p/100:.3f};.9" calcMode="discrete" dur="{T}s" repeatCount="indefinite"/></g>')
    def path(pts,dur,beg):
        return f'<animateTransform attributeName="transform" type="translate" values="{";".join(pts)}" dur="{dur}s" begin="{beg}s" repeatCount="indefinite"/>'
    # hero fish: eats along the seabed
    xs=[-60+(W+120)*i/18 for i in range(19)]
    pts=[f"{x:.0f},{222+14*math.sin(i*1.3):.0f}" for i,x in enumerate(xs)]
    pts[min(range(19),key=lambda i:abs(xs[i]-bx))]=f"{bx:.0f},202"
    hero=f'<g transform="translate(-60,222)"><g>{fish("#ff9f43","#f2643d")}<animateTransform attributeName="transform" type="scale" values="1;1.45;1;1" keyTimes="0;.08;.2;1" begin="{tp:.2f}s" dur="{T}s" repeatCount="indefinite"/></g>'
    hero+=f'<animateTransform attributeName="transform" type="translate" values="{";".join(pts+[pts[-1]])}" keyTimes="{";".join(f"{i*.9/18:.3f}" for i in range(19))};1" dur="{T}s" repeatCount="indefinite"/></g>'
    o.append(hero)
    o.append('<g>'+path(["910,95","430,130","-60,90"],22,-6)+f'<g transform="scale(-.9,.9)">{fish("#ff6fae","#c94f9b")}</g></g>')
    o.append('<g>'+path(["-60,150","400,110","910,160"],29,-17)+f'<g transform="scale(.7)">{fish("#ffe066","#f4b400")}</g></g>')
    o.append('<g>'+path(["690,90","730,55","690,90"],9,0)+f'<g>{jelly()}<animateTransform attributeName="transform" type="translate" values="0,0;90,-45;0,0;0,0" keyTimes="0;.12;.3;1" begin="{tp:.2f}s" dur="{T}s" repeatCount="indefinite"/></g></g>')
    o.append(f'<text x="18" y="28" font-size="15" fill="#eafff6">FINAL LEVEL · CONTRIBUTION REEF</text></svg>')
    return ''.join(o)

def dress_reef(svg):
    svg=svg.replace('#0d5c75','#0d5c75').replace('<stop offset="1" stop-color="#06303b"/>','<stop offset=".45" stop-color="#0a3a5c"/><stop offset="1" stop-color="#07283f"/>')
    def wave(y,a,op,dur):
        d=f'M-170 0V{y}'+''.join(f'q42.5 {-a if i%2==0 else a} 85 0' for i in range(14))+'V0Z'
        return f'<path d="{d}" fill="#d9fff6" opacity="{op}"><animateTransform attributeName="transform" type="translate" values="0 0;170 0" dur="{dur}s" repeatCount="indefinite"/></path>'
    back=wave(14,9,.25,7)+wave(22,12,.12,11)
    # distant reef and fish school
    back+='<path d="M0 290V215Q30 180 55 225Q75 240 100 232Q160 268 260 262Q360 290 470 268Q560 285 640 250Q690 262 720 225Q745 170 775 215Q805 190 850 205V290Z" fill="#06435a" opacity=".75"/>'
    school=''.join(f'<path d="M{x} {y}q9-7 18 0q-9 7-18 0l-6-5v10z"/>' for x,y in [(0,0),(26,-12),(30,10),(55,-2),(60,-22),(82,8),(90,-12)])
    back+=f'<g fill="#9be8dc" opacity=".35"><g>{school}<animateTransform attributeName="transform" type="translate" values="-120 75;900 60" dur="34s" begin="-12s" repeatCount="indefinite"/></g></g>'
    def coral(x,c,s):
        return f'<g transform="translate({x},288) scale({s})" stroke="{c}" stroke-width="7" stroke-linecap="round" fill="none"><path d="M0 0V-42M0-18Q-18-20-18-38M0-27Q17-29 17-50M-18-30l-9-8M17-39l10-7"/></g>'
    front=coral(34,'#ff6f91',1.25)+coral(815,'#ff9671',1.4)+coral(775,'#b98cff',.8)+coral(75,'#ffc75f',.7)
    front+='<path d="M0 292q14-24 44-12q22 6 28 18H0ZM760 298q18-28 52-16q28 0 38 22Z" fill="#35586a"/>'
    front+=''.join(f'<path transform="translate({x},{y}) scale({s})" d="M0-10L3-3L10-3L4 2L6 9L0 5L-6 9L-4 2L-10-3L-3-3Z" fill="{c}" stroke="{c}" stroke-width="3" stroke-linejoin="round"/>' for x,y,s,c in [(150,301,1,'#ff8a5c'),(590,305,.7,'#ff6f91')])
    total=0
    last=None
    steps=[(0,0)]
    for w in range(NW):
        total+=score[w]
        d=datetime.date.fromisoformat(dates[w])
        if d.month!=last and w>1: front+=f'<text x="{X(w):.0f}" y="315" font-size="10" fill="#3d2f14">{d:%b}</text>'
        last=d.month
        if w%4==3 or w==NW-1: steps.append((t_at(X(w))/T,total))
    for i,(a,n) in enumerate(steps):
        z=steps[i+1][0] if i+1<len(steps) else 1
        k,v=("0;%.3f;1"%z,"1;0;0") if i==0 else (("0;%.3f"%a,"0;1") if z==1 else ("0;%.3f;%.3f;1"%(a,z),"0;1;0;0"))
        front+=f'<text x="832" y="44" text-anchor="end" font-size="13" fill="#eafff6" opacity="0">SCORE {n}<animate attributeName="opacity" calcMode="discrete" keyTimes="{k}" values="{v}" dur="{T}s" repeatCount="indefinite"/></text>'
    svg=svg.replace('<path d="M90 0L',back+'<path d="M90 0L',1)
    return svg.replace('<circle class="b"',front+'<circle class="b"',1)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--user",default="kumud1606")
    ap.add_argument("--output",default="contrib-heatmap.svg")
    a=ap.parse_args()
    token=os.environ.get("GH_TOKEN")
    if not token: sys.exit("GH_TOKEN env var not set")
    weeks=fetch_contributions(a.user,token)
    load(weeks)
    open(a.output,"w",encoding="utf-8").write(dress_reef(build()))
    os.makedirs("docs",exist_ok=True)
    json.dump([[days.get((w,d),0) for d in range(7)] for w in range(NW)],open("docs/data.json","w"))

if __name__=="__main__": main()
