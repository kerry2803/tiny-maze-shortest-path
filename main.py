import os
i='/input/'
n=os.listdir(i)[0]
f=open('/output/'+n,'w')
t=open(i+n).read().split()[1:]
while t:
 R,w=map(int,t[:2]);w+=1;g='#'.join(t[2:R+2])+'#'*w;t=t[R+2:]
 d={g.find('S'):0};q=[*d]
 for x in q:
  for y in x-1,x+1,x-w,x+w:
   if g[y]!='#'and y not in d:d[y]=d[x]+1;q+=y,
 f.write(f"{d.get(g.find('E'),-1)}\n")