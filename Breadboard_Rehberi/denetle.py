"""Breadboard yerleşimini denetler. KiCad dosyalarına dokunmaz, geçici kopyadan netlist çıkarır.
Kullanım: python denetle.py            (tam denetim)
          python denetle.py --oztest   (denetçinin hatayı yakaladığını bilerek bozarak sınar)
Çıkış kodu 0 = fark yok, hata yok."""
import json, sys, os, re, math, shutil, subprocess, tempfile, itertools, copy, random, csv
import xml.etree.ElementTree as ET
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
sys.stdout.reconfigure(encoding='utf-8')
BU=os.path.dirname(os.path.abspath(__file__)); KOK=os.path.dirname(BU)
SCH=os.path.join(KOK,'Sinyal_RevB','Sinyal'); PANEL=os.path.join(KOK,'RevB_Tam_Montaj','Panel_Baglantilari.csv')

def coz(a):
    # "1-A+24" ray, "1-A24" sıra A
    m=re.match(r'^([12])-(Ü\+|Ü-|A\+|A-)(\d+)$',a)
    if m: return m[1],'ray',m[2],int(m[3])
    m=re.match(r'^([12])-([A-J])(\d+)$',a)
    if m: return m[1],'sira',m[2],int(m[3])
    raise ValueError('Geçersiz delik adresi: '+a)

def dugum(a):
    t,tur,s,c=coz(a)
    if tur=='ray': return (t,s,'sol' if c<32 else 'sag')   # en kötü durum: ray ortadan kesik
    return (t,'AE' if s in 'ABCDE' else 'FJ',c)

def netlist_kicad():
    cli=next((p for p in (r'C:\Program Files\KiCad\10.0\bin\kicad-cli.exe',r'C:\Program Files\KiCad\9.0\bin\kicad-cli.exe') if os.path.exists(p)),shutil.which('kicad-cli'))
    with tempfile.TemporaryDirectory() as d:
        shutil.copytree(SCH,os.path.join(d,'k')); x=os.path.join(d,'n.xml')
        subprocess.run([cli,'sch','export','netlist','--format','kicadxml','-o',x,os.path.join(d,'k','Sinyal.kicad_sch')],check=True,capture_output=True)
        r=ET.parse(x).getroot()
    deger={c.get('ref'):c.findtext('value') for c in r.find('components')}
    net={n.get('name'):[(p.get('ref'),p.get('pin')) for p in n] for n in r.find('nets')}
    return deger,net

OLCUM_HAT=[('Sigortadan','+12V_F'),('+12 V','+12V'),('−12 V','-12V'),('(SQ)','SQ'),('(TRI)','TRI'),('(SIN)','SIN'),('(AMP)','AMP'),('(DRV)','DRV'),('Çıkış, genlik','OUT'),('Kademe','OUT')]
try: IC=json.load(open(os.path.join(BU,'icerik.json'),encoding='utf8'))
except FileNotFoundError: IC=None

class UF(dict):
    def f(s,x):
        s.setdefault(x,x)
        while s[x]!=x: s[x]=s[s[x]]; x=s[x]
        return x
    def u(s,a,b): s[s.f(a)]=s.f(b)

def kicad_gruplari(net,ozel):
    """W köprüleri takılı sayılır, W ve H parçaları listeden düşer."""
    u=UF(); ad=defaultdict(set)
    for n,ps in net.items():
        for r,p in ps: u.u(('p',r,p),('n',n))
    for w in ozel['koprüler']: u.u(('p',w,'1'),('p',w,'2'))
    for n in net: ad[u.f(('n',n))].add(n)
    g=defaultdict(set)
    for n,ps in net.items():
        for r,p in ps:
            if r not in ozel['koprüler'] and r not in ozel['mekanik']: g[u.f(('n',n))].add(f'{r}.{p}')
    return {frozenset(v):sorted(ad[k]) for k,v in g.items() if v}

