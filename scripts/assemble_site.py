"""Assemble a self-contained Pages site from checksum-pinned public media."""
from pathlib import Path
import concurrent.futures
import hashlib
import json
import time
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
SITE = (ROOT / 'site').resolve()
SOURCES = json.loads((ROOT / 'media-sources.json').read_text(encoding='utf-8'))

def assemble(item):
    target = (SITE / item['path']).resolve()
    if SITE not in target.parents:
        raise ValueError('Invalid asset path')
    if target.is_file() and hashlib.sha256(target.read_bytes()).hexdigest() == item['sha256']:
        return item['path']
    target.parent.mkdir(parents=True, exist_ok=True)
    for attempt in range(5):
        try:
            request = urllib.request.Request(item['url'], headers={'User-Agent': 'portfolio-pages-build/1.0'})
            with urllib.request.urlopen(request, timeout=60) as response:
                data = response.read()
            if len(data) != item['size'] or hashlib.sha256(data).hexdigest() != item['sha256']:
                raise ValueError('Checksum mismatch: ' + item['path'])
            target.write_bytes(data)
            return item['path']
        except Exception:
            if attempt == 4:
                raise
            time.sleep(min(2 ** attempt, 8))

def main():
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        futures = [pool.submit(assemble, item) for item in SOURCES]
        try:
            for count, task in enumerate(concurrent.futures.as_completed(futures), 1):
                task.result()
                if count % 20 == 0 or count == len(SOURCES):
                    print(f'Verified {count}/{len(SOURCES)} assets', flush=True)
        except Exception:
            for task in futures:
                task.cancel()
            raise
    works = (SITE / 'works-v6.js').read_text(encoding='utf-8')
    if 'chatgpt.site' in works:
        raise ValueError('Published media must use relative local paths')
    print('Self-contained website assembled successfully', flush=True)

if __name__ == '__main__':
    main()
