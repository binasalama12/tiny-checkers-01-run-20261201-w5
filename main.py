import os,json,urllib.request
CP=10000;DC=13;N=[0];TT={};KL={}
def rc(i):r=i//4;return(i%4)*2+r%2,r
def ix(f,r):return r*4+(f-r%2)//2 if 0<=f<8 and 0<=r<8 and (f+r)%2==0 else -1
def dr(p):
 if p==1:return((1,1),(-1,1))
 if p==3:return((1,-1),(-1,-1))
 return((1,1),(-1,1),(1,-1),(-1,-1))
def fo(s):return(3,4)if s==1 else(1,2)
def jm(b,s,i,pa):
 f,r=rc(i);p=b[i];f2=False
 for a,c in dr(p):
  j=ix(f+a,r+c);k=ix(f+2*a,r+2*c)
  if j>=0 and k>=0 and b[j] in fo(s) and b[k]==0:
   f2=True;d=b[:];d[k]=d[i];d[i]=0;d[j]=0
   if(p==1 and r+2*c==7)or(p==3 and r+2*c==0):
    d[k]=p+1;yield pa+[k]
   else:yield from jm(d,s,k,pa+[k])
 if not f2 and len(pa)>1:yield pa
def gn(b,s):
 c=[]
 for i,p in enumerate(b):
  if p and(p<3)==(s==1):c+=jm(b,s,i,[i])
 if c:return c
 o=[]
 for i,p in enumerate(b):
  if p and(p<3)==(s==1):
   f,r=rc(i)
   for a,d in dr(p):
    k=ix(f+a,r+d)
    if k>=0 and b[k]==0:o.append([i,k])
 return o
def ap(b,m):
 c=b[:];p=c[m[0]]
 for a,z in zip(m,m[1:]):
  f,r=rc(a);g,h=rc(z)
  if abs(g-f)==2:c[ix(f+(g-f)//2,r+(h-r)//2)]=0
  c[z]=p;c[a]=0
 if p==1 and rc(m[-1])[1]==7:c[m[-1]]=2
 if p==3 and rc(m[-1])[1]==0:c[m[-1]]=4
 return c
def ev(b,s):
 t=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1;f,r=rc(i)
   if p==1:v=100+r*4-(3 if r==0 else 0)
   elif p==3:v=100+(7-r)*4-(3 if r==7 else 0)
   else:v=130+max(0,6-abs(f-3)-abs(r-3))
   t+=v if p<3 else-v
 t=int(t*(1+(24-n)/24))
 return t if s==1 else-t
class A(Exception):pass
def od(b,s,m,y,t=None):
 def k(x):
  v=0
  if t and x==t:v+=100000
  f,r=rc(x[0]);g,h=rc(x[1])
  if abs(g-f)==2:
   j=ix(f+(g-f)//2,r+(h-r)//2);v+=1000+(130 if b[j] in(2,4) else 100)+len(x)*10
  p=b[x[0]]
  if(p==1 and rc(x[-1])[1]==7)or(p==3 and rc(x[-1])[1]==0):v+=500
  if x in KL.get(y,[]):v+=100
  return-v
 return sorted(m,key=k)
def qs(b,s,a,e,d):
 m=gn(b,s)
 if not m:return-100000
 c=[x for x in m if abs(rc(x[1])[0]-rc(x[0])[0])==2]
 if not c:return ev(b,s)
 if d>24:return ev(b,s)
 N[0]+=1
 if N[0]>CP:raise A
 w=-10**9
 for x in od(b,s,c,0):
  v=-qs(ap(b,x),3-s,-e,-a,d+1)
  if v>w:w=v
  if w>a:a=w
  if a>=e:break
 return w
def sr(b,s,a,e,d,y):
 if d==0:return qs(b,s,a,e,0)
 N[0]+=1
 if N[0]>CP:raise A
 k=(tuple(b),s,d);a0=a;bm=None
 if k in TT:
  z,fl,tm=TT[k]
  if fl==0:return z
  if fl==1 and z>=e:return z
  if fl==2 and z<=a:return z
  bm=tm
 m=gn(b,s)
 if not m:return-100000+y
 w=-10**9
 for x in od(b,s,m,y,bm):
  v=-sr(ap(b,x),3-s,-e,-a,d-1,y+1)
  if v>w:w=v;bm=x
  if w>a:a=w
  if a>=e:
   if abs(rc(x[1])[0]-rc(x[0])[0])!=2:
    q=KL.setdefault(y,[])
    if x not in q:q.insert(0,x);del q[2:]
   break
 TT[k]=(w,0 if a0<w<e else 1 if w>=e else 2,bm)
 return w
def best(b,s,lg=None):
 m=lg or gn(b,s)
 if len(m)==1:return m[0]
 N[0]=0;TT.clear();KL.clear();bm=m[0]
 for d in range(1,DC+1):
  try:
   w=-10**9;a=-10**9;bb=bm
   for x in od(b,s,m,0):
    v=-sr(ap(b,x),3-s,-10**9,-a,d-1,1)
    if v>w:w=v;bb=x
    if v>a:a=v
   bm=bb
  except A:break
 return bm
def sq(i):
 f,r=rc(i);return chr(97+f)+str(r+1)
def ps(p):
 q=p.split();mp={'.':0,'b':1,'B':2,'w':3,'W':4}
 return[mp[c] for c in q[0]],1 if q[1]=='b' else 2
def rq(u,pa,o):
 r=urllib.request.Request(u+pa,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'})
 with urllib.request.urlopen(r) as x:return json.load(x)
def nm(s):return[ix(ord(s[i])-97,int(s[i+1])-1)for i in range(0,len(s),2)]
if __name__=="__main__":
 u=os.environ["MAKEFUN_ENV_URL"]
 while True:
  g=rq(u,"/game",{})
  if g.get("status")=="done":break
  if g.get("status")!="your_move":continue
  b,s=ps(g["position"]);lg=[nm(x)for x in g.get("legal_moves")or[]]
  mv=best(b,s,lg)if lg else best(b,s)
  ms="".join(sq(i)for i in mv)
  try:rq(u,"/move",{"game":g["game"],"move":ms})
  except Exception:
   for x in g.get("legal_moves")or[]:
    if x!=ms:
     try:rq(u,"/move",{"game":g["game"],"move":x});break
     except Exception:pass
