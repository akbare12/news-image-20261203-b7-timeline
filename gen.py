from PIL import Image, ImageDraw, ImageFont
import textwrap
W=H=1024
BG=(11,18,38); PANEL=(20,30,58); CARD=(245,242,232); INK=(16,20,34)
RED=(220,48,58); GOLD=(245,183,49); TEAL=(32,190,178); WHITE=(255,255,255)
MUT=(178,188,214); BLUE=(64,110,220)
img=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(img)
def F(sz,bold=True):
    p="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p,sz)
def txt(x,y,s,sz,c=WHITE,bold=True,anchor="la"):
    d.text((x,y),s,font=F(sz,bold),fill=c,anchor=anchor)
def wrap(s,n): return textwrap.wrap(s,n)
# header
d.rectangle([0,0,W,118],fill=(7,11,26)); d.rectangle([0,112,W,118],fill=RED)
txt(28,14,"THURSDAY 3 DECEMBER 2026",40,WHITE)
txt(28,62,"DATE CHECK: THURSDAY",19,GOLD)
txt(300,62,"WORLD NEWS IN ONE DAY - TIMELINE EDITION",19,TEAL)
txt(996,20,"44 STORIES",22,RED,anchor="ra")
txt(996,52,"4 COLUMNS",16,MUT,anchor="ra")
txt(996,78,"ONE DAY",16,MUT,anchor="ra")
# timeline band
d.rectangle([0,118,W,272],fill=PANEL)
txt(28,126,"THE DAY ON A LINE  -  DAWN TO NIGHT, EVERY TIME ZONE",16,GOLD)
d.line([40,205,984,205],fill=GOLD,width=5)
nodes=[("DAWN","KYIV\n4 DEAD",RED),("MORNING","BLACK SEA\n2 SHIPS",BLUE),("MIDDAY","HORMUZ\nTANKER",TEAL),
("AFTERNOON","GAZA\n20,000 TENTS",GOLD),("EVENING","NEPAL\n5,366",RED),("NIGHT","RIYADH 4\nBAD BUNNY 5x",(170,90,220))]
for i,(t,lab,c) in enumerate(nodes):
    x=95+i*167
    d.ellipse([x-17,188,x+17,222],fill=c,outline=WHITE,width=3)
    txt(x,196,str(i+1),18,WHITE,anchor="ma")
    txt(x,158,t,14,MUT,anchor="ma")
    for j,ln in enumerate(lab.split("\n")):
        txt(x,228+j*17,ln,15,WHITE,anchor="ma")
# KPI strip
kpis=[("4","KYIV DEAD"),("2","BLACK SEA SHIPS"),("5,366","NEPAL COUNT"),("20,000","GAZA TENTS"),(">100","MAURITANIA"),("5x","BAD BUNNY")]
for i,(v,l) in enumerate(kpis):
    x=14+i*166
    d.rounded_rectangle([x,280,x+156,330],8,fill=WHITE if i%2==0 else GOLD)
    txt(x+78,284,v,26,INK,anchor="ma"); txt(x+78,312,l,11,INK,anchor="ma")
