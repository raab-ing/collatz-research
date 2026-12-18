use std::sync::atomic::{AtomicUsize, Ordering};
use std::sync::Arc;
use std::thread;

#[derive(Clone, Copy)]
struct Prefix {
    t: usize,
    w: usize,
    bits: u64,
}

#[derive(Default)]
struct Stats {
    words: u64,
    negwords: u64,
    negrots: u64,
    neginitial: u64,
    minmargin: i64,
    maxrun: usize,
    examples: Vec<String>,
}

fn modinv_pow2(a: u64) -> u64 {
    let mut inv = a;
    for _ in 0..6 {
        inv = inv.wrapping_mul(2u64.wrapping_sub(a.wrapping_mul(inv)));
    }
    inv
}

fn bitstr(bits: u64, k: usize) -> String {
    let mut s = String::with_capacity(k);
    for i in 0..k {
        s.push(if ((bits >> (k - 1 - i)) & 1) != 0 { '1' } else { '0' });
    }
    s
}

fn process_word(bits: u64, k: usize, w: usize, p3: &[u64], st: &mut Stats) {
    st.words += 1;
    let mut q: u64 = 0;
    let mut seen = 0usize;
    for i in 0..k {
        if ((bits >> (k - 1 - i)) & 1) != 0 {
            q += p3[w - 1 - seen] << i;
            seen += 1;
        }
    }

    let mask = (1u64 << k) - 1;
    let p3w = p3[w];
    let inv = modinv_pow2(p3w & mask);
    let gap = (1u64 << k) - p3w;

    let mut any = false;
    let mut negcount = 0u64;
    let mut neg = vec![false; k];

    for t in 0..k {
        let x0 = ((inv as u128).wrapping_mul(q as u128) as u64).wrapping_neg() & mask;
        let x = if x0 == 0 { 1u64 << k } else { x0 };
        let y = (((p3w as u128) * (x as u128) + q as u128) >> k) as u64;
        let z = x as i64 - y as i64;
        if z < 0 {
            any = true;
            negcount += 1;
            neg[t] = true;
            if t == 0 {
                st.neginitial += 1;
            }
        }
        if z < st.minmargin {
            st.minmargin = z;
        }
        if t + 1 < k {
            let bit = ((bits >> (k - 1 - t)) & 1) != 0;
            if bit {
                q = (3 * q + gap) / 2;
            } else {
                q /= 2;
            }
        }
    }

    if any {
        st.negwords += 1;
        st.negrots += negcount;
        let mut best = 0usize;
        for p in 0..k {
            if !neg[p] || neg[(p + k - 1) % k] {
                continue;
            }
            let mut len = 0usize;
            let mut j = p;
            while neg[j % k] && len < k {
                len += 1;
                j += 1;
            }
            best = best.max(len);
        }
        st.maxrun = st.maxrun.max(best);
        if st.examples.len() < 8 {
            st.examples.push(bitstr(bits, k));
        }
    }
}

fn gen_prefixes(t: usize, w: usize, bits: u64, k: usize, split: usize, p3: &[u64], out: &mut Vec<Prefix>) {
    if t == split {
        out.push(Prefix { t, w, bits });
        return;
    }
    for bit in [1usize, 0usize] {
        let nw = w + bit;
        let nt = t + 1;
        if nt == k || p3[nw] >= (1u64 << nt) {
            gen_prefixes(nt, nw, bits | ((bit as u64) << (k - 1 - t)), k, split, p3, out);
        }
    }
}

fn dfs_suffix(t: usize, w: usize, bits: u64, k: usize, p3: &[u64], st: &mut Stats) {
    if t == k {
        if p3[w] < (1u64 << k) {
            process_word(bits, k, w, p3, st);
        }
        return;
    }
    for bit in [1usize, 0usize] {
        let nw = w + bit;
        let nt = t + 1;
        if nt == k || p3[nw] >= (1u64 << nt) {
            dfs_suffix(nt, nw, bits | ((bit as u64) << (k - 1 - t)), k, p3, st);
        }
    }
}

fn main() {
    let args: Vec<String> = std::env::args().collect();
    let k: usize = args.get(1).map(|s| s.parse().unwrap()).unwrap_or(27);
    let nthreads: usize = args.get(2).map(|s| s.parse().unwrap()).unwrap_or(32);
    if k >= 63 {
        eprintln!("this implementation expects k<63");
        std::process::exit(2);
    }
    let mut p3 = vec![1u64; k + 1];
    for i in 1..=k {
        p3[i] = p3[i - 1] * 3;
    }
    let split = k.min(14);
    let mut prefixes = Vec::new();
    gen_prefixes(0, 0, 0, k, split, &p3, &mut prefixes);
    let prefixes = Arc::new(prefixes);
    let p3 = Arc::new(p3);
    let next = Arc::new(AtomicUsize::new(0));

    let mut handles = Vec::new();
    for _ in 0..nthreads {
        let prefixes = Arc::clone(&prefixes);
        let p3 = Arc::clone(&p3);
        let next = Arc::clone(&next);
        handles.push(thread::spawn(move || {
            let mut st = Stats { minmargin: i64::MAX / 2, ..Stats::default() };
            loop {
                let idx = next.fetch_add(1, Ordering::Relaxed);
                if idx >= prefixes.len() {
                    break;
                }
                let p = prefixes[idx];
                dfs_suffix(p.t, p.w, p.bits, k, &p3, &mut st);
            }
            st
        }));
    }

    let mut all = Stats { minmargin: i64::MAX / 2, ..Stats::default() };
    for h in handles {
        let s = h.join().unwrap();
        all.words += s.words;
        all.negwords += s.negwords;
        all.negrots += s.negrots;
        all.neginitial += s.neginitial;
        all.minmargin = all.minmargin.min(s.minmargin);
        all.maxrun = all.maxrun.max(s.maxrun);
        for e in s.examples {
            if all.examples.len() < 8 {
                all.examples.push(e);
            }
        }
    }

    print!(
        "{{\"length\":{},\"word_count\":{},\"words_with_negative_rotations\":{},\"negative_rotation_total\":{},\"negative_initial_words\":{},\"max_negative_run\":{},\"minimum_margin\":{},\"prefixes\":{},\"examples\":[",
        k, all.words, all.negwords, all.negrots, all.neginitial, all.maxrun,
        if all.words != 0 { all.minmargin } else { 0 }, prefixes.len()
    );
    for (i, e) in all.examples.iter().enumerate() {
        if i != 0 { print!(","); }
        print!("\"{}\"", e);
    }
    println!("]}}");
}
