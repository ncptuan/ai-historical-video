"""Hình vẽ tay ở hai rìa bản YouTube của PS-02 (ba hình mỗi chương). Công cụ: working-space/tools/render/module/side_lib.py.
Chữ trong hình chỉ nhắc lại điều chương đã nói; chỉnh hình ở đây rồi chạy lại build_long.py."""
import math
from side_lib import S

def dial(s, cx, cy, r, d=0.5):   # mặt đồng hồ phác, không tả mẫu cụ thể
    s.circ(cx, cy, r, d, 'black', 7)
    for h in range(4):
        a = h * math.pi / 2
        s.p([[cx + (r - 22) * math.cos(a), cy + (r - 22) * math.sin(a)], [cx + (r - 8) * math.cos(a), cy + (r - 8) * math.sin(a)]], 0.06, 'black', 5)
    s.p([[cx, cy], [cx + r * 0.1, cy - r * 0.55]], 0.12, 'black', 6); s.p([[cx, cy], [cx - r * 0.42, cy - r * 0.22]], 0.12, 'black', 6)

def person(s, x, y, d=0.2, c='black'):
    s.circ(x, y, 18, d * 0.5, c, 6)
    s.p([[x - 30, y + 75], [x - 24, y + 36], [x, y + 24], [x + 24, y + 36], [x + 30, y + 75]], d * 0.5, c, 6)

def ch1():   # Mất toà nhà, mất quyền sở hữu, mất tên
    s = S()
    # trái: mặt đồng hồ, tên Lange bị gạch
    cx, cy, r = 330, 480, 230
    s.text(330, 165, 'lập năm 1845', 56, 'black', 'center', 0.7)
    s.circ(cx, cy, r, 1.0, 'black', 8); s.circ(cx, cy, r - 24, 0.6, 'black', 4)
    s.p([[cx, cy + 40], [cx + 15, cy + 150]], 0.2, 'black', 7); s.p([[cx, cy + 40], [cx + 90, cy + 75]], 0.2, 'black', 7)
    s.text(cx, cy - 40, 'A. Lange & Söhne', 48, 'black', 'center', 0.9)
    s.p([[cx - 200, cy - 52], [cx + 200, cy - 64]], 0.5, 'red', 11)
    s.text(cx, 815, 'tên biến khỏi', 54, 'red', 'center', 0.6); s.text(cx, 880, 'mặt số', 54, 'red', 'center', 0.4)
    s.gap(0.4)
    # phải-trên: trục sáu năm
    x = 1350
    s.p([[x, 140], [x, 440]], 0.5, 'black', 7)
    for y, year, what in ((170, '1945', 'bom phá toà nhà'), (290, '1948', 'bị tịch thu'), (410, '1951', 'gộp vào GUB')):
        s.circ(x, y, 14, 0.2, 'red', 8)
        s.text(x + 35, y + 16, year, 52, 'black', 'left', 0.3)
        s.text(x + 165, y + 16, what, 46, 'black', 'left', 0.5)
    s.gap(0.4)
    # phải-dưới: ở lại hay chạy?
    person(s, 1590, 610, 0.5)
    s.p([[1540, 700], [1430, 775]], 0.3, 'black', 8); s.p([[1435, 740], [1430, 775], [1468, 780]], 0.2, 'black', 8)
    s.p([[1640, 700], [1750, 775]], 0.3, 'red', 8); s.p([[1745, 740], [1750, 775], [1712, 780]], 0.2, 'red', 8)
    s.text(1430, 845, 'ở lại?', 56, 'black', 'center', 0.5); s.text(1750, 845, 'chạy?', 56, 'red', 'center', 0.5)
    s.text(1590, 940, 'tháng 11/1948:', 46, 'black', 'center', 0.6); s.text(1590, 1000, 'sang Tây Đức', 52, 'red', 'center', 0.6)
    return s.I