def bb_gruplari(parcalar):
    u=UF(); g=defaultdict(set)
    for p in parcalar:
        d=[dugum(a) for a in p['bacak'].values()]
        for x in d: u.f(x)
        if p['tip']=='tel': u.u(*d)
    for p in parcalar:
        if p['tip']!='tel':
            for no,a in p['bacak'].items(): g[u.f(dugum(a))].add(f"{p['ref']}.{no}")
    return {frozenset(v) for v in g.values()},u

# Geçici parçaların takılı olması gereken test anları ve bağlaması gereken hatlar.
GECICI={'RG1':(('T1',),{'+12V','GND'}),'RG2':(('T1',),{'-12V','GND'}),'RG3':(('T2','T3'),None),'KG1':(('T2','T3'),{'SUM','S47'})}

def zaman(V):
    """Her parçanın takılma ve çıkarılma sırası."""
    dog={};ol={};sorun=[]
    for i,a in enumerate(V['adimlar']):
        if a['tur'] in('parca','tel'):
            if a['ref'] in dog: sorun.append('İki kez takılıyor: '+a['ref'])
            dog[a['ref']]=i
        elif a['tur']=='panel_tel': dog.setdefault(a['ref'],i)
        elif a['tur']=='kaldir':
            if a['ref'] not in dog: sorun.append('Takılmadan çıkarılıyor: '+a['ref'])
            ol[a['ref']]=i
    refs=[p['ref'] for p in V['parcalar']]
    if len(set(refs))!=len(refs): sorun.append('Yinelenen referans var')
    sorun+=['Adımı olmayan parça: '+r for r in refs if r not in dog]+['Parçası olmayan adım: '+r for r in dog if r not in refs]
    sorun+=['Geçici parça hiç çıkarılmıyor: '+p['ref'] for p in V['parcalar'] if p.get('gecici') and p['ref'] not in ol]
    return dog,ol,sorun

# ---------- geometri (birim: delik aralığı) ----------
def xy(V,a):
    t,tur,s,c=coz(a); k=V['koordinat']
    return (c,(k['ray_y'][s] if tur=='ray' else k['sira_y'][s])+k['tahta_y'][t])
def dikd(cx,cy,b,e,aci):
    c,s=math.cos(aci),math.sin(aci); return [(cx+x*c-y*s,cy+x*s+y*c) for x,y in((-b/2,-e/2),(b/2,-e/2),(b/2,e/2),(-b/2,e/2))]
def daire(cx,cy,r): return [(cx+r*math.cos(i*math.pi/12),cy+r*math.sin(i*math.pi/12)) for i in range(24)]
def govde(V,p):
    """(çokgen, çıplak bacak parçaları)"""
    mm=2.54; o=V['olculer_mm']; b=p['bacak']; t=p['tip']; q=[xy(V,a) for a in b.values()]
    if t in('direnc','diyot','seramik','film'):
        (x1,y1),(x2,y2)=q; L=math.hypot(x2-x1,y2-y1); a=math.atan2(y2-y1,x2-x1)
        boy,en=(p.get('boy',o[t][0])/mm,p.get('cap',p.get('en',o[t][1]))/mm); g=dikd((x1+x2)/2,(y1+y2)/2,boy,en,a)
        k=max(0,(L-boy)/2); ux,uy=math.cos(a),math.sin(a)
        return g,[((x1,y1),(x1+ux*k,y1+uy*k)),((x2,y2),(x2-ux*k,y2-uy*k))]
    cx=sum(x for x,_ in q)/len(q); cy=sum(y for _,y in q)/len(q)
    if t=='elektrolitik': return daire(cx,cy,p['cap']/2/mm),[(z,z) for z in q]
    if t=='led': return daire(cx,cy,2.5/mm),[(z,z) for z in q]
    if t=='to92': return daire(cx,cy,2.4/mm),[(z,z) for z in q]
    if t=='trimpot': return dikd(cx,cy,o[t][0]/mm,o[t][1]/mm,0),[(z,z) for z in q]
    if t=='dip8': return dikd(cx,cy,o[t][0]/mm,o[t][1]/mm,0),[(z,z) for z in q]
    if t=='dcdc':
        x1,y1=xy(V,b['1']); return dikd(x1+7.615/mm,y1-2.3625/mm,19.65/mm,7.575/mm,0),[(z,z) for z in q]
    return None,[(z,z) for z in q]
