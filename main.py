import os,re,json
I=os.environ['MAKEFUN_INPUT_DIR']
O=os.environ['MAKEFUN_OUTPUT_DIR']
f=os.listdir(I)[0]
n,m,h,g=json.load(open(I+'/'+f)).values()
W=lambda s:re.findall(r'\w+',s)
N=lambda s:[w for w in W(s)if w!='I'and w[0].isupper()]
q=[w.lower()for w in W(g)if len(w)>2]
a=[]
z=''
for x in h:
    if x[0]>'c':
        if any(w.lower()in q for w in W(x[6:])):a+=N(x[6:])
    else:z=x[11:]
R=[]
s=''
for x in N(g):
    if len(s+x)>99:R.append(s);s=''
    s+=x+' '
if s:R.append(s)
r=n+' '+'rant safe quest eager glad alone heart rest'.split()['aabehlst'.index(m[0])+(m[2]>'w')]
if a:r+=' '+' '.join(a)
if W(r.lower())==W(z.lower()):r+=' x'
json.dump({'reply':r,'remember':R},open(O+'/'+f[:-3]+'.out','w'))