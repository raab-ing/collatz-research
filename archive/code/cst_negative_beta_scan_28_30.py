import json
from pathlib import Path
from cst_negative_beta_scan import scan_length

def main():
 rows=[]
 for length in range(28,31):
  row=scan_length(length,workers=32);rows.append(row)
  print(length,{k:v for k,v in row.items() if k!='negative_examples'},flush=True)
 data={'range':'28..30','rows':rows,'total_words':sum(r.get('word_count',0) for r in rows),
 'total_words_with_negative_rotations':sum(r.get('words_with_negative_rotations',0) for r in rows),
 'total_negative_rotations':sum(r.get('negative_rotation_total',0) for r in rows)}
 path=Path('data/cst-negative-beta-census-28-30.json')
 path.write_text(json.dumps(data,indent=2),encoding='utf-8')
 print(path)
if __name__=='__main__':main()
