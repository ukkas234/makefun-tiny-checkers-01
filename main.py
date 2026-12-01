import json,os,sys,urllib.request as u
E=os.environ['MAKEFUN_ENV_URL']
D=(-1,-1,1,1);F=(-1,1,-1,1)
N=[[-1]*4 for _ in range(32)];J=[[-1]*4 for _ in range(32)];A=['']*32
for q in range(32):
 r=q//4;c=(q%4)*2+r%2;A[q]='abcdefgh'[c]+str(r+1)
 for d in range(4):
  a,b=r+D[d],c+F[d]
  if 0<=a<8 and 0<=b<8:N[q][d]=a*4+(b>>1)
  a,b=r+2*D[d],c+2*F[d]
  if 0<=a<8 and 0<=b<8:J[q][d]=a*4+(b>>1)
M=(0,100,140,100,140)
PM=(0,0,0,0,4,0,4,0,0,6,0,6,8,0,10,0,0,12,0,12,14,0,16,0,0,18,0,20,22,0,24,0)
PK=(0,3,3,0,3,6,6,3,3,6,10,6,0,6,10,6,6,10,6,0,6,10,6,3,3,6,6,3,0,3,3,0)
T={};K={};H={};O=0
class Z(Exception):pass
def X(b,q,p,s,W,h,t,o):
 f=0
 for d in W:
  m=N[q][d];l=J[q][d]
  if m<0 or l<0:continue
  v=b[m]
  if v and (v-1)//2!=s and not b[l]:
   f=1;b[m]=0;b[q]=0;b[l]=p;t.append((m,v));h.append(l)
   if p in(1,3) and (l>=28 if s==0 else l<4):o.append((list(h),list(t)))
   else:X(b,l,p,s,W,h,t,o)
   h.pop();t.pop();b[l]=0;b[q]=p;b[m]=v
 if not f and len(h)>1:o.append((list(h),list(t)))
def G(b,s):
 C=[];S=[]
 for q,p in enumerate(b):
  if p and (p-1)//2==s:
   W=(0,1,2,3) if p in(2,4) else ((2,3),(0,1))[s]
   X(b,q,p,s,W,[q],[],C)
   for d in W:
    t=N[q][d]
    if t>=0 and not b[t]:S.append(([q,t],[]))
 return (C,1) if C else (S,0)
def P(b,m):
 h,t=m;p=b[h[0]]
 for q,_ in t:b[q]=0
 b[h[0]]=0;z=0
 if p in(1,3) and (h[-1]>=28 if (p-1)//2==0 else h[-1]<4):p+=1;z=1
 b[h[-1]]=p
 return (h[0],h[-1],t,z)
def U(b,v):
 a,c,t,z=v;p=b[c]
 if z:p-=1
 b[c]=0;b[a]=p
 for q,w in t:b[q]=w
def V(b,s):
 t=0;n=0
 for q,p in enumerate(b):
  if p:
   n+=1
   if p==1:v=100+PM[q]
   elif p==3:v=-(100+PM[31-q])
   elif p==2:v=140+PK[q]
   else:v=-(140+PK[31-q])
   t+=v
 if n<=10 and t:t+=t//8
 return t if s==0 else -t
def S(m,w,s,l,k):
 def t(x):
  h,y=x;v=0
  if w and h==w[0]:v+=100000
  for _,q in y:v+=10*M[q]
  if (h[-1]>=28 and s==0) or (h[-1]<4 and s==1):v+=500
  if not k:
   if K.get((l,h[0],h[-1])):v+=1000
   v+=H.get((s,h[0],h[-1]),0)
  return -v
 return sorted(m,key=t)
def R(b,s,d,a,y,l,c):
 global O
 O+=1
 if O>20000:raise Z
 if c>=40:return 0
 m,k=G(b,s)
 if not m:return -100000+l
 if d<=0:
  if not k:return V(b,s)
  return Q(b,s,a,y,l,c)
 e=T.get((bytes(b),s,c));w=None
 if e and e[0]>=d:
  v,f,w=e[1],e[2],e[3]
  if f==0 or (f==1 and v>=y) or (f==-1 and v<=a):return v
 B=-100000;g=None;h=a
 for x in S(m,w,s,l,k):
  v=P(b,x)
  try:
   z=len(x[1]);r=-R(b,1-s,d-1,-y,-h,l+1,0 if z else c+1)
  finally:U(b,v)
  if r>B:B=r;g=x
  if r>h:
   h=r
   if h>=y:
    if not k:K[(l,x[0][0],x[0][-1])]=1;H[(s,x[0][0],x[0][-1])]=H.get((s,x[0][0],x[0][-1]),0)+d*d
    break
 f=-1 if B<=a else (1 if B>=y else 0)
 if g:T[(bytes(b),s,c)]=(d,B,f,g)
 return B
def Q(b,s,a,y,l,c):
 global O
 O+=1
 if O>20000:raise Z
 if c>=40:return 0
 m,k=G(b,s)
 if not m:return -100000+l
 if not k:return V(b,s)
 B=-100000;h=a
 for x in S(m,None,s,l,1):
  v=P(b,x)
  try:r=-Q(b,1-s,-y,-h,l+1,0)
  finally:U(b,v)
  if r>B:B=r
  if r>h:
   h=r
   if h>=y:break
 return B
def C(b,s,c):
 global O
 m,k=G(b,s)
 if not m:return None
 if len(m)==1:return m[0]
 z=m[0];O=0
 try:
  for d in range(1,31):
   R(b,s,d,-100000,100000,0,c)
   e=T.get((bytes(b),s,c))
   if e and e[3]:z=e[3]
 except Z:pass
 return z
def p(t,y):
 q=u.Request(E+t,data=json.dumps(y).encode(),headers={'content-type':'application/json'})
 try:
  with u.urlopen(q) as r:return json.load(r)
 except Exception as e:sys.exit(str(e))
while 1:
 g=p('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':
  f=g['position'].split();c=int(f[2]);s=0 if f[1]=='b' else 1
  b=[0]*32
  for i,ch in enumerate(f[0]):b[i]='.bBwW'.index(ch)
  x=C(b,s,c)
  if x is None:sys.exit('no move')
  g=p('/move',{'game':g['game'],'move':''.join(A[q] for q in x[0])})
 print('game',g['game'],g['outcome'],file=sys.stderr)
