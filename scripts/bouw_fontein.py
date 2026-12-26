"""Smeedijzeren fontein van Janus Dingemans (1914), Burgemeester Stulemeijerlaan, Bergen op Zoom (rijksmonument 517151) - FreeCAD-model.
Draaien: scripts/bouw.sh. mm; x = oost, y = noord, z = 0 = gras aan de voet van de kom = NAP + 13,4 m. Toestand na de restauratie van 2018-2019.
[O] luchtfoto 2024, [L] laserhoogte AHN, [F] teruggerekend uit foto's (1978, 2011, 2019), [A] aangenomen."""
import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); NAAM='Dingemansfontein'
for f_ in('gereedschap','vrij'): exec(compile(open(ROOT+'/scripts/%s.py'%f_).read(),f_+'.py','exec'))
G1='1 Kom en kikkers'; G2='2 Sokkel'; G3='3 Smeedijzeren toren'; G4='4 Draken en koppen'; G5='5 Kroon'; G6='6 Water'; G7='7 Terrein'
AZ=238.                                          # kompasrichting van een zijde van de toren [O]
def om(hoek,r=0,z=0): return App.Placement(V(r*math.sin(math.radians(hoek)),r*math.cos(math.radians(hoek)),z),App.Rotation(V(0,0,1),180-hoek)).toMatrix()     # -Y wijst naar buiten
M4=[om(AZ+90*i) for i in range(4)]; D4=[om(AZ+45+90*i) for i in range(4)]; N4=[nm4(m) for m in M4]; ND=[nm4(m) for m in D4]
IJ='ijzergroen'; Z0=1150.; ZF0,ZF1=3255.,3395.; HB,HT=362.,340.                                   # toren: onderkant, band, halve breedte onder en boven [F]
hz=lambda z:HB+(np.asarray(z,float)-Z0)*(HT-HB)/(ZF1-Z0)
def leun(T): T=np.concatenate(T).copy(); h=hz(T[...,2]); T[...,0]*=h/HB; T[...,1]-=h; return T          # vlak paneel tegen de licht hellende zijde van de toren
def reks(nm,T,mats,g,k): reeksm(nm,T,mats,g,k)
SP=lambda T:[T,(np.concatenate(T) if isinstance(T,list) else T)[:,::-1]*A(-1,1,1)]               # met spiegelbeeld
def sp(l): T=np.concatenate(l); return [T,T[:,::-1]*A(-1,1,1)]
# ================================================================ 1. kom: diameter 3,2 m [O], rand 0,30 m [F]
zet('Kom - hardsteen',draai([(0,-300),(1575,-300),(1590,230),(1580,275),(1545,300),(1380,300),(1345,285),(1290,215),(1230,60),(1180,20),(0,20)]),G1,'hardsteen')
# kikker: zit op de rand, kijkt naar het midden en spuwt omhoog [F]; lokaal: voorkant = +Y, z = 0 op de rand
b=[('b',(0,-18,46),(40,40,42)),('b',(0,0,86),(31,30,44)),('b',(0,14,128),(26,30,26)),('k',(0,20,136),(0,34,163),19,13),('b',(-19,6,150),(10,11,10)),('b',(19,6,150),(10,11,10)),('k',(0,-50,34),(0,-20,120),9,6)]
for e in(-1,1):
    b+=[('k',(e*30,-22,28),(e*64,26,40),20,13),('k',(e*64,26,40),(e*58,-26,10),12,7),('k',(e*58,-26,9),(e*84,22,6),8,5),('k',(e*26,16,92),(e*46,34,62),10,7),('k',(e*46,34,62),(e*38,62,66),7,5)]
    b+=[('k',(e*84,22,6),(e*x,y,4),5,3.5) for x,y in((84,60),(102,52),(114,34))]+[('k',(e*38,62,66),(e*x,y,z),4.5,3) for x,y,z in((30,84,72),(42,88,66),(52,80,60))]
