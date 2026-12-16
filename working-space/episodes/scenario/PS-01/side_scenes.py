"""Hình vẽ tay ở hai rìa bản YouTube của PS-01 (ba hình mỗi chương). Công cụ: working-space/tools/render/module/side_lib.py.
Chữ trong hình chỉ nhắc lại điều chương đã nói; chỉnh hình ở đây rồi chạy lại build_long.py."""
import math
from side_lib import S, bar, ring

def ch1():   # Một nửa ngành biến mất
    s = S()
    # trái: hai cột 12 triệu → 2 triệu (Omega + Tissot, 1974 → 1982)
    base = 800
    bar(s, 150, base, 130, 460); s.text(215, base + 62, '1974', 44); s.text(215, base - 490, '>12 triệu', 48)
    s.p([[300, base - 200], [400, base - 90]], 0.5, 'red', 8); s.p([[360, base - 120], [405, base - 88], [345, base - 70]], 0.3, 'red', 8)
    bar(s, 420, base, 130, 80); s.text(485, base + 62, '1982', 44); s.text(485, base - 110, '~2 triệu', 48)
    s.text(330, 200, 'số đồng hồ bán', 52, 'black', 'center', 0.8); s.text(330, 262, 'nhóm Omega', 52, 'black', 'center', 0.7)
    s.gap(0.4)
    # phải-trên: nửa việc làm biến mất (90.000 người → hơn một nửa mất)
    cx, cy, r = 1590, 270, 120
    s.circ(cx, cy, r, 0.8)
    s.hatch(cx - r + 14, cy - r + 14, cx + 4, cy + r - 14, 20, 0.7, 'red')
    s.p([[cx, cy - r], [cx, cy + r]], 0.3, 'black', 6)
    s.text(cx, cy + r + 70, 'hơn một nửa việc làm', 50, 'red', 'center', 0.9); s.text(cx, cy + r + 128, 'đã mất', 50, 'red', 'center', 0.5)
    s.gap(0.4)
    # phải-dưới: ngân hàng
    bx, by = 1590, 800
    s.p([[bx - 150, by - 30], [bx, by - 130], [bx + 150, by - 30], [bx - 150, by - 30]], 0.6)
    s.p([[bx - 135, by - 5], [bx + 135, by - 5]], 0.3)
    for x in (-95, -32, 32, 95): s.p([[bx + x, by + 10], [bx + x, by + 110]], 0.22)
    s.p([[bx - 150, by + 125], [bx + 150, by + 125]], 0.3)
    s.text(bx, by + 195, 'ngân hàng ở thế khó', 50, 'black', 'center', 0.9)
    return s.I

def ch2():   # Interlaken và ba cái tên núi
    s = S()
    # trái: ba ngọn Eiger – Jungfrau – Mönch, khoanh đỏ Mönch
    base = 760
    s.p([[70, base], [170, base - 280], [250, base - 150], [300, base]], 0.9, 'black', 7)
    s.p([[250, base], [360, base - 420], [440, base - 250], [520, base]], 1.0, 'black', 7)
    s.p([[430, base], [520, base - 330], [600, base - 180], [610, base]], 0.9, 'black', 7)
    s.p([[40, base], [630, base]], 0.4, 'black', 6)
    s.text(170, base + 62, 'Eiger', 44, 'black', 'center', 0.4); s.text(360, base + 62, 'Jungfrau', 44, 'black', 'center', 0.5); s.text(535, base + 122, 'Mönch', 54, 'red', 'center', 0.5)
    s.circ(535, base + 108, 82, 0.6, 'red', 6)
    s.text(330, 210, 'ba phương án', 56, 'black', 'center', 0.9); s.text(330, 274, 'tên mã', 48, 'black', 'center', 0.5)
    s.gap(0.4)
    # phải-trên: hai vòng → một (Mönch = hợp nhất)
    cx, cy = 1590, 270
    s.circ(cx - 85, cy, 80, 0.6); s.circ(cx + 85, cy, 80, 0.6)
    s.p([[cx - 25, cy + 120], [cx - 25, cy + 190]], 0.25, 'red', 8)
    s.p([[cx - 55, cy + 160], [cx - 25, cy + 195], [cx + 5, cy + 160]], 0.25, 'red', 8)
    s.circ(cx, cy + 290, 120, 0.8, 'red', 8)
    s.text(cx, cy + 305, 'hợp nhất', 52, 'red', 'center', 0.7)
    s.gap(0.4)
    # phải-dưới: cổ đông cũ mất chín phần mười vốn
    x0, y0 = 1380, 745
    s.rect(x0, y0, x0 + 420, y0 + 90, 0.7)
    s.hatch(x0 + 42, y0 + 4, x0 + 416, y0 + 86, 22, 0.8, 'red')
    s.text(x0 + 210, y0 + 175, 'cổ đông cũ mất', 50, 'black', 'center', 0.8); s.text(x0 + 210, y0 + 232, '9/10 vốn', 56, 'red', 'center', 0.6)
    return s.I

