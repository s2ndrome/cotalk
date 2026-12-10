# 임시 점검: 최근 게시물 사진 모델 · 사진 없는 글 개수만 (내용 출력 안 함)
import importlib.util, json, glob, collections
s = importlib.util.spec_from_file_location('ai', '.github/scripts/ai.py'); ai = importlib.util.module_from_spec(s); s.loader.exec_module(ai)
for f in ['data/feed.json'] + glob.glob('data/chars/*/*.json'):
    try:
        d = json.loads(ai.unseal(open(f).read()))
    except Exception as e:
        print(f.split('/')[-2] if 'chars' in f else 'main', 'unreadable', type(e).__name__); continue
    ps = [p for p in (d.get('feed') or []) if isinstance(p, dict) and str(p.get('at') or '') >= '2026-12-03']
    ai_ps = [p for p in ps if p.get('model')]
    c = collections.Counter((p.get('img_model') or ('NO-IMG(photo desc)' if p.get('photo') else 'NO-IMG(no desc)')) for p in ai_ps)
    print(f.split('/')[-2] if 'chars' in f else 'main', len(ai_ps), dict(c))
    for p in sorted(ai_ps, key=lambda p: p.get('at') or '')[-10:]:
        print('  ', str(p.get('at'))[:16], p.get('img_model') or 'NO-IMG')