KI=klei(b,3.2,11); reks('Kikker (8x)',KI,[om(22.5+AZ+45*i,1455,300) for i in range(8)],G1,'kikker'); mk=lat((13,0),(13,9),(8,9),(8,0),n=12); reks('Kikker - mondstuk',zetm(mk,naar((0,36,166),(0,.45,1))),[om(22.5+AZ+45*i,1455,300) for i in range(8)],G1,'koper'); log('kikkers')
# ================================================================ 2. sokkel: hardsteen, naar boven smaller, geprofileerde dekplaat, vier halfronde bakken [F]
vk=lambda h,z:Part.makePolygon([V(a*h,b*h,z) for a,b in((-1,-1),(1,-1),(1,1),(-1,1),(-1,-1))]); lf=lambda *p:fuse([Part.makeLoft([vk(*a),vk(*b)],True,True) for a,b in zip(p,p[1:])])
sk=lf((505,-50),(500,190),(492,190.5),(440,925)); zet('Sokkel - romp',_tr(sk,M4[0]),G2,'hardsteen')
zet('Sokkel - dekplaat',_tr(lf((446,905),(452,940),(470,946),(474,972),(500,990),(505,996),(556,1030),(560,1036),(560,1072),(548,1080),(436,1118),(432,Z0)),M4[0]),G2,'hardsteen')
zet('Sokkel - naden',_tr(comp([box(-446,446,-446,446,898,903),box(-497,497,-497,497,186,190)]),M4[0]),G2,'voeg')
kn=lambda r,z,y=-466:[V(-r,y+60,z),V(-r,y-r*.30,z),V(-r*.70,y-r*.80,z),V(r*.70,y-r*.80,z),V(r,y-r*.30,z),V(r,y+60,z)]; kw=lambda r,z:Part.makePolygon(kn(r,z)+kn(r,z)[:1])
bk=[Part.makeLoft([kw(315,694),kw(322,700),kw(322,738)],True,True)]; pr_=[(300,694),(292,668),(262,628),(214,594),(150,566),(96,552),(70,548)]
bk+=[Part.makeLoft([kw(*a),kw(*c)],True,True) for a,c in zip(pr_,pr_[1:])]; bk=fuse(bk).cut(Part.makeLoft([kw(292,745),kw(280,712),kw(230,672)],True,True)).cut(box(-600,600,-440,0,0,2000)); reeks('Bak aan de sokkel (4x)',bk,M4,G2,'hardsteen')
reeks('Bak - console met druppel',comp([box(-52,52,-540,-460,530,552),box(-38,38,-524,-460,512,531),Part.makeSphere(26,V(0,-498,500)),Part.makeSphere(15,V(0,-496,470))]),M4,G2,'hardsteen'); reeks('Bak - waterspiegel',Part.Face(kw(284,716)).cut(box(-600,600,-440,0,0,2000)),M4,G6,'woeligwater'); log('sokkel')
# ================================================================ 3. toren
def hoekstijl():
    s=[veeg([(0,-hz(z)*2**.5+34,z) for z in(Z0+70,ZF1)],PLAT(48,48),vn=(1,0,0),draai=[math.pi/4]*2)]
    v=lambda *p:[Part.makeLoft([Part.makePolygon([V(q[0],-HB*2**.5+34+q[1],z) for q in((-r,0),(0,-r),(r,0),(0,r),(-r,0))]) for r,z in p],True,True)]
    s+=[van(x) for x in v((62,Z0),(62,Z0+34))+v((56,Z0+34),(40,Z0+58),(40,Z0+64),(46,Z0+72))+v((44,Z0+72),(44,Z0+90))]; return s
reks('Toren - hoekstijlen',hoekstijl(),D4,G3,IJ)
kl=[]                                            # klinknagels, verguld
for z in(1240,1335,1560,1700,2050,2400,2640,2960,3120,3225): kl+=[zetm(lat((8,0),(7,3),(4,5.5),(0,6.5),n=8),naar((e*(hz(z)-24),-hz(z),z),(0,-1,0))) for e in(-1,1)]
reks('Toren - klinknagels',kl,M4,G3,'goud')
p=[veeg([(0,0,z) for z in(Z0+40,3270)],PLAT(34,34),vn=(0,1,0)),zetm(lat((34,0),(34,26),(22,40),n=4),naar((0,0,Z0),(0,0,1),(1,1,0)))]; reks('Toren - middenstijlen',[leun(p)],M4,G3,IJ)
def torsie(x,z0,z1,b,gang): n=int((z1-z0)/14)+1; z=np.linspace(z0,z1,n); return veeg([(x,0,q) for q in z],PLAT(b,b),vn=(0,1,0),draai=(z-z0)/gang*2*math.pi)
X2=183.; t=[torsie(X2,1640,2915,25,230),zetm(lat((0,-34),(9,-26),(17,-6),(17,2),(26,8),(26,22),(17,28),(17,40),n=10),naar((X2,0,1640),(0,0,1)))]; reks('Toren - getordeerde staven',[leun(sp(t))],M4,G3,IJ)
# onderste zone: hoefijzerbogen met krullen, staaf, band met spietsen
q=[]; S=PLAT(13,20); vn=(0,1,0)
q.append(veeg(vlk([(X2+a-X2,b) for a,b in boogl(X2,1552,146,152,-48,228,40)]),S,vn))
for e in(-1,1):                                  # uiteinden van de hoefijzerboog krullen naar buiten, ernaast een krul in de boog
    a=boogl(0,1552,146,152,-48,228,40)[0 if e>0 else -1]; q.append(veeg(vlk([(X2+e*x,z) for x,z in krul(abs(a[0]),a[1],232,150,17,-1)]),PLAT(11,18),vn)); q.append(veeg(vlk([(X2+e*x,z) for x,z in krul(6,1498,84,210,17,-1)]),PLAT(10,16),vn)); q.append(veeg(vlk([(X2+e*x,z) for x,z in krul(8,1712,74,235,19,-1)]),PLAT(12,18),vn))
