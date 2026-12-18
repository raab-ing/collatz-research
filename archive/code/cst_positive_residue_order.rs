// Exact inverse-residue order statistics for coefficient-positive parity prefixes.
//
// Every length-L parity word is one residue class modulo 2^L.  This scanner
// enumerates lattice-positive prefixes directly, decodes the inverse residue
// x = -q 3^{-w} (mod 2^L), and retains the K smallest residues.  Thus it
// measures the placement of the rare positive-prefix classes rather than
// scanning seeds upward.

use std::cmp::Reverse;
use std::collections::BinaryHeap;
use std::sync::atomic::{AtomicUsize, Ordering};
use std::sync::Arc;
use std::thread;

#[derive(Clone, Copy)]
struct Prefix { t: usize, w: usize, bits: u64 }

#[derive(Clone, Copy, PartialEq, Eq, PartialOrd, Ord)]
struct Hit { x: u64, bits: u64 }

#[derive(Default)]
struct Stats {
    count: u64,
    heap: BinaryHeap<Reverse<Hit>>, // reverse trick is not convenient for max; custom ordering below
}

// BinaryHeap is a max-heap by the wrapped ordering.  We store Hit directly;
// the largest current hit is at the top and can be evicted when a smaller x arrives.
struct Stats2 {
    count: u64,
    heap: BinaryHeap<Hit>,
}

impl Stats2 {
    fn new() -> Self { Self { count: 0, heap: BinaryHeap::new() } }
    fn insert(&mut self, hit: Hit, keep: usize) {
        if self.heap.len() < keep {
            self.heap.push(hit);
        } else if let Some(top) = self.heap.peek() {
            if hit.x < top.x {
                self.heap.pop();
                self.heap.push(hit);
            }
        }
    }
    fn merge(&mut self, other: Stats2, keep: usize) {
        self.count += other.count;
        for h in other.heap.into_vec() { self.insert(h, keep); }
    }
}

fn modinv_pow2(a: u64) -> u64 {
    let mut inv = a;
    for _ in 0..6 { inv = inv.wrapping_mul(2u64.wrapping_sub(a.wrapping_mul(inv))); }
    inv
}

fn inverse_residue(bits: u64, k: usize, w: usize, p3: &[u64]) -> u64 {
    let mut q = 0u64;
    let mut seen = 0usize;
    for i in 0..k {
        if ((bits >> (k - 1 - i)) & 1) != 0 {
            q += p3[w - 1 - seen] << i;
            seen += 1;
        }
    }
    let mask = (1u64 << k) - 1;
    let inv = modinv_pow2(p3[w] & mask);
    let x0 = ((inv as u128 * q as u128) as u64).wrapping_neg() & mask;
    if x0 == 0 { 1u64 << k } else { x0 }
}

fn process_leaf(bits: u64, k: usize, w: usize, p3: &[u64], keep: usize, st: &mut Stats2) {
    st.count += 1;
    let x = inverse_residue(bits, k, w, p3);
    st.insert(Hit { x, bits }, keep);
}

fn gen_prefixes(t: usize, w: usize, bits: u64, k: usize, split: usize, p3: &[u64], out: &mut Vec<Prefix>) {
    if t == split {
        if p3[w] >= (1u64 << t) { out.push(Prefix { t, w, bits }); }
        return;
    }
    for bit in [1usize, 0usize] {
        let nw = w + bit;
        let nt = t + 1;
        // Positive lattice condition at every prefix, including the final leaf.
        if p3[nw] >= (1u64 << nt) {
            gen_prefixes(nt, nw, bits | ((bit as u64) << (k - 1 - t)), k, split, p3, out);
        }
    }
}

fn dfs_positive(t: usize, w: usize, bits: u64, k: usize, p3: &[u64], keep: usize, st: &mut Stats2) {
    if t == k {
        process_leaf(bits, k, w, p3, keep, st);
        return;
    }
    for bit in [1usize, 0usize] {
        let nw = w + bit;
        let nt = t + 1;
        if p3[nw] >= (1u64 << nt) {
            dfs_positive(nt, nw, bits | ((bit as u64) << (k - 1 - t)), k, p3, keep, st);
        }
    }
}

fn bitstr(bits: u64, k: usize) -> String {
    let mut s = String::with_capacity(k);
    for i in 0..k { s.push(if ((bits >> (k - 1 - i)) & 1) != 0 { '1' } else { '0' }); }
    s
}

fn main() {
    let args: Vec<String> = std::env::args().collect();
    let k: usize = args.get(1).map(|s| s.parse().unwrap()).unwrap_or(20);
    let nthreads: usize = args.get(2).map(|s| s.parse().unwrap()).unwrap_or(56);
    let keep: usize = args.get(3).map(|s| s.parse().unwrap()).unwrap_or(1000);
    if k >= 63 { eprintln!("expects k<63"); std::process::exit(2); }
    let mut p3 = vec![1u64; k + 1];
    for i in 1..=k { p3[i] = p3[i - 1] * 3; }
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
            let mut st = Stats2::new();
            loop {
                let idx = next.fetch_add(1, Ordering::Relaxed);
                if idx >= prefixes.len() { break; }
                let p = prefixes[idx];
                dfs_positive(p.t, p.w, p.bits, k, &p3, keep, &mut st);
            }
            st
        }));
    }
    let mut all = Stats2::new();
    for h in handles {
        let st = h.join().unwrap();
        all.merge(st, keep);
    }
    let mut hits = all.heap.into_vec();
    hits.sort_by_key(|h| h.x);
    print!("{{\"length\":{},\"count\":{},\"keep\":{},\"minimum\":{},\"hits\":[", k, all.count, keep, hits.first().map(|h| h.x).unwrap_or(0));
    for (i, h) in hits.iter().enumerate().take(100) {
        if i != 0 { print!(","); }
        print!("{{\"x\":{},\"bits\":\"{}\"}}", h.x, bitstr(h.bits, k));
    }
    println!("]}}");
}