def nokta_dogru(p,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1]; L=dx*dx+dy*dy
    t=0 if L==0 else max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/L)); return math.hypot(p[0]-a[0]-t*dx,p[1]-a[1]-t*dy)
def yon(a,b,c): return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
def dogru_dogru(s,t):
    a,b=s;c,d=t
    if a!=b and c!=d and yon(a,b,c)*yon(a,b,d)<0 and yon(c,d,a)*yon(c,d,b)<0: return 0
    return min(nokta_dogru(a,c,d),nokta_dogru(b,c,d),nokta_dogru(c,a,b),nokta_dogru(d,a,b))
def icinde(p,g): 
    s=[yon(g[i],g[(i+1)%len(g)],p) for i in range(len(g))]; return all(x>1e-9 for x in s) or all(x<-1e-9 for x in s)
def kenar(g): return [(g[i],g[(i+1)%len(g)]) for i in range(len(g))]
def cok_dogru(g,s): return 0 if icinde(s[0],g) or icinde(s[1],g) else min(dogru_dogru(k,s) for k in kenar(g))
def cok_cok(g,h): return 0 if icinde(g[0],h) or icinde(h[0],g) else min(dogru_dogru(a,b) for a in kenar(g) for b in kenar(h))

def denetle(V,deger,net,ayrintili=True):
    H=[];U=[];N=[]     # hata, uyarı, bilgi
    K=V['koordinat'];parca={p['ref']:p for p in V['parcalar']}
    dog,ol,s=zaman(V); H+=s
    if any('olmayan' in x for x in s): return H,U,N,None
    son=len(V['adimlar'])
    birlikte=lambda a,b: max(dog[a],dog[b])<min(ol.get(a,son),ol.get(b,son))
    # 1 delik geçerliliği ve doluluk
    delik=defaultdict(list)
    for p in V['parcalar']:
        for no,a in p['bacak'].items():
            try: t,tur,sr,c=coz(a)
            except ValueError as e: H.append(str(e)); return H,U,N,None
            if tur=='ray' and c not in K['ray_sutunlari']: H.append(f'{p["ref"]}.{no}: {a} hizasında ray deliği yok')
            if not 1<=c<=63: H.append(f'{p["ref"]}.{no}: {a} tahtanın dışında')
            delik[a].append((p['ref'],no))
    for a,l in delik.items():
        for (r1,n1),(r2,n2) in itertools.combinations(l,2):
            if r1==r2 or birlikte(r1,r2): H.append(f'Aynı delikte iki bacak: {a} → {r1}.{n1} ve {r2}.{n2}')
    # 2 bağlantı listesi karşılaştırması (son durum)
    kg=kicad_gruplari(net,V['pcb_ye_ozel'])
    sonp=[p for p in V['parcalar'] if p['ref'] not in ol]
    bg,uf=bb_gruplari(sonp)
    fark=[]
    for g in kg:
        if g not in bg:
            pc=[sorted(x&g) for x in bg if x&g]; ek=sorted(set().union(*[x for x in bg if x&g] or [set()])-g)
            fark.append(f"{'+'.join(kg[g])}: parçalar {pc}"+(f' fazladan {ek}' if ek else ''))
    for g in bg:
        if g not in kg and not any(g&k for k in kg): fark.append('KiCad’de olmayan bacaklar: '+str(sorted(g)))
    adi={pin:n for g,n in kg.items() for pin in g}
    # tel hat adı (renk) doğru mu, boşta tel var mı
    kisalt=lambda ns:{'/+12V':'+12V','/-12V':'-12V','/GND':'GND'}.get(next((n for n in ns if n in('/+12V','/-12V','/GND')),''),ns[0].lstrip('/'))
    kok2ad={}
    for p in sonp:
        if p['tip']!='tel':
            for no,a in p['bacak'].items():
                if f"{p['ref']}.{no}" in adi: kok2ad[uf.f(dugum(a))]=kisalt(adi[f"{p['ref']}.{no}"])
    for p in sonp:
        if p['tip']=='tel':
            g=kok2ad.get(uf.f(dugum(p['bacak']['1'])))
            if g!=p['hat']: H.append(f"{p['ref']} teli {p['hat']} diye yazılmış, gerçekte {g}")
    for t_s,ad in V['raylar'].items():
        for y in('sol','sag'):
            g=kok2ad.get(uf.f((t_s[0],t_s[2:],y)))
            if g!=ad: H.append(f'Ray {t_s} {y} yarısı {ad} olmalı, {g} çıktı')
    # her şeritte en az iki uç olmalı (NC hariç)
    say=defaultdict(list)
    for p in sonp:
        for no,a in p['bacak'].items(): say[dugum(a)].append((p['ref'],no))
    for d,l in say.items():
        if len(l)<2 and l[0] not in(('U1','5'),('U1','6')): H.append(f'Şeritte tek uç var, boşta kalmış: {d} {l}')
    # 3 aşama sonlarında kısa devre
    for i,a in enumerate(V['adimlar']):
        if a['tur'] in('test','ara_olcum'):
            var=[p for p in V['parcalar'] if dog[p['ref']]<i<ol.get(p['ref'],son)]
            g,uf_an=bb_gruplari(var); kisa=[]
            # o anda takılı bacaklar arasında açık devre: aynı KiCad hattındaki bacaklar tek grupta olmalı
            anda={f"{p['ref']}.{no}" for p in var if p['tip']!='tel' for no in p['bacak']}
            for k,ad in kg.items():
                par=[sorted(x&k) for x in g if x&k&anda]
                if len(par)>1: H.append(f"{a['ref']} anında {'+'.join(ad)} hattı kopuk: {par}")
            kok_an={}
            for p in var:
                if p['tip']!='tel':
                    for no,x in p['bacak'].items():
                        if f"{p['ref']}.{no}" in adi: kok_an[uf_an.f(dugum(x))]=kisalt(adi[f"{p['ref']}.{no}"])
            if a['tur']=='test':   # iki tahtanın bütün besleme hatları, iki yarısıyla, o anda beslenmeli
                for t_s,ad in V['raylar'].items():
                    for y in('sol','sag'):
                        if kok_an.get(uf_an.f((t_s[0],t_s[2:],y)))!=ad: H.append(f"{a['ref']} anında ray {t_s} {y} yarısı {ad} hattına bağlı değil")
            for r,(an,hatlar) in GECICI.items():
                takili=any(p['ref']==r for p in var)
                if takili!=(a['ref'] in an): H.append(f"{a['ref']} anında {r} {'takılı olmamalı' if takili else 'eksik'}")
                elif takili:
                    uc=[kok2ad.get(uf.f(dugum(x))) if parca[r]['tip']=='tel' else kok_an.get(uf_an.f(dugum(x))) for x in parca[r]['bacak'].values()]
                    if set(uc)!=(hatlar or {kisalt(adi['J4.1']),kisalt(adi['J4.2'])}) or len(set(uc))!=2: H.append(f"{r} yanlış hatlarda: {uc}")
            for x in g:
                ns={kisalt(adi[pin]) for pin in x if pin in adi}
                if len(ns)>1: kisa.append(sorted(ns))
            bek=[['S47','SUM']] if any(p['ref']=='KG1' for p in var) else []
            if sorted(kisa)!=bek: H.append(f"{a['ref']} anında farklı hatlar birleşik: {kisa}")
            else: N.append(f"{a['ref']}: {len(var)} parça/tel takılı, istenmeyen birleşme veya kopuk hat yok"+(' (SUM–S47 geçici köprü KG1 ile bilerek birleşik)' if bek else ''))
            if IC and a['ref'] in IC['olcumler']:
                dolu={x:p for p in var for x in p['bacak'].values()}; bek_hat=dict(OLCUM_HAT)
                for o in IC['olcumler'][a['ref']]['olc']:
                    for renk in('kirmizi','siyah'):
                        x=o[renk]; oc=dolu.get(x)
                        if oc and oc['tip'] not in('olcum','baglanti'): H.append(f"{a['ref']} ölçüm deliği dolu: {x} ({oc['ref']})")
                        g=kok_an.get(uf_an.f(dugum(x))); b='GND' if renk=='siyah' else next((h for k,h in bek_hat.items() if k in o['ne']),None)
                        if not b or g!=b: H.append(f"{a['ref']} ölçüm noktası {x}: hat {g}, beklenen {b} ({o['ne']})")
    # 4 değerler
    BF=V.get('bilerek_farkli',{})
    for r,ac in BF.items(): N.append(f'Bilerek farklı: {r} KiCad’de {deger[r]} → {ac}')
    norm=lambda v:v.lower().replace(' ','').replace('ω','').replace('µ','u').replace('f','')
    def ke(ref):
        v=deger[ref]
        m=re.match(r'^(\d+)([kunR])(\d*)$',v)
        return f"{m[1]}{','+m[3] if m[3] else ''}{m[2]}" if m else v.lower()
    for p in sonp:
        r=p['ref']
        if r in BF: continue
        if p['tip'] in('direnc','elektrolitik','seramik','film','trimpot') and r in deger and not norm(p['deger']).startswith(ke(r).lower()): H.append(f"{r} değeri farklı: KiCad {deger[r]}, yerleşim {p['deger']}")
        if p['tip'] in('dip8','to92','diyot','diyot_kalin','dcdc') and deger[r].upper() not in p['deger'].upper(): H.append(f"{r} tipi farklı: {deger[r]} / {p['deger']}")
    # 5 bacak dizilimi ve açıklık
    for p in V['parcalar']:
        b=p['bacak'];q={n:xy(V,a) for n,a in b.items()};t=p['tip'];r=p['ref']
        if t=='dip8':
            x,y=q['1']
            if any(q[str(i+1)]!=(x+i,y) for i in range(4)) or any(q[str(8-i)]!=(x+i,y+3) for i in range(4)) or coz(b['1'])[2]!='E': H.append(r+' DIP-8 bacak düzeni bozuk')
        if t in('to92','trimpot') and [q[k] for k in '123']!=[(q['1'][0]+i,q['1'][1]) for i in range(3)]: H.append(r+' bacak sırası bozuk')
        if t=='dcdc' and [q[k][0]-q['1'][0] for k in('1','2','4','5','6')]!=[0,1,3,4,5]: H.append(r+' bacak sırası bozuk')
        if t in('direnc','diyot','seramik','film','elektrolitik','led'):
            L=math.dist(*q.values())
            a,z={'direnc':(4,12),'diyot':(3,6),'seramik':(2,3.7),'film':(1.9,2.2),'elektrolitik':(1,1),'led':(1,1)}[t]
            if t=='direnc' and p.get('boy',0)>8: a=5
            if not a-1e-9<=L<=z+1e-9: H.append(f'{r} bacak açıklığı {L*2.54:.1f} mm uygun değil')
        if t=='tel' and math.dist(*q.values())<1: H.append(r+' tel iki ucu aynı yerde')
    # 100 nF'lar entegrenin besleme bacağıyla aynı şeritte mi
    for c,(u,no) in dict(C3=('U1','8'),C4=('U1','4'),C5=('U2','8'),C6=('U2','4'),C7=('U3','8'),C8=('U3','4')).items():
        if dugum(parca[u]['bacak'][no]) not in [dugum(a) for a in parca[c]['bacak'].values()]: H.append(f'{c}, {u}.{no} şeridinde değil')
    # 6 geometri
    G={r:govde(V,p) for r,p in parca.items()}
    hat=lambda r,no: adi.get(f'{r}.{no}') or ([parca[r]['hat']] if 'hat' in parca[r] else r)
    enaz=9;gecis=0
    R=list(parca)
    def yolu(p):
        z=[xy(V,p['bacak']['1'])]+[tuple(k) for k in p.get('yol',[])]+[xy(V,p['bacak']['2'])]; return list(zip(z,z[1:]))
    for a,b in itertools.combinations(R,2):
        if not birlikte(a,b): continue
        pa,pb=parca[a],parca[b];(ga,la),(gb,lb)=G[a],G[b]
        if ga and gb and cok_cok(ga,gb)<0.02: H.append(f'Gövdeler çakışıyor: {a} ve {b}')
        for (g,x,y) in((ga,a,b),(gb,b,a)):
            if not g: continue
            for no,ad_ in parca[y]['bacak'].items():
                if icinde(xy(V,ad_),g): H.append(f'{x} gövdesi {y}.{no} ({ad_}) deliğini kapatıyor')
            if parca[y]['tip'] not in('tel',) and G[y][0]:
                for i,l in enumerate(G[y][1]):
                    if cok_dogru(g,l)<0.02 and not icinde(l[0],g): H.append(f'{y} çıplak bacağı {x} gövdesine giriyor'+(' (entegre altı)' if parca[x]['tip'] in('dip8','dcdc') else ''))
            if parca[y]['tip']=='tel':
                for l in yolu(parca[y]):
                    if cok_dogru(g,l)<0.02:
                        (H if parca[x]['tip'] in('dip8','dcdc','trimpot','elektrolitik') else U).append(f'{y} teli {x} gövdesinin üstünden geçiyor')
        # çıplak bacak - çıplak bacak / delik ağzı
        if pa['tip']!='tel' or pb['tip']!='tel':
            for (na,l1),(nb,l2) in itertools.product(zip(pa['bacak'],la),zip(pb['bacak'],lb)):
                d=dogru_dogru(l1,l2)
                if hat(a,na)!=hat(b,nb):
                    enaz=min(enaz,d)
                    if d*2.54<1.2: H.append(f'Çıplak bacaklar çok yakın ({d*2.54:.2f} mm): {a}.{na} ve {b}.{nb}')
        if pa['tip']==pb['tip']=='tel': gecis+=any(dogru_dogru(x,y)==0 for x in yolu(pa) for y in yolu(pb))
    N.append(f'Farklı hatlardaki çıplak bacaklar arasında en az {enaz*2.54:.2f} mm (üstten izdüşüm, tel uçları dahil)')
    N.append(f'Yalıtımlı tellerin üst üste geçtiği yer: {gecis}')
    # 7 panel tablosu
    if os.path.exists(PANEL):
        for r in list(csv.reader(open(PANEL,encoding='utf-8-sig'),delimiter=';'))[1:]:
            for uc in r[1:3]:
                m=re.match(r'^(J\w*?)\.(\d)\s+·\s+(.*)$',uc)
                if not m: continue
                if m[1] not in parca or m[2] not in parca[m[1]]['bacak']: H.append(f'Panel ucu yerleşimde yok: {uc}'); continue
                d=kisalt(adi[f'{m[1]}.{m[2]}']); b={'0 V':'GND','+12 V':'+12V_IN','470 nF':'S470','47 nF':'S47','4,7 nF':'S4'}.get(m[3].strip(),m[3].strip())
                if d!=b: H.append(f'Panel ucu {uc}: hat {d}, beklenen {b}')
    return H,U,N,fark