def ch3():   # Ai làm ra chiếc Swatch?
    s = S()
    # trái: đồng hồ nhựa, 51 linh kiện
    cx, cy, r = 330, 450, 165
    s.circ(cx, cy, r, 1.0, 'black', 8); s.circ(cx, cy, r - 30, 0.6, 'black', 5)
    for h in range(12):
        a = h * math.pi / 6 - math.pi / 2; r0 = (r - 80) if h % 3 == 0 else (r - 64)
        s.p([[cx + r0 * math.cos(a), cy + r0 * math.sin(a)], [cx + (r - 42) * math.cos(a), cy + (r - 42) * math.sin(a)]], 0.1, 'black', 6 if h % 3 == 0 else 4)
    s.p([[cx - 85, cy - r + 8], [cx - 70, cy - r - 150], [cx + 70, cy - r - 150], [cx + 85, cy - r + 8]], 0.5)
    s.p([[cx - 85, cy + r - 8], [cx - 70, cy + r + 150], [cx + 70, cy + r + 150], [cx + 85, cy + r - 8]], 0.5)
    s.p([[cx, cy], [cx + 14, cy - 90]], 0.25, 'black', 8); s.p([[cx, cy], [cx - 70, cy - 40]], 0.25, 'black', 8)
    s.text(cx, 905, 'vỏ nhựa, 51 linh kiện', 52, 'black', 'center', 1.0)
    s.gap(0.4)
    # phải-trên: dấu hỏi đỏ lớn (công của ai?)
    q = [[1500, 175], [1530, 120], [1600, 100], [1670, 130], [1690, 195], [1650, 255], [1600, 300], [1590, 360], [1590, 395]]
    s.p(q, 1.0, 'red', 12); s.circ(1590, 450, 12, 0.3, 'red', 10)
    s.text(1590, 560, 'công của ai?', 58, 'red', 'center', 0.8)
    s.gap(0.4)
    # phải-dưới: bóng đèn ý tưởng
    bx, by = 1590, 780
    s.circ(bx, by, 80, 0.8, 'black', 7)
    s.p([[bx - 38, by + 72], [bx - 38, by + 125], [bx + 38, by + 125], [bx + 38, by + 72]], 0.5)
    s.p([[bx - 38, by + 98], [bx + 38, by + 98]], 0.2, 'black', 5); s.p([[bx - 24, by + 125], [bx - 24, by + 148], [bx + 24, by + 148], [bx + 24, by + 125]], 0.35)
    for a in (-2.4, -1.9, -1.571, -1.24, -0.74): s.p([[bx + 112 * math.cos(a), by + 112 * math.sin(a)], [bx + 150 * math.cos(a), by + 150 * math.sin(a)]], 0.12, 'red', 6)
    s.text(bx, by + 225, 'ý tưởng của ai?', 50, 'black', 'center', 0.9)
    return s.I

