from bisect import*
import os
f=os.listdir('/input')[0]
g=map(int,open('/input/'+f).read().split())
o=''
for _ in range(next(g)):
 d=[]
 for _ in range(next(g)):
  x=next(g);j=bisect_left(d,x);d[j:j+1]=[x]
 o+=f'{len(d)}\n'
open('/output/'+f[:-2]+'out','w').write(o)