def boz_listesi(V):
    random.seed(7); l=[]
    for p in V['parcalar']:
        if p.get('gecici'):
            l+=[('eksik',p['ref'],None,0),('kaydır',p['ref'],'1',1),('kaydır',p['ref'],'2',1)]; continue
        l.append(('kaydır',p['ref'],random.choice(list(p['bacak'])),random.choice([-1,1])))
        if p['tip'] in('diyot','elektrolitik','led','diyot_kalin'): l.append(('ters',p['ref'],None,0))
        if p['tip']=='tel': l.append(('eksik',p['ref'],None,0))
    # tel, kendi aşamasının testinden sonraya kalırsa
    dog,_,_=zaman(V); test=[i for i,a in enumerate(V['adimlar']) if a['tur']=='test']
    for p in V['parcalar']:
        if p['tip']=='tel' and dog[p['ref']]<test[-1]: l.append(('geç',p['ref'],next(i for i in test if i>dog[p['ref']]),0))
    return l
def boz_dene(is_,V,deger,net):
    ne,ref,k,yon_=is_; W=copy.deepcopy(V); p=next(x for x in W['parcalar'] if x['ref']==ref); b=p['bacak']
    if ne=='kaydır':
        t,tur,s_,c=coz(b[k]); b[k]=f"{t}-{s_}{c+yon_}" if tur=='sira' else f"{t}-{ {'Ü+':'Ü-','Ü-':'Ü+','A+':'A-','A-':'A+'}[s_]}{c}"
    elif ne=='geç':
        A=W['adimlar']; i=next(i for i,a in enumerate(A) if a['ref']==ref and a['tur']!='kaldir'); A.insert(k,A.pop(i))
    elif ne=='ters': b['1'],b['2']=b['2'],b['1']
    else:
        for l in('parcalar','adimlar'): W[l]=[x for x in W[l] if x['ref']!=ref]
    h,_,_,f=denetle(W,deger,net)
    return bool(f) if ne=='ters' else bool(h or f)