q+=[zetm(van(box(-24,24,-14,14,-13,13)),naar((X2,0,1712),(0,0,1))),zetm(van(box(-30,30,-12,12,-6,6)),naar((X2,0,1736),(0,0,1)))]
q=sp(q)+[veeg([(-HB,0,1375),(HB,0,1375)],ROND(13)),veeg([(-HB,0,1310),(HB,0,1310)],PLAT(26,10),vn=(0,1,0))]+[zetm(lat((20,-20),(20,20),n=10),naar((x,0,1375),(1,0,0))) for x in(-290,-75,75,290)]
reks('Toren - onderste zone met hoefijzerbogen',[leun(q)],M4,G3,IJ)
sr=lat((0,-92),(9,-62),(15,-30),(8,-14),(8,14),(15,30),(9,62),(0,92),n=4); reks('Toren - spietsen',[leun([zetm(sr,naar((x,-10,1310),(0,0,1),(1,1,0))) for x in(-X2-62,-X2+62,X2-62,X2+62)])],M4,G3,'goud')
pt=[]                                            # hangende krullen onder de band
for e in(-1,1): pt+=[veeg(vlk([(X2+e*x,z) for x,z in krul(5,1306,-88,170,16,1)]),PLAT(9,14),vn)]
reks('Toren - krullen onder de band',[leun(sp(pt))],M4,G3,IJ)
# kruisstaaf met koppen en tulpvormige knoppen op 2,64 m; tracering met kruisende spitsbogen onder de band
kp=lat((0,-44),(8,-38),(17,-22),(15,-8),(9,0),(15,8),(17,22),(8,38),(0,44),n=8)
q=[veeg([(-HB,0,2640),(HB,0,2640)],ROND(11))]+[zetm(kp,naar((x,0,2640),(1,0,0))) for x in(-X2,X2)]+[zetm(kp*A(.8,.8,.8),naar((x,0,2640),(0,0,1))) for x in(-280,-90,90,280)]
for e in(-1,1): q+=[veeg(vlk([(e*x,z) for x,z in krul(22,2648,70,190,17,-1)]),PLAT(9,14),vn),veeg(vlk([(e*x,z) for x,z in krul(22,2632,-70,190,17,1)]),PLAT(9,14),vn)]
reks('Toren - kruisstaaf',[leun(q)],M4,G3,IJ)
tr=[]
for e in(-1,1):                                  # per halve zijde: ruit boven de getordeerde staaf en takken naar beide kanten
    f=lambda *p:veeg(vlk([(X2+e*a,b) for a,b in bez(*p,n=18)]),PLAT(13,20),vn)
    tr+=[f((3,2905),(34,2950),(34,2965),(5,3015)),f((5,3015),(45,3075),(148,3110),(166,3262)),f((160,2925),(140,2985),(168,3020),(140,3060)),f((160,3040),(120,3070),(10,3140),(-8,3262)),f((62,3085),(60,3035),(92,3005),(108,3030)),f((62,3085),(56,3060),(34,3050),(30,3070))]
reks('Toren - tracering met spitsbogen',[leun(sp(tr))],M4,G3,IJ)
def bloem5(r):                                   # rozet: vijf bladen om een hart, voorkant = +z
    d=[('b',(r*.62*math.cos(a),r*.62*math.sin(a),r*.1),(r*.40,r*.40,r*.22)) for a in np.arange(5)*2*math.pi/5+.3]; return klei(d+[('b',(0,0,r*.22),(r*.32,r*.32,r*.28))],r*.085,r*.16)
