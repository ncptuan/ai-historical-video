"""Lớp mỏng gọi whisper cho bước căn từ, chạy được trên cả Mac và Linux.

- Mac (chip Apple): dùng mlx_whisper như trước. Hành vi và kết quả không đổi.
- Linux: dùng faster-whisper trên CPU (mlx chỉ chạy trên chip Apple). CHƯA kiểm chứng độ chính xác và tốc độ so với bản Mac.

transcribe(path, model=None) trả về dict cùng dạng mlx_whisper:
  {'text': str, 'segments': [{'words': [{'word': str, 'start': float, 'end': float}, ...]}, ...]}
Tên model: DEFAULT_MODEL, hoặc biến môi trường ALIGN_MODEL, hoặc tham số --model của script gọi.
Biến ALIGN_BACKEND=mlx|faster ép chọn backend (mặc định tự chọn: mlx nếu import được).
"""
import os

_forced = os.environ.get('ALIGN_BACKEND', '').lower()
BACKEND = None
if _forced in ('', 'mlx'):
    try:
        import mlx_whisper  # noqa: F401
        BACKEND = 'mlx'
    except ImportError:
        if _forced == 'mlx':
            raise
if BACKEND is None:
    BACKEND = 'faster'

DEFAULT_MODEL = os.environ.get(
    'ALIGN_MODEL',
    'mlx-community/whisper-large-v3-turbo' if BACKEND == 'mlx' else 'large-v3-turbo')

_fw_model = None


def transcribe(path, model=None, language='vi'):
    model = model or DEFAULT_MODEL
    if BACKEND == 'mlx':
        import mlx_whisper
        return mlx_whisper.transcribe(path, path_or_hf_repo=model, language=language,
                                      word_timestamps=True, condition_on_previous_text=False)
    global _fw_model
    if _fw_model is None:
        from faster_whisper import WhisperModel
        _fw_model = WhisperModel(model, device='cpu', compute_type='int8')
    segments, _info = _fw_model.transcribe(path, language=language, word_timestamps=True,
                                           condition_on_previous_text=False)
    segs, texts = [], []
    for s in segments:
        texts.append(s.text)
        segs.append({'words': [{'word': w.word, 'start': w.start, 'end': w.end} for w in (s.words or [])]})
    return {'text': ''.join(texts), 'segments': segs}
