import json,glob,os,re
M={'happy':['yay','glad'],'sad':['hug','sorry'],'tired':['nap','rest'],'anxious':['calm','safe'],'angry':['vent','rant'],'excited':['hype','eager'],'lonely':['alone','visit'],'bored':['game','quest']}
W=re.compile(r'[^\W_]+')
def w(s):return W.findall(s)
def nm(s):return[x for x in w(s)if x[0].isalpha()and x[0].isupper()and x!='I']
os.makedirs('/output',exist_ok=True)
for f in glob.glob('/input/*.in'):
 d=json.load(open(f,encoding='utf-8'));n=d['name'];h=d['history'];s=d['message']
 mw={x.lower()for x in w(s)if len(x)>=3}
 rec=[]
 for l in h:
  if l.startswith('user: '):
   t=l[6:]
   if mw&{x.lower()for x in w(t)}:rec+=nm(t)
 r=n+', '+M[d['mood']][0]+'!'+(' '+' '.join(rec)if rec else'')
 L=[]
 for l in reversed(h):
  if l.startswith('companion: '):L=[x.lower()for x in w(l[11:])];break
 if L and[x.lower()for x in w(r)]==L:
  r=n+', '+M[d['mood']][1]+'!'+(' '+' '.join(rec)if rec else'')
  while[x.lower()for x in w(r)]==L:r+=' again'
 open('/output/'+os.path.basename(f)[:-3]+'.out','w',encoding='utf-8').write(json.dumps({'reply':r,'remember':['mentioned '+x for x in nm(s)]})+'\n')
