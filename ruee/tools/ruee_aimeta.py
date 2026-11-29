"""JPEG에 IPTC 'AI 생성(trainedAlgorithmicMedia)' XMP 표시를 넣는다. 사용: python3 ruee_aimeta.py 폴더또는파일 ..."""
import sys, glob, os
NS = b'http://ns.adobe.com/xap/1.0/\x00'
XMP = ('<?xpacket begin="﻿" id="W5M0MpCehiHzreSzNTczkc9d"?>'
 '<x:xmpmeta xmlns:x="adobe:ns:meta/"><rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">'
 '<rdf:Description rdf:about="" xmlns:Iptc4xmpExt="http://iptc.org/std/Iptc4xmpExt/2008-02-29/">'
 '<Iptc4xmpExt:DigitalSourceType>http://cv.iptc.org/newscodes/digitalsourcetype/trainedAlgorithmicMedia</Iptc4xmpExt:DigitalSourceType>'
 '</rdf:Description></rdf:RDF></x:xmpmeta><?xpacket end="w"?>').encode('utf-8')
def tag(p):
    b = open(p, 'rb').read()
    if NS in b[:4000]: return False
    seg = b'\xff\xe1' + (len(NS) + len(XMP) + 2).to_bytes(2, 'big') + NS + XMP
    pos = 2
    if b[2:4] == b'\xff\xe0': pos = 4 + int.from_bytes(b[4:6], 'big')
    open(p, 'wb').write(b[:pos] + seg + b[pos:]); return True
for a in sys.argv[1:]:
    for p in (glob.glob(os.path.join(a, '*.jpg')) if os.path.isdir(a) else [a]): print(p, tag(p))
