import json,os,sys,urllib.request as u
U=os.environ.get('MAKEFUN_ENV_URL') or sys.exit()
N=[];S=[-1]*128
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1);N.append('abcdefgh'[f]+str(r+1))
 for d in range(4):
  a=1-d//2*2;b=-1+d%2*2
  if 0<=r+a<8 and 0<=f+b<8:S[q*4+d]=(r+a)*4+((f+b)>>1)
J=[S[S[i]*4+i%4] if S[i]>=0 else -1 for i in range(128)]
A=list(map(ord,'clhldddceiifhkkgjnnkorrnstttdddc'))
B=[ord(c)+90 for c in 'EKNHKQNHKQTNQWTNNTWQNTQKHNQKHNKE']
AM=A[::-1]
DR=((0,1),(2,3),(0,1,2,3))
E=StopIteration
p=[0]*3;s=[0];Q=[0];V=[];T={};ND=[0]
LIM=16000;MT=10**5
def dfs(sq,kg,oc,th,tk,pa,ms):
 cr=7-7*s[0];an=0
 for d in DR[2 if kg else s[0]]:
  ld=J[sq*4+d]
  if ld<0 or oc>>ld&1:continue
  md=S[sq*4+d]
  if not th>>md&1:continue
  an=1;t=tk|1<<md
  if not kg and ld>>2==cr:ms.append((pa+(ld,),t,1))
  else:dfs(ld,kg,oc^1<<md,th^1<<md,t,pa+(ld,),ms)
 if not an and tk:ms.append((pa,tk,0))
def gen():
 us=p[s[0]];th=p[1-s[0]];oc=p[0]|p[1];ms=[];b=us
 while b:
  l=b&-b;b^=l;i=l.bit_length()-1
  dfs(i,p[2]>>i&1,oc^l,th,0,(i,),ms)
 if ms:return ms
 cr=7-7*s[0];b=us
 while b:
  l=b&-b;b^=l;i=l.bit_length()-1
  kg=p[2]>>i&1
  for d in DR[2 if kg else s[0]]:
   t=S[i*4+d]
   if t>=0 and not oc>>t&1:ms.append(((i,t),0,t>>2==cr and not kg))
 return ms
def ev():
 v=0;m=0
 for x,t,k,w in ((p[0]&p[2],B,165,1),(p[0]&~p[2],A,100,1),(p[1]&p[2],B,165,-1),(p[1]&~p[2],AM,100,-1)):
  while x:
   l=x&-x;i=l.bit_length()-1;x^=l;v+=w*t[i];m+=w*k
 y=v+m*(24-(p[0]|p[1]).bit_count())//96
 return y if s[0]==0 else -y
def make(m):
 pa,c,cr=m;f=pa[0];t=pa[-1]
 V.append(p[:]+[s[0],Q[0]])
 wk=p[2]>>f&1
 p[s[0]]^=1<<f|1<<t
 p[1-s[0]]&=~c;p[2]&=~c
 p[2]^=1<<f|1<<t if wk else 1<<t if cr else 0
 Q[0]=0 if c else Q[0]+1
 s[0]=1-s[0]
def unmake():
 p[0],p[1],p[2],s[0],Q[0]=V.pop()
def aj(z,pl):return z-pl if z>90000 else z+pl if z<-90000 else z
def sr(d,a,b,pl):
 ND[0]+=1
 if ND[0]>LIM:raise E
 if Q[0]>=40:return 0
 if d<=0:return qs(a,b,pl)
 key=(p[0],p[1],p[2],s[0],Q[0])
 e=T.get(key)
 if e and e[0]>=d and (e[2]==1 or e[2]==2 and aj(e[1],pl)>=b or e[2]==3 and aj(e[1],pl)<=a):return aj(e[1],pl)
 ms=gen()
 if not ms:return -MT+pl
 ms.sort(key=lambda m:(0 if e and m==e[3] else 1,-m[1].bit_count()))
 bs=-MT;bm=ms[0];al=a
 for m in ms:
  make(m)
  try:v=-sr(d-1,-b,-al,pl+1)
  finally:unmake()
  if v>bs:bs=v;bm=m
  if v>al:al=v
  if al>=b:break
 T[key]=(d,aj(bs,pl),2 if bs>=b else 1 if bs>a else 3,bm)
 return bs
def qs(a,b,pl):
 ND[0]+=1
 if ND[0]>LIM:raise E
 if Q[0]>=40:return 0
 ms=gen()
 if not ms:return -MT+pl
 st=ev()
 if st>=b:return b
 if st>a:a=st
 if not ms[0][1]:return a
 ms.sort(key=lambda m:-m[1].bit_count())
 for m in ms:
  make(m)
  try:v=-qs(-b,-a,pl+1)
  finally:unmake()
  if v>a:a=v
  if a>=b:return b
 return a
def parse(pos):
 f=pos.split();p[0]=p[1]=p[2]=0;m=1
 for ch in f[0]:
  if ch!='.':p[0 if ch in 'bB' else 1]|=m;p[2]|=m*(ch<'a')
  m<<=1
 s[0]=f[1]=='w';Q[0]=int(f[2]);V.clear()
def choose(g):
 parse(g['position'])
 lg=g['legal_moves'];ms=gen()
 d={''.join(N[i] for i in m[0]):m for m in ms}
 if set(lg)-set(d):
  print('mismatch',file=sys.stderr)
  return max(lg,key=len)
 rm=[d[mv] for mv in lg]
 if len(rm)==1:return lg[0]
 if len(T)>200000:T.clear()
 ND[0]=0;best=rm[0];dep=1
 try:
  while 1:
   bv=bb=al=-MT
   for m in rm:
    make(m)
    try:v=-sr(dep-1,-MT,-al,1)
    finally:unmake()
    if v>bv:bv=v;bb=m
    if v>al:al=v
   best=bb;rm.remove(bb);rm.insert(0,bb);dep+=1
 except E:pass
 return ''.join(N[i] for i in best[0])
def post(pt,bd):
 try:return json.load(u.urlopen(U+pt,json.dumps(bd).encode(),timeout=8))
 except Exception as e:return {'_e':str(e)}
while 1:
 g=post('/game',{})
 if '_e' in g:sys.exit()
 if g.get('status')=='done':break
 while g.get('status')=='your_move':
  try:mv=choose(g)
  except Exception as e:print('choose failed',e,file=sys.stderr);mv=max(g['legal_moves'],key=len)
  h=post('/move',{'game':g['game'],'move':mv})
  if '_e' in h:
   h=post('/move',{'game':g['game'],'move':g['legal_moves'][0]})
   if '_e' in h:sys.exit()
  g=h
 print(f"game {g['game']}: {g.get('outcome')} by {g.get('reason')}",file=sys.stderr)
