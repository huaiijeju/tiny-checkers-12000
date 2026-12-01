import json as J0,os,urllib.request as W0
D=[(i>>2,(i&3)*2+(i>>2&1))for i in range(32)];C0=[f"{f+97:c}{r+1}"for r,f in D];A,B,C,G,P,W=0xE0E0E0E,0xF0F0F0F,0x707070,0xF181818F,15<<28,2**32-1;Z=B^15
T,V,I,O,L,N,H,M={},{},{},{},{},int.bit_count,int.bit_length,12000;Y=[0,24];U0=os.environ["MAKEFUN_ENV_URL"]
R=lambda x:int(f"{x:032b}"[::-1],2);U=lambda x:(x&A)<<3|(x&Z>>4)<<4;E=lambda x:(x&B)<<4|(x&C)<<5;J=lambda x:(x&(A^14))>>5|(x&B<<4)>>4;K=lambda x:(x&Z)>>4|(x&A<<3)>>3;S=U,E,J,K
F=lambda p,b:J0.load(W0.urlopen(W0.Request(U0+p,J0.dumps(b).encode(),{"content-type":"application/json"})))
def gj(u,o,k,Q=[""]*32):
 c,x,l=u|o,u,[]
 def f(t,i,r,q,p):
  z=0
  for g in(S if i else S[:2]):
   if r&(m:=g(t))and(d:=g(m))and not(v&d):
    z=1;n,w,s=r^m,q&~m,p+Q[H(d)-1]
    if not i and d&P:l.append((h|d,n,w|d,s))
    else:f(d,i,n,w,s)
  z or r==o or l.append((h|t,r,q|t if i else q,p))
 while x:t=x&-x;x^=t;h,v=u^t,c^t;f(t,k&t,o,k&~t,Q[H(t)-1])
 return l
def gq(u,o,k):
 e,x,l=~(u|o)&W,u,[]
 while x:
  t=x&-x;x^=t;i=k&t;m=(U(t)|E(t)|(J(t)|K(t)if i else 0))&e
  while m:d=m&-m;m^=d;l.append((u^t|d,o,k&~t|(d if i or d&P else 0)))
 return l
def sd(u,o,k,e,t,f,r):
 m,q,w,b=u&~k,u&k,o&~k,U(u)|E(u);v=N(u&b)*3+N((b|J(q)|K(q))&e)*(8-(t>8)*3)+N((U(m)|E(m))&e&P)*14-(m>>24&o>>28&1)*18+(N(u&0x666600)+N(u&0x66000))*(2+(t>8)*2)+N(m>>8)*3+N(m>>12)*3+N(m>>16)*4+N(m>>20)*6+N(m>>24)*8+(w>0)*(N(m&15)*7+(m&5>4 or m&10>8)*10)
 if t>10:return v-N(q&G)*6
 if f<=-50:return v-(N(u&G)+N(u&(1|2**31)))*8
 v-=(f<50)*N(q&G)*6;z,g=(o,7)if f>=50 else((w,4)if w else(o if r else 0,2))
 while q and z:
  l=q&-q;a,c=D[H(l)-1];q^=l;y=z
  while y:n=y&-y;y^=n;d,x=D[H(n)-1];v-=max(abs(a-d),abs(c-x))*g
 return v
def ev(u,o,k,c):
 if(v:=V.get(y:=(u,o,k,c)))is None:t,e=N(u|o),~(u|o)&W;f=(N(u&~k)-N(o&~k))*100+(N(u&k)-N(o&k))*175;v=V[y]=f+(f-c*40+20)*(24-t)//24+sd(u,o,k,e,t,f,c)-sd(R(o),R(u),R(k),R(e),t,-f,c^1)+3
 return v
def choose(pos,lg):
 b,w,k=[sum((pos[i]in c)<<i for i in range(32))for c in("bB","wW","BW")];s="w"not in pos[32:].lower();u,o,k=(b,w,k)if s else(R(w),R(b),R(k));t=N(u|o);Y[:]=[(Y[0]+2)*(t>=Y[1]),t];Y[0]or I.clear();r=(u,o,k,1);I[r]=I.get(r,0)+1;len(V)>2**18 and(T.clear(),V.clear())
 if len(lg)<2:return lg[0]
 for x in O:O[x]>>=2
 Q=C0 if s else C0[::-1];j=gj(u,o,k,Q);j={m[:3]:m[3]for m in j if m[3]in lg}if j else{m:q for m in gq(u,o,k)if(q:=Q[H(u&~m[0])-1]+Q[H(m[0]&~u)-1])in lg};n=X=0;_=set();b=29+(Y[0]>30)*20;w=M//4 if I[r]>3 else M
 def sh(u,o,k,c,d,a,g0,p):
  nonlocal n,X;n+=1;y=(u,o,k,c)
  if n>=w:X=1;return 0
  if p and(y in _ or y in I):return b-b*2*c
  e=T.get(y);t=e[3]if e else()
  if e and e[0]>=d:
   f,v=e[1],e[2]+(e[2]<-M)*p-(e[2]>M)*p
   if f<1 or(a:=max(a,v))>=g0 if f<2 else a>=(g0:=min(g0,v)):return v
  z=~(u|o)&W;x=u&k;q=(U(U(u)&o)|E(E(u)&o)|J(J(x)&o)|K(K(x)&o))&z
  if q:g=gj(u,o,k);len(g)>1 and g.sort(key=lambda m:N(m[1])*9-(m==t)*999-(m[2]!=k))
  else:
   if not((U(u)|E(u)|J(x)|K(x))&z):return p-30000
   if d<=0:return ev(u,o,k,c)
   l=L.get(p);g=gq(u,o,k);g.sort(key=lambda m:(u&~m[0]&15>0)*400-O.get(h:=m[0]-u,0)-(h==l)*9**5-(m[2]!=k)*9**6-(m==t)*9**8)
  z,s,v,h=a,-9**5,t or g[0],max(0,d-(len(g)>1 or p>43));_.add(y)
  for i,m in enumerate(g):
   f=not q and d>3 and i>3 and m[2]==k and len(g)>4;x,u0,l=R(m[1]),R(m[0]),R(m[2]);c0=-sh(x,u0,l,c^1,h-f,-a-1 if i else-g0,-a,p+1)
   if i and not X and(c0>a if f else a<c0<g0):c0=-sh(x,u0,l,c^1,h,-g0,-a,p+1)
   if X:_.remove(y);return 0
   if c0>s:
    s,v=c0,m
    if c0>a:
     a=c0
     if a>=g0:
      if not q and d>0:l=m[0]-u;O[l]=O.get(l,0)+d*d;L[p]=l
      break
  _.remove(y)
  if not X and abs(s)!=b and(not e or d>=e[0]-1):T[y]=(d,(s<=z)*2+(s>=g0),s+(s>M)*p-(s<-M)*p,v)
  return s
 v=next(iter(j.values()),lg[0])
 for d in range(1,28):
  c0=sh(u,o,k,1,d,-9**5,9**5,0)
  if X:break
  if(e:=T.get(r))and e[3][:3]in j:v=j[e[3][:3]]
  if abs(c0)>M:break
 return v
while(g:=F("/game",{}))["status"]!="done":
 for d in(T,V,I,O,L):d.clear()
 Y[:]=[0,24]
 while g["status"]=="your_move":g=F("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
