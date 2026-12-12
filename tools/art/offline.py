"""Bundle Vite's compiled app and generated art into a self-contained HTML file."""
import base64
import json
import re
from pathlib import Path

root = Path(__file__).resolve().parents[2]
dist = root / 'dist'
source = (dist / 'index.html').read_text()


def data(path, mime):
    return 'data:' + mime + ';base64,' + base64.b64encode(path.read_bytes()).decode()


art = {}
for folder in ('sprites', 'fx'):
    for path in sorted((dist / 'assets' / folder).iterdir()):
        mime = {'png':'image/png', 'json':'application/json'}.get(path.suffix[1:])
        if mime:
            art[folder + '/' + path.name] = data(path, mime)
source = re.sub(r'<link rel="stylesheet"[^>]*href="/([^"]+)">', lambda m:
    '<style>'+(dist/m[1]).read_text().replace('/art/moon-shrine.png',data(dist/'art/moon-shrine.png','image/png'))+'</style>', source)


def inline_script(match):
    js = re.sub(r'</script',lambda _: r'<\/script',(dist / match[1]).read_text(),flags=re.I)
    return '<script>globalThis.kitsuneArt='+json.dumps(art,separators=(',',':'))+'</script><script type="module">'+js+'</script>'


source = re.sub(r'<script type="module"[^>]*src="/([^"]+)"></script>',inline_script,source)
(root / 'Kitsune-Guard-Offline.html').write_text(source)
print('Bundled Kitsune-Guard-Offline.html')
