import os
f=os.listdir('/input')[0];a=iter(open('/input/'+f).read().split());o='';n=next
for _ in range(int(n(a))):
 r=int(n(a));w=int(n(a))+2;g='#'*w+''.join(f'#{n(a)}#'for _ in range(r))+'#'*w;d={g.find('S'):0};q=list(d)
 for x in q:
  for y in x+1,x-1,x+w,x-w:
   if g[y]!='#'and y not in d:d[y]=d[x]+1;q+=[y]
 o+=f"{d.get(g.find('E'),-1)}\n"
open('/output/'+f[:-3]+'.out','w').write(o)
