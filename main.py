import glob,bisect
f,=glob.glob('/input/*')
w=open(f.replace('in','out'),'w').write
for s in[*open(f)][2::2]:
 d=[]
 for x in map(int,s.split()):i=bisect.bisect_left(d,x);d[i:i+1]=x,
 w(f'{len(d)}\n')