# Spanish word error rate. python3 -I score_es.py          -> scores outputs/<tool>/<clip>.txt against keys/<clip>.txt
#                          python3 -I score_es.py --test   -> self-test of the rules
# Rules (fixed 2026-12-26, before any tool was run on these clips; rules 1-8 are the ones of the first Spanish round). Applied the same way to the answer key and to every tool:
#  1 lower case, no punctuation; accents are kept (que and qué are different words)
#  2 digits, % and years are written out as Spanish words
#  3 pure hesitation sounds are removed (eh, em, ehm, mm, mhm, hm, ah, uh, um); real words such as "este", "bueno", "o sea" stay
#  4 a word or a 2-3 word phrase said twice in a row counts once; cut-off words written with a dash ("inves-") are removed
#  6 spellings that are both correct count as the same: cardíaco/cardiaco, período/periodo, etc./etcétera, sólo/solo
#  7 spoken spellings used by the radio transcripts count as the normal word: entons, entoces = entonces; pus = pues; búm = boom
#  8 the radio transcripts write the hesitation "eh" as "e": "e" is removed unless the next word starts with i/hi (where it means "and")
#  9 (new for this round) spoken forms that the corpus itself pairs with a standard word count as that word: pa=para, ps/po/pu=pues, tonces=entonces, ora=ahora,
#    complicao=complicado, car=claro, vea=verdad; "uhm" is a hesitation sound; súper=super, chakra=chacra, nomás=no más; clock times are written out (7:30 = siete y media, 7:15 = siete y cuarto)
#  5 SRT numbers/timecodes, speaker labels in [brackets] and <tags> are removed
import re,sys,glob,os,unicodedata,json
U='cero uno dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce quince dieciséis diecisiete dieciocho diecinueve veinte veintiuno veintidós veintitrés veinticuatro veinticinco veintiséis veintisiete veintiocho veintinueve'.split()
T={3:'treinta',4:'cuarenta',5:'cincuenta',6:'sesenta',7:'setenta',8:'ochenta',9:'noventa'}
C={1:'ciento',2:'doscientos',3:'trescientos',4:'cuatrocientos',5:'quinientos',6:'seiscientos',7:'setecientos',8:'ochocientos',9:'novecientos'}
def num(n):
    if n<30: return U[n]
    if n<100: return T[n//10]+(' y '+U[n%10] if n%10 else '')
    if n==100: return 'cien'
    if n<1000: return C[n//100]+(' '+num(n%100) if n%100 else '')
    if n<10**6:
        k=n//1000; h='mil' if k==1 else re.sub('uno$','ún' if k%100==21 else 'un',num(k))+' mil'
        return h+(' '+num(n%1000) if n%1000 else '')
    m=n//10**6; return ('un millón' if m==1 else re.sub('uno$','un',num(m))+' millones')+(' '+num(n%10**6) if n%10**6 else '')
SAME={'cardíaco':'cardiaco','cardíaca':'cardiaca','cardíacos':'cardiacos','cardíacas':'cardiacas','período':'periodo','períodos':'periodos','etc':'etcétera','sólo':'solo','entons':'entonces','entoces':'entonces','pus':'pues','búm':'boom','pa':'para','ps':'pues','po':'pues','pu':'pues','tonces':'entonces','ora':'ahora','complicao':'complicado','car':'claro','vea':'verdad','súper':'super','chakra':'chacra','chakras':'chacras'}
FILL={'eh','em','ehm','mm','mmm','mhm','hm','hmm','ah','uh','um','uhm'}
def norm(t):
    t=unicodedata.normalize('NFC',t)
    t=re.sub(r'(?m)^\d+\s*$',' ',t); t=re.sub(r'\d\d:\d\d:\d\d[,.]\d+\s*-->\s*\d\d:\d\d:\d\d[,.]\d+[^\n]*',' ',t)
    t=re.sub(r'\[[^\]]*\]|<[^>]*>',' ',t).lower()
    t=re.sub(r"\b[^\W\d_]+-+(?=[\s,.;…]|$)",' ',t)
    t=re.sub(r'\b(\d{1,2}):(\d\d)\b(?!:)',lambda m:f" {num(int(m[1]))} "+{0:'',15:'y cuarto',30:'y media'}.get(int(m[2]),num(int(m[2])) if int(m[2]) else '')+' ',t)
    t=re.sub(r'(?<=\d)[.,\u00a0\u202f ](?=\d{3}(?!\d))','',t)
    t=re.sub(r'(\d+)[.,](\d+)',lambda m:f' {num(int(m[1]))} coma {num(int(m[2]))} ',t)
    t=re.sub(r'\d+',lambda m:' '+num(int(m[0]))+' ',t); t=t.replace('%',' por ciento ')
    w=''.join(c if unicodedata.category(c)[0] in 'LM' else ' ' for c in t).split()
    w=' '.join(w).replace('nomás','no más').split()
    w=[SAME.get(x,x) for x in w if x not in FILL]
    w=[x for i,x in enumerate(w) if x!='e' or re.match('h?i',w[i+1] if i+1<len(w) else '')]
    for k in (3,2,1):                       # repeated phrase -> once
        i=0;o=[]
        while i<len(w):
            if len(o)>=k and i+k<=len(w) and o[-k:]==w[i:i+k]: i+=k; continue
            o.append(w[i]); i+=1
        w=o
    return w
def align(r,h):
    n,m=len(r),len(h);D=[list(range(m+1))]+[[i]+[0]*m for i in range(1,n+1)]
    for i in range(1,n+1):
        for j in range(1,m+1): D[i][j]=min(D[i-1][j-1]+(r[i-1]!=h[j-1]),D[i-1][j]+1,D[i][j-1]+1)
    i,j,o=n,m,[]
    while i or j:
        if i and j and D[i][j]==D[i-1][j-1]+(r[i-1]!=h[j-1]):
            if r[i-1]!=h[j-1]: o.append((i-1,r[i-1],h[j-1]))
            i-=1;j-=1
        elif i and D[i][j]==D[i-1][j]+1: o.append((i-1,r[i-1],''));i-=1
        else: o.append((i,'',h[j-1]));j-=1
    return D[n][m],o[::-1]
def either(r,h,spots):
    # second score: at a disputed spot the published wording or the heard wording may match, whichever is closer
    best,_=align(r,h)
    for a,*heard in spots:
        a=a.split(); i=next((i for i in range(len(r)) if r[i:i+len(a)]==a),None)
        assert i is not None,('disputed spot not in key',a)
        base=r
        for b in heard:
            r2=base[:i]+b.split()+base[i+len(a):]; n,_=align(r2,h)
            if n<best: best,r=n,r2
    return best
def test():
    j=lambda s:' '.join(norm(s))
    assert j('El 70% de 1.500 galaxias, en 1969.')=='el setenta por ciento de mil quinientos galaxias en mil novecientos sesenta y nueve'
    assert j('Eh, es que es que la la NASA… inves- investiga')=='es que la nasa investiga'
    assert j('1\n00:00:01,000 --> 00:00:02,500\nHola, ¿qué tal?')=='hola qué tal'
    assert j('más de 21.000 y 3,5 millones')=='más de veintiún mil y tres coma cinco millones'
    assert norm('que')!=norm('qué') and j('tan, tan, tan precisa')=='tan precisa'
    assert j('[Speaker 1] 2.000.000 <i>años</i>')=='dos millones años'
    assert align('a b c'.split(),'a x c d'.split())[0]==2
    k='creo que la hemos visto'.split(); s=[('que la hemos','que lo hemos')]
    assert either(k,'creo que lo hemos visto'.split(),s)==0 and either(k,'creo que la hemos visto'.split(),s)==0 and either(k,'creo que le hemos visto'.split(),s)==1
    assert norm('Tejido cardíaco, etc.')==norm('tejido cardiaco etcétera')
    assert j('entons e fuimos padre e hijo, pus sí')=='entonces fuimos padre e hijo pues sí'
    assert either('muchas ves en'.split(),'muchas veces en'.split(),[('muchas ves en','muchas veces hay en','muchas veces en')])==0
    assert j('a las 7:30, po, pa eso')=='a las siete y media pues para eso' and j('00:00:07,000 --> 00:00:08,000')==''
    print('self-test ok')
if __name__=='__main__':
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    if '--test' in sys.argv: test(); sys.exit()
    keys=sorted(glob.glob('keys/*.txt')); S=json.load(open('disputed.json')); K={os.path.basename(k)[:-4]:norm(open(k).read()) for k in keys}; res={}
    for d in sorted(glob.glob('outputs/*/')):
        t=d.split('/')[1]; e=w=e2=0; row=[]
        for c,r in K.items():
            p=f'{d}{c}.txt'
            if not os.path.exists(p): row.append('   -  '); continue
            h=norm(open(p).read()); n,_=align(r,h); e+=n; e2+=either(r,h,S.get(c,[])); w+=len(r); row.append(f'{n/len(r)*100:5.1f}%')
        print(t.ljust(20),*row,f'  total {e}/{w} = {e/max(1,w)*100:.1f}% | disputed spots either way {e2}/{w} = {e2/max(1,w)*100:.1f}%')