def ch4():   # 16%
    s = S()
    # trái: bánh 16%
    cx, cy, r = 330, 440, 180
    s.circ(cx, cy, r, 1.0, 'black', 8)
    a0, a1 = -math.pi / 2, -math.pi / 2 + 0.16 * 2 * math.pi
    s.p([[cx, cy], [cx + r * math.cos(a0), cy + r * math.sin(a0)]], 0.3, 'black', 7)
    s.p([[cx, cy], [cx + r * math.cos(a1), cy + r * math.sin(a1)]], 0.3, 'black', 7)
    wedge = [[cx + r * math.cos(a0 + (a1 - a0) * i / 12) * 0.96, cy + r * math.sin(a0 + (a1 - a0) * i / 12) * 0.96] for i in range(13)]
    s.p([[cx, cy]] + wedge + [[cx, cy]], 0.5, 'red', 5)
    s.hatch(cx + 6, cy - r + 24, cx + r * 0.55, cy - 24, 16, 0.6, 'red', 4)
    s.text(cx, cy + r + 105, '16%', 120, 'red', 'center', 0.8)
    s.text(cx, cy + r + 175, 'doanh thu cả tập đoàn', 48, 'black', 'center', 0.9)
    s.gap(0.4)
    # phải-trên: kính lúp (kiểm lại huyền thoại)
    mx, my = 1560, 215
    s.circ(mx, my, 95, 0.9, 'black', 8); s.circ(mx, my, 75, 0.5, 'black', 4)
    s.p([[mx + 68, my + 68], [mx + 170, my + 170]], 0.4, 'black', 14)
    s.text(1590, 470, 'đo bằng số liệu', 54, 'red', 'center', 0.8)
    s.gap(0.4)
    # phải-dưới: hàng đồng hồ nhựa lớn nhanh ~13 → >200 triệu franc (1980 → 1985)
    s.text(1590, 590, 'hàng đồng hồ nhựa', 48, 'black', 'center', 0.8); s.text(1590, 650, 'triệu franc', 46, 'black', 'center', 0.6)
    base = 960
    bar(s, 1420, base, 110, 55); s.text(1475, base + 56, '1980', 40); s.text(1475, base - 80, '~13', 44)
    s.p([[1550, base - 60], [1625, base - 135]], 0.4, 'red', 8)
    bar(s, 1650, base, 110, 230); s.text(1705, base + 56, '1985', 40); s.text(1705, base - 258, '>200', 44)
    return s.I

def ch5():   # Từ 1.600 xuống 284
    s = S()
    # trái: ba cột 1.600 → 850 → 284
    base = 820
    bar(s, 70, base, 120, 520); s.text(130, base - 548, '1.600', 50); s.text(130, base + 56, 'từng', 40)
    bar(s, 260, base, 120, 277); s.text(320, base - 305, '850', 50); s.text(320, base + 56, '1985', 40)
    bar(s, 450, base, 120, 92, 'red'); s.text(510, base - 120, '284', 52, 'red'); s.text(510, base + 56, '1986', 40)
    s.text(330, 180, 'số mẫu Omega', 54, 'black', 'center', 0.9)
    s.gap(0.4)
    # phải-trên: cây kéo (cắt mẫu)
    cx, cy = 1590, 300
    s.circ(cx - 65, cy + 145, 48, 0.5, 'red', 7); s.circ(cx + 65, cy + 145, 48, 0.5, 'red', 7)
    s.p([[cx - 50, cy + 105], [cx + 95, cy - 130]], 0.4, 'red', 9); s.p([[cx + 50, cy + 105], [cx - 95, cy - 130]], 0.4, 'red', 9)
    s.text(cx, cy + 290, 'cắt mạnh', 56, 'red', 'center', 0.7)
    s.gap(0.4)
    # phải-dưới: đồng xu "có lãi"
    bx, by = 1590, 770
    s.circ(bx, by, 105, 0.8, 'black', 8); s.circ(bx, by, 82, 0.5, 'black', 4)
    s.p([[bx - 42, by], [bx + 42, by]], 0.25, 'red', 10); s.p([[bx, by - 42], [bx, by + 42]], 0.25, 'red', 10)
    s.text(bx, by + 190, 'Omega có lãi', 54, 'black', 'center', 0.8); s.text(bx, by + 250, 'năm 1986', 50, 'black', 'center', 0.6)
    return s.I

def ch0(): return []   # intro/outtro: chỉ giấy trơn
SCENES = {'00': ch0, '01': ch1, '02': ch2, '03': ch3, '04': ch4, '05': ch5}
SCENES = {'01': ch1, '02': ch2, '03': ch3, '04': ch4, '05': ch5}
