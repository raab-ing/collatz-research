"""Extension census of negative beta states at selected lengths."""

import json
import time
from pathlib import Path

from cst_negative_beta_scan import scan_length


def main():
    rows=[]
    for length in range(25,28):
        row=scan_length(length,workers=32)
        rows.append(row)
        printable={k:v for k,v in row.items() if k!='negative_examples'}
        print(length,printable,flush=True)
    data={
      'range':'25..27',
      'rows':rows,
      'total_words':sum(r.get('word_count',0) for r in rows),
      'total_words_with_negative_rotations':sum(r.get('words_with_negative_rotations',0) for r in rows),
      'total_negative_rotations':sum(r.get('negative_rotation_total',0) for r in rows),
    }
    path=Path('data/cst-negative-beta-census-25-27.json')
    path.write_text(json.dumps(data,indent=2),encoding='utf-8')
    print(path)

if __name__=='__main__':
    main()