def ch2():   # Lời từ chối, và bắt đầu lại
    s = S()
    # trái: nhà máy GUB, Blümlein nói không
    base = 640
    s.p([[90, base], [90, base - 200], [190, base - 270], [190, base - 200], [290, base - 270], [290, base - 200], [390, base - 270], [390, base - 200], [470, base - 200], [480, base - 340], [530, base - 340], [540, base], [90, base]], 1.4, 'black', 7)
    for x in (130, 230, 330, 430): s.rect(x, base - 130, x + 55, base - 75, 0.2)
    s.text(315, 225, 'GUB', 80, 'black', 'center', 0.5)
    s.text(315, base + 70, 'gần 2.000 người', 54, 'black', 'center', 0.8)
    s.text(315, 850, 'KHÔNG', 110, 'red', 'center', 0.6)
    s.p([[150, 885], [480, 870]], 0.3, 'red', 12)
    s.text(315, 975, 'theo Blümlein', 44, 'black', 'center', 0.6)
    s.gap(0.4)
    # phải-trên: tờ đăng ký
    s.p([[1430, 130], [1700, 130], [1750, 180], [1750, 440], [1430, 440], [1430, 130]], 0.9)
    s.p([[1700, 130], [1700, 180], [1750, 180]], 0.2)
    s.text(1590, 250, 'Lange Uhren', 52, 'black', 'center', 0.6); s.text(1590, 310, 'GmbH', 52, 'black', 'center', 0.3)
    s.text(1590, 400, '7.12.1990', 52, 'red', 'center', 0.6)
    s.text(1590, 510, 'đăng ký lại', 50, 'black', 'center', 0.6)
    s.gap(0.4)
    # phải-dưới: đội đầu tiên
    for row, y in enumerate((620, 740)):
        for i in range(5): person(s, 1410 + i * 90, y, 0.16)
    s.text(1590, 910, 'khoảng một chục người', 46, 'black', 'center', 0.8)
    s.text(1590, 975, 'chưa có đồng hồ để bán', 46, 'red', 'center', 0.8)
    return s.I

def ch3():   # Bốn mẫu, và hãng thuộc về ai
    s = S()
    # trái: bốn mẫu đầu tiên (mặt số phác giống nhau, không tả hình dáng thật)
    s.text(330, 165, '24.10.1994', 64, 'red', 'center', 0.6); s.text(330, 230, 'bốn mẫu đầu tiên', 52, 'black', 'center', 0.7)
    for cx, cy, name in ((190, 400, 'Lange 1'), (470, 400, 'Tourbillon'), (190, 735, 'Saxonia'), (470, 735, 'Arkade')):
        dial(s, cx, cy, 95)
        s.text(cx, cy + 160, name, 50, 'black', 'center', 0.4)
    s.text(470, 600, 'Pour le Mérite', 42, 'black', 'center', 0.4)
    s.text(330, 970, 'hình phác', 36, 'black', 'center', 0.3)
    s.gap(0.4)
    # phải-trên: 90% / 10%
    cx = 1590; x0, x1, y0, y1 = 1380, 1800, 220, 350
    s.text(cx, 160, 'năm 2000', 56, 'black', 'center', 0.5)
    s.rect(x0, y0, x1, y1, 0.8)
    cut = x0 + 0.9 * (x1 - x0)
    s.p([[cut, y0], [cut, y1]], 0.3, 'black', 7)
    s.hatch(x0 + 6, y0 + 6, cut - 6, y1 - 6, 22, 0.8, 'red')
    s.text(cx, 440, 'Richemont: 90%', 58, 'red', 'center', 0.6); s.text(cx, 510, 'gia đình Lange: 10%', 50, 'black', 'center', 0.7)
    s.gap(0.4)
    # phải-dưới: nghiêng về (theo mình)
    s.text(1590, 660, '2003: cả hãng', 50, 'black', 'center', 0.6); s.text(1590, 720, 'về Richemont', 50, 'black', 'center', 0.5)
    s.p([[1420, 760], [1760, 760]], 0.3, 'black', 6)
    s.text(1590, 830, 'theo mình:', 46, 'red', 'center', 0.4)
    s.text(1590, 895, 'tên, tinh thần: gia đình', 46, 'red', 'center', 0.8)
    s.text(1590, 960, 'quyền sở hữu: không', 46, 'red', 'center', 0.8)
    return s.I

SCENES = {'01': ch1, '02': ch2, '03': ch3}
