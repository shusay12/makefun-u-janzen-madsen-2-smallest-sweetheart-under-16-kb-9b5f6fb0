import json,os,re,sys
E=os.environ.get
W=lambda s:re.findall(r'[^\W_]+',s)
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
N=lambda w:w!='I' and w[0].isupper()
a=sys.argv[1:]
p=a[0] if a else 0
o=a[1] if len(a)>1 else 0
if not p:
 d=E('MAKEFUN_INPUT_DIR','/input');p=d if os.path.isfile(d) else d+'/'+sorted(os.listdir(d))[0]
if not o:o=E('MAKEFUN_OUTPUT')or E('MAKEFUN_OUTPUT_DIR','/output')+'/'+os.path.basename(p)[:-3]+'.out'
c=json.load(open(p,encoding='utf-8'))
n,m,g,h=c['name'],c['mood'],c['message'],c['history']
s={w.lower() for w in W(g) if len(w)>2}
q=[]
for t in h:
 if t[:6]=='user: ':
  t=t[6:]
  if any(len(w)>2 and w.lower() in s for w in W(t)):
   for w in W(t):
    if N(w) and w not in q:q.append(w)
v=[t[11:] for t in h if t[:11]=='companion: ']
r=n+', '+M[m]+'!'+(' I remember '+', '.join(q)+'.' if q else ' I am here with you.')
if v and [x.lower() for x in W(r)]==[x.lower() for x in W(v[-1])]:r+=' again'
d=[]
for w in W(g):
 if N(w) and 'mentioned '+w not in d:d.append('mentioned '+w)
try:os.makedirs(os.path.dirname(o)or'.',exist_ok=True)
except OSError:pass
open(o,'w',encoding='utf-8').write(json.dumps({'reply':r,'remember':d},ensure_ascii=False)+'\n')
