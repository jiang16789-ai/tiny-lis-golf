import bisect,glob;d,=glob.glob('/input/*')
g=open(d.replace('in','out'),'w')
for n in list(open(d))[2::2]:
 c=[]
 for a in map(int,n.split()):i=bisect.bisect(c,a-1);c[i:i+1]=a,
 print(len(c),file=g)