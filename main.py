import os
f=os.listdir('/input')[0]
L=open('/input/'+f).read().split()
i=1;o=[]
while L[i:]:
 r,c=map(int,L[i:i+2]);i+=2;s='#'.join(L[i:i+r]);i+=r;c+=1;G={k for k,x in enumerate(s)if'#'<x};q={s.find('S')};e=s.find('E');G-=q;d=0
 while q and e in G:q={u+z for u in q for z in(1,-1,c,-c)}&G;G-=q;d+=1
 o+=str(-(e in G)or d),
open('/output/'+f[:-2]+'out','w').write('\n'.join(o))
