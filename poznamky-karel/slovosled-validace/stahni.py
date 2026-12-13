"""Fetch and verify only the public or authorized original inputs; never redistribute them."""
import hashlib, json, urllib.request
from pathlib import Path
out=Path('input')
out.mkdir(exist_ok=True)
for source in json.loads(Path('manifest.json').read_text(encoding='utf-8'))['sources']:
    path=out/(source['id']+'.raw')
    if not path.exists():
        with urllib.request.urlopen(source['url'], timeout=60) as response:
            data=response.read()
    else:
        data=path.read_bytes()
    if hashlib.sha256(data).hexdigest()!=source['sha256']:
        raise SystemExit('SHA-256 mismatch: '+source['id'])
    if not path.exists():
        path.write_bytes(data)
    print(source['id'], 'OK')
