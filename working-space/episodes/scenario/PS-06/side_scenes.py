"""Hình vẽ tay ở hai rìa bản YouTube của PS-06 (ba hình mỗi chương). Công cụ: working-space/tools/render/module/side_lib.py.
Chữ trong hình chỉ nhắc lại điều chương đã nói; chỉnh hình ở đây rồi chạy lại build_long.py."""
import math
from side_lib import S, bar, ring

def ch1():   # Swatch có quyền ngừng bán bộ máy ETA không?
    s = S()
    # trái: bánh "khoảng 80%" (theo một tờ báo 2011)
    cx, cy, r = 330, 440, 180
    s.circ(cx, cy, r, 1.0, 'black', 8)
    a0, a1 = -math.pi / 2, -math.pi / 2 + 0.8 * 2 * math.pi
    s.p([[cx, cy], [cx + r * math.cos(a0), cy + r * math.sin(a0)]], 0.3, 'black', 7)
    s.p([[cx, cy], [cx + r * math.cos(a1), cy + r * math.sin(a1)]], 0.3, 'black', 7)
    wedge = [[cx + r * 0.96 * math.cos(a1 + (a0 + 2 * math.pi - a1) * i / 12), cy + r * 0.96 * math.sin(a1 + (a0 + 2 * math.pi - a1) * i / 12)] for i in range(13)]
    rest = [[cx + r * 0.96 * math.cos(a0 + (a1 - a0) * i / 24), cy + r * 0.96 * math.sin(a0 + (a1 - a0) * i / 24)] for i in range(25)]
    s.p([[cx, cy]] + rest + [[cx, cy]], 0.6, 'red', 6)
    s.text(cx, cy + r + 105, '~80%', 110, 'red', 'center', 0.8)
    s.text(cx, cy + r + 170, 'thương hiệu dùng ETA', 48, 'black', 'center', 0.8)
    s.text(cx, cy + r + 225, '(theo một tờ báo 2011)', 44, 'black', 'center', 0.7)
    s.gap(0.4)
    # phải-trên: hai mốc ngừng bán
    x0 = 1400
    s.text(1590, 130, 'Swatch định ngừng bán', 48, 'red', 'center', 0.8)
    s.p([[x0, 270], [x0 + 380, 270]], 0.5, 'black', 7)
    s.circ(x0 + 40, 270, 22, 0.3, 'red', 8); s.circ(x0 + 340, 270, 22, 0.3, 'red', 8)
    s.text(x0 + 40, 200, 'cuối 2012', 46, 'black', 'center', 0.6); s.text(x0 + 40, 355, 'bộ máy ETA', 42, 'black', 'center', 0.6)
    s.text(x0 + 340, 200, 'cuối 2014', 46, 'black', 'center', 0.6); s.text(x0 + 340, 355, 'Nivarox', 42, 'black', 'center', 0.5)
    s.gap(0.4)
    # phải-dưới: bảng "không bán" + câu hỏi COMCO
    bx, by = 1590, 740
    s.rect(bx - 150, by - 100, bx + 150, by + 60, 0.7)
    s.p([[bx - 150, by - 100], [bx + 150, by + 60]], 0.3, 'red', 9); s.p([[bx + 150, by - 100], [bx - 150, by + 60]], 0.3, 'red', 9)
    s.text(bx, by + 150, 'COMCO phải trả lời', 52, 'black', 'center', 0.9)
    s.text(bx, by + 210, 'được ngừng không?', 52, 'red', 'center', 0.7)
    return s.I

