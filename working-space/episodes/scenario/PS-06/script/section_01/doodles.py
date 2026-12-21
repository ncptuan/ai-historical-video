#!/usr/bin/env python3
"""Nét vẽ độc lập trên giấy cho chương 01 của PS-06 (thư viện: tools/render/ink.py). Chạy lại được.
Mực đen = dẫn truyện; mực đỏ = ý kiến / câu hỏi của mình. Mốc giây lấy từ words.json qua W().
Chạy SAU retime.py/apply_alignment.py, rồi: build_part.py <section> --stills ..."""
import os, sys, json, re, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../../../../../tools/render'))
from ink import Ink
ink = Ink(HERE); L = ink.L
G = ink.group; cam = ink.cam
WORDS = json.load(open(os.path.join(HERE, 'words.json')))

def _n(s):
    return unicodedata.normalize('NFC', re.sub(r'[^\w]', '', s.lower()))

def W(line, word, nth=0, lead=0.1):
    """giây từ đầu câu của từ `word` (lần thứ nth) trừ lead; không thấy thì 0.5."""
    f = os.path.basename(L[line]['audio']['file'])
    hits = [w for w in WORDS[f]['words'] if _n(w['w']) == _n(word)]
    if len(hits) <= nth:
        print('!! không thấy', line, word); return 0.5
    return round(max(0.0, hits[nth]['start'] - lead), 2)

# ---- 01-1: câu hỏi mở đầu, bàn trống ----
# chủ kênh (2026-12-21): 0-4 s không được trắng -> nhà máy ngay giây 0.2, bánh răng, dấu hỏi, rồi chữ
g = G('gA', '01-1', h=440)
g.icon('01-1', 0.2, 'factory', (-250, -90), dur=1.1, sc=1.15)
g.icon('01-1', 1.4, 'gear', (-40, -70), dur=0.9, r=48)
g.icon('01-1', 2.5, 'question', (230, -90), dur=0.9, c='red', sc=1.2)
g.text('01-1', W('01-1', 'thôi'), 'ngừng bán = ?', 0, 100, 96, 'red')
g.shape('01-1', W('01-1', 'xảy') , 'wave', 0.7, 'red', **{'from': [-300, 155], 'to': [300, 148]})
g.clear_at('01-2')

# ---- 01-9: Nivarox, hẹn quay lại cuối tập (đỏ), dưới ảnh e09 ----
g = G('gB', '01-9', h=240)
g.text('01-9', W('01-9', 'Niverock'), 'Nivarox', -250, -40, 66, 'red')
g.shape('01-9', W('01-9', 'quay'), 'arrow', 0.7, 'red', **{'from': [-110, -40], 'to': [70, -40]})
g.text('01-9', W('01-9', 'cuối', 1), 'cuối tập', 250, -40, 66, 'red')
g.clear_at('01-10')
cam(['01-9'], 'ink', ['e09', 'gB'])

# ---- 01-17: ETA giảm giao đánh vào Sellita (đỏ), dưới ba ảnh ----
g = G('gC', '01-17', h=260)
g.text('01-17', W('01-17', 'giảm'), 'ETA giảm giao', -270, -40, 64, 'red')
g.shape('01-17', W('01-17', 'đánh'), 'arrow', 0.7, 'red', **{'from': [-30, -40], 'to': [100, -40]})
g.text('01-17', W('01-17', 'Solita'), 'Sellita', 270, -40, 66, 'red')
g.clear_at('01-18')
cam(['01-17'], 'ink', ['e69', 'gC'])

# ---- 01-20: thoả thuận riêng, mốc 2011 -> 2013, bàn trống ----
g = G('gD', '01-20', h=360)
g.text('01-20', W('01-20', 'Hai'), '2011', -280, -110, 90)
g.shape('01-20', W('01-20', 'sau'), 'timeline', 0.8, 'black', **{'from': [-330, -35], 'to': [330, -35], 'ticks': [0.07, 0.93]})
g.text('01-20', W('01-20', 'sau') + 0.8, '2013', 280, -110, 90)
g.icon('01-20', W('01-20', 'thỏa'), 'document', (-410, 105), dur=0.9, sc=0.6)
g.text('01-20', W('01-20', 'thỏa'), 'thoả thuận riêng', 0, 80, 62)
g.shape('01-20', W('01-20', 'lộ'), 'wave', 0.7, 'black', **{'from': [-230, 118], 'to': [230, 112]})
g.clear_at('01-21')

