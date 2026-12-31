import json,csv,re,ast,math,itertools,collections,unicodedata,os
exec(open('/tmp/w/hv2.py',encoding='utf8').read().split("H=list(R);")[0])   # HV,VN,V1,V2,R,J,chars,words,seen
SRC='/tmp/w/src/';OUT='/tmp/w/out/';os.makedirs(OUT,exist_ok=True)
M={}
for l in open('/tmp/h/mmh.txt',encoding='utf8'):
    r=json.loads(l);M[r['character']]=r
IDS={}
for l in open('/tmp/h/ids.txt',encoding='utf8'):
    f=l.rstrip('\n').split('\t')
    if len(f)>2 and not l.startswith('#'):IDS[f[1]]=re.sub(r'\[.*?\]','',f[2])
H=list(R);S=set(H)
def lv(c):
    x=R[c]['Level'] if c in R else '8';return 8 if x=='8' else 7 if '7' in x else int(x)
F=collections.Counter();WF={}
for l in open('/tmp/h2/r_chinese-hanviet-cognates_x/inputs/blcu.txt',encoding='utf-8-sig'):
    f=l.rstrip().split('\t')
    if len(f)==2 and f[1].isdigit():
        n=int(f[1]);WF.setdefault(f[0],n)
        if f[0]!='第':
            for c in f[0]:F[c]+=n
X=[]
rank={c:i for i,(c,_) in enumerate(F.most_common())}
X=[c for c in sorted(rank,key=rank.get) if c not in S and c in M and rank[c]<7000]
G={}
for t in open(SRC+'comp.txt',encoding='utf8').read().replace('\n','|').split('|'):
    t=t.strip()
    if ' ' in t:
        a,b=t.split(' ',1);G.setdefault(a,b)
NOTE={l[0]:(l[2],l[4:].strip()) for l in open(SRC+'notes.txt',encoding='utf8') if l.strip()}
FALSE={}
for l in open(SRC+'false.txt',encoding='utf8'):
    a,b=l.strip().split('=');z,h=a.split(' ',1);FALSE[z]=(T(h),b)
KEEP={'事迹','赞赏','开张','开创','开垦','通告','附和','联合','忠实','海绵','迟缓','融合'}
DROP=set()
for a,b in re.findall(r'(\S+?)=([^=]*?)(?=\s+\S+=|\s*$)',open(SRC+'drop.txt',encoding='utf8').read()):
    b=b.strip()
    if b and not b.endswith('-') and a not in KEEP:DROP.add((a,T(b)))
def clean(d,n=3,m=70):
    d=re.sub(r'\[[^\]]*\]','',d);out=[]
    for s in d.split('/'):
        s=re.sub(r'^\((dạng|hình thức|hình vị)[^)]*\)\s*','',s.strip())
        if not s or s.startswith(('LT:','họ ','biến thể','phát âm','Phát âm','tiếng Trung Hoa Đài Loan','(Đài Loan) phát','viết tắt','dùng trong','cũng ','bộ Khang')) or s=='họ':continue
        s=re.sub(r'[\u3400-\u9fff]+\|([\u3400-\u9fff]+)',r'\1',s)
        out.append(s)
    r='; '.join(out[:n])
    return r if len(r)<=m else r[:m].rsplit(' ',1)[0]+'…'
TM='āáǎàa ēéěèe īíǐìi ōóǒòo ūúǔùu ǖǘǚǜü'.split()
def pyn(p):
    p=p.replace('u:','ü').replace('v','ü')
    m=re.match(r'([A-Za-zü]+)([1-5])$',p)
    if not m:return p
    s,t=m[1].lower(),int(m[2])
    v='a' if 'a' in s else 'e' if 'e' in s else 'o' if 'ou' in s else ([x for x in s if x in 'iouü'] or [''])[-1]
    if not v:return s
    return s.replace(v,TM['aeiouü'.index(v)][t-1],1) if s.count(v)==1 else s[:s.rindex(v)]+TM['aeiouü'.index(v)][t-1]+s[s.rindex(v)+1:]
# readings & words
ent=collections.defaultdict(list)
for l in open('/tmp/h/cvdict.u8',encoding='utf8'):
    m=re.match(r'(\S+) (\S+) \[(.*?)\] /(.*)/',l)
    if m:ent[m[2]].append((m[1],m[3],m[4]))
def hvword(tr,py):
    o=[]
    for c,p in zip(tr,py.lower().replace('u:','v').split()):
        a=HV.get((c,p)) or HV.get((c,'*'))
        if not a and p.endswith('5'):
            a=next((HV[(c,p[:-1]+str(i))] for i in range(1,5) if (c,p[:-1]+str(i)) in HV),None)
        o.append(a)
    return o
