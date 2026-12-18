import re
from pathlib import Path

root = Path(r'F:\.dev\math')
md_files = list(root.rglob('*.md'))
print(f'{len(md_files)} markdown files')

pat = re.compile(r'[\w\-./]+\.(?:md|py|json|npz|csv|txt|lean|toml|yaml|yml)')
refs = {}
for f in md_files:
    try:
        text = f.read_text(encoding='utf-8', errors='replace')
    except Exception:
        continue
    for m in pat.finditer(text):
        ref = m.group(0).replace('/', '/')
        refs.setdefault(ref, set()).add(str(f.relative_to(root)))

missing = {}
for ref, srcs in refs.items():
    cands = [ref.lstrip('./')]
    if not ref.startswith(('scratch/', 'archive/', 'literature/', 'data/', 'tests/', 'lean_cst/', 'research/', 'docs/')):
        cands += ['scratch/' + ref.lstrip('./'), 'archive/' + ref.lstrip('./'), ref.lstrip('./')]
    found = any((root / c).exists() for c in cands)
    if not found:
        missing[ref] = srcs

print(f'{len(refs)} unique file refs, {len(missing)} unresolved')
for ref in sorted(missing):
    srcs = sorted(missing[ref])
    extra = f' (+{len(srcs)-1} more)' if len(srcs) > 1 else ''
    print(f'  MISSING: {ref}   <- {srcs[0]}{extra}')
