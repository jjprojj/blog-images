import sys,json,re,base64
f,out=sys.argv[1],sys.argv[2]
s=open(f).read()
m=re.search(r'base64,([A-Za-z0-9+/=]+)',s)
open(out,'wb').write(base64.b64decode(m.group(1)))
print(len(m.group(1)))
