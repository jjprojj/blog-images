#!/usr/bin/env python3
"""Gemini 다운로드 원본(PNG 1840x2304 등)에서 우하단 반짝이 워터마크를 잘라내고 4:5 JPG(1600x2000)로 저장.
워터마크: 우측·하단 가장자리에서 약 3.5% 안쪽, 크기 약 4% (1840x2304 기준 약 170px 영역).
사용: ruee_wmcrop.py IN.png OUT.jpg   또는   ruee_wmcrop.py IN_DIR OUT_DIR  (정렬순 01..07.jpg)"""
import sys, os
from PIL import Image
BOTTOM = 0.09   # 하단 9% 제거
def crop(src, dst):
    im = Image.open(src).convert('RGB'); w, h = im.size
    im = im.crop((0, 0, w, int(h * (1 - BOTTOM))))
    w, h = im.size
    tw = int(h * 0.8)
    if tw <= w:
        x = (w - tw) // 2; im = im.crop((x, 0, x + tw, h))
    else:
        th = int(w / 0.8); im = im.crop((0, 0, w, th))
    im.resize((1600, 2000), Image.LANCZOS).save(dst, quality=93)
    return im.size
if __name__ == '__main__':
    a, b = sys.argv[1:3]
    if os.path.isdir(a):
        os.makedirs(b, exist_ok=True)
        fs = sorted(f for f in os.listdir(a) if f.lower().endswith(('.png', '.jpg', '.jpeg', '.webp')))
        for i, f in enumerate(fs, 1):
            print(f, crop(os.path.join(a, f), os.path.join(b, '%02d.jpg' % i)))
    else:
        print(crop(a, b))
