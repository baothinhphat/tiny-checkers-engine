import json as j,os,sys,urllib.request as u
B=os.getenv("MAKEFUN_ENV_URL")or sys.exit(1)
S=[-1]*128
T=[-1]*128
R=(1,1,-1,-1);C=(-1,1,-1,1)
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for d in range(4):
  a=r+R[d];b=f+C[d]
  if 0<=a<8 and 0<=b<8:S[q*4+d]=a*4+(b>>1)
  a+=R[d];b+=C[d]
  if 0<=a<8 and 0<=b<8:T[q*4+d]=a*4+(b>>1)
A=[0,0,2,4,7,11,16,0]
M=[0]*32
K=[0]*32
for s in range(32):
 r=s>>2;f=(s&3)*2+(r&1);v=A[r]
 if 2<=r<=5 and 2<=f<=5:v+=3
 v-=(f==0 or f==7)
 if r==0:v+=8 if f in(2,6)else(4 if f==4 else 0)
 M[s]=v;K[s]=3*(min(f,7-f)+min(r,7-r))-6
N=0;L=0;X=0;TT={};KL=[0]*256
W=100000
CR=(15<<28,15)
def DL(g,s):return(0,3)if g else((0,1),(2,3))[s]
def G(s,k,a,b,o,t,n,p,z,c):
 y=0
 for d in range(a,b+1):
  l=T[s*4+d]
  if l<0 or(o>>l)&1:continue
  m=S[s*4+d]
  if not(t>>m)&1:continue
  y=1;v=n|(1<<m)
  if not k and(c>>l)&1:z.append((p+(l,),v))
  else:G(l,k,a,b,o&~(1<<m),t&~(1<<m),v,p+(l,),z,c)
 if not y and n:z.append((p,n))
def V(b,w,k,s):
 u=b if s==0 else w;v=w if s==0 else b;o=b|w;c=CR[s];z=[]
 m=u
 while m:
  e=m&-m;q=e.bit_length()-1;m^=e;g=(k>>q)&1;a,l=DL(g,s);G(q,g,a,l,o^e,v,0,(q,),z,c)
 if z:return z,1
 m=u
 while m:
  e=m&-m;q=e.bit_length()-1;m^=e;g=(k>>q)&1;a,l=DL(g,s)
  for d in range(a,l+1):
   t=S[q*4+d]
   if t>=0 and not(o>>t)&1:z.append(((q,t),0))
 return z,0
def E(b,w,k,s):
 a=0;p=0;x=b
 while x:
  e=x&-x;q=e.bit_length()-1;x^=e
  if(k>>q)&1:a+=200;p+=K[q]
  else:a+=100;p+=M[q]
 x=w
 while x:
  e=x&-x;q=e.bit_length()-1;x^=e;t=31-q
  if(k>>q)&1:a-=200;p-=K[t]
  else:a-=100;p-=M[t]
 n=(b|w).bit_count();v=a+p+int(a*(24-n)/96)
 return v if s==0 else-v
def P(b,w,k,s,p,t):
 f=p[0];o=p[-1];g=(k>>f)&1;r=not g and((CR[s]>>o)&1)
 if s==0:b=(b^(1<<f))|(1<<o);w&=~t
 else:w=(w^(1<<f))|(1<<o);b&=~t
 k&=~t
 if g:k=(k^(1<<f))|(1<<o)
 elif r:k|=1<<o
 return b,w,k
def R(b,w,k,s,q,g,d,a,e,y):
 global N,X
 N+=1
 if L and N>=L:X=1;return 0
 if q>=40:return 0
 v,c=V(b,w,k,s)
 if not v:return-W+y
 if g>=400:return 0
 if d<=0 and not c:return E(b,w,k,s)
 if d<0:d=0
 h=b|(w<<32)|(k<<64)|(s<<96)|(q<<97)|(g<<104);t=TT.get(h);m=-1
 if t:
  if t[0]>=d:
   o=t[1]-y if t[1]>W-128 else(t[1]+y if t[1]<-W+128 else t[1])
   if t[2]==1 or(t[2]==2 and o>=e)or(t[2]==3 and o<=a):return o
  m=t[3]
 def K2(u):
  p,t=u;z=p[0]|(p[-1]<<5)
  if z==m:return 1000000
  if t:return 500000+t.bit_count()*10+((CR[s]>>p[-1])&1)
  if KL[y*2]==z:return 300000
  if KL[y*2+1]==z:return 200000
  return 0
 v.sort(key=K2,reverse=True);a0=a;B2=-W-1;C2=-1
 for p,t in v:
  b2,w2,k2=P(b,w,k,s,p,t);o=-R(b2,w2,k2,s^1,0 if t else q+1,g+1,d-1,-e,-a,y+1)
  if X:return 0
  if o>B2:B2=o;C2=p[0]|(p[-1]<<5)
  if o>a:a=o
  if a>=e:
   if not t:
    z=p[0]|(p[-1]<<5)
    if KL[y*2]!=z:KL[y*2+1]=KL[y*2];KL[y*2]=z
   break
 f=3 if B2<=a0 else(2 if B2>=e else 1);o=B2+y if B2>W-128 else(B2-y if B2<-W-128 else B2);TT[h]=(d,o,f,C2);return B2
def Q(b,w,k,s,q,g,n):
 global N,L,X
 z=(b|w).bit_count();d=7 if z>=18 else(8 if z>=12 else 9)
 if len(n)==1:return n[0][2]
 o=[(0,i,v)for i,v in enumerate(n)];r=n[0][2]
 for d in range(1,d+1):
  N=0;L=0 if d==1 else 15000;X=0;a=-W-1;u=[]
  for _,i,v in o:
   p,t,x=v;b2,w2,k2=P(b,w,k,s,p,t);o2=-R(b2,w2,k2,s^1,0 if t else q+1,g+1,d-1,-W-1,-a,1)
   if X:break
   u.append((o2,i,v))
   if o2>a:a=o2
  if X:break
  u.sort(key=lambda v:-v[0]);o=u;r=o[0][2][2]
  if o[0][0]>=W-128:break
 return r
def D(p):
 a=p.split();s=a[0];b=w=k=0
 for i,c in enumerate(s):
  if c=='b':b|=1<<i
  elif c=='B':b|=1<<i;k|=1<<i
  elif c=='w':w|=1<<i
  elif c=='W':w|=1<<i;k|=1<<i
 return b,w,k,0 if a[1]=='b' else 1,int(a[2])
def Z(t):
 p=tuple((int(t[i+1])-1)*4+((ord(t[i])-97)>>1)for i in range(0,len(t),2));v=0
 for a,b in zip(p,p[1:]):
  for d in range(4):
   if T[a*4+d]==b:v|=1<<S[a*4+d];break
 return p,v,t
def post(p,y):
 try:
  with u.urlopen(u.Request(B+p,data=j.dumps(y).encode()))as s:return j.load(s)
 except Exception as e:sys.exit(e)
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b,w,k,s,q=D(g["position"]);n=[Z(m)for m in g["legal_moves"]];g=post("/move",{"game":g["game"],"move":Q(b,w,k,s,q,g["plies"],n)})