# ---- 01-22: ba lý do, dưới ảnh e33 ----
g = G('gE', '01-22', h=220)
g.text('01-22', W('01-22', 'lý'), '3 lý do', 0, 0, 90)
g.shape('01-22', W('01-22', 'do'), 'wave', 0.5, 'black', **{'from': [-150, 45], 'to': [150, 40]})
g.clear_at('01-23')
cam(['01-22'], 'ink', ['e33', 'gE'])

# ---- 01-30: chỉ là đề nghị (đỏ), dưới ảnh e46 ----
g = G('gF', '01-30', h=260)
g.text('01-30', W('01-30', 'đề'), 'chỉ là đề nghị', 0, -30, 78, 'red')
g.shape('01-30', W('01-30', 'chưa'), 'wave', 0.7, 'red', **{'from': [-260, 20], 'to': [260, 14]})
g.icon('01-30', W('01-30', 'đề'), 'document', (-410, 20), dur=0.8, sc=0.6)
g.shape('01-30', W('01-30', 'chưa') + 0.4, 'cross', 0.5, 'red', r=[-445, -15, -375, 55])
g.text('01-30', W('01-30', 'chưa') + 0.3, 'chưa thi hành', 0, 90, 60, 'red')
g.clear_at('01-31')
cam(['01-30'], 'ink', ['e46', 'gF'])

# ---- 01-34: ngừng sớm = dùng vị thế để ép, dưới ảnh e19 ----
g = G('gG', '01-34', h=340)
g.icon('01-34', 0.2, 'factory', (0, -125), dur=0.9, sc=0.6)
g.text('01-34', W('01-34', 'ngừng'), 'ngừng sớm', -250, -30, 66)
g.text('01-34', W('01-34', 'là'), '=', -30, -30, 70)
g.text('01-34', W('01-34', 'vị'), 'dùng vị thế để ép', 230, -30, 56)
g.shape('01-34', W('01-34', 'ép'), 'wave', 0.6, 'black', **{'from': [20, 15], 'to': [440, 10]})
g.clear_at('01-35')
cam(['01-34'], 'ink', ['e19', 'gG'])

# ---- 01-35: chọn khách, đúng không? (đỏ), bàn trống ----
g = G('gH', '01-35', h=320)
g.text('01-35', W('01-35', 'chọn'), 'chọn khách', 0, -40, 96, 'red')
g.text('01-35', W('01-35', 'đúng'), 'đúng không?', 0, 80, 84, 'red')
g.icon('01-35', W('01-35', 'chọn'), 'scales', (-390, 0), dur=1.0, c='red', sc=0.8)
g.icon('01-35', W('01-35', 'đúng') + 0.3, 'question', (390, 30), dur=0.8, c='red', sc=0.8)
g.clear_at('01-36')

# ---- 01-38..40: ý kiến của mình, ba dòng xếp chồng dưới hai ảnh ----
g = G('gI', '01-38', h=360)
g.text('01-38', W('01-38', 'không'), 'không có đáp án sạch', 0, -110, 64, 'red')
g.text('01-39', W('01-39', 'Quyền'), 'quyền chọn khách: có thật', 0, 0, 56, 'red')
g.text('01-40', W('01-40', 'nguồn'), 'nguồn của cả ngành', -170, 110, 52, 'red')
g.shape('01-40', W('01-40', 'nghĩa'), 'arrow', 0.5, 'red', **{'from': [60, 110], 'to': [160, 110]})
g.text('01-40', W('01-40', 'nghĩa') + 0.3, 'nghĩa vụ', 290, 110, 56, 'red')
g.clear_at('01-41')
cam(['01-38', '01-39', '01-40'], 'ink', ['e33@2', 'gI'])

# ---- 01-41..43: ba câu hỏi chốt chương, bàn trống ----
g = G('gJ', '01-41', h=420)
g.text('01-41', W('01-41', 'nghiêng'), 'cuối tập: mình nghiêng về…', 0, -140, 56, 'red')
g.text('01-42', W('01-42', 'thỏa'), 'thoả thuận? đến mức nào?', 0, 0, 56, 'red')
g.icon('01-42', W('01-42', 'thỏa'), 'document', (-420, 0), dur=0.8, sc=0.6)
g.icon('01-42', W('01-42', 'mức'), 'question', (420, 0), dur=0.7, c='red', sc=0.7)
g.text('01-43', W('01-43', 'ai'), 'ai thắng?', 0, 130, 90, 'red')
g.icon('01-43', 0.2, 'person', (-340, 130), dur=0.8, sc=0.7)
g.icon('01-43', 0.9, 'person', (340, 130), dur=0.8, sc=0.7)
cam(['01-41', '01-42', '01-43'], 'ink', ['gJ'])

ink.save()
