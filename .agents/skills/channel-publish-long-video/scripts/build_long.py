#!/usr/bin/env -S uv run
# /// script
# requires-python = ">=3.11"
# ///
"""Dựng video dài YouTube (16:9, 1920×1080) của một tập: intro + các chương + outtro -> working-space/publish/media/{ID}/long/video.mp4.
Chương dọc (section_NN/video.mp4) được đặt giữa khung ngang, hai rìa có hình vẽ tay (episodes/scenario/{ID}/side_scenes.py).
Intro và outtro luôn render mới trong lần chạy này (tên kênh từ channel_infomation.json, tagline từ long/title.txt); file dùng chung
publish/module/{intro,outtro}/*.mp4 được khôi phục như cũ khi xong. In một JSON ra stdout; lỗi thì một dòng ra stderr, exit 1."""
import argparse, concurrent.futures as cf, importlib.util, json, re, shutil, subprocess, sys, tempfile, time
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]
WS = REPO / 'working-space'
RENDER = WS / 'tools' / 'render'
MODULE = WS / 'publish' / 'module'
OUT_SIZE = '1920,1080'
TAGLINE_MAX = 28   # ký tự mỗi dòng tagline (trang intro không tự xuống dòng)


def die(msg: str):
    sys.stderr.write(' '.join(str(msg).split())[:600] + '\n')
    sys.exit(1)


def run(*a) -> str:
    r = subprocess.run([str(x) for x in a], capture_output=True, text=True)
    if r.returncode:
        tail = (r.stderr or r.stdout).strip().splitlines()[-3:]
        die(f"lệnh lỗi ({Path(str(a[0])).name} {' '.join(str(x) for x in a[1:3])}): {' / '.join(tail)}")
    return r.stdout.strip()


def probe(f) -> dict:
    j = json.loads(run('ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type,width,height,pix_fmt,color_range,duration:format=duration', '-of', 'json', f))
    v = next((s for s in j['streams'] if s['codec_type'] == 'video'), None)
    a = next((s for s in j['streams'] if s['codec_type'] == 'audio'), None)
    return {'v': v, 'a': a, 'dur': float(j['format']['duration']), 'size': f"{v['width']},{v['height']}" if v else None}


def episode_id(arg: str) -> str:
    m = re.search(r'scenario/([^/]+)', str(Path(arg).resolve())) if Path(arg).exists() else None
    return m.group(1) if m else Path(arg).name


def split_tagline(title: str, limit: int = TAGLINE_MAX) -> str:
    """Title -> 'Dòng 1|Dòng 2' (ngắt ở khoảng trắng gần giữa). ValueError khi một dòng vượt `limit`."""
    t = ' '.join(title.split())
    if len(t) <= limit:
        return t
    sp = [i for i, c in enumerate(t) if c == ' ']
    if not sp:
        raise ValueError(t)
    i = min(sp, key=lambda i: abs(i - len(t) / 2))
    a, b = t[:i], t[i + 1:]
    if len(a) > limit or len(b) > limit:
        raise ValueError(t)
    return f'{a}|{b}'


def stamp_label(sec: float) -> str:
    sec = int(sec)
    return f'{sec // 60}:{sec % 60:02d}'


def description_stamps(text: str) -> list[int]:
    """Mốc 'm:ss' ở đầu dòng của description.txt (giây)."""
    out = []
    for line in text.splitlines():
        m = re.match(r'\s*(\d+):(\d{2})(?::(\d{2}))?\s', line)
        if m:
            a, b, c = m.group(1), m.group(2), m.group(3)
            out.append(int(a) * 3600 + int(b) * 60 + int(c) if c else int(a) * 60 + int(b))
    return out


