# 임시 점검: 나노바나나 2.1 이 되는 버텍스 지역 (오류 종류만)
import importlib.util, json, urllib.request, urllib.error
s = importlib.util.spec_from_file_location('ai', '.github/scripts/ai.py'); ai = importlib.util.module_from_spec(s); s.loader.exec_module(ai)
v = ai.vertex_token()
for loc in ['global', 'us-east1', 'us-east4', 'us-west1', 'us-south1', 'europe-west1', 'europe-west4', 'asia-northeast1', 'asia-southeast1']:
    for model in ['gemini-nano-banana-2.1', 'gemini-3.1-flash-image']:
        body = {'contents': [{'role': 'user', 'parts': [{'text': 'a red apple on a table'}]}], 'generationConfig': {'responseModalities': ['TEXT', 'IMAGE']}}
        url, head = ai.endpoint('vertex', (v[0], v[1], loc), model)
        try:
            with urllib.request.urlopen(urllib.request.Request(url, data=json.dumps(body).encode(), method='POST', headers={'Content-Type': 'application/json', **head}), timeout=120) as r:
                d = json.loads(r.read())
            parts = ((d.get('candidates') or [{}])[0].get('content') or {}).get('parts') or []
            print('DG', loc, model, 'OK', 'image' if any(p.get('inlineData') for p in parts) else 'no-image')
        except urllib.error.HTTPError as e:
            print('DG', loc, model, 'HTTP', e.code)
        except Exception as e:
            print('DG', loc, model, type(e).__name__)
