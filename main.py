import os
a=os.environ.get
p=a("MAKEFUN_INPUT_DIR","/input")
n=os.listdir(p)[0]
L=iter(open(p+"/"+n).read().split())
o=[]
for _ in range(int(next(L))):
 r,c=int(next(L)),int(next(L));w=c+1
 g=bytearray(("#".join(next(L)for _ in range(r))+"#"*-~w).encode())
 s=g.find(83);e=g.find(69);g[s]=35;q=[s];d=0
 while q and g[e]>35:
  d+=1;q=[v for u in q for v in(u-1,u+1,u-w,u+w)if g[v]>35 and not g.__setitem__(v,35)]
 o+=str(-1 if g[e]>35 else d),
open(a("MAKEFUN_OUTPUT_DIR","/output")+"/"+n[:-3]+".out","w").write("\n".join(o))
