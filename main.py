import json,os,re
M={'hap':'yay','sad':'hug','tir':'nap','anx':'calm','ang':'vent','exc':'hype','lon':'alone','bor':'game'}
W=lambda s:re.findall(r'[^\W_]+',s)
N=lambda s:[w for w in W(s)if w!='I'and w[0].isupper()]
for f in os.listdir('/input'):
 c=json.load(open('/input/'+f,encoding='utf-8'))
 n=c['name'];m=M[c['mood'][:3]];s=c['message'];h=c['history']
 U=[x[6:]for x in h if x[0]=='u']
 C=[x[11:]for x in h if x[0]=='c']
 v={w.lower()for w in W(s)if len(w)>2}
 R=[w for u in U if any(len(w)>2 and w.lower()in v for w in W(u))for w in N(u)]
 r=f"hey {n}, {m} - "+(' '.join(dict.fromkeys(R))+'.'if R else"i'm here.")
 if C and[w.lower()for w in W(r)]==[w.lower()for w in W(C[-1])]:r+=' again'
 open('/output/'+f[:-3]+'.out','w').write(json.dumps({'reply':r,'remember':[f'mentioned {w}'for w in dict.fromkeys(N(s))][:10]}))
