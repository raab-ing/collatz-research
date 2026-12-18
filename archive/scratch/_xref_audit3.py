import re, os
from pathlib import Path
from collections import defaultdict

root = Path(r'F:\.dev\math')
dev = Path(r'F:\.dev')
SKIP = {'.git', '.pytest_cache', 'node_modules', '__pycache__', 'literature'}

def walk(base):
    for dirpath, dirnames, filenames in os.walk(base):
        dirnames[:] = [d for d in dirnames if d not in SKIP]
        for fn in filenames:
            yield Path(dirpath) / fn

md_files = [p for p in walk(root) if p.suffix == '.md']
print(f'{len(md_files)} workspace markdown files')

pat = re.compile(r'[\w\-./]+\.(?:md|py|json|npz|csv|txt|lean|toml|yaml|yml)')
refs = defaultdict(set)
for f in md_files:
    try:
        text = f.read_text(encoding='utf-8', errors='replace')
    except Exception:
        continue
    for m in pat.finditer(text):
        ref = m.group(0)
        if '://' in ref or ref.startswith('//') or ref.startswith('www.'):
            continue
        refs[ref].add(f)

# name index over workspace + mathSUB siblings
by_name = defaultdict(list)
all_paths = []
for p in walk(root):
    all_paths.append(p.resolve())
    by_name[p.name.lower()].append(p.resolve())
for sib in dev.glob('mathSUB*'):
    if sib.is_dir():
        for p in walk(sib):
            rp = p.resolve()
            all_paths.append(rp)
            by_name[p.name.lower()].append(rp)

path_set = set(all_paths)

def resolves(ref, src):
    cands = [(src.parent / ref).resolve(), (root / ref).resolve()]
    m = re.match(r'^(mathSUB\d*)/(.+)$', ref)
    if m:
        cands.append((dev / m.group(1) / m.group(2)).resolve())
    if any(c in path_set for c in cands):
        return True
    # bare filename fallback
    if '/' not in ref and ref.lower() in by_name:
        return True
    return False

missing = {ref: srcs for ref, srcs in refs.items()
           if not any(resolves(ref, s) for s in srcs)}

print(f'{len(refs)} unique refs, {len(missing)} unresolved')
by_src = defaultdict(set)
for ref, srcs in missing.items():
    for s in srcs:
        by_src[str(s.relative_to(root))].add(ref)
for d in sorted(by_src, key=lambda x: -len(by_src[x])):
    print(f'\n== {d} ({len(by_src[d])} refs) ==')
    for ref in sorted(by_src[d])[:60]:
        print(f'   {ref}')
    if len(by_src[d]) > 60:
        print(f'   ... +{len(by_src[d])-60} more')
