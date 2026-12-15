from bisect import*;from glob import*
f,=glob('/input/*');o=open(f'/output/{f[7:-2]}out','w');n=next
a=map(int,open(f).read().split())
for _ in[0]*n(a):
 d=[]
 for x in map(n,[a]*n(a)):i=bisect(d,x-1);d[i:i+1]=x,
 print(len(d),file=o)