COG=set()
for r_ in csv.reader(open('/tmp/h2/r_chinese-hanviet-cognates_x/outputs/chinese-hanviet-cognates.tsv',encoding='utf8'),delimiter='\t'):
    if len(r_)>5:COG.add((r_[2],T(r_[5])))
ok=collections.defaultdict(list) # char -> cards
wordhv={}
for s,w in sorted(seen):
    if (s,w) in DROP or len(s)<2:continue
    d='/'.join(x[2] for x in ent[s]).lower()
    vf='T' if T(w) in T(d) else ''
    if s in FALSE:
        if FALSE[s][0]==w:wordhv[s]=(w,FALSE[s][1])
        continue
    if all(x[1][:1].isupper() for x in ent[s]) or s=='博古':continue
    if (s in J and w in V2) or vf or (s,w) in COG:
        old=wordhv.get(s)
        if not old or (vf and not old[2:] ):wordhv[s]=(w,'') if not vf else (w,'','v')
for s,(h,b) in FALSE.items():
    wordhv[s]=(h,b)
for s,v in wordhv.items():
    w=v[0];sc=(0 if w in V1 else 4 if w in V2 else 9)+(0 if s in J else 5)+max(0,(18-math.log2(WF.get(s,1)+1))/3)+(1.5 if v[1] else 0)
    for c in set(s):
        if c in S:ok[c].append((sc,s,w,v[1]))
def comps(c):
    d=M[c]['decomposition']
    if '？' in d and c in IDS and '&' not in IDS[c] and not re.search('[①-⑳]',IDS[c]) and IDS[c]!=c:d=IDS[c]
    return [x for x in d if not '\u2ff0'<=x<='\u2fff' and x not in '？?' and x!=c],d
P={c:comps(c) for c in H+X}
use=collections.Counter(p for c in H for p in set(P[c][0]))
def hvc(c):
    r=[]
    for (tr,p),v in hvidx.get(c,[]):r+=v
    return list(dict.fromkeys(r))
hvidx=collections.defaultdict(list)
for k,v in HV.items():hvidx[k[0]].append((k,v))
simp=collections.defaultdict(set)
for s,es in ent.items():
    if len(s)==1:
        for e in es:simp[s].add(e[0])
def hvany(c):
    # reading in order of most frequent pinyin entry
    r=[]
    for tr,py,_ in ent.get(c,[]):
        if len(tr)==1:
            o=hvword(tr,py)[0]
            if o:r+=o
    return list(dict.fromkeys(r)) or hvc(c)
def ease(c):return lv(c)+min(rank.get(c,4000),4000)/900
MINI=set('丿丶丨亅乚丷亠冂')
LOOK=[set(x) for x in '己已巳 未末 土士 日曰 千干于 人入八 天夫无元 大太犬 王玉主 戍戌戊成 兔免 鸟乌 拔拨 折拆析 侯候 辨辩辫瓣 徒徙 微徽 赢羸 籍藉 慢漫 竟竞 即既 农衣 今令 贝见 风凤 午牛 石右 撒撤 缀辍 崇祟 幻幼 刺剌 茶荼 束东 陪倍培赔 载栽裁截 哀衷衰 买卖 名各 暖缓 历厉 晴睛 往住 使便 找我 抢枪 狠狼 恨根跟 园圆 侍待 孤狐 弊蔽 博搏膊 陷馅 梁粱 燥躁噪澡操 遣遗 密蜜 概慨 幅副福辐 仪议 绵棉锦 拘构 捐损 歉谦嫌 暑署 谜迷 熬敖傲 竖坚 技枝 冶治 贷货 宣宜 蓝篮 塞赛寨 挤济 抱报 仓仑 抡抢 摄慑 瞩嘱 缉辑 渝输愉偷 拐另别 爪瓜 甲申由田 享亨 尖尘 晾谅 粒拉 脸险检验捡 导异 孟盂 盲肓 芒茫 肆肄 骄娇轿 逐遂 厘里 复夏 陈阵 荒慌 眼眠 师帅 仿访防纺 惯贯 催摧 墙嫱 碎醉 辈背 斤斥 杆秆 尽昼 延廷 沫沬 弦炫 眯咪 贪贫 拨泼 晒洒 栏拦 抄炒钞吵 胳络 赋贼 狡绞 妨纺 欧殴 隔融 赚嫌 裙群 侵浸 骗编偏遍 绩债渍 挽晚 喝渴 蒸燕 拆诉 沉沈 泪汨 券卷 肓育 矛予 棘枣 卧朴 臣巨 凭任 酒洒 昂仰 躲射 盐监 垦恳 魄魂 尝赏 掌常 薄簿 熟热 壁璧 幕墓慕暮 摸模膜 逮隶 辱唇 膏高 盆盒 袭装 裂烈 瘦搜 逛狂 哄洪 循盾 疆僵 渴竭揭 沿铅 峡狭侠 惋碗婉'.split()]
look=collections.defaultdict(set)
for g in LOOK:
    for c in g:look[c]|=(g-{c})&S
