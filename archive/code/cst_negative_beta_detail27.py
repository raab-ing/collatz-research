"""Detailed length-27 negative beta-state census."""

import json
import multiprocessing as mp
from pathlib import Path

from cst_beta import separation_certified
from cst_lattice import iter_first_crossing_words
from cst_necklace import necklace_realizers


def scan(bits):
    rows=necklace_realizers(bits)
    neg=[{'rotation':r.rotation,'x':r.x,'y':r.y,'margin':r.x-r.y,
          'forward_iterate':r.forward_iterate,'exact_forward':r.exact_forward}
         for r in rows if r.x-r.y<0]
    if not neg:return None
    return {
      'bits':''.join(map(str,bits)),'weight':sum(bits),
      'separation_certified':separation_certified(bits),
      'x0':rows[0].x,'y0':rows[0].y,'margin0':rows[0].x-rows[0].y,
      'negative_count':len(neg),'negative_rows':neg,
      'margins':[r.x-r.y for r in rows],
      'xs':[r.x for r in rows],
    }


def main():
    words=[bits for bits in iter_first_crossing_words(27) if any(bits)]
    with mp.Pool(32) as pool:
        rows=[r for r in pool.map(scan,words,chunksize=128) if r]
    # Cluster negative words by exact cyclic rotation of their bit strings.
    def rotations(s):return {s[i:]+s[:i] for i in range(len(s))}
    unseen=[r['bits'] for r in rows];necklaces=[]
    while unseen:
      a=unseen[0];ro=rotations(a)
      mem=[b for b in unseen if b in ro]
      necklaces.append({'representative':a,'member_count':len(mem),'members':mem})
      unseen=[b for b in unseen if b not in ro]
    for r in rows:r['necklace_index']=next(i for i,n in enumerate(necklaces) if r['bits'] in n['members'])
    data={'length':27,'word_count':len(words),'negative_word_count':len(rows),
          'negative_rotation_total':sum(r['negative_count'] for r in rows),
          'negative_necklace_count':len(necklaces),'necklaces':necklaces,
          'minimum_margin':min(x['margin'] for r in rows for x in r['negative_rows']),
          'maximum_negative_run':max((r['negative_count'] for r in rows),default=0),
          'rows':rows}
    path=Path('data/cst-negative-beta-detail-27.json')
    path.write_text(json.dumps(data,indent=2),encoding='utf-8')
    print('negative words',len(rows),'necklaces',len(necklaces),'rotations',data['negative_rotation_total'])
    print('necklace member counts',[n['member_count'] for n in necklaces])
    print('min margin',data['minimum_margin'])
    for r in rows[:8]:
      print(r['bits'],'ni',r['necklace_index'],'neg',[(x['rotation'],x['margin']) for x in r['negative_rows']],'x0',r['x0'],'m0',r['margin0'])
    print(path)

if __name__=='__main__':main()