def main():
    V=json.load(open(os.path.join(BU,'yerlesim.json'),encoding='utf8')); deger,net=netlist_kicad()
    H,U,N,fark=denetle(V,deger,net)
    kg=kicad_gruplari(net,V['pcb_ye_ozel'])
    print(f'KiCad: {len(net)} ağ, köprüler takılıyken {len(kg)} hat, {sum(map(len,kg))} bacak')
    print(f'Yerleşim: {len(V["parcalar"])} parça/tel, {len(V["adimlar"])} adım')
    print('BAĞLANTI FARKI:',len(fark) if fark is not None else 'hesaplanamadı'); [print('  -',x) for x in fark or []]
    print('HATA:',len(H)); [print('  -',x) for x in dict.fromkeys(H)]
    print('UYARI:',len(U)); [print('  -',x) for x in dict.fromkeys(U)]
    [print('BİLGİ:',x) for x in N]
    kod=0 if not H and fark==[] else 1
    if '--oztest' in sys.argv:
        isler=boz_listesi(V)
        with ProcessPoolExecutor(max_workers=max(1,min(6,(os.cpu_count() or 2)-2))) as h:
            sonuc=list(h.map(boz_dene,isler,itertools.repeat(V),itertools.repeat(deger),itertools.repeat(net),chunksize=8))
        kacan=[x for x,y in zip(isler,sonuc) if not y]
        print(f'ÖZ TEST: {len(isler)} bilerek yapılan bozmanın {len(isler)-len(kacan)} tanesi yakalandı'); [print('  kaçan:',x) for x in kacan]
        if kacan: kod=1
    sys.exit(kod)
if __name__=='__main__': main()
