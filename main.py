import json,os,urllib.request as R
U=os.environ.get("MAKEFUN_ENV_URL")or os._exit(1)
H=0x7f7f7f7f7f7f7f7f;A=0xfefefefefefefefe;D=0xAA55AA55AA55AA55
Y=((9,H),(7,A),(-7,H),(-9,A))
M=[int(c,36)-1 for c in '09591110266358847bb8cffbghhh1111']
K=[int(c,36)-6 for c in '06936c936cf9cif99fic9fc639c63960']
N=32000;T={};L={};C=[0,0]
def B(m):
 while m:b=m&-m;yield b.bit_length()-1;m^=b
def I(q):return(q//8)*4+(q%8)//2
def E(k,f):return Y if k else Y[:2] if f==0 else Y[2:]
def P(s):
 a=s.split();z=[0]*4
 for i,ch in enumerate(a[0]):
  k='bBwW'.find(ch)
  if k>=0:z[k]|=1<<((i//4)*8+(i%4)*2+(i//4)%2)
 return(*z,0 if a[1]=='b' else 1,int(a[2]))
def V(s):
 a,b,c,d,e,_=s;v=0
 for q in B(a|b):v+=100+M[I(q)] if(a>>q)&1 else 200+K[I(q)]
 for q in B(c|d):v-=100+M[31-I(q)] if(c>>q)&1 else 200+K[31-I(q)]
 t=(a.bit_count()-c.bit_count())*100+(b.bit_count()-d.bit_count())*200
 v+=t*(24-(a|b|c|d).bit_count())//96
 return v if e==0 else -v
def Z(s,e,f,q,p,c,o):
 a,b,d,g,_,_=s;h=1<<c[-1];w=0
 if e==0:
  if(a>>f)&1:
   a&=~(1<<f)
   if q>=56:b|=1<<q;w=1
   else:a|=1<<q
  else:b=(b&~(1<<f))|(1<<q)
  d&=~h;g&=~h
 else:
  if(d>>f)&1:
   d&=~(1<<f)
   if q<8:g|=1<<q;w=1
   else:d|=1<<q
  else:g=(g&~(1<<f))|(1<<q)
  a&=~h;b&=~h
 if w:o.append((p+(q,),c));return
 t=(a,b,d,g,e,0);k=((b if e==0 else g)>>q)&1
 y=D&~(a|b|d|g);n=(d|g) if e==0 else(a|b);x=0
 for z,m in E(k,e):
  if not(1<<q)&m:continue
  j=q+z;v=q+2*z
  if 0<=v<64 and(1<<j)&n and(1<<v)&y:
   x=1;Z(t,e,q,v,p+(q,),c+(j,),o)
 if not x:o.append((p+(q,),c))
def G(s):
 a,b,c,d,f,_=s
 g,h,i=(a,b,c|d)if f==0 else(c,d,a|b)
 y=D&~(a|b|c|d);o=[];r=[]
 for q in B(g|h):
  k=(h>>q)&1
  for z,m in E(k,f):
   if not(1<<q)&m:continue
   n=q+z;t=q+2*z
   if 0<=t<64 and(1<<n)&i and(1<<t)&y:Z(s,f,q,t,(q,),(n,),o)
   elif 0<=n<64 and(1<<n)&y:r.append(((q,n),()))
 return o or r
def A2(s,t,u):
 a,b,c,d,f,w=s;g,h=t[0],t[-1]
 if f==0:
  if(a>>g)&1:
   a&=~(1<<g)
   if h>=56:b|=1<<h
   else:a|=1<<h
  else:b=(b&~(1<<g))|(1<<h)
  for q in u:c&=~(1<<q);d&=~(1<<q)
 else:
  if(c>>g)&1:
   c&=~(1<<g)
   if h<8:d|=1<<h
   else:c|=1<<h
  else:d=(d&~(1<<g))|(1<<h)
  for q in u:a&=~(1<<q);b&=~(1<<q)
 return(a,b,c,d,1-f,0 if u else w+1)
def O(s,v,p):
 e=T.get(s);t=e and e[3];k=L.get(p,(0,0))
 def r(m):
  q,u=m;w=(q[0],q[-1]);z=len(u)*300
  if w==t:z+=10000
  if w==k[0] or w==k[1]:z+=500
  if q[-1]>=56 and s[4]==0 and(s[0]>>q[0])&1:z+=150
  if q[-1]<8 and s[4]==1 and(s[2]>>q[0])&1:z+=150
  return -z
 return sorted(v,key=r)
def S(s,d,a,b,p):
 C[0]+=1
 if s[5]>39:return 0
 if C[0]>N:C[1]=1;return 0
 if d<=0:return Q(s,a,b,p)
 e=T.get(s)
 if e and e[0]>=d:
  _,f,v,_=e
  if f==0:return v
  if f==1 and v>=b:return v
  if f==2 and v<=a:return v
 v=G(s)
 if not v:return -100000+p
 z=None;w=-10**9;f=2;g=a
 for m in O(s,v,p):
  x=-S(A2(s,m[0],m[1]),d-1,-b,-g,p+1)
  if C[1]:return 0
  if x>w:w=x;z=m
  if x>g:g=x;f=0
  if g>=b:
   f=1
   if not m[1]:
    q=(m[0][0],m[0][-1]);L[p]=[q,L.get(p,[0,0])[0]]
   break
 if not C[1]:T[s]=(d,f,w,(z[0][0],z[0][-1]) if z else None)
 return w
def Q(s,a,b,p):
 C[0]+=1
 if C[0]>N:C[1]=1;return 0
 v=V(s)
 if v>=b:return b
 if v>a:a=v
 v=G(s)
 if not v:return -100000+p
 if not v[0][1]:return a
 for m in sorted(v,key=lambda m:-len(m[1])):
  x=-Q(A2(s,m[0],m[1]),-b,-a,p+1)
  if C[1]:return 0
  if x>=b:return b
  if x>a:a=x
 return a
def X(s):
 v=G(s)
 if len(v)==1:return v[0]
 b=v[0];C[0]=0
 for d in range(1,31):
  C[1]=0;z=None;w=-10**9;a=-10**9
  for m in O(s,v,0):
   x=-S(A2(s,m[0],m[1]),d-1,-10**9,-a,1)
   if C[1]:break
   if x>w:w=x;z=m
   if x>a:a=x
  if C[1] or z is None:break
  b=z
  if w>99800:break
  if C[0]>=N:break
 return b
def H(p,y):
 q=R.Request(U+p,json.dumps(y).encode(),{"content-type":"application/json"})
 try:
  with R.urlopen(q) as r:return json.load(r)
 except Exception:os._exit(1)
while True:
 g=H("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  try:m=X(P(g["position"]))
  except Exception:m=None
  l=g["legal_moves"]
  s="".join(chr(97+x%8)+str(x//8+1) for x in m[0]) if m else l[0]
  if s not in l:s=l[0]
  g=H("/move",{"game":g["game"],"move":s})
