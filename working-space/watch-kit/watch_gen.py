#!/usr/bin/env python3
"""Parametric chronograph, one SVG file PER COMPONENT + a composite.
  python3 watch_gen.py models/<model>.json [out_dir]     (default out_dir: out/<model>)
Writes <out_dir>/parts/NN_name.svg (same canvas, transparent -> they stack) and <out_dir>/watch.svg.
No brand logo, no brand text.
"""
import math, sys, json, os

W, H = 1000, 1500
CX, CY = 500, 750

DEFS = '''<defs>
<linearGradient id="steel" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f7f8f9"/><stop offset=".35" stop-color="#b4babf"/><stop offset=".55" stop-color="#eceef0"/><stop offset="1" stop-color="#868c92"/></linearGradient>
<linearGradient id="steelh" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8d9298"/><stop offset=".3" stop-color="#eef0f1"/><stop offset=".6" stop-color="#b9bec3"/><stop offset="1" stop-color="#7d838a"/></linearGradient>
<linearGradient id="brushed" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#c3c8cc"/><stop offset=".5" stop-color="#e2e5e7"/><stop offset="1" stop-color="#b3b9be"/></linearGradient>
<radialGradient id="dialg" cx=".4" cy=".35" r=".9"><stop offset="0" stop-color="DIALHI"/><stop offset="1" stop-color="DIALLO"/></radialGradient>
<filter id="sh" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="10" stdDeviation="14" flood-opacity=".35"/></filter>
</defs>'''


def pol(r, deg, cx=CX, cy=CY):
    a = math.radians(deg - 90)
    return cx + r * math.cos(a), cy + r * math.sin(a)


def n(x):
    return f"{x:.2f}"


def ln(p1, p2, **kw):
    attrs = " ".join(f'{k.replace("_", "-")}="{v}"' for k, v in kw.items())
    return f'<line x1="{n(p1[0])}" y1="{n(p1[1])}" x2="{n(p2[0])}" y2="{n(p2[1])}" {attrs}/>'


