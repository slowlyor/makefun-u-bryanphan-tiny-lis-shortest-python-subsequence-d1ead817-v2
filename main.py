import os
from bisect import*
f=os.listdir('/input')[0]
a=[*map(int,open('/input/'+f).read().split())]
i=1
o=[]
for _ in[0]*a[0]:
 d=[]
 for v in a[i+1:i+a[i]+1]:
  j=bisect_left(d,v);d[j:j+1]=[v]
 i+=a[i]+1
 o+=str(len(d)),
open('/output/'+f[:-2]+'out','w').write('\n'.join(o))