RO=bloem5(46.); reks('Toren - rozetten',[leun([zetm(RO,naar((x,-26,3236),(0,-1,0),(0,0,1))) for x in(-300,-62,62,300)])],M4,G3,'goud')
fr=lambda z0,z1,h,d:_tr(box(-h,h,-h,-h+d,z0,z1),App.Matrix()); reks('Toren - gladde band',[van(box(-HT-6,HT+6,-HT-8,-HT+2,ZF0,ZF1)),van(box(-HT-22,HT+22,-HT-22,-HT+6,ZF1-4,ZF1+14)),van(box(-HT-14,HT+14,-HT-15,-HT+4,ZF1-22,ZF1-4)),van(box(-HT-12,HT+12,-HT-14,-HT+4,ZF0-3,ZF0+9))],M4,G3,IJ)
zet('Toren - middenbuis',comp([Part.makeCylinder(74,300,V(0,0,Z0)),Part.makeCylinder(84,40,V(0,0,Z0+290)),Part.makeCone(74,56,30,V(0,0,Z0+330)),Part.makeCylinder(54,820,V(0,0,Z0+330)),Part.makeCylinder(64,34,V(0,0,2280)),Part.makeCylinder(34,420,V(0,0,2314)),Part.makeCylinder(44,24,V(0,0,2610)),Part.makeCylinder(25,240,V(0,0,2734)),Part.makeCone(30,12,60,V(0,0,2960))]),G3,IJ)
q=[veeg([(0,-50,2345),(0,-hz(2345)*2**.5+40,2345)],ROND(15)),veeg([(0,-r,z) for r,z in bez((58,2160),(70,2300),(260,2300),(hz(2200)*2**.5-10,2440),n=18)],PLAT(12,18),vn=(1,0,0)),veeg([(0,-r,z) for r,z in bez((58,2300),(110,2180),(390,2280),(hz(1950)*2**.5-6,1960),n=20)],PLAT(12,18),vn=(1,0,0))]
q+=[veeg([(0,-r,z) for r,z in boogl(400,2225,56,56,0,360,24)],PLAT(10,16),vn=(1,0,0)),veeg([(0,-r,z) for r,z in boogl(414,2432,46,46,0,360,22)],PLAT(10,16),vn=(1,0,0)),zetm(lat((24,-20),(24,20),n=10),naar((0,-250,2345),(0,1,0)))]; reks('Toren - schoren naar de middenbuis',q,D4,G3,IJ); log('toren')
# hoekuitlopers onderaan: staaf met krullen en waterkop
rh=HB*2**.5-6; q=[veeg([(0,-rh,1375),(0,-rh-290,1375)],ROND(12))]+[zetm(lat((19,-9),(19,9),n=10),naar((0,-rh-y,1375),(0,1,0))) for y in(60,150,245)]
for e in(-1,1): q.append(veeg([(0,-rh-r,1375+e*z) for r,z in pad(8,150,-78,[(120,30,50),(60,10,0),(95,-60,-330)])],PLAT(10,16),vn=(1,0,0)))
reks('Hoekuitlopers met krullen',q,D4,G3,IJ)
# ================================================================ 4. draken, hondenkoppen
hd=[('b',(0,0,0),(22,20,22)),('k',(0,8,0),(0,44,-4),16,9.5),('k',(0,8,-12),(0,34,-20),11,6),('b',(0,48,0),(9,7,7)),('b',(-10,12,14),(8,9,7)),('b',(10,12,14),(8,9,7)),('k',(-12,-6,14),(-22,-16,46),9,2.5),('k',(12,-6,14),(22,-16,46),9,2.5),('k',(0,-26,0),(0,0,0),15,18)]
KOP=klei(hd,2.2,6); reks('Hondenkop in het midden van de zijde (4x)',[zetm(KOP*1.12,naar((0,-hz(2640)-80,2648),(0,-.3,1),(-1,0,0)))],M4,G4,'goud')       # lokale +y = naar buiten
reks('Hondenkop - tuit',[zetm(lat((0,-60),(12,-60),(12,0),(8,0),n=10),naar((0,-hz(2640)-150,2630),(0,-1,-.25))),veeg([(0,-hz(2640),2640),(0,-hz(2640)-60,2644)],ROND(13))],M4,G4,IJ)
reks('Kop op de hoekuitloper (4x)',[zetm(KOP*.8,naar((0,-rh-300,1375),(0,0,1),(-1,0,0)))],D4,G4,'goud')
# draak: voorkant = -y (naar buiten), hangt schuin naar voren aan de hoekstijl [F]
dr=[('k',(0,60,40),(0,-60,10),46,40),('k',(0,-60,10),(0,-150,-46),36,24),('k',(0,-150,-46),(0,-205,-84),25,23),('k',(0,-205,-80),(0,-262,-112),20,11),('k',(0,-205,-98),(0,-246,-128),13,7),('b',(-13,-206,-62),(9,11,9)),('b',(13,-206,-62),(9,11,9)),('b',(0,40,44),(44,50,46))]
for e in(-1,1): dr+=[('k',(e*12,-196,-62),(e*26,-176,-30),7,2),('k',(e*30,-40,-10),(e*44,-96,-62),20,12),('k',(e*44,-96,-62),(e*36,-150,-92),11,7),('k',(e*30,60,30),(e*52,10,-30),26,15),('k',(e*52,10,-30),(e*34,66,-74),13,8)]+[('k',(e*36,-150,-92),(e*(36+d),-176,-98),6,2.5) for d in(-10,2,14)]+[('k',(e*34,66,-74),(e*(34+d),44,-92),6,2.5) for d in(-10,2,14)]
dr+=[('k',(0,90,46),(0,130,-10),24,12),('k',(0,130,-10),(0,110,-90),12,5)]+[('b',(0,70-34*i,86-13*i),(5,13,16)) for i in range(5)]+[('b',(0,-90-24*i,34-17*i),(4,9,11)) for i in range(4)]
DR=klei(dr,4.2,13)
def vleugel(e):
    w=A(e*30,-8,60); pols=A(e*120,30,215); tip=[A(e*372,64,226),A(e*330,96,120),A(e*250,110,62),A(e*150,104,40)]; R=[w,pols]; T=[veeg(bez(w,A(e*50,-10,150),pols,n=10),ROND(11),schaal=np.linspace(1.2,.8,10))]; ar=[]
    for i,p in enumerate(tip): c=bez(pols,(pols+p)/2+A(e*18,14,40-12*i),p,n=14); ar.append(c); T.append(veeg(c,ROND(8,6),schaal=np.linspace(1,.28,14)))
    ar.append(bez(pols,A(e*60,60,110),A(e*36,70,58),n=14)); vl=[]
    for a,b in zip(ar,ar[1:]):                   # huid tussen de vingers, met ingesneden rand
        m=7; g=[]
        for i in range(m+1): s=i/m; bol=math.sin(math.pi*s); g.append(np.array([(1-s)*a[int(t*(1-.0))]+s*b[int(t)] for t in np.arange(14)])*1.); g[-1]=np.array([pols+(q-pols)*(1-.20*bol*(k/13)**2)+A(0,-10*bol*k/13,-5*bol*k/13) for k,q in enumerate(g[-1])])
        g=np.array(g)
        for i in range(m):
            for k in range(13): vl+=[(g[i,k],g[i+1,k],g[i+1,k+1]),(g[i,k],g[i+1,k+1],g[i,k+1])]
    vl=np.array(vl); n=A(0,1,0)*1.6; return T+[vl+n,(vl-n)[:,::-1]]