def nm(x):
    if x in G:return G[x]
    h=hvany(x)
    return ''
def phon(c):
    e=M[c].get('etymology')or{};t=e.get('type')
    if t=='pictophonetic' and e.get('phonetic') and e.get('semantic'):return e['semantic'],e['phonetic'],0
    h=(e.get('hint')or'').replace('\xa0','')
    m=re.search(r'(\S)\s*(?:also )?provides the pronunciation',h)
    if m and m[1] in P[c][0]:
        o=[x for x in P[c][0] if x!=m[1]]
        if len(o)==1:return o[0],m[1],1 if 'also' in h else 0
    if t=='pictophonetic' and e.get('phonetic'):return '',e['phonetic'],0
    return None
def pick(cand):
    good=[x for x in cand if not x[4]]
    if len(good)>=2:return [[d,r,k] for _,d,r,k,w in good[:8]]
    return [[d,r,k]+([1] if w else []) for _,d,r,k,w in (good+[x for x in cand if x[4]])[:5]]
def far(c,p):
    I=lambda s:re.match('(zh|ch|sh|[bpmfdtnlgkhjqxrzcsyw]?)(.*)',s).groups()
    A=[I(unicodedata.normalize('NFD',x).encode('ascii','ignore').decode()) for x in M[c]['pinyin']];B=[I(unicodedata.normalize('NFD',x).encode('ascii','ignore').decode()) for x in M.get(p,{}).get('pinyin',[])]
    return bool(B) and not any(a[1].lstrip('iu')==b[1].lstrip('iu') for a in A for b in B)
FIX={'邓':'họ Đặng','杭':'Hàng Châu (杭州)','浙':'tỉnh Chiết Giang (浙江)'}
lib={};st=collections.Counter()
PYF=collections.defaultdict(collections.Counter)
for s in J:
    if len(s)>1 and ent.get(s):
        pp_=ent[s][0][1].split()
        if len(pp_)==len(s):
            for a,b in zip(s,pp_):PYF[a][pyn(b)]+=WF.get(s,1)
for c in H+X:
    if not ent.get(c):continue
    es=[e for e in ent[c] if e[0]!=''] ; rd=[];mean=[]
    seenp={}
    for tr,py,d in es:
        if py[:1].isupper():continue
        k=pyn(py);cl=clean(d,3,60)
        if not cl:continue
        if k in seenp:
            continue
        h=hvword(tr,py)[0] or []
        seenp[k]=1;rd.append([k,'/'.join(h[:2]),cl])
    mm=[p for p in M[c]['pinyin']]
    rd.sort(key=lambda r:(-PYF[c][r[0]],0 if mm and r[0]==mm[0] else 1))
    if not rd:rd=[[mm[0] if mm else '','/'.join(hvany(c)[:2]),clean(ent[c][0][2]) if ent[c] else '']]
    ps=list(dict.fromkeys(x for x in P[c][0] if x not in MINI and ord(x)<65536 and x not in '〢乛乀𠄌'))
    ph=phon(c)
    if c in NOTE:et=[NOTE[c][0],NOTE[c][1]];st[('x' if c in X else '')+'note']+=1
    elif ph:et=['P',ph[0],ph[1],2 if far(c,ph[1]) else ph[2]];st[('x' if c in X else '')+'phon']+=1
    else:et=None;st[('x' if c in X else '')+'none']+=1
    pp=set(ps)
    cand=[]
    for d in H:
        if d==c:continue
        dp=set(x for x in P[d][0] if x not in MINI);sh=pp&dp
        if c in dp:sh=sh|{c}
        if d in pp:sh=sh|{d}
        lk=d in look[c]
        if not sh and not lk:continue
        if not (ease(d)<ease(c)-.05 or lk and ease(d)<ease(c)+1.5):continue
        r=min(sh,key=lambda p:use[p]) if sh else ''
        n=use[r] if r else 5
        phb=1 if ph and r==ph[1] else 0
        # low = better
        sc=math.log2(n+1)*1.0+ease(d)*.18-1.6*phb-(2.2 if lk else 0)-(1.0 if d in pp else 0)
        if n>45 and not lk:continue
        cand.append((round(sc,2),d,r if ord(r or 'a')<65536 else '',1 if lk else 0,0 if (lk or phb or n<=12 or d==r) else 1))
    cand.sort()
    for r_ in rd[:1]:
        if not r_[2]:
            ws=sorted((-WF.get(s,0),s) for s in J if c in s and len(s)==2)
            if ws:r_[2]='chỉ dùng trong '+ws[0][1]+' ('+clean(ent[ws[0][1]][0][2],2,50)+')'
    if not rd[0][2]:rd[0][2]=(['họ '+(hvany(c) or ['?'])[0].capitalize()] if any(re.search(r'(^|/)họ',e[2]) for e in ent[c]) else ['dùng trong tên riêng'])[0]
    if c in FIX:rd[0][2]=FIX[c]
    lib_c={'c':c,'l':lv(c),'f':rank.get(c,9999)+1,'r':rd[:4],'p':ps,'e':et,'s':pick(cand),'v':[],'w':round(math.log2(WF.get(c,0)+2),1)}
    vs=[];us=set()
    for sc,s,w,b in sorted(ok[c]):
        if w in us:continue
        us.add(w);vs.append([s,w,b])
        if len(vs)==4:break
    lib_c['v']=vs
    lib[c]=lib_c
