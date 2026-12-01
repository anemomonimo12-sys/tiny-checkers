import json,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL")
def P(p,b):
 r=u.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with u.urlopen(r) as x:return json.load(x)
N=[]
for i in range(32):
 r=i//4;f=(i%4)*2+(r&1);d=[]
 for a,c in((-1,-1),(-1,1),(1,-1),(1,1)):
  def s(x,y):
   return x*4+(y-(x&1))//2 if 0<=x<8 and 0<=y<8 and (x+y)%2==0 else -1
  d.append((s(r+a,f+c),s(r+2*a,f+2*c)))
 N.append(d)
F="abcdefgh"
def q(i):return F[(i%4)*2+((i//4)&1)]+str(i//4+1)
def C(b,w,i,p,h,t,o):
 g=0
 for d in range(4):
  if p&1 and((w==0 and d<2)or(w==1 and d>1)):continue
  s,j=N[i][d]
  if j<0:continue
  v=b[s]
  if v and(v-1)//2!=w and b[j]==0:
   g=1;b[s]=0;b[i]=0;b[j]=p
   if(p==1 and j>=28)or(p==3 and j<4):o.append((h+(j,),t+(s,)))
   else:C(b,w,j,p,h+(j,),t+(s,),o)
   b[s]=v;b[i]=p;b[j]=0
 if not g and len(h)>1:o.append((h,t))
def G(b,w):
 o=[]
 for i,p in enumerate(b):
  if p and(p-1)//2==w:C(b,w,i,p,(i,),(),o)
 if o:return o
 for i,p in enumerate(b):
  if p and(p-1)//2==w:
   for d in range(4):
    if p&1 and((w==0 and d<2)or(w==1 and d>1)):continue
    s,_=N[i][d]
    if s>=0 and b[s]==0:o.append(((i,s),()))
 return o
def A(b,m):
 h,t=m;p=b[h[0]];n=b[:];n[h[0]]=0
 for x in t:n[x]=0
 if p==1 and h[-1]>=28:p=2
 if p==3 and h[-1]<4:p=4
 n[h[-1]]=p;return n
def V(b,w):
 s=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1;k=6 if 8<=i<24 and i%4 in(1,2) else 0
   if p==1:s+=100+5*(i//4)
   elif p==3:s-=100+5*(7-i//4)
   elif p==2:s+=150+k
   elif p==4:s-=150+k
 return(s*(48-n)//24)if w==0 else-(s*(48-n)//24)
class X(Exception):pass
n=[0];B=20000;T={}
def Q(b,w,a,z):
 n[0]+=1
 if n[0]>B:raise X
 s=V(b,w)
 if s>=z:return z
 if s>a:a=s
 m=[]
 for i,p in enumerate(b):
  if p and(p-1)//2==w:C(b,w,i,p,(i,),(),m)
 for v in m:
  r=-Q(A(b,v),1-w,-z,-a)
  if r>=z:return z
  if r>a:a=r
 return a
def S(b,w,d,a,z,y=0):
 n[0]+=1
 if n[0]>B:raise X
 if d<=0:return Q(b,w,a,z)
 k=(bytes(b),w,d);e=T.get(k);t=None
 if e:
  f,v,t=e
  if f==0:return v
  if f==1 and v>=z:return v
  if f==2 and v<=a:return v
 m=G(b,w)
 if not m:return -99999+y
 if len(m)>1:m.sort(key=lambda v:-len(v[1]))
 if t and t in m:m.remove(t);m.insert(0,t)
 o=a;g=-100000;c=m[0]
 for v in m:
  r=-S(A(b,v),1-w,d-1,-z,-a,y+1)
  if r>g:g=r;c=v
  if g>a:a=g
  if a>=z:break
 T[k]=(0 if g>o and g<z else 1 if g>=z else 2,g,c)
 return g
def M(b,w):
 m=G(b,w)
 if len(m)==1:return m[0]
 n[0]=0;r=m[0];s={v:0 for v in m};d=1
 try:
  while 1:
   g=-100000;c=r
   for v in sorted(m,key=lambda v:-s[v]):
    x=-S(A(b,v),1-w,d-1,-100000,100000);s[v]=x
    if x>g:g=x;c=v
   r=c;d+=1
 except X:pass
 return r
while 1:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b=[".bBwW".index(c)for c in g["position"].split()[0]]
  w=0 if g["position"].split()[1]=="b" else 1
  g=P("/move",{"game":g["game"],"move":"".join(q(i)for i in M(b,w)[0])})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
