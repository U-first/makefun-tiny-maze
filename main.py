import os
f=os.listdir('/input')[0];d=open('/input/'+f).read().split();i=1;o=[]
for _ in range(int(d[0])):
 R,C=map(int,d[i:i+2]);g=''.join(d[i+2:i+2+R]);i+=2+R
 q=[g.index('S')];v={q[0]:0};a=-1
 while q:
  x=q.pop(0)
  if g[x]=='E':a=v[x];break
  for p in x+1,x-1,x+C,x-C:
   if 0<=p<R*C and g[p]!='#'and p not in v and abs(p%C-x%C)+abs(p//C-x//C)==1:v[p]=v[x]+1;q+=[p]
 o+=[str(a)]
open('/output/'+f[:-3]+'.out','w').write('\n'.join(o)+'\n')
