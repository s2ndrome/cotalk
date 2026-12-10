# 임시 점검: 버텍스 지역 · 사진 모델별로 되는지 (오류 종류만, 열쇠 · 내용 출력 안 함)
import importlib.util, json, urllib.request, urllib.error
s = importlib.util.spec_from_file_location('ai', '.github/scripts/ai.py'); ai = importlib.util.module_from_spec(s); s.loader.exec_module(ai)
v = ai.vertex_token()
for loc in ['global', 'us-central1', 'asia-northeast3']:
    for model in ['gemini-nano-banana-2.1', 'gemini-3.1-flash-image', 'gemini-2.5-flash-image']:
        body = {'contents': [{'role': 'user', 'parts': [{'text': 'a red apple on a table'}]}], 'generationConfig': {'responseModalities': ['TEXT', 'IMAGE']}}
        url, head = ai.endpoint('vertex', (v[0], v[1], loc), model)
        try:
            with urllib.request.urlopen(urllib.request.Request(url, data=json.dumps(body).encode(), method='POST', headers={'Content-Type': 'application/json', **head}), timeout=120) as r:
                d = json.loads(r.read())
            parts = ((d.get('candidates') or [{}])[0].get('content') or {}).get('parts') or []
            print(loc, model, 'OK', 'image' if any(p.get('inlineData') for p in parts) else 'no-image')
        except urllib.error.HTTPError as e:
            try:
                st = (json.loads(e.read()).get('error') or {}).get('status')
            except Exception:
                st = ''
            print(loc, model, 'HTTP', e.code, st)
        except Exception as e:
            print(loc, model, type(e).__name__)
