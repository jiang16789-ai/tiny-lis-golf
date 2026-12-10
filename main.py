import bisect,glob;c,=glob.glob('/input/*')
g=open(c.replace('in','out'),'w')
for n in list(open(c))[2::2]:
 b=[]
 for a in map(int,n.split()):s=bisect.bisect(b,a-1);b[s:s+1]=a,
 print(len(b),file=g)