rd=hz(2345)*2**.5; MD=[m*np.array(1.) for m in ND]; Sd=np.diag([.86,.86,.86,1.]); Sd[:3,3]=(0,-rd-92,2352); reks('Draak (4x)',DR,[m@Sd for m in ND],G4,'goud'); reks('Draak - vleugels',vleugel(1)+vleugel(-1),[m@Sd for m in ND],G4,'goud'); reks('Draak - tuit',zetm(lat((9,0),(9,34),(6,34),(6,0),n=10),naar((0,-262,-114),(0,-.85,-.5))),[m@Sd for m in ND],G4,'koper'); log('draken')
# ================================================================ 5. kroon: ribben, krullen, lelies en bloemknoppen
k5=[('b',(math.cos(a)*15,math.sin(a)*15,40),(12,12,34)) for a in np.arange(5)*2*math.pi/5]; KG=np.concatenate([klei(k5+[('b',(0,0,34),(18,18,30)),('k',(0,0,-6),(0,0,16),7,14)],2.8,6)]+[veeg([(r*math.cos(a),r*math.sin(a),z) for r,z in bez((14,14),(34,2),(44,-8),(36,-20),n=8)],PLAT(15,3.5),schaal=np.linspace(1,.45,8)) for a in np.arange(5)*2*math.pi/5+.6]+[veeg([(r*math.cos(a),r*math.sin(a),z) for r,z in bez((14,66),(20,84),(32,86),(33,76),n=7)],PLAT(12,3.5),schaal=np.linspace(1,.4,7)) for a in np.arange(5)*2*math.pi/5])
th=np.linspace(0,2*math.pi*5,60); rr=np.linspace(16,2.5,60); KT=np.concatenate([veeg(np.stack([rr*np.cos(th),rr*np.sin(th),np.linspace(72,150,60)],1),ROND(5,6),schaal=np.linspace(1.1,.5,60)),lat((0,60),(12,64),(9,100),(0,150),n=8)])
KN=[]                                            # plaatsingen van de knoppen
def knop(M,o,d,s=1.): KN.append(M@naar(o,d,None,s))
ZT=ZF1+10.; AP=(0.,ZT+560)                       # kruin waar de ribben samenkomen
st=[]; rc=HT*2**.5-14; kr=[]
rib=bez((rc,ZT),(rc+6,ZT+190),(rc*.62,ZT+300),(rc*.34,ZT+360),(70,ZT+400),(40,AP[1]),n=30); st.append(veeg([(0,-r,z) for r,z in rib],PLAT(26,30),vn=(1,0,0))); st.append(veeg([(0,-r,z) for r,z in bez((rc-60,ZT),(rc-50,ZT+130),(rc*.5,ZT+250),(60,ZT+330),n=22)],PLAT(12,20),vn=(1,0,0)))
st.append(veeg([(0,-rc,ZT-4),(0,-rc,ZT+215)],PLAT(34,34),vn=(1,0,0),draai=[math.pi/4]*2)); st.append(veeg([(0,-rc,ZT+210),(0,-rc,ZT+345)],ROND(9)))
for z,h,L,s in((ZT+20,-24,210,.95),(ZT+95,14,235,1.),(ZT+165,40,265,1.08)):       # drie stelen per hoek, met tegenkrul
    c=pad(rc+14,z,h-16,[(L*.5,0,14),(L*.5,14,-6)]); st.append(veeg([(0,-r,q) for r,q in c],ROND(8),schaal=np.linspace(1.3,.8,len(c)))); a,b_=np.array(c[-1]),np.array(c[-1])-np.array(c[-3]); [knop(M,(0,-a[0],a[1]),(0,-b_[0],b_[1]),s) for M in ND]
    st.append(veeg([(0,-r,q) for r,q in krul(rc+14,z-6,h-6,215,20,-1)],PLAT(11,18),vn=(1,0,0)))
