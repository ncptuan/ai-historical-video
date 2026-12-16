#!/usr/bin/env python3
"""Nét vẽ độc lập trên giấy cho chương 03 của PS-01 (thư viện: tools/render/ink.py). Chạy lại được.
Mực đen = dẫn truyện; mực đỏ = ý kiến / câu hỏi gửi người xem / lời rào đón. Mốc giây = từ đầu câu (words.json).
Chạy SAU retime.py/apply_alignment.py, rồi: build_part.py <section> --all"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../../../../../tools/render'))
from ink import Ink
ink = Ink(HERE); L = ink.L
G = ink.group; cam = ink.cam

# 03-2: Swatch -> chiến lược Hayek (lời hãng)
g = G('gSpark', '03-2', h=420)
g.text('03-2', 0.0, 'Swatch', 0, -110, 100, dur=0.5)
g.shape('03-2', 0.5, 'arrow', 0.4, **{'from': [0, -50], 'to': [0, 15]})
g.text('03-2', 0.94, 'chiến lược Hayek', 0, 95, 84, dur=1.0)
g.text('03-2', 1.9, 'lời hãng', 0, 180, 60, 'red', dur=0.5)
g.clear_at('03-3')
cam(['03-2'], 'ink', ['e06', 'gSpark'])

# 03-4: hai cặp người, A ≠ B
g = G('gTeam', '03-4', h=640)
g.text('03-4', 0.0, 'Mock + Müller', 0, -230, 80, dur=0.35)
g.text('03-4', 0.0, 'làm ra', 0, -165, 52, dur=0.3)
g.text('03-4', 0.4, '≠', 0, -80, 90, dur=0.4)
g.text('03-4', 0.4, 'tung ra 1983', 0, 40, 84, dur=0.9)
g.text('03-4', 2.2, 'theo SRF', 0, 115, 60, 'red', dur=0.6)
g.text('03-4', 3.6, 'Hayek + Thomke', 0, 230, 80, dur=1.0)
g.clear_at('03-7')
cam(['03-4'], 'ink', ['e59', 'gTeam'])

# 03-11: ý tưởng của Mock + Müller (theo sách)
g = G('gIdea', '03-11', h=440)
g.text('03-11', 0.7, 'theo một cuốn sách', 0, -150, 60, 'red', dur=1.2)
g.text('03-11', 3.8, 'Mock + Müller', 0, -20, 96, dur=0.7)
g.shape('03-11', 4.5, 'arrow', 0.4, **{'from': [0, 40], 'to': [0, 105]})
g.text('03-11', 4.95, 'ý tưởng', 0, 190, 96, dur=0.5)
g.clear_at('03-12')
cam(['03-11'], 'ink', ['e05', 'gIdea'])
cam(['03-12'], 'ink', ['e41', 'e60'])   # khung cả chân dung Thomke lẫn dòng SRF (review: chân dung bị đẩy ra ngoài)

# 03-16: đa số nguồn 1986 ≠ trang hãng 1985
g = G('gYear', '03-16', h=420)
g.text('03-16', 0.0, 'đa số nguồn: 1986', 0, -110, 72, dur=1.0)
g.text('03-16', 1.0, '≠', 0, 0, 90, dur=0.4)
g.text('03-16', 1.7, 'trang hãng: 1985', 0, 110, 72, dur=1.0)
g.shape('03-16', 2.7, 'wave', 0.4, **{'from': [130, 150], 'to': [250, 147]})
g.clear_at('03-17')
cam(['03-16'], 'ink', ['e39', 'gYear'])

# 03-20..21: câu hỏi gửi người xem (đỏ)
g = G('gQ', '03-20', h=640)
g.text('03-20', 0.1, 'công của Swatch', -40, -270, 96, 'red', dur=1.0)
g.text('03-20', 1.2, '?', 400, -270, 150, 'red', dur=0.4)
g.text('03-21', 0.1, 'Mock + Müller', 0, -100, 84, 'red', dur=0.8)
g.text('03-21', 1.0, '(dưới Thomke)', 0, -40, 48, 'red', dur=0.8)
g.text('03-21', 2.1, '?', 0, 75, 120, 'red', dur=0.4)
g.text('03-21', 2.6, 'chiến lược Hayek', 0, 170, 84, 'red', dur=1.0)
g.text('03-21', 3.6, '(theo hãng)', 0, 230, 48, 'red', dur=0.6)
g.clear_at('03-22')
cam(['03-20', '03-21'])

# 03-22..24: ý kiến của mình (đỏ)
g = G('gCredit', '03-22', h=800)
g.text('03-22', 0.6, 'Mock + Müller', 0, -300, 96, dur=0.9)
g.shape('03-22', 1.8, 'circle', 0.6, 'red', ctr=[0, -320], rx=320, ry=62)
g.text('03-22', 2.3, 'ghi tên trước', 0, -190, 80, 'red', dur=0.7)
g.text('03-23', 2.5, 'ai làm ra sản phẩm?', 0, -60, 78, 'red', dur=1.4)
g.text('03-23', 4.5, 'ai cho nó chỗ ra đời?', 0, 40, 78, 'red', dur=1.5)
g.text('03-24', 0.1, 'Hayek góp gì cho', 0, 170, 76, 'red', dur=1.0)
g.text('03-24', 1.3, 'chiếc đồng hồ?', 0, 250, 76, 'red', dur=0.9)
g.text('03-24', 2.4, '→ chưa rõ', 0, 350, 92, 'red', dur=0.9)
g.clear_at('03-25')
cam(['03-22', '03-23', '03-24'])

# 03-25: lời hãng ≠ SRF
g = G('gCredit2', '03-25', h=520)
g.text('03-25', 0.0, 'hãng: công → Hayek', 0, -150, 80, dur=1.5)
g.text('03-25', 1.6, '≠', 0, -30, 120, dur=0.4)
g.text('03-25', 2.0, 'SRF: Hayek + Thomke', 0, 100, 80, dur=1.4)
g.text('03-25', 3.5, 'tung ra', 0, 200, 64, dur=0.6)
g.clear_at('03-26')
cam(['03-25'])

# 03-26: câu hỏi giả định (đỏ)
g = G('gIf', '03-26', h=700)
g.text('03-26', 0.3, 'giả định:', 0, -270, 90, 'red', dur=0.7)
g.text('03-26', 1.3, 'không hợp nhất', 0, -170, 72, 'red', dur=1.1)
g.text('03-26', 2.7, 'Omega', -220, -60, 72, 'red', dur=0.5)
g.text('03-26', 3.6, 'Longines', 220, -60, 72, 'red', dur=0.7)
g.text('03-26', 4.8, 'ETA ở nhóm Longines', 220, 5, 44, 'red', dur=1.2)
g.text('03-26', 6.7, 'Mock + Müller', 0, 130, 80, 'red', dur=0.9)
g.text('03-26', 7.7, 'có xưởng không?', 0, 250, 88, 'red', dur=0.95)
g.clear_at('03-27')
cam(['03-26'])

# 03-28..29: câu hỏi mở sang chương sau (đỏ, không số)
g = G('gNext', '03-28', h=560)
g.text('03-28', 0.25, 'Swatch', 0, -150, 150, 'red', dur=0.6)
g.text('03-28', 0.9, 'chiếm bao nhiêu %', 0, 0, 76, 'red', dur=0.8)
g.text('03-28', 1.7, 'doanh thu?', 0, 90, 76, 'red', dur=0.9)
g.text('03-29', 1.7, '!', 0, 290, 200, 'red', dur=0.5)
cam(['03-28', '03-29'])

ink.save()
