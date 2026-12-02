import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
def post(p,d):
 q=urllib.request.Request(U+p,data=json.dumps(d).encode(),headers={"content-type":"application/json"})
 with urllib.request.urlopen(q) as r:return json.load(r)
F="abcdefgh"
N=[]
for i in range(32):
 r=i//4;f=2*(i%4)+(r%2);L=[]
 for dr,df in((1,1),(1,-1),(-1,1),(-1,-1)):
  a=l=-1;r2=r+dr;f2=f+df
  if 0<=r2<8 and 0<=f2<8:a=r2*4+(f2//2 if r2%2==0 else (f2-1)//2)
  r3=r+2*dr;f3=f+2*df
  if 0<=r3<8 and 0<=f3<8:l=r3*4+(f3//2 if r3%2==0 else (f3-1)//2)
  L.append((a,l))
 N.append(L)
PM=[0]*32
for i in range(32):
 r=i//4;f=2*(i%4)+(r%2)
 PM[i]=4*r+(3 if f in(3,4) else 0)+(6 if r==0 else 0)
M=1000000;T={};ND=0;BUD=20000;K=[[0,0] for _ in range(64)]
class X(Exception):pass
def ev(b):
 s=0;w=0
 for i,p in enumerate(b):
  if p:
   if p>0:s+=100+PM[i] if p==1 else 165
   else:s-=100+PM[31-i] if p==-1 else 165
   for a,l in N[i]:
    if a>=0 and b[a]==0 and (abs(p)==2 or (p>0)==(a//4>i//4)):w+=1 if p>0 else -1;break
 return s+4*w
def caps(b,s,i,p,c,o):
 f=0;D=N[i] if abs(b[p[0]])==2 else N[i][:2] if s>0 else N[i][2:]
 for a,l in D:
  if l>=0 and b[a]*s<0 and a not in c and b[l]==0:
   f=1
   if (s>0 and l//4==7) or (s<0 and l//4==0):o.append((p+(l,),c+(a,)))
   else:caps(b,s,l,p+(l,),c+(a,),o)
 if not f and c:o.append((p,c))
def gen(b,s):
 o=[]
 for i,p in enumerate(b):
  if p*s>0:caps(b,s,i,(i,),(),o)
 if o:
  o.sort(key=lambda m:(-len(m[1]),-sum(abs(b[a])for a in m[1])));return o
 for i,p in enumerate(b):
  if p*s>0:
   for a,l in N[i]:
    if a>=0 and b[a]==0 and (abs(p)==2 or (s>0)==(a//4>i//4)):o.append(((i,a),()))
 return o
def do(b,m):
 q=m[0];p=b[q[0]];b[q[0]]=0;u=[]
 for a in m[1]:u.append(b[a]);b[a]=0
 e=q[-1];b[e]=2 if p==1 and e//4==7 else -2 if p==-1 and e//4==0 else p
 return(q[0],e,p,u)
def un(b,m,u):
 b[u[0]]=u[2];b[u[1]]=0
 for a,v in zip(m[1],u[3]):b[a]=v
def qs(b,s,a,be,pl):
 global ND;ND+=1
 if ND>BUD:raise X
 ms=gen(b,s)
 if not ms:return -M+pl
 v=s*ev(b)
 if v>=be:return be
 if v>a:a=v
 if pl>20:return a
 for m in ms:
  if m[1] or (abs(b[m[0][0]])==1 and m[0][-1]//4==(7 if s>0 else 0)):
   u=do(b,m);v=-qs(b,-s,-be,-a,pl+1);un(b,m,u)
   if v>=be:return be
   if v>a:a=v
 return a
def sr(b,s,d,a,be,pl):
 global ND;ND+=1
 if ND>BUD:raise X
 ms=gen(b,s)
 if not ms:return -M+pl
 if d==0:return qs(b,s,a,be,0)
 k=(tuple(b),s,d);e=T.get(k)
 if e:
  if e[0]>=d:return e[1]
  if e[2] in ms:ms.remove(e[2]);ms.insert(0,e[2])
 for j in K[pl]:
  if j in ms:ms.remove(j);ms.insert(0,j)
 bv=-M;bo=ms[0];f=1;a0=a
 for m in ms:
  u=do(b,m)
  if f:v=-sr(b,-s,d-1,-be,-a,pl+1)
  else:
   v=-sr(b,-s,d-1,-a-1,-a,pl+1)
   if a<v<be:v=-sr(b,-s,d-1,-be,-a,pl+1)
  un(b,m,u);f=0
  if v>bv:bv=v;bo=m
  if v>a:a=v
  if a>=be:break
 else:
  if bv>a0:T[k]=(d,bv,bo)
 if a>=be and not bo[1] and bo!=K[pl][0]:K[pl][1]=K[pl][0];K[pl][0]=bo
 return bv
def best(b,s,ms):
 global ND;ND=0;bm=ms[0]
 ms.sort(key=lambda m:-len(m[1]))
 for d in range(1,15):
  try:
   a=-M;bv=-M;cur=bm
   for m in ms:
    u=do(b,m);v=-sr(b,-s,d-1,-M,-a,1);un(b,m,u)
    if v>bv:bv=v;cur=m
    if v>a:a=v
   bm=cur
  except X:break
 return bm
def idx(q):
 f=ord(q[0])-97;r=int(q[1])-1
 return r*4+(f//2 if r%2==0 else (f-1)//2)
def mid(a,z):
 ra=a//4;rz=z//4;fa=2*(a%4)+(ra%2);fz=2*(z%4)+(rz%2);r=(ra+rz)//2;f=(fa+fz)//2
 return r*4+(f//2 if r%2==0 else (f-1)//2)
def parse(mv):
 p=tuple(idx(mv[i:i+2]) for i in range(0,len(mv),2))
 return(p,tuple(mid(a,z) for a,z in zip(p,p[1:]) if abs(a//4-z//4)==2))
def sqn(i):
 r=i//4;f=2*(i%4)+(r%2)
 return F[f]+str(r+1)
V={'b':1,'B':2,'w':-1,'W':-2,'.':0}
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  t=g["position"].split();b=[V[c] for c in t[0]];s=1 if t[1]=="b" else -1
  ms=[parse(m) for m in g["legal_moves"]]
  mv=best(b,s,ms)
  g=post("/move",{"game":g["game"],"move":"".join(map(sqn,mv[0]))})
 print("game",g["game"],g["outcome"],g["reason"],file=sys.stderr)
print("done",g.get("wins"),g.get("draws"),g.get("losses"),file=sys.stderr)
