import glob,bisect as b
p=glob.glob('/input/*')[0]
a=[*map(int,open(p).read().split())]
i=1;o=''
while a[i:]:
 d=[];n=a[i];i+=1
 for v in a[i:i+n]:k=b.bisect_left(d,v);d[k:k+1]=v,
 i+=n;o+=f'{len(d)}\n'
open(f'/output{p[6:-3]}.out','w').write(o)
