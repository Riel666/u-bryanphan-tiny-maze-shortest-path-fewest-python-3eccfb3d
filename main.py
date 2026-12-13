import os
n,=os.listdir('/input')
t=open('/input/'+n).read().split()[1:]
O=open('/output/'+n[:-2]+'out','w')
while t:
 r,c=map(int,t[:2]);w=c+1
 g=list('#'*w+'#'.join(t[2:2+r])+'#'*w);t=t[2+r:]
 f={g.index('S')};e=g.index('E');d=0
 while f and e not in f:
  d+=1
  for x in f:g[x]='#'
  f={x+k for x in f for k in(1,-1,w,-w)if g[x+k]!='#'}
 print(d*(e in f)or-1,file=O)