# ---------- components: each returns an SVG fragment ----------
def bracelet(p):
    bw, R = p["bracelet_w"], p["case_r"]
    o = []
    for side in (-1, 1):
        y_in = CY + side * (R - 20)
        y_end = CY + side * 1000
        rows = int(abs(y_end - y_in) // 92) + 1
        for i in range(rows):
            y0 = y_in + side * i * 92
            y1 = y0 + side * 86
            wtop = bw / 2 - i * 0.6
            # center brushed link
            cw = wtop * 0.50
            o.append(f'<rect x="{n(CX-cw)}" y="{n(min(y0,y1))}" width="{n(2*cw)}" height="86" rx="10" fill="url(#brushed)" stroke="#6b7076" stroke-width="2.5"/>')
            # polished side links
            for s in (-1, 1):
                x0 = CX + s * cw + (4 if s > 0 else -4 - (wtop - cw - 4))
                o.append(f'<rect x="{n(x0)}" y="{n(min(y0,y1))}" width="{n(wtop-cw-4)}" height="86" rx="12" fill="url(#steelh)" stroke="#5c6166" stroke-width="2.5"/>')
    return "\n".join(o)


def lugs(p):
    R, bw = p["case_r"], p["bracelet_w"]
    hw = bw / 2
    # slim, angular lug (top-left); mirrored into 4 corners
    A = (CX - R * 0.90, CY - R * 0.36)
    B = (CX - R * 0.74, CY - R * 0.70)
    C = (CX - hw - 26, CY - R - 36)
    D = (CX - hw + 4, CY - R - 36)
    E = (CX - hw + 4, CY - R + 70)
    F = (CX - R * 0.40, CY - R * 0.80)
    pts = " ".join(f"{n(x)},{n(y)}" for x, y in (A, B, C, D, E, F))
    hl = f"M{n(B[0]+6)} {n(B[1]+6)} L{n(C[0]+8)} {n(C[1]+8)}"
    o = []
    for sx, sy in ((1, 1), (-1, 1), (1, -1), (-1, -1)):
        o.append(f'<g transform="translate({CX} {CY}) scale({sx} {sy}) translate({-CX} {-CY})">'
                 f'<polygon points="{pts}" fill="url(#steel)" stroke="#555b60" stroke-width="3.5" stroke-linejoin="round"/>'
                 f'<path d="{hl}" fill="none" stroke="#fff" stroke-opacity=".75" stroke-width="5" stroke-linecap="round"/>'
                 f'</g>')
    return "\n".join(o)


def case(p):
    R = p["case_r"]
    return (f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="url(#steel)" stroke="#4d5257" stroke-width="4" filter="url(#sh)"/>'
            f'<circle cx="{CX}" cy="{CY}" r="{R-10}" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="3"/>')


def crown_pushers(p):
    R = p["case_r"]
    o = []

    def knurled(cx, cy, ang, length, width, flare=1.0):
        # cylinder drawn along direction `ang` from (cx,cy) outward, with knurl ridges across it
        g = [f'<g transform="translate({n(cx)} {n(cy)}) rotate({n(ang-90)})">']
        g.append(f'<rect x="0" y="{-width/2}" width="{length}" height="{width}" rx="8" fill="url(#steelv2)" stroke="#555b60" stroke-width="3"/>')
        k = 7
        for i in range(1, k):
            x = length * i / k
            g.append(f'<line x1="{n(x)}" y1="{-width/2+3}" x2="{n(x)}" y2="{width/2-3}" stroke="#555b60" stroke-width="3"/>')
        g.append('</g>')
        return "".join(g)

    o.append('<defs><linearGradient id="steelv2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f1f3f4"/><stop offset=".5" stop-color="#9ea4a9"/><stop offset="1" stop-color="#dfe2e4"/></linearGradient></defs>')
    # crown guards (shoulders) around the crown at 3 o'clock: two wedges
    gx = CX + R - 30
    for s in (-1, 1):
        o.append(f'<path d="M{gx} {CY+s*40} L{gx+58} {CY+s*52} L{gx+78} {CY+s*52} L{gx+78} {CY+s*70} L{gx+4} {CY+s*86} Z" fill="url(#steel)" stroke="#555b60" stroke-width="3.5" stroke-linejoin="round"/>')
    # crown: big knurled screw-down crown
    o.append(f'<g>'
             f'<rect x="{gx+36}" y="{CY-56}" width="{20}" height="112" rx="6" fill="url(#steelv2)" stroke="#555b60" stroke-width="3"/>'
             f'<rect x="{gx+52}" y="{CY-64}" width="62" height="128" rx="14" fill="url(#steelv2)" stroke="#555b60" stroke-width="3.5"/>')
    for i in range(1, 9):
        yy = CY - 64 + i * 128 / 9
        o.append(f'<line x1="{gx+54}" y1="{n(yy)}" x2="{gx+112}" y2="{n(yy)}" stroke="#555b60" stroke-width="3"/>')
    o.append('</g>')
    # pushers at ~2 and 4 o'clock: screw-down knurled caps on a tube
    for ang in ((62, 118) if p.get('pushers', True) else ()):
        x, y = pol(R - 6, ang)
        o.append(f'<g transform="translate({n(x)} {n(y)}) rotate({ang-90})">'
                 f'<rect x="0" y="-18" width="34" height="36" fill="url(#steelv2)" stroke="#555b60" stroke-width="3"/>'
                 f'<rect x="30" y="-30" width="50" height="60" rx="10" fill="url(#steelv2)" stroke="#555b60" stroke-width="3.5"/>')
        for i in range(1, 7):
            xx = 30 + i * 50 / 7
            o.append(f'<line x1="{n(xx)}" y1="-28" x2="{n(xx)}" y2="28" stroke="#555b60" stroke-width="3"/>')
        o.append('</g>')
    return "\n".join(o)


def bezel(p):
    if p.get('bezel_type') == 'dive':
        return bezel_dive(p)
    return bezel_tachy(p)


def bezel_tachy(p):
    R, dr = p["case_r"], p["dial_r"]
    outer = R - 14
    inner = dr + 6
    mid = (outer + inner) / 2
    ink = p["bezel_ink"]
    o = [f'<circle cx="{CX}" cy="{CY}" r="{outer}" fill="{p["bezel_ceramic"]}" stroke="#3a3d41" stroke-width="3"/>',
         f'<circle cx="{CX}" cy="{CY}" r="{inner}" fill="url(#steel)" stroke="#555b60" stroke-width="3"/>']
    # tachymeter: angle (deg from 12, clockwise) = 21600 / N, N from 400 down to 60
    big = [400, 300, 240, 200, 180, 160, 150, 140, 130, 120, 110, 100, 95, 90, 85, 80, 75, 70, 65, 60]
    ticks = sorted(set(list(range(60, 100, 5)) + list(range(100, 200, 10)) + list(range(200, 400, 20)) + [240, 300, 400]))
    for N in ticks:
        a = 21600 / N
        o.append(ln(pol(outer - 3, a), pol(outer - 10, a), stroke=ink, stroke_width=3))
    # triangle marker at every numeral
    for N in big:
        a = 21600 / N
        x1, y1 = pol(inner + 6, a); x2, y2 = pol(inner + 6, a - 1.6); x3, y3 = pol(inner + 15, a)
        # small dot next to numeral
    for N in big:
        a = 21600 / N
        x, y = pol(mid - 5, a)
        o.append(f'<text x="{n(x)}" y="{n(y)}" transform="rotate({n(a)} {n(x)} {n(y)})" text-anchor="middle" dominant-baseline="central" '
                 f'font-family="Helvetica Neue, Arial, sans-serif" font-size="20" font-weight="600" fill="{ink}">{N}</text>')
    # "UNITS PER HOUR" along the top arc (just left of 12 -> 12)
    rr = mid - 5
    o.append(f'<defs><path id="topArc" d="M{n(pol(rr,10)[0])} {n(pol(rr,10)[1])} A{n(rr)} {n(rr)} 0 0 1 {n(pol(rr,46)[0])} {n(pol(rr,46)[1])}"/></defs>'
             f'<text font-family="Helvetica Neue, Arial, sans-serif" font-size="19" font-weight="600" letter-spacing="3" fill="{ink}" dominant-baseline="central">'
             f'<textPath href="#topArc" startOffset="50%" text-anchor="middle">UNITS PER HOUR</textPath></text>')
    return "\n".join(o)


def bezel_dive(p):
    """Rotating 60-minute dive bezel: coin-edge steel ring, coloured insert, triangle+pearl at 12,
    ticks for minutes 1-14, bars at 5-min marks, numerals 10..50."""
    R, dr = p["case_r"], p["dial_r"]
    ink = p["bezel_ink"]
    outer_ins = R - 24          # outer edge of the insert
    inner_ins = dr + 8          # inner edge of the insert
    mid = (outer_ins + inner_ins) / 2
    o = [f'<circle cx="{CX}" cy="{CY}" r="{R-2}" fill="url(#steel)" stroke="#4d5257" stroke-width="3"/>']
    # coin-edge knurl on the steel ring
    for i in range(120):
        a = i * 3
        o.append(ln(pol(R - 2, a), pol(R - 19, a), stroke="#5c6166", stroke_width=5))
        o.append(ln(pol(R - 3, a + 1.5), pol(R - 17, a + 1.5), stroke="#f2f4f5", stroke_width=2))
    o.append(f'<circle cx="{CX}" cy="{CY}" r="{outer_ins+1}" fill="#3b4045"/>')
    o.append(f'<circle cx="{CX}" cy="{CY}" r="{outer_ins-2}" fill="{p["bezel_ceramic"]}"/>')
    o.append(f'<circle cx="{CX}" cy="{CY}" r="{inner_ins}" fill="url(#steel)" stroke="#555b60" stroke-width="3"/>')
    # minute ticks 1..14 (every minute) and bars at 5-minute marks
    for m in range(1, 60):
        a = m * 6
        if m % 5 == 0:
            if m % 10 == 0:
                continue  # numerals drawn instead
            o.append(ln(pol(mid + 20, a), pol(mid - 20, a), stroke=ink, stroke_width=9))
        elif m < 15:
            o.append(ln(pol(mid + 20, a), pol(mid - 8, a), stroke=ink, stroke_width=4))
    for m in (10, 20, 30, 40, 50):
        a = m * 6
        x, y = pol(mid, a)
        o.append(f'<text x="{n(x)}" y="{n(y)}" transform="rotate({n(a)} {n(x)} {n(y)})" text-anchor="middle" dominant-baseline="central" '
                 f'font-family="Helvetica Neue, Arial, sans-serif" font-size="34" font-weight="600" fill="{ink}">{m}</text>')
    # triangle at 12 with a pearl
    t1, t2, t3 = pol(mid - 24, -9), pol(mid - 24, 9), pol(mid + 26, 0)
    tp = [pol(mid - 26, 0), pol(mid + 28, -7.5), pol(mid + 28, 7.5)]
    o.append(f'<polygon points="{" ".join(n(x)+","+n(y) for x,y in tp)}" fill="{ink}"/>')
    px, py = pol(mid + 17, 0)
    o.append(f'<circle cx="{n(px)}" cy="{n(py)}" r="9" fill="#f4f1e4" stroke="#8d9298" stroke-width="2"/>')
    return "\n".join(o)


def dial(p):
    dr, ink = p["dial_r"], p["ink"]
    o = [f'<circle cx="{CX}" cy="{CY}" r="{dr}" fill="url(#dialg)"/>']
    for i in range(300):
        a = i * 1.2
        major = i % 5 == 0
        o.append(ln(pol(dr - 8, a), pol(dr - (24 if major else 16), a), stroke=ink, stroke_width=3 if major else 1.4))
    o.append(f'<circle cx="{CX}" cy="{CY}" r="{dr-8}" fill="none" stroke="{ink}" stroke-width="1.5"/>')
    return "\n".join(o)


def indices(p):
    if p.get('indices_type') == 'dive':
        return indices_dive(p)
    return indices_baton(p)


def indices_baton(p):
    dr = p["dial_r"]
    o = []

    def off(a, r, dw):
        x, y = pol(r, a)
        px, py = pol(1, a + 90, 0, 0)
        return (x + px * dw, y + py * dw)

    for h in range(12):
        a = h * 30
        if h in (3, 9, 6):
            r0, r1, w = dr * 0.70, dr * 0.80, 13
            poly = [off(a, r0, -w/2), off(a, r0, w/2), off(a, r1, w/2), off(a, r1, -w/2)]
            inner = [off(a, r0+4, -w/2+3.5), off(a, r0+4, w/2-3.5), off(a, r1-4, w/2-3.5), off(a, r1-4, -w/2+3.5)]
        else:
            r0, r1, w = dr * 0.58, dr * 0.76, 17
            tip = r1 + 6
            k = r0 + (tip - r0) * 0.80  # taper covers only the last 20% of the length
            poly = [off(a, r0, -w/2), off(a, r0, w/2), off(a, k, w/2), off(a, tip, w*0.12), off(a, tip, -w*0.12), off(a, k, -w/2)]
            ki = r0 + 5 + (tip - 5 - r0 - 5) * 0.80
            inner = [off(a, r0+5, -w/2+4), off(a, r0+5, w/2-4), off(a, ki, w/2-4), off(a, tip-5, w*0.06), off(a, tip-5, -w*0.06), off(a, ki, -w/2+4)]
        pts = " ".join(f"{n(x)},{n(y)}" for x, y in poly)
        o.append(f'<polygon points="{pts}" fill="url(#steel)" stroke="#555b60" stroke-width="2.5" stroke-linejoin="round"/>')
        pts2 = " ".join(f"{n(x)},{n(y)}" for x, y in inner)
        o.append(f'<polygon points="{pts2}" fill="#f3f4ee"/>')
    return "\n".join(o)


def indices_dive(p):
    """Triangle at 12, bars at 6 and 9, round dots elsewhere; none at 3 when there is a date window."""
    dr = p["dial_r"]
    o = []
    lume = "#f1ecd6"
    rim = "#aeb4b9"

    def off(a, r, dw):
        x, y = pol(r, a)
        px, py = pol(1, a + 90, 0, 0)
        return (x + px * dw, y + py * dw)
    for h in range(12):
        a = h * 30
        if h == 3 and p.get("date"):
            continue
        if h == 0:
            outer = [off(a, dr * 0.60, -30), off(a, dr * 0.60, 30), off(a, dr * 0.88, 0)]
            # point toward centre: base at the outside
            outer = [off(a, dr * 0.92, -30), off(a, dr * 0.92, 30), off(a, dr * 0.64, 0)]
            inn = [off(a, dr * 0.89, -23), off(a, dr * 0.89, 23), off(a, dr * 0.69, 0)]
            o.append(f'<polygon points="{" ".join(n(x)+","+n(y) for x,y in outer)}" fill="{rim}" stroke="#7d838a" stroke-width="3" stroke-linejoin="round"/>')
            o.append(f'<polygon points="{" ".join(n(x)+","+n(y) for x,y in inn)}" fill="{lume}" stroke-linejoin="round"/>')
        elif h in (3, 6, 9):
            r0, r1, w = dr * 0.70, dr * 0.90, 30
            outer = [off(a, r0, -w/2), off(a, r0, w/2), off(a, r1, w/2), off(a, r1, -w/2)]
            inn = [off(a, r0+5, -w/2+5), off(a, r0+5, w/2-5), off(a, r1-5, w/2-5), off(a, r1-5, -w/2+5)]
            o.append(f'<polygon points="{" ".join(n(x)+","+n(y) for x,y in outer)}" fill="{rim}" stroke="#7d838a" stroke-width="3" stroke-linejoin="round"/>')
            o.append(f'<polygon points="{" ".join(n(x)+","+n(y) for x,y in inn)}" fill="{lume}"/>')
        else:
            x, y = pol(dr * 0.80, a)
            o.append(f'<circle cx="{n(x)}" cy="{n(y)}" r="19" fill="{rim}" stroke="#7d838a" stroke-width="3"/>')
            o.append(f'<circle cx="{n(x)}" cy="{n(y)}" r="14" fill="{lume}"/>')
    return "\n".join(o)


def date_window(p):
    if not p.get("date"):
        return ""
    dr = p["dial_r"]
    cx, cy = CX + dr * 0.76, CY
    return (f'<rect x="{n(cx-30)}" y="{n(cy-26)}" width="60" height="52" fill="#f7f7f4" stroke="#aeb4b9" stroke-width="5"/>'
            f'<text x="{n(cx)}" y="{n(cy+2)}" text-anchor="middle" dominant-baseline="central" font-family="Helvetica Neue, Arial, sans-serif" font-size="34" font-weight="600" fill="#111">15</text>'
            f'<rect x="{n(cx-37)}" y="{n(cy-34)}" width="74" height="68" rx="10" fill="#ffffff" fill-opacity=".22" stroke="#e7eaec" stroke-width="3"/>')


def subdials(p):
    if not p.get("subs"):
        return ""
    sr = p["sub_r"]
    o = []
    for dx, dy, kind in p["subs"]:
        sx, sy = CX + dx, CY + dy
        o.append(f'<circle cx="{sx}" cy="{sy}" r="{sr+3}" fill="#9aa0a5"/>')
        o.append(f'<circle cx="{sx}" cy="{sy}" r="{sr}" fill="#f6f6f2"/>')
        # thick black ring with white graduation
        o.append(f'<circle cx="{sx}" cy="{sy}" r="{sr-12}" fill="none" stroke="#141517" stroke-width="22"/>')
        ticks = {"sec": 60, "min": 30, "hr": 12}[kind]
        for i in range(ticks):
            a = i * 360 / ticks
            major = (i % 5 == 0) if kind == "sec" else (i % 5 == 0) if kind == "min" else True
            o.append(ln(pol(sr - 1, a, sx, sy), pol(sr - (8 if major else 4), a, sx, sy), stroke="#fff", stroke_width=2.5 if major else 1.4))
        ang = {"sec": 35, "min": 190, "hr": 330}[kind]
        o.append(ln((sx, sy), pol(sr - 24, ang, sx, sy), stroke="#8e8159", stroke_width=5, stroke_linecap="round"))
        o.append(f'<circle cx="{sx}" cy="{sy}" r="7" fill="#8e8159"/>')
    return "\n".join(o)


def hands(p):
    if p.get('hands_type') == 'mercedes':
        return hands_mercedes(p)
    return hands_baton(p)


def hands_baton(p):
    dr = p["dial_r"]
    pose = p["hands_pose"]
    o = []

    def at(a, r, dw):
        x, y = pol(r, a)
        px, py = pol(1, a + 90, 0, 0)
        return (x + px * dw, y + py * dw)

    def baton(a, length, w, tail):
        # baton: parallel sides, square end, same width from base to tip
        poly = [at(a, -tail, -w/2), at(a, -tail, w/2), at(a, length, w/2), at(a, length, -w/2)]
        pts = " ".join(f"{n(x)},{n(y)}" for x, y in poly)
        o.append(f'<polygon points="{pts}" fill="url(#steel)" stroke="#3f4448" stroke-width="3" stroke-linejoin="miter"/>')
        core = [at(a, 8, -w/2+7), at(a, 8, w/2-7), at(a, length-8, w/2-7), at(a, length-8, -w/2+7)]
        pts = " ".join(f"{n(x)},{n(y)}" for x, y in core)
        o.append(f'<polygon points="{pts}" fill="#f4f5ec"/>')
    baton(pose["hour"], dr * 0.62, 30, 24)
    baton(pose["minute"], dr * 0.92, 26, 24)
    a = pose["chrono"]
    o.append(ln(pol(-80, a), pol(dr * 0.90, a), stroke="#111214", stroke_width=5))
    o.append(f'<circle cx="{n(pol(-62, a)[0])}" cy="{n(pol(-62, a)[1])}" r="9" fill="#111214"/>')
    o.append(f'<circle cx="{CX}" cy="{CY}" r="20" fill="url(#steel)" stroke="#3f4448" stroke-width="3"/>')
    o.append(f'<circle cx="{CX}" cy="{CY}" r="7" fill="#111214"/>')
    return "\n".join(o)


def hands_mercedes(p):
    """Dive-watch hands: hour hand with a ring + three-spoke star, wide sword minute hand,
    thin seconds hand with a lollipop. Pose from hands_pose (chrono key = seconds)."""
    dr = p["dial_r"]
    pose = p["hands_pose"]
    lume = "#f1ecd6"
    o = []

    def at(a, r, dw):
        x, y = pol(r, a)
        px, py = pol(1, a + 90, 0, 0)
        return (x + px * dw, y + py * dw)

    def poly(pts, fill, stroke="#3f4448", sw=3):
        o.append(f'<polygon points="{" ".join(n(x)+","+n(y) for x,y in pts)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>')
    # minute: straight shaft, short sharp tip
    a = pose["minute"]; L = dr * 0.90; w = 30
    poly([at(a, -26, -w/3), at(a, -26, w/3), at(a, 0, w/2), at(a, L * 0.84, w/2), at(a, L, 0), at(a, L * 0.84, -w/2), at(a, 0, -w/2)], "url(#steel)")
    poly([at(a, 10, -w/6-1), at(a, 10, w/6+1), at(a, L * 0.80, w/6+1), at(a, L * 0.90, 0), at(a, L * 0.80, -w/6-1)], lume, stroke=lume, sw=1)
    # hour: narrow shaft, ring at ~0.34 dr, short tip
    a = pose["hour"]; L = dr * 0.58; rr = 30; rc = dr * 0.34
    poly([at(a, -26, -9), at(a, -26, 9), at(a, rc - rr, 12), at(a, L * 0.92, 12), at(a, L, 0), at(a, L * 0.92, -12), at(a, rc - rr, -12)], "url(#steel)")
    cx, cy = pol(rc, a)
    o.append(f'<circle cx="{n(cx)}" cy="{n(cy)}" r="{rr}" fill="url(#steel)" stroke="#3f4448" stroke-width="3"/>')
    o.append(f'<circle cx="{n(cx)}" cy="{n(cy)}" r="{rr-7}" fill="{lume}"/>')
    for k in (0, 120, 240):       # Mercedes star spokes
        o.append(ln((cx, cy), pol(rr - 7, a + k, cx, cy), stroke="#8d9298", stroke_width=5))
    # seconds: thin hand, lollipop, counterweight tail
    a = pose["chrono"]
    o.append(ln(pol(-60, a), pol(dr * 0.90, a), stroke="#d9dcdf", stroke_width=5))
    lx, ly = pol(dr * 0.68, a)
    o.append(f'<circle cx="{n(lx)}" cy="{n(ly)}" r="12" fill="{lume}" stroke="#d9dcdf" stroke-width="4"/>')
    tx, ty = pol(-44, a)
    o.append(f'<circle cx="{n(tx)}" cy="{n(ty)}" r="9" fill="#d9dcdf"/>')
    o.append(f'<circle cx="{CX}" cy="{CY}" r="16" fill="url(#steel)" stroke="#3f4448" stroke-width="3"/>')
    o.append(f'<circle cx="{CX}" cy="{CY}" r="6" fill="#111214"/>')
    return "\n".join(o)


def glare(p):
    dr = p["dial_r"]
    return (f'<path d="M{CX-dr*0.82} {CY-dr*0.32} A{dr} {dr} 0 0 1 {CX+dr*0.22} {CY-dr*0.96} '
            f'A{dr*1.35} {dr*1.35} 0 0 0 {CX-dr*0.82} {CY-dr*0.32} Z" fill="#fff" fill-opacity=".14"/>')


PARTS = [("bracelet", bracelet), ("lugs", lugs), ("case", case), ("crown_pushers", crown_pushers),
         ("bezel", bezel), ("dial", dial), ("date_window", date_window), ("indices", indices),
         ("subdials", subdials), ("hands", hands), ("glare", glare)]


def wrap(p, body, bg=False):
    defs = DEFS.replace("DIALHI", p["dial_hi"]).replace("DIALLO", p["dial_lo"])
    bgrect = f'<rect width="{W}" height="{H}" fill="{p["bg"]}"/>' if bg else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{defs}{bgrect}{body}</svg>'


def main(model, out):
    p = json.load(open(model))
    os.makedirs(f"{out}/parts", exist_ok=True)
    body = []
    for i, (name, fn) in enumerate(PARTS, 1):
        frag = fn(p)
        if not frag.strip():
            continue  # this model has no such part (e.g. no date window); numbering stays stable
        open(f"{out}/parts/{i:02d}_{name}.svg", "w").write(wrap(p, frag))
        body.append(f'<g id="{name}">{frag}</g>')
    open(f"{out}/watch.svg", "w").write(wrap(p, "\n".join(body), bg=True))
    print("parts:", [f"{i:02d}_{nm}" for i, (nm, _) in enumerate(PARTS, 1)])


if __name__ == "__main__":
    model = sys.argv[1]
    default_out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", os.path.splitext(os.path.basename(model))[0])
    main(model, sys.argv[2] if len(sys.argv) > 2 else default_out)