COLS=[
("EUROPE & WAR",RED,[
("KYIV: 4 DEAD","Strike hits the capital; four people killed, officials say."),
("BLACK SEA: 2 SHIPS","Two vessels hit in Black Sea waters in one day."),
("GERMANY SUMMONS","Berlin calls in the Russian ambassador."),
("DENMARK-FRANCE","Nuclear talks deepen European deterrence."),
("EU VISA MOVE","Brussels puts visa rules at top of agenda."),
("KYIV MOURNS","Capital counts the cost of the latest strike."),
("SEA LANES AT RISK","Black Sea shipping faces fresh danger."),
("BERLIN SIGNAL","Ambassador summons marks a sharper tone."),
("NUCLEAR UMBRELLA","Denmark looks to France on deterrence."),
("EUROPE ON EDGE","War, seas and visas dominate the day."),
("DATE CHECK","Thursday 3 Dec 2026, in every time zone.")]),
("MIDDLE EAST",TEAL,[
("HORMUZ TANKER","Tanker incident reported in Strait of Hormuz."),
("EISENKOT SPEAKS","Israeli figure weighs in on security."),
("RIYADH: 4 REPORTED","Saudi capital in the day's headlines."),
("GAZA: 20,000 TENTS","Aid tents reach displaced families."),
("HORMUZ CHOKEPOINT","Oil route watched after tanker scare."),
("GAZA SHELTER PUSH","20,000 tents for families without homes."),
("EISENKOT WARNING","Security debate sharpens in Israel."),
("RIYADH WATCH","Capital awaits a fuller official account."),
("AID VS ACCESS","Tents arrive; needs in Gaza still vast."),
("ENERGY JITTERS","Hormuz scare ripples through oil markets."),
("REGION ON ALERT","Tanker, tents and tensions in one day.")]),
("ASIA, AFRICA, WORLD",GOLD,[
("NEPAL: 5,366","Nepal count reaches 5,366 reported."),
("MAURITANIA >100","More than 100 reported in Mauritania."),
("HUANG IN FOCUS","Huang draws global attention today."),
("NEPAL TOLL RISES","5,366 figure dominates Himalayan news."),
("MAURITANIA ALERT","Over one hundred reported; watch continues."),
("HUANG HEADLINE","Name at centre of the day's Asia story."),
("ASIA LEDGER","Nepal number leads the regional bulletin."),
("AFRICA WATCH","Mauritania count passes one hundred."),
("NUMBERS THAT MATTER","5,366 and >100 define two crises."),
("AID MAP SHIFTS","Nepal and Mauritania seek support."),
("WORLD IN FIGURES","Counts, not claims, lead the day.")]),
("POLITICS & CULTURE",(170,90,220),[
("NOBEL CHAIR","Nobel chair in the spotlight over prize."),
("BAD BUNNY 5x","Star tops the charts five times over."),
("NOBEL SPOTLIGHT","Chair faces questions on the prize."),
("BAD BUNNY RUN","Fivefold feat cements pop dominance."),
("CULTURE DESK","Music and Nobel share the front page."),
("PRIZE POLITICS","Nobel chair defends the institution."),
("CHART KING","Bad Bunny's 5x run leads culture news."),
("EUROPE CULTURE","Nobel story anchors arts coverage."),
("POP VS PRIZES","Bunny streams while Nobel deliberates."),
("DAY IN BRIEF","War to pop: 3 December in 44 lines."),
("SOURCES","Wire reports, 3 Dec 2026 editions.")])]
n=0
for ci,(title,col,items) in enumerate(COLS):
    x=14+ci*251
    d.rounded_rectangle([x,338,x+241,366],6,fill=col)
    txt(x+120,343,title,14,WHITE if ci!=2 else INK,anchor="ma")
    y=370
    for head,desc in items:
        n+=1
        bg=CARD if n%2 else (226,232,246)
        d.rounded_rectangle([x,y,x+241,y+53],6,fill=bg)
        d.rectangle([x,y,x+7,y+53],fill=col)
        d.ellipse([x+11,y+6,x+37,y+32],fill=INK)
        txt(x+24,y+9,str(n),13,GOLD,anchor="ma")
        txt(x+42,y+5,head,14,INK)
        lines=wrap(desc,31)[:2]
        for j,ln in enumerate(lines):
            txt(x+42,y+24+j*14,ln,11,(55,62,82),bold=False)
        y+=56
d.rectangle([0,990,W,1024],fill=(7,11,26))
txt(28,998,"THURSDAY 3 DECEMBER 2026 - KYIV 4 - BLACK SEA 2 - NEPAL 5,366 - GAZA 20,000 TENTS - BAD BUNNY 5x",15,GOLD)
img.save("entry.png",optimize=True)
print("stories",n,"saved")
