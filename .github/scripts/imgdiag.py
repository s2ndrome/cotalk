# 임시 점검: 사진 모델이 왜 막히는지 (오류 종류 · 코드만 출력, 내용 · 열쇠 출력 안 함)
import importlib.util, json, urllib.request, urllib.error, re
s = importlib.util.spec_from_file_location('ai', '.github/scripts/ai.py'); ai = importlib.util.module_from_spec(s); s.loader.exec_module(ai)
KW = ['billing', 'quota', 'permission', 'terms', 'disabled', 'not been used', 'organization', 'policy', 'region', 'location', 'allowlist', 'access', 'free tier', 'express']
for name, kind, cred in ai.api_keys():
    for model in ['gemini-2.5-flash', 'gemini-2.5-flash-image', 'gemini-3.1-flash-image', 'gemini-3-pro-image']:
        img = 'image' in model
        body = {'contents': [{'role': 'user', 'parts': [{'text': 'a red apple on a table' if img else 'say ok'}]}]}
        if img:
            body['generationConfig'] = {'responseModalities': ['TEXT', 'IMAGE']}
        url, head = ai.endpoint(kind, cred, model)
        try:
            with urllib.request.urlopen(urllib.request.Request(url, data=json.dumps(body).encode(), method='POST', headers={'Content-Type': 'application/json', **head}), timeout=120) as r:
                d = json.loads(r.read())
            parts = ((d.get('candidates') or [{}])[0].get('content') or {}).get('parts') or []
            print(name, model, 'OK', 'image' if any(p.get('inlineData') for p in parts) else 'text-only')
        except urllib.error.HTTPError as e:
            try:
                er = json.loads(e.read()).get('error') or {}
            except Exception:
                er = {}
            msg = str(er.get('message') or '').lower()
            reasons = [x.get('reason') for x in er.get('details') or [] if isinstance(x, dict) and x.get('reason')]
            print(name, model, 'HTTP', e.code, er.get('status'), reasons, [k for k in KW if k in msg])
        except Exception as e:
            print(name, model, type(e).__name__)
