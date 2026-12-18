#!/usr/bin/env python3
"""So sánh hai thư mục ảnh cùng tên (ví dụ khung hình render trên Mac và trên Linux).
Dùng: <python có Pillow và numpy> compare_images.py <thư_mục_A> <thư_mục_B> [thư_mục_ảnh_lệch]
Với mỗi ảnh chung: cỡ ảnh, độ lệch trung bình mỗi kênh (0 đến 255), % điểm ảnh lệch hơn 16 và hơn 48.
Có thư mục thứ ba thì lưu ảnh lệch (khuếch đại 4 lần) vào đó. Chỉ báo cáo, thoát mã 0."""
import sys, os
import numpy as np
from PIL import Image

A, B = sys.argv[1], sys.argv[2]
out = sys.argv[3] if len(sys.argv) > 3 else None
names = sorted(set(os.listdir(A)) & set(os.listdir(B)))
names = [n for n in names if n.lower().endswith(('.jpg', '.jpeg', '.png'))]
print(f'ảnh chung: {len(names)} (chỉ có ở A: {len(set(os.listdir(A)) - set(os.listdir(B)))}, chỉ có ở B: {len(set(os.listdir(B)) - set(os.listdir(A)))})')
if out: os.makedirs(out, exist_ok=True)
for n in names:
    a = Image.open(os.path.join(A, n)).convert('RGB'); b = Image.open(os.path.join(B, n)).convert('RGB')
    if a.size != b.size:
        print(f'{n}: KHÁC CỠ {a.size} và {b.size}'); continue
    d = np.abs(np.asarray(a, dtype=np.int16) - np.asarray(b, dtype=np.int16))
    m = d.max(axis=2)
    print(f'{n}: {a.size[0]}x{a.size[1]}; lệch trung bình {d.mean():.2f}/255; điểm ảnh lệch >16: {100 * (m > 16).mean():.2f}%; >48: {100 * (m > 48).mean():.2f}%')
    if out: Image.fromarray(np.clip(d * 4, 0, 255).astype('uint8')).save(os.path.join(out, 'diff_' + n))
