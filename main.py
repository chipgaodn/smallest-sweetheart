import json,os,re
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'calm','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}
def w(s):return re.findall(r'[^\W_]+',s)
def n(s):return[x for x in w(s)if x[0].isupper()and x!='I']
I=os.getenv('MAKEFUN_INPUT_DIR','/input')
O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(I)[0]
a,b,c,e=json.load(open(I+'/'+f)).values()
m=set(w(e.lower()))
r=[];g=''
for h in c:
 if h[0]=='u':
  t=h[6:]
  if{x for x in w(t.lower())if len(x)>2}&m:
   for x in n(t):
    x not in r and r.append(x)
 else:g=h[11:]
p=f'Oh {a}, {M[b]}!'
p+=' I remember '+', '.join(r)+'.'if r else' Tell me more.'
if g and w(p.lower())==w(g.lower()):p+=' Again.'
open(O+'/'+f[:-3]+'.out','w').write(json.dumps({'reply':p,'remember':n(e)})+'\n')