# component info for display
allc=set(x for c in lib for x in lib[c]['p'])|{x for c in lib if lib[c]['e'] and lib[c]['e'][0]=='P' for x in lib[c]['e'][1:3] if x}
cp=[{'c':x,'n':G.get(x,''),'h':(hvany(x) or [''])[0]} for x in sorted(allc)]
json.dump(lib,open('/tmp/w/lib.json','w',encoding='utf8'),ensure_ascii=False)
def dump(rows,fn):
    open(OUT+fn,'w',encoding='utf8').write('[\n'+',\n'.join(json.dumps(r,ensure_ascii=False,separators=(',',':')) for r in rows)+'\n]\n');print(fn,len(rows),os.path.getsize(OUT+fn)//1024,'KB')
dump(lib.values(),'chars.json');dump(cp,'parts.json')
# words
rows=[]
for s,es in ent.items():
    if not 2<=len(s)<=6 or not re.fullmatch('[\u3400-\u9fff]+',s):continue
    f=WF.get(s,0)
    if s not in J and f<1500 and s not in wordhv:continue
    es2=[e for e in es if not e[1][:1].isupper()] or es
    tr,py,d=next((e for e in es2 if clean(e[2])),es2[0]);cl=clean(d,3,80)
    if not cl:continue
    w=wordhv.get(s);r=[s,' '.join(pyn(x) for x in py.split()),cl,round(math.log2(f+2),1)]
    if w:r+=[w[0]]+([w[1]] if w[1] else [])
    else:
        # âm ghép từng chữ, chỉ để tham khảo -> đánh dấu ~
        o=hvword(tr,py)
        if all(o):r.append('~'+' '.join(x[0] for x in o))
    rows.append(r)
dump(rows,'words.json')
print('far',''.join(c for c in H if lib[c]['e'] and lib[c]['e'][0]=='P' and lib[c]['e'][3]==2)[:400]);print('empty mean',[c for c in H if not lib[c]['r'][0][2]]);print('weak only',sum(bool(x['s']) and len(x['s'][0])>3 for x in lib.values()));print(st,'any sugg',sum(bool(x['s']) for x in lib.values() if x['l']<8),'hv',sum(bool(x['v']) for x in lib.values()),'hsk5+ hv',sum(bool(x['v']) for x in lib.values() if x['l']>=5),'none etym hsk5+',''.join(c for c in H if lib[c]['l']>=5 and not lib[c]['e']))
miss=collections.Counter(x for c in H for x in lib[c]['p'] if x not in G);print('unnamed comps',len(miss),miss.most_common(60))
wd={r[0]:r for r in rows}
def show(c):
    x=lib[c];print(c,x['l'],x['f'],x['r'],x['p'],x['e'],x['s'][:5],x['v'])
for c in '慑渝魅瞩辨缉徽赢海博融尴谜的发撤栽姜弊':show(c)
for w in ('批准','博士','海关','行人','不行','犹豫','辨别','魅力'):print(wd.get(w))

new=[(s,w) for s,w in COG if wordhv.get(s,('',))[0]==w and s not in J]
print('COG',len(COG),'added',len(new)," ".join(a+"="+b.replace(" ","_") for a,b in sorted(new)[260:]))
