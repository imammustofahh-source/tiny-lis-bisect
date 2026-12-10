import os,glob,bisect as b
def s(d):
 a=map(int,d.split());o=''
 for _ in[0]*next(a,0):
  t=[]
  for _,x in zip([0]*next(a),a):
   j=b.bisect_left(t,x);t[j:j+1]=x,
  o+=f'{len(t)}\n'
 return o
I,O=[os.getenv(f'MAKEFUN_{x}PUT_DIR',f'/{x.lower()}put')for x in('IN','OUT')];f=glob.glob(I+'/*.in')
if f:
 os.makedirs(O,exist_ok=True)
 for p in f:open(O+p[len(I):-3]+'.out','w').write(s(open(p).read()))
else:print(s(open(0).read()),end='')