for M in ND: knop(M,(0,-rc,ZT+340),(0,0,1),1.2); knop(M,(0,-rc*.62,ZT+300),(0,-.22,1),1.05); knop(M,(0,-rc*.36,ZT+372),(0,-.2,1),.95)
st+=[veeg([(0,-r,z) for r,z in krul(rib[k][0]+10,rib[k][1]+8,ho,150,15,-1)],PLAT(10,16),vn=(1,0,0)) for k,ho in((9,30),(14,64),(19,70))]
reks('Kroon - ribben en stelen op de hoeken',st,D4,G5,IJ)
q=[]                                             # zijvlak: twee spitsbogen met middenstijl, krullen, lelies
f=lambda *p,b=12:veeg(vlk(bez(*p,n=20),-HT+14),PLAT(b,20),vn)
q0=[f((HT-14,ZT),(HT-20,ZT+190),(230,ZT+250),(168,ZT+300)),f((18,ZT),(30,ZT+170),(110,ZT+240),(172,ZT+300)),f((HT-40,ZT+4),(HT-60,ZT+130),(190,ZT+190),(168,ZT+214),b=9),f((40,ZT+4),(52,ZT+130),(140,ZT+190),(168,ZT+214),b=9)]
for x in(168.,):
    q0+=[veeg(vlk([(x+e*a,b) for a,b in krul(14,ZT+4,60,190,18,1)],-HT+14),PLAT(9,15),vn) for e in(-1,1)]+[veeg(vlk([(x+e*a,b) for a,b in krul(6,ZT+206,-60,130,13,1)],-HT+14),PLAT(8,14),vn) for e in(-1,1)]+[veeg(vlk([(x+e*a,b) for a,b in krul(4,ZT+300,62,120,13,-1)],-HT+14),PLAT(8,14),vn) for e in(-1,1)]
q=sp(q0)+[veeg([(0,-HT+14,ZT),(0,-HT+14,ZT+250)],PLAT(28,28),vn=(0,1,0)),veeg([(0,-r,z) for r,z in bez((HT-14,ZT+250),(HT-30,ZT+330),(140,ZT+340),(40,AP[1]-20),n=22)],PLAT(18,22),vn=(1,0,0)),veeg([(0,-HT+14,ZT+250),(0,-HT-4,ZT+345)],ROND(8))]
reks('Kroon - spitsbogen en krullen per zijde',q,M4,G5,IJ)
def lelie(s):
    g=[('k',(0,0,0),(0,0,46),7,13),('k',(0,0,46),(0,0,92),13,2.5)]
    for e in(-1,1): c=bez((e*4,0,12),(e*10,0,52),(e*42,0,66),(e*46,0,30),n=6); g+=[('k',a,b,7-.6*i,6.4-.7*i) for i,(a,b) in enumerate(zip(c,c[1:]))]
    return klei(g+[('b',(0,0,16),(22,8,6))],2.8,4)*s
LE=lelie(1.); reks('Kroon - lelies',[zetm(LE,naar((x,-HT+14,z),(0,0,1))) for x,z in((168,ZT+6),(-168,ZT+6),(168,ZT+214),(-168,ZT+214))],M4,G5,IJ)
for M in N4: knop(M,(0,-HT-4,ZT+340),(0,-.12,1),1.15); [knop(M,(e*168,-HT+10,ZT+306),(0,-.1,1),.8) for e in(-1,1)]
# bekroning: stijl met vier paar krullen, vier knoppen, ring op 4,44 m
q=[]; A0=AP[1]
for z,L,r,kant in((A0+10,250,24,-1),(A0+130,300,27,-1)): q+=[veeg([(0,-a,b) for a,b in krul(18,z,55,L,r,kant)],PLAT(12,20),vn=(1,0,0))]
q+=[veeg([(0,-a,b) for a,b in krul(18,A0+110,-55,230,22,1)],PLAT(12,20),vn=(1,0,0))]; c=pad(16,A0+190,20,[(70,0,60),(75,30,-10)]); q.append(veeg([(0,-a,b) for a,b in c],ROND(8))); reks('Bekroning - krullen',q,M4+D4,G5,IJ)
for M in N4: knop(M,(0,-c[-1][0],c[-1][1]),(0,-(c[-1][0]-c[-3][0])-.3,c[-1][1]-c[-3][1]),1.05)
for M in ND: knop(M,(0,-92,A0+62),(0,-1,.35),.62)
mesh('Bekroning - stijl en ring',np.concatenate([lat((0,A0-60),(44,A0-60),(46,A0-30),(34,A0),(22,A0+20),(20,A0+120),(28,A0+128),(28,A0+142),(18,A0+152),(15,A0+330),(24,A0+338),(24,A0+350),(10,A0+362),(0,A0+364),n=12),veeg([(26*math.cos(a),0,A0+392+36*math.sin(a)) for a in np.arange(24)*2*math.pi/24],ROND(8),dicht=True),lat((9,A0+424),(12,A0+436),(5,A0+455),(0,A0+468),n=8)]),G5,IJ)
reks('Bloemknoppen - verguld (%dx)'%len(KN),KG,KN,G5,'goud'); reks('Bloemknoppen - gedraaide punt',KT,KN,G5,IJ)
KS=[]                                            # losse knoppen lager aan de toren [F]
sl=[]; c=pad(10,1800,10,[(80,0,60),(70,40,0)]); sl.append(veeg([(0,-rh-a,b) for a,b in c],ROND(8))); sl.append(veeg([(0,-rh-a,b) for a,b in krul(8,1790,20,170,16,-1)],PLAT(9,15),vn=(1,0,0))); reks('Knopstelen op de hoeken',sl,D4,G5,IJ)
for M in ND: KS.append(M@naar((0,-rh-c[-1][0],c[-1][1]),(0,-.8,1),None,.9))
for M in N4: KS+=[M@naar((0,-hz(1900)-30,1880),(0,-.45,1),None,1.0),M@naar((0,-hz(1450)-26,1440),(0,-.4,1),None,.62)]
reks('Bloemknoppen aan de toren - verguld',KG,KS,G5,'goud'); reks('Bloemknoppen aan de toren - punt',KT,KS,G5,IJ); log('kroon')
# ================================================================ 6. waterstralen (baan van een worp)
rw=np.random.default_rng(1914); W='waterstraal'; ZW=158.; SL=[]                       # waterpeil; SL = plekken waar een straal neerkomt (plaatsing, kracht)
def druppel(p,v,r,m=1.):                          # langgerekt in de richting van de beweging
    v=np.array(v,float); u=v/(np.linalg.norm(v)+1e-9); return zetm(lat((0,-r*1.2*m),(r*.8,-r*.5*m),(r,.1*r),(r*.55,r*.9*m),(0,r*1.7*m),n=5),naar(p,u))
