import json,os,sys,urllib.request as u
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit(1)
F="abcdefgh"
X=[0]*32;Y=[0]*32;S={}
for i in range(32):
 y=i//4;x=(i%4)*2+y%2;X[i]=x;Y[i]=y;S[(x,y)]=i
D=((-1,-1),(-1,1),(1,-1),(1,1))
J=[];T=[]
for i in range(32):
 j=[];t=[]
 for dx,dy in D:
  a=S.get((X[i]+dx,Y[i]+dy));c=S.get((X[i]+2*dx,Y[i]+2*dy))
  if a is not None and c is not None:j.append((a,c,dy))
  if a is not None:t.append((a,dy))
 J.append(j);T.append(t)
LIM=30000
N=0;TT={}
class A(Exception):pass
def Jm(b,i,p,h):
 r=[]
 for a,c,dy in J[i]:
  if p==1 and dy<0 or p==-1 and dy>0:continue
  if b[a]==0 or b[a]*p>0 or b[c]:continue
  d=b[:];d[i]=0;d[a]=0
  if p==1 and Y[c]==7 or p==-1 and Y[c]==0:
   d[c]=p*2;r.append(h+[c])
  else:
   d[c]=p;w=Jm(d,c,p,h+[c]);r+=w if w else [h+[c]]
 return r
def G(b,s):
 c=[]
 for i,p in enumerate(b):
  if p*s>0:c+=Jm(b,i,p,[i])
 if c:return c
 m=[]
 for i,p in enumerate(b):
  if p*s>0:
   for a,dy in T[i]:
    if p==1 and dy<0 or p==-1 and dy>0:continue
    if b[a]==0:m.append([i,a])
 return m
def P(b,h):
 c=b[:];p=c[h[0]];c[h[0]]=0
 for a,z in zip(h,h[1:]):
  if abs(X[z]-X[a])==2:c[S[((X[a]+X[z])//2,(Y[a]+Y[z])//2)]]=0
 y=Y[h[-1]]
 if p==1 and y==7:p=2
 if p==-1 and y==0:p=-2
 c[h[-1]]=p;return c
def E(b):
 t=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1;v=100 if p*p==1 else 175
   if p*p==1:v+=(Y[i]*7 if p>0 else (7-Y[i])*7)+(5 if 2<=X[i]<=5 else 0)+(8 if (p>0 and Y[i]==0) or (p<0 and Y[i]==7) else 0)
   else:v+=8-abs(X[i]-3)-abs(Y[i]-3)
   t+=v if p>0 else -v
 return t+t*(24-n)//32
def Q(b,s,a,be):
 global N;N+=1
 if N>LIM:raise A
 v=s*E(b)
 if v>=be:return v
 if v>a:a=v
 for h in G(b,s):
  if abs(X[h[1]]-X[h[0]])!=2:continue
  v=-Q(P(b,h),-s,-be,-a)
  if v>=be:return v
  if v>a:a=v
 return a
def Z(b,s,d,a,be):
 global N;N+=1
 if N>LIM:raise A
 if d<=0:return Q(b,s,a,be)
 k=(tuple(b),s,d);e=TT.get(k)
 if e:
  sc,fl,hm=e
  if fl==0:return sc
  if fl==1 and sc>=be:return sc
  if fl==2 and sc<=a:return sc
 mv=G(b,s)
 if not mv:return -9999
 def ky(h):
  v=0
  if e and h==hm:v+=10000
  for x,z in zip(h,h[1:]):
   if abs(X[z]-X[x])==2:
    q=b[S[((X[x]+X[z])//2,(Y[x]+Y[z])//2)]];v+=(175 if q*q==4 else 100)
  y=Y[h[-1]]
  if (h and b[h[0]]==1 and y==7) or (b[h[0]]==-1 and y==0):v+=500
  return -v
 mv.sort(key=ky)
 bs=-10**9;fl=2;bm=None
 for h in mv:
  v=-Z(P(b,h),-s,d-1,-be,-a)
  if v>bs:bs=v;bm=h
  if bs>a:a=bs
  if a>=be:fl=1;break
 TT[k]=(bs,fl,bm)
 return bs
def MP(m):return [S[(F.index(m[i]),int(m[i+1])-1)] for i in range(0,len(m),2)]
def MS(h):return "".join(F[X[i]]+str(Y[i]+1) for i in h)
def R(b,s,legal):
 global N
 mv=[MP(m) for m in legal]
 if len(mv)==1:return mv[0]
 best=mv[0]
 for d in (2,4,6,8,10,12):
  N=0
  try:
   mv.sort(key=lambda h:0 if h==best else 1)
   a=-10**9;cur=best
   for h in mv:
    v=-Z(P(b,h),-s,d-1,-10**9,-a)
    if v>a:a=v;cur=h
   best=cur
  except A:break
  if len(TT)>300000:TT.clear()
 return best
def post(p,body):
 q=u.Request(U+p,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(q) as r:return json.load(r)
 except Exception as e:
  print("post fail",p,e,file=sys.stderr);return None
if __name__=="__main__":
 while True:
  g=post("/game",{})
  if not g or g.get("status")=="done":break
  while g.get("status")=="your_move":
   f=g["position"].split();b=[{'.':0,'b':1,'B':2,'w':-1,'W':-2}[c] for c in f[0]];s=1 if f[1]=='b' else -1
   m=MS(R(b,s,g["legal_moves"]))
   if m not in g["legal_moves"]:m=max(g["legal_moves"],key=lambda x:len(x))
   g2=post("/move",{"game":g["game"],"move":m})
   if g2 is None:g2=post("/move",{"game":g["game"],"move":g["legal_moves"][0]})
   g=g2
   if not g:break
  if g:print(f"game {g.get('game')}: {g.get('outcome')} by {g.get('reason')}",file=sys.stderr)
 print("done",file=sys.stderr)