def check_yt(f: Path, want_dur: float, what: str):
    p = probe(f)
    v = p['v']
    if p['size'] != OUT_SIZE or v['pix_fmt'] != 'yuv420p' or v.get('color_range') != 'tv':
        die(f"{what}: khổ/dải màu sai ({p['size']}, {v['pix_fmt']}, {v.get('color_range')}); cần {OUT_SIZE} yuv420p tv")
    if not p['a']:
        die(f'{what}: mất tiếng')
    if abs(p['dur'] - want_dur) > 0.15:
        die(f"{what}: độ dài {p['dur']:.2f}s lệch {want_dur:.2f}s của bản dọc")
    return p['dur']


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('episode', help="mã tập (PS-01) hoặc đường dẫn working-space/episodes/scenario/PS-01")
    ap.add_argument('--plain-sides', action='store_true', help='rìa giấy trơn, không hình vẽ (mặc định: bắt buộc có side_scenes.py của tập)')
    ap.add_argument('--keep', action='store_true', help='giữ thư mục làm việc (file trung gian)')
    a = ap.parse_args()
    ID = episode_id(a.episode)
    ep = WS / 'episodes' / 'scenario' / ID
    script = ep / 'script'
    media = WS / 'publish' / 'media' / ID / 'long'
    if not script.is_dir():
        die(f'không thấy {script}')

    # ---- đầu vào ----
    sections = sorted(p for p in script.iterdir() if re.fullmatch(r'section_\d+', p.name))
    if not sections:
        die(f'không có section_NN trong {script}')
    for s in sections:
        if not (s / 'video.mp4').exists():
            die(f'thiếu {s / "video.mp4"} (dựng chương trước: channel-video-render)')
        sz = probe(s / 'video.mp4')['size']
        if sz != '1080,1920':
            die(f'{s.name}/video.mp4 phải 1080x1920 (đang {sz})')
    info = MODULE / 'channel_infomation.json'
    if not info.exists():
        die(f'thiếu {info}')
    name = json.loads(info.read_text(encoding='utf-8'))['name']
    if 'watch' in name.lower():
        die(f'tên kênh "{name}" không được chứa "Watch" (build_module.py tự thêm)')
    override = media / 'tagline.txt'
    title = media / 'title.txt'
    if override.exists():
        tagline = override.read_text(encoding='utf-8').strip()
    elif title.exists():
        try:
            tagline = split_tagline(title.read_text(encoding='utf-8'))
        except ValueError:
            die(f'title.txt dài quá cho tagline (mỗi dòng ≤{TAGLINE_MAX} ký tự): ghi tagline vào {override} dạng "Dòng 1|Dòng 2"')
    else:
        die(f'thiếu {title} (tạo bằng channel-publish-pack) hoặc {override}')
    if any(len(x) > TAGLINE_MAX for x in tagline.split('|')) or tagline.count('|') > 1:
        die(f'tagline "{tagline}" không vừa: tối đa 2 dòng, mỗi dòng ≤{TAGLINE_MAX} ký tự')
    scenes = ep / 'side_scenes.py'
    if not a.plain_sides:
        if not scenes.exists():
            die(f'thiếu {scenes}: viết hình rìa cho tập (mẫu: episodes/scenario/PS-01/side_scenes.py, công cụ: tools/render/module/side_lib.py) hoặc chạy với --plain-sides')
        sys.path.insert(0, str(RENDER / 'module'))
        spec = importlib.util.spec_from_file_location('side_scenes_check', scenes)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        miss = [s.name[8:] for s in sections if s.name[8:] not in mod.SCENES]
        if miss:
            die(f'{scenes.name} thiếu hình cho chương {", ".join(miss)}')

    work = Path(tempfile.mkdtemp(prefix=f'long_{ID}_'))
    saved = {}
    started = time.time() - 1
    try:
        # ---- intro + outtro: luôn render mới, rồi khôi phục file dùng chung ----
        for k in ('intro', 'outtro'):
            f = MODULE / k / f'{k}.mp4'
            if f.exists():
                saved[k] = work / f'{k}.orig.mp4'
                shutil.copy(f, saved[k])
        fresh = {}
        for k in ('intro', 'outtro'):
            cmd = [sys.executable, RENDER / 'module' / 'build_module.py', k, '--name', name] + (['--tagline', tagline] if k == 'intro' else [])
            run(*cmd)
            f = MODULE / k / f'{k}.mp4'
            if not f.exists() or f.stat().st_mtime < started:
                die(f'{k}: build_module.py không ghi file mới ({f})')
            fresh[k] = work / f'{k}.mp4'
            shutil.copy(f, fresh[k])
        for k, want in (('intro', (3.8, 4.6)), ('outtro', (5.5, 6.5))):
            p = probe(fresh[k])
            if p['size'] != '1080,1920' or not p['a'] or not (want[0] <= p['dur'] <= want[1]):
                die(f"{k} dựng ra lạ: {p['size']}, {p['dur']:.1f}s (cần 1080x1920, {want[0]}-{want[1]}s, có tiếng)")

        # ---- hình rìa ----
        sides = {}
        if not a.plain_sides:
            def side(s):
                n = s.name[8:]
                out = work / f'side_{n}.mp4'
                run(sys.executable, RENDER / 'module' / 'build_side.py', ID, n, out)
                return n, out
            with cf.ThreadPoolExecutor(max_workers=3) as ex:
                sides = dict(ex.map(side, sections))

        # ---- đặt vào khung ngang ----
        jobs = [('intro', fresh['intro'], None), *[(s.name, s / 'video.mp4', sides.get(s.name[8:])) for s in sections], ('outtro', fresh['outtro'], None)]
        outs = {}

        def pillar(j):
            label, src, side = j
            out = work / f'{label}.yt.mp4'
            run('sh', RENDER / 'pillarbox.sh', src, out, *([side] if side else []))
            return label, out, probe(src)['dur']
        with cf.ThreadPoolExecutor(max_workers=4) as ex:
            res = list(ex.map(pillar, jobs))
        durs = {}
        for label, out, want in res:
            outs[label] = out
            durs[label] = check_yt(out, want, label)

        # ---- ghép (copy: mọi mảnh cùng thông số) ----
        order = [label for label, *_ in jobs]
        lst = work / 'list.txt'
        lst.write_text(''.join(f"file '{outs[l]}'\n" for l in order), encoding='utf-8')
        joined = work / 'video.mp4'
        run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', '-movflags', '+faststart', joined)
        p = probe(joined)
        total = sum(durs.values())
        if p['size'] != OUT_SIZE or p['v']['pix_fmt'] != 'yuv420p' or not p['a']:
            die(f"file ghép sai thông số: {p['size']}, {p['v']['pix_fmt']}, audio={bool(p['a'])}")
        if abs(p['dur'] - total) > 0.3 or abs(float(p['a']['duration']) - float(p['v']['duration'])) > 0.15:
            die(f"file ghép lệch: {p['dur']:.2f}s (cần {total:.2f}s), tiếng {float(p['a']['duration']):.2f}s / hình {float(p['v']['duration']):.2f}s")
        media.mkdir(parents=True, exist_ok=True)
        final = media / 'video.mp4'
        shutil.move(str(joined), final)

        # ---- mốc chương + so với description.txt ----
        t = durs['intro']
        chapters = []
        for s in sections:
            chapters.append({'section': s.name, 'start': round(t, 2), 'label': stamp_label(t), 'duration': round(durs[s.name], 2)})
            t += durs[s.name]
        desc = media / 'description.txt'
        warn = []
        if desc.exists():
            st = description_stamps(desc.read_text(encoding='utf-8'))[:len(chapters)]
            if len(st) != len(chapters):
                warn.append(f'description.txt có {len(st)} mốc, video có {len(chapters)} chương')
            else:
                for c, d in list(zip(chapters, st))[1:]:   # chương 1 luôn ghi 0:00 (YouTube bắt đầu từ 0:00)
                    if abs(c['start'] - d) > 1.5:
                        warn.append(f"{c['section']}: video bắt đầu {c['label']}, description ghi {stamp_label(d)}")
        else:
            warn.append('chưa có description.txt')

        # ---- ảnh kiểm: intro, giữa mỗi chương, outtro ----
        pts = [('intro', 3.3)] + [(c['section'], c['start'] + min(30, c['duration'] / 2)) for c in chapters] + [('outtro', total - 3)]
        frames = work / 'frames'
        frames.mkdir()
        for i, (_, at) in enumerate(pts):
            run('ffmpeg', '-v', 'error', '-y', '-ss', f'{at:.2f}', '-i', final, '-frames:v', '1', frames / f'f_{i:02d}.png')
        sheet = Path(tempfile.gettempdir()) / f'long_check_{ID}.jpg'
        run('ffmpeg', '-v', 'error', '-y', '-i', frames / 'f_%02d.png', '-vf', f'scale=640:-1,tile=4x{(len(pts) + 3) // 4}', '-frames:v', '1', sheet)

        print(json.dumps({
            'id': ID, 'output': str(final), 'size': OUT_SIZE.replace(',', 'x'), 'duration': round(p['dur'], 2),
            'channel_name': name, 'tagline': tagline, 'plain_sides': a.plain_sides,
            'chapters': chapters, 'description_warnings': warn, 'check_sheet': str(sheet),
        }, ensure_ascii=False, indent=2))
    finally:
        for k, f in saved.items():   # trả file dùng chung (short) về như trước khi chạy
            shutil.copy(f, MODULE / k / f'{k}.mp4')
        if a.keep:
            sys.stderr.write(f'giữ thư mục làm việc: {work}\n')
        else:
            shutil.rmtree(work, ignore_errors=True)


if __name__ == '__main__':
    main()
