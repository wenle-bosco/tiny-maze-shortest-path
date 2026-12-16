from glob import*
f,=glob('/input/*')
t=open(f).read().split()[1:]
o=open('/output/'+f[7:-2]+'out','w')
while t:
 r,c=map(int,t[:2]);w=c+1;g=[*'#'*w+'#'.join(t[2:2+r])+'#'*w];t=t[2+r:];f={g.index('S')};e=g.index('E');d=0
 while f and e not in f:
  for x in f:g[x]='#'
  f={x+d for x in f for d in(-1,1,-w,w)if g[x+d]>'#'};d+=1
 print(d*(e in f)or-1,file=o)
