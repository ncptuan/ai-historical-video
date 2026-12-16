"""Chung cho các script của channel-publish-pack: tìm gốc dự án, đường dẫn tập, chương, đo thời lượng."""
import os, re, sys, subprocess, json

def project_root():
    here = os.path.dirname(os.path.abspath(__file__))
    for start in (here, os.getcwd()):
        d = start
        while d != os.path.dirname(d):
            if os.path.isdir(os.path.join(d, 'working-space', 'episodes')): return d
            d = os.path.dirname(d)
    die('không tìm thấy gốc dự án (thư mục chứa working-space/episodes)')

def die(msg):
    print(msg, file=sys.stderr); sys.exit(1)

def paths(ep):
    ws = os.path.join(project_root(), 'working-space')
    return dict(ws=ws, script=os.path.join(ws, 'episodes', 'scenario', ep, 'script'), evidence=os.path.join(ws, 'episodes', 'evidences', ep),
                outline=os.path.join(ws, 'episodes', 'scenario', ep, 'outline.md'), out=os.path.join(ws, 'publish', 'media', ep),
                intro=os.path.join(ws, 'publish', 'module', 'intro', 'intro.mp4'), font=os.path.join(ws, 'tools', 'render', 'assets', 'PatrickHand.ttf'))

def sections(ep):
    p = paths(ep)['script']
    if not os.path.isdir(p): die(f'không có thư mục kịch bản: {p}')
    return sorted(d for d in os.listdir(p) if re.fullmatch(r'section_\d+', d))

def duration(f):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True)
    if r.returncode or not r.stdout.strip(): die(f'ffprobe không đọc được {f}')
    return float(r.stdout.strip())

def chapter_names(ep):
    """Tên chương tạm trong bảng của outline.md: dòng '| 1 | Tên | ...'. Trả {số: tên}."""
    f = paths(ep)['outline']; names = {}
    if os.path.exists(f):
        for l in open(f, encoding='utf-8'):
            m = re.match(r'\|\s*(\d+)\s*\|\s*([^|]+?)\s*\|', l)
            if m: names.setdefault(int(m.group(1)), m.group(2))
    return names
