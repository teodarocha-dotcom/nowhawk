"""Copy the public ids the sign-up needs (Resend list and sectors) into lib/config.json before a deploy.

  python3 api/sync_config.py
Nothing secret: the same ids are in data/envio.json. The Resend key lives only in Netlify's environment variables
(RESEND_API_KEY).
"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'engine'))
import edicoes  # noqa: E402

cfg = json.load(open(os.path.join(ROOT, 'data', 'envio.json'), encoding='utf-8'))
out = {'segment_id': cfg['lista'], 'from': cfg['de'], 'reply_to': cfg['responder_para'],
       'sectors': {s: {'name': n, 'topic': cfg['setores'][s]} for s, n, _ in edicoes.SETORES}}
with open(os.path.join(ROOT, 'api', 'lib', 'config.json'), 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
    f.write('\n')
print('lib/config.json:', len(out['sectors']), 'setores')
