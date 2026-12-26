"""Build three deterministic distributions from the portable skill. Python 3.10+."""
from pathlib import Path
import hashlib, io, json, re, zipfile, argparse
ROOT = Path(__file__).resolve().parent
NAME = 'keyshot-python'
SOURCE = ROOT / 'ai/skills/keyshot-python-anthropic'
def normalized(path):
    return path.read_bytes().replace(b'\r\n', b'\n')

def digest(data):
    return hashlib.sha256(data).hexdigest()

def collect():
    manifest = json.loads((SOURCE/'SOURCE_MANIFEST.json').read_bytes())
    pkg = manifest['package']
    data = {}
    def add(key, pin=None):
        f = SOURCE/key
        validate(f.resolve().is_relative_to(SOURCE.resolve()) and not f.is_symlink(), key)
        raw = f.read_bytes()
        if pin and digest(raw) != pin:
            raw = normalized(f)
            validate(digest(raw)==pin, 'Reference drift: '+key)
        data[key] = raw
    for key in ['README.md','SOURCE_MANIFEST.json']:
        add(key)
    for row in [pkg['entry_point'],pkg['license'],*pkg['bundled_tools']]:
        add(row['path'],row['sha256'])
    for row in manifest['files']:
        add('references/repo/'+row['path'],row['sha256'])
    captures = {}
    for cap in manifest['split_captures']:
        rebuilt = b''.join(b''.join(data['references/repo/'+p].splitlines(True)[3:]) for p in cap['parts'])
        validate(digest(rebuilt)==cap['source_sha256'],cap['source'])
        captures[cap['source']] = rebuilt
    for row in manifest['files']:
        if 'source' in row:
            captures[row['source']] = data['references/repo/'+row['path']]
    for path, expected in captures.items():
        validate(normalized(ROOT/path)==expected.replace(b'\r\n',b'\n'),path)
    validate(normalized(ROOT/'luxmath/KeyShot_luxmath_API.md')==normalized(ROOT/'lux/KeyShot_luxmath_API.md'),'luxmath drift')
    index = json.loads(data['references/api/2026.3/symbols.json'])
    for item in index['sources']:
        validate(digest(captures[item['file'].removeprefix('references/repo/')])==item['sha256'],'GUI index drift')
    return data,pkg

def validate(ok, error):
    if not ok:
        raise ValueError(error)

def generate():
    data,pkg = collect()
    validate(data['LICENSE'] == (ROOT/'LICENSE').read_bytes().replace(b'\r\n',b'\n'), 'license mismatch')
    header, body = data['SKILL.md'].decode().split('---',2)[1:]
    def field(key):
        match = re.search(r'^ *'+key+r': (.+)$',header,re.M)
        validate(match, 'missing '+key)
        return match[1].strip('"')
    version = field('version')
    validate(field('name') == NAME and re.fullmatch(r'\d+\.\d+\.\d+',version), 'identity')
    validate(version==pkg['version'] and NAME==pkg['name'],'manifest mismatch')
    for path in re.findall(r'\]\(((?:references|scripts)/[^)#]+)',body):
        validate(path in data, path)
    manifest = dict(name=NAME,version=version,description=field('description'),author={'name':field('author')})
    result = {}
    for kind, entry in [('skill',None),('openai','plugin.json'),('claude-code','.claude-plugin/plugin.json')]:
        prefix = ('skills/' if entry else '') + NAME + '/'
        members = {prefix+p:b for p,b in data.items()}
        if entry:
            if kind == 'claude-code':
                members['LICENSE'] = data['LICENSE']
                members['README.md'] = data['README.md']
            m = manifest.copy()
            if kind == 'openai':
                m['$schema'] = 'https://agent-plugins.org/schemas/1.0.0/plugin.schema.json'
            members[entry] = (json.dumps(m,sort_keys=True,indent=2)+'\n').encode()
        buf = io.BytesIO()
        with zipfile.ZipFile(buf,'w') as z:
            for path,b in sorted(members.items()):
                info = zipfile.ZipInfo(path,(2020,1,1,0,0,0))
                info.create_system = 3
                info.external_attr = 0o100644 << 16
                z.writestr(info,b,compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
        with zipfile.ZipFile(buf) as z:
            validate(z.testzip() is None and {p:z.read(p) for p in z.namelist()} == members,kind)
        result[f'{NAME}-{version}-{kind}.zip'] = buf.getvalue()
    result['SHA256SUMS'] = ''.join(f'{hashlib.sha256(b).hexdigest()}  {n}\n' for n,b in sorted(result.items())).encode()
    return result

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--verify',action='store_true')
    mode.add_argument('--sync-entry',action='store_true')
    args = parser.parse_args()
    if args.sync_entry:
        path = SOURCE/'SOURCE_MANIFEST.json'
        previous = path.read_bytes()
        meta = json.loads(previous)
        entry = normalized(SOURCE/'SKILL.md')
        version = re.search(r'(?m)^  version: "([0-9]+[.][0-9]+[.][0-9]+)"$',entry.decode().split('---',2)[1])
        validate(version,'version')
        meta['package']['version'] = version[1]
        meta['package']['entry_point']['sha256'] = digest(entry)
        path.write_bytes((json.dumps(meta,indent=2,ensure_ascii=False)+'\n').encode())
        try:
            outputs = generate()
        except Exception:
            path.write_bytes(previous)
            raise
    else:
        outputs = generate()
    dest = ROOT/'dist'
    if not args.verify:
        dest.mkdir(exist_ok=True)
    for name,b in outputs.items():
        f = dest/name
        if not args.verify:
            f.write_bytes(b)
        validate(f.read_bytes()==b, 'Stale output '+name)
    print('Verified three packages and SHA256SUMS.')
