import json
from cst_efficiency_scan import scan_length, scan_word
from cst_lattice import iter_first_crossing_words

if __name__=='__main__':
 row=scan_length(27)
 words=list(iter_first_crossing_words(27))
 # Reconstruct low-clearance rows serially; only 312k words and most cost already paid in scan summary.
 # For the artifact, scan just enough to identify the minimum unambiguously.
 rows=[]
 for bits in words:
  z=scan_word(bits)
  if z['clearance']<=row['min_clearance']+1:rows.append(z)
 row['low_clearance_rows']=sorted(rows,key=lambda z:(z['clearance'],-z['cancellation']))[:50]
 print('length',row['length'],'count',row['count'],'minclear',row['min_clearance'],'maxcancel',row['max_cancellation'],'seconds',row['seconds'])
 print('low rows',row['low_clearance_rows'][:10])
 open('data/cst-defect-efficiency-frontier-27.json','w').write(json.dumps(row,indent=2))
