#!/bin/bash
# save.sh <toolresult> <name>  -> raw1080/<name>.jpg (resized 1080x1350) + preview p.jpg
python3 /tmp/ruee/dec.py "$1" /tmp/ruee/new_$2.jpg >/dev/null
python3 - "$2" <<'P'
import sys
from PIL import Image
n=sys.argv[1]
im=Image.open(f'/tmp/ruee/new_{n}.jpg').resize((1080,1350),Image.LANCZOS)
im.save(f'/tmp/ruee/raw1080/{n}.jpg',quality=93); im.resize((540,675)).save('/tmp/ruee/p.jpg')
P