def straal(o,v,ze,r=6.,r1=3.5,n=34,M=None,kracht=1.):
    """baan van een worp; eerst een gladde straal, verderop snoert hij in en laat hij druppels los"""
    g=9810.; o=np.array(o,float); v=np.array(v,float); T=(v[2]+math.sqrt(max(0,v[2]**2+2*g*(o[2]-ze))))/g; t=np.linspace(0,T,n); P=o+v*t[:,None]; P[:,2]-=g*t*t/2; q=np.linspace(0,1,n); fa=rw.uniform(0,6)
    s_=np.linspace(1,r1/r,n)*(1+np.clip(q-.25,0,1)*.62*np.sin(np.arange(n)*2.1+fa)); w=np.clip(q-.3,0,1)[:,None]*r*.9; P+=w*np.stack([np.sin(np.arange(n)*.9+fa),np.cos(np.arange(n)*1.3+fa),0*q],1); Q=[veeg(P,ROND(r,6),schaal=s_)]
    for _ in range(int(16*kracht+4)):
        a=rw.uniform(.35,1)*T; p=o+v*a; p[2]-=g*a*a/2; Q.append(druppel(p+rw.normal(0,3+13*(a/T)**2,3),v-np.array([0,0,g*a]),rw.uniform(1.1,2.7),1.5))
    for m in M: SL.append((nm4(m) if isinstance(m,App.Matrix) else np.asarray(m),P[-1],v,kracht))
    return np.concatenate(Q)
fm=[om(22.5+AZ+45*i,1455,300) for i in range(8)]
reks('Straal uit de kikkers',[straal((0,38,176),(0,900,3650),-142,6.5,4.5,M=fm,kracht=1.)],fm,G6,W)
reks('Straal uit de draken',[straal((0,-rd-92-.86*290,2352-.86*130),(0,-480,-350),ZW,6.5,4,M=D4,kracht=1.25)],D4,G6,W); reks('Straal uit de hondenkoppen',[straal((0,-hz(2640)-162,2626),(0,-900,120),ZW,5.5,3.5,M=M4,kracht=1.15)],M4,G6,W); reks('Straal uit de hoekuitlopers',[straal((0,-rh-338,1366),(0,-180,0),ZW,5,3.5,M=D4,kracht=.9)],D4,G6,W)
reks('Water over de rand van de bakken',[straal((x,y,736),(x*.5,-190 if y<-560 else -60,0),ZW,4,2.5,16,M=M4,kracht=.45) for x,y in((-215,-727),(-75,-727),(75,-727),(215,-727),(-322,-540),(322,-540))],M4,G6,W)
IP=np.array([(*(m[:3,:3]@p+m[:3,3])[:2],k) for m,p,v,k in SL]); print('stralen',len(IP),'verste inslag %.0f mm uit het hart'%np.hypot(IP[:,0],IP[:,1]).max())
# spetters: opspringende druppels en een kraagje, schuim op het water
def spetter(k,rw=rw):
    Q=[]
    for _ in range(int(70*k)):
        h=rw.uniform(0,2*math.pi); e=math.radians(rw.uniform(48,86)); v=rw.uniform(350,1500)*k**.4; u=np.array([math.cos(h)*math.cos(e),math.sin(h)*math.cos(e),math.sin(e)])*v; a=rw.uniform(.05,1.)*2*u[2]/9810; p=u*a; p[2]-=4905*a*a; Q.append(druppel(p,u-np.array([0,0,9810*a]),rw.uniform(1.1,3.4)*k**.3))
    for i in range(int(13*k)): h=i*2*math.pi/int(13*k)+rw.uniform(-.2,.2); d=np.array([math.cos(h)*.5,math.sin(h)*.5,1.]); L=rw.uniform(12,42)*k; Q.append(zetm(lat((3.6,-3),(2.2,L*.5),(.9,L*.85),(2.,L*.95),(0,L),n=5),naar((math.cos(h)*13*k,math.sin(h)*13*k,0),d)))
    return np.concatenate(Q)
