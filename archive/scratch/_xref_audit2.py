import re
from pathlib import Path

root = Path(r'F:\.dev\math')
md_files = [f for f in root.rglob('*.md') if '.pytest_cache' not in str(f) and 'node_modules' not in str(f)]
print(f'{len(md_files)} markdown files')

pat = re.compile(r'[\w\-./]+\.(?:md|py|json|npz|csv|txt|lean|toml|yaml|yml)')
refs = {}
for f in md_files:
    try:
        text = f.read_text(encoding='utf-8', errors='replace')
    except Exception:
        continue
    for m in pat.finditer(text):
        ref = m.group(0)
        # skip URLs and protocol-relative links
        if '://' in ref or ref.startswith('//') or ref.startswith('www.'):
            continue
        # skip latex-ish or math fragments
        if ref.startswith('.') and not ref.startswith('./') and not ref.startswith('../'):
            pass
        refs.setdefault(ref, set()).add(f)

missing = {}
for ref, srcs in refs.items():
    resolved = set()
    for src in srcs:
        # candidate 1: relative to the source file's directory
        p = (src.parent / ref).resolve()
        resolved.add(p)
        # candidate 2: relative to repo root
        resolved.add((root / ref).resolve())
        # candidate 3: bare name -> search scratch/, archive/, root
        if '/' not in ref:
            for d in ('scratch', 'archive', 'data', 'tests', 'research', 'docs'):
                resolved.add((root / d / ref).resolve())
        else:
            # strip leading dirs progressively (e.g. 'research/x.md' may live at root or scratch/)
            parts = ref.split('/')
            for i in range(1, len(parts)):
                resolved.add((root / '/'.join(parts[i:])).resolve())
                for d in ('scratch', 'archive'):
                    resolved.add((root / d / '/'.join(parts[i:])).resolve())
    if not any(p.exists() for p in resolved):
        missing[ref] = srcs

print(f'{len(refs)} unique file refs, {len(missing)} unresolved in-workspace')
# group by source dir for readability
from collections import defaultdict
by_src = defaultdict(list)
for ref, srcs in missing.items():
    for s in srcs:
        by_src[str(s.parent.relative_to(root))].append(ref)
for d in sorted(by_src):
    print(f'\n== refs from {d}/ ({len(by_src[d])}) ==')
    for ref in sorted(set(by_src[d]))[:40]:
        print(f'   {ref}')
    if len(set(by_src[d])) > 40:
        print(f'   ... +{len(set(by_src[d]))-40} more')
