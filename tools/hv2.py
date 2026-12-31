import csv,re,ast,json,itertools,collections,unicodedata
N=lambda s:unicodedata.normalize('NFC',s).lower().strip()
# unify tone placement (hoà/hòa, thuỷ/thủy)
def T(s):
    s=N(s)
    for a,b in(('oà','òa'),('oá','óa'),('oả','ỏa'),('oã','õa'),('oạ','ọa'),('uỳ','ùy'),('uý','úy'),('uỷ','ủy'),('uỹ','ũy'),('uỵ','ụy'),('oè','òe'),('oé','óe'),('oẻ','ỏe'),('oẽ','õe'),('oẹ','ọe')):
        s=re.sub(a+r'(?![a-zà-ỹ])',b,s)
    return re.sub(r'qùy','quỳ',s).replace('qúy','quý').replace('qủy','quỷ').replace('qũy','quỹ').replace('qụy','quỵ')
HV={}
for r in csv.DictReader(open('/tmp/h2/hv1.csv',encoding='utf8')):
    HV[(r['char'],r['pinyin'])]=[T(x) for x in ast.literal_eval(r['hanviet'])]
VN={T(l) for l in open('/tmp/h2/r_vietnamese-wordlist/Viet39K.txt',encoding='utf8')}
V1={T(l) for l in open('/tmp/h2/r_vietnamese-wordlist/Viet11K.txt',encoding='utf8')};V2={T(l) for l in open('/tmp/h2/r_vietnamese-wordlist/Viet22K.txt',encoding='utf8')}
R={r['Hanzi']:r for r in csv.DictReader(open('/tmp/h/hskchars.csv',encoding='utf8'))}
J={w['s']:w for w in json.load(open('/tmp/h/hsk.json',encoding='utf8'))}
chars=collections.defaultdict(lambda:collections.Counter());words=collections.defaultdict(list);seen=set()
for l in open('/tmp/h/cvdict.u8',encoding='utf8'):
    m=re.match(r'(\S+) (\S+) \[(.*?)\] /(.*)/',l)
    if not m:continue
    tr,si,py,de=m.groups();ps=py.lower().replace('u:','v').split()
    if len(tr)!=len(ps):continue
    opts=[]
    for c,p in zip(tr,ps):
        o=HV.get((c,p)) or HV.get((c,'*')) or HV.get((c,p.replace('v','ü')))
        if not o and p.endswith('5'):
            o=[x for (cc,pp),v in ((k,HV[k]) for k in ((c,p[:-1]+str(i)) for i in range(1,5)) if k in HV) for x in v]
        opts.append(o or [])
    if len(tr)==1:
        for x in opts[0]:chars[si][x]+=1
    if 2<=len(tr)<=4 and all(opts):
        for combo in itertools.product(*opts):
            w=' '.join(combo)
            if w in VN and (si,w) not in seen:
                seen.add((si,w))
                for c in set(si):words[c].append((w not in V1,w not in V2,si not in J,si,w,de[:45]))
H=list(R);print('cards words',len(seen),'char reading',sum(c in chars for c in H),'missing',''.join(c for c in H if c not in chars)[:150])
k=[len({w for _,_,_,_,w,_ in words[c]}) for c in H];print('>=1',sum(x>=1 for x in k),'>=3',sum(x>=3 for x in k))
h=[c for c in H if not R[c]['Level'][0] in '1234'];kk=[len({w for _,_,_,_,w,_ in words[c]}) for c in h];print('hsk5+',len(h),sum(x>=1 for x in kk),sum(x>=3 for x in kk))
for c in '海魅慑渝辨瞩谜尴赢融困博':
    print(c,dict(chars[c]),[(s,w,d) for _,_,_,s,w,d in sorted(words[c])[:9]],len(words[c]))
import random;random.seed(4)
for s,w in random.sample(sorted(seen),45):print(s,w,end=' | ')
print()
for s in('困难','丈夫','博士','办公','亲戚','东西','经理','表情','大家','方便','紧张','到底','暗示','海洋','海分','海安'):print(s,[w for a,w in seen if a==s],[d for _,_,_,a,_,d in words[s[0]] if a==s][:1])
print([w for w in sorted(VN) if w.startswith('hải ')])

homo=collections.defaultdict(set)
for a,w in seen:homo[w].add(a)
print('homophone words',sum(len(v)>1 for v in homo.values()),len(homo),[(w,v) for w,v in homo.items() if len(v)>1][:12])
print('11K>=1',sum(any(not x[0] for x in words[c]) for c in H),'hsk5+',sum(any(not x[0] for x in words[c]) for c in h))
print('multi reading',sum(len(chars[c])>1 for c in H))
print('@@@')
def lv(c):
    x=R[c]['Level'];return 7 if '7' in x else int(x)
M={}
for l in open('/tmp/h/mmh.txt',encoding='utf8'):
    r=json.loads(l);M[r['character']]=r
n=[c for c in H if (M[c].get('etymology')or{}).get('type')!='pictophonetic']
print('nonpp',len(n),collections.Counter(lv(c) for c in n))
ff=sorted({(s,w) for s,w in seen if s in J and w in V2 and len(s)>1})
print('hskpairs',len(ff));print(' '.join(s+'='+w.replace(' ','_') for s,w in ff))