def schuim(k,rw=rw):
    Q=[]
    for _ in range(int(420*k)):
        a=rw.uniform(0,2*math.pi); d=abs(rw.normal(0,42*k**.5))+4; r=rw.triangular(.8,1.3,4.)*(1 if d<60 else .8); Q.append(lat((r,-1.),(0,r*.45),n=5,o=(d*math.cos(a),d*math.sin(a),0)))
    return np.concatenate(Q)
for nr,(kl,ku) in enumerate(((0,.6),(.6,1.05),(1.05,9))):
    I=[(x,y) for x,y,k in IP if kl<k<=ku]; k=float(np.mean(IP[(IP[:,2]>kl)&(IP[:,2]<=ku),2]))
    for w in range(2):
        MM=[App.Placement(V(x,y,ZW),App.Rotation(V(0,0,1),rw.uniform(0,360))).toMatrix() for x,y in I[w::2]]
        if MM: mesh('Spetters %d%s'%(nr+1,'ab'[w]),spetter(k),G6,W,MM); mesh('Schuim %d%s'%(nr+1,'ab'[w]),schuim(k),G6,'schuim',MM)
# wateroppervlak: kringen om elke inslag en onrustig water ertussen
st_=13.; xs=np.arange(-1300,1300.1,st_); X,Y=np.meshgrid(xs,xs); R_=np.hypot(X,Y); H=np.zeros_like(X)
for x,y,k in IP: d=np.hypot(X-x,Y-y); H+=5.5*k*np.exp(-d/150)*np.cos(2*math.pi*d/(58+12*k)-rw.uniform(0,6)); H-=5*k*np.exp(-(d/17)**2)
for _ in range(16): a=rw.uniform(0,6.28); l=rw.uniform(70,210); H+=.55*np.sin(2*math.pi*(X*math.cos(a)+Y*math.sin(a))/l+rw.uniform(0,6))
f_=np.minimum(1,1285/np.maximum(R_,1)); G=np.stack([X*f_,Y*f_,ZW+np.clip(H,-11,13)],-1); a_=math.radians(AZ); in_=np.maximum(abs(X*math.cos(a_)+Y*math.sin(a_)),abs(-X*math.sin(a_)+Y*math.cos(a_)))<470; ok=(R_[:-1,:-1]<1285)&~(in_[:-1,:-1]&in_[1:,1:]); q=lambda a,b:G[a:len(xs)-1+a,b:len(xs)-1+b][ok]
mesh('Wateroppervlak',np.concatenate([np.stack([q(0,0),q(0,1),q(1,1)],1),np.stack([q(0,0),q(1,1),q(1,0)],1)]),G6,'woeligwater')
# ================================================================ 7. terrein: gazon loopt af [L], band, ovale klinkervlakte, rijbaan [O]
zg=lambda r:float(np.interp(r,[0,1500,2000,3000,4000,5000,5760],[0,0,-90,-215,-370,-520,-640]))
zet('Gazon',draai([(1500,-900),(5760,-900)]+[(r,zg(r)) for r in(5760,5000,4000,3000,2000,1500)]).cut(Part.makeCylinder(1560,3000,V(0,0,-2000))),G7,'gras')
S36=Part.Face(Part.makePolygon([V(*p) for p in((5762,0,-1000),(6090,0,-1000),(6090,0,-625),(6075,0,-608),(5762,0,-608),(5762,0,-1000))])).revolve(V(0,0,0),V(0,0,1),9.93); reeks('Band om het gazon (36x)',S36,[App.Placement(V(0,0,0),App.Rotation(V(0,0,1),10*i)).toMatrix() for i in range(36)],G7,'hardsteen')
mx,my=-480.,250.; ov=[]                          # ovaal volgens de luchtfoto: 24,8 x 21 m, lange as langs de weg
for t in np.arange(0,2*math.pi,math.pi/40): x,y=12100*np.sign(math.cos(t))*abs(math.cos(t))**.86,10600*np.sign(math.sin(t))*abs(math.sin(t))**.86; a=math.radians(90-333); ov.append((mx+x*math.cos(a)-y*math.sin(a),my+x*math.sin(a)+y*math.cos(a)))
zet('Klinkervlakte',prisma(ov,-1100,-860).cut(Part.makeCylinder(6000,3000,V(0,0,-2500))),G7,'klinker'); P=Polygon(ov); R=P.buffer(130)
zet('Band om de klinkervlakte',prisma(list(R.exterior.coords)[:-1],-1100,-850).cut(prisma(ov,-1200,-800)),G7,'hardsteen')
zet('Rijbaan',Part.makeCylinder(17500,100,V(0,0,-1080)).cut(prisma(list(R.exterior.coords)[:-1],-1200,-800)),G7,'asfalt')
opslaan()