def ch2():   # Lộ trình cắt dần 75 → 65 → 55
    s = S()
    # trái: ba cột 75 → 65 → 55 (so với mức TB 2009–2011)
    base = 800
    bar(s, 70, base, 120, 450); s.text(130, base - 478, '75%', 52); s.text(130, base + 56, '2 năm đầu', 36)
    bar(s, 260, base, 120, 390); s.text(320, base - 418, '65%', 52); s.text(320, base + 56, 'tiếp', 40)
    bar(s, 450, base, 120, 330, 'red'); s.text(510, base - 358, '55%', 52, 'red'); s.text(510, base + 56, 'tiếp', 40)
    s.text(330, 170, 'ETA giao ít dần', 54, 'black', 'center', 0.9); s.text(330, 230, 'so với 2009–2011', 46, 'black', 'center', 0.6)
    s.gap(0.4)
    # phải-trên: ETA xuống, Sellita lên (khoảng)
    s.text(1590, 130, 'ETA: phần bán ra', 48, 'black', 'center', 0.8)
    base = 420
    bar(s, 1380, base, 100, 210); s.text(1430, base - 238, '8–9/10', 40); s.text(1430, base + 50, '2010', 38)
    bar(s, 1500, base, 100, 100, 'red'); s.text(1550, base - 128, '3–4/10', 40, 'red'); s.text(1550, base + 50, '2019', 38)
    s.text(1760, base - 70, 'Sellita', 44, 'black', 'center', 0.5); s.text(1760, base - 20, '1–2 → 5–6', 40, 'red', 'center', 0.5)
    s.text(1590, base + 105, 'COMCO chỉ công bố khoảng', 42, 'black', 'center', 0.7)
    s.gap(0.4)
    # phải-dưới: 700.000 bộ máy đặt ít đi (theo lời Swatch)
    bx, by = 1590, 770
    s.circ(bx, by, 85, 0.7, 'black', 7); s.circ(bx, by, 22, 0.3, 'black', 6)
    for a in (0, 1.05, 2.1, 3.14, 4.2, 5.25):
        s.p([[bx + 85 * math.cos(a), by + 85 * math.sin(a)], [bx + 115 * math.cos(a), by + 115 * math.sin(a)]], 0.12, 'black', 9)
    s.text(bx, by + 190, 'khách đặt ít hơn', 50, 'black', 'center', 0.8)
    s.text(bx, by + 250, '700.000 bộ máy', 52, 'red', 'center', 0.7)
    s.text(bx, by + 305, '(theo lời Swatch)', 44, 'black', 'center', 0.5)
    return s.I

def ch3():   # Swatch có quyền ngừng bán không?
    s = S()
    # trái: 16.12.2019 tạm đình chỉ → 13.7.2020 quyết định cuối
    x0 = 120
    s.rect(x0, 200, x0 + 420, 330, 0.6); s.text(x0 + 210, 285, '16.12.2019', 56, 'black', 'center', 0.7)
    s.text(x0 + 210, 390, 'tạm đình chỉ', 50, 'red', 'center', 0.7)
    s.p([[x0 + 210, 430], [x0 + 210, 560]], 0.4, 'black', 7); s.p([[x0 + 175, 525], [x0 + 210, 565], [x0 + 245, 525]], 0.25, 'black', 7)
    s.rect(x0, 600, x0 + 420, 730, 0.6); s.text(x0 + 210, 685, '13.7.2020', 56, 'black', 'center', 0.7)
    s.text(x0 + 210, 790, 'quyết định cuối', 50, 'red', 'center', 0.7)
    s.text(x0 + 210, 850, 'được ngừng giao', 50, 'black', 'center', 0.7)
    s.gap(0.4)
    # phải-trên: cán cân, hai cách đếm
    cx, cy = 1590, 300
    s.p([[cx, cy - 100], [cx, cy + 90]], 0.4, 'black', 8); s.p([[cx - 70, cy + 95], [cx + 70, cy + 95]], 0.3, 'black', 8)
    s.p([[cx - 190, cy - 70], [cx + 190, cy - 100]], 0.5, 'black', 8)
    s.p([[cx - 190, cy - 70], [cx - 240, cy + 30], [cx - 140, cy + 30], [cx - 190, cy - 70]], 0.5)
    s.p([[cx + 190, cy - 100], [cx + 140, cy], [cx + 240, cy], [cx + 190, cy - 100]], 0.5)
    s.text(cx - 190, cy + 90, 'ETA', 40, 'black', 'center', 0.3); s.text(cx + 190, cy + 90, 'Sellita', 40, 'black', 'center', 0.3)
    s.text(cx, cy + 190, 'ai thống lĩnh? hai cách đếm', 44, 'red', 'center', 0.8)
    s.text(cx, cy + 245, 'ETA ~6–7/10 nếu tính tự dùng', 40, 'black', 'center', 0.7)
    s.gap(0.4)
    # phải-dưới: lò xo cân bằng Nivarox + dấu hỏi
    bx, by = 1590, 770
    pts = [[bx - 110 + i * 7, by + 60 * math.sin(i * 0.5) * (1 - i / 60)] for i in range(0, 32)]
    s.p(pts, 1.0, 'black', 6)
    s.p([[bx + 70, by - 70], [bx + 90, by - 100], [bx + 130, by - 95], [bx + 135, by - 60], [bx + 105, by - 35], [bx + 100, by - 10]], 0.5, 'red', 8)
    s.text(bx, by + 140, 'lò xo cân bằng Nivarox', 46, 'black', 'center', 0.8)
    s.text(bx, by + 200, 'ai sẽ trả lời?', 52, 'red', 'center', 0.6)
    return s.I

def ch0(): return []   # intro/outtro: chỉ giấy trơn
SCENES = {'00': ch0, '01': ch1, '02': ch2, '03': ch3}
