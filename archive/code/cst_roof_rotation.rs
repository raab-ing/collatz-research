// Fixed-point rotation scan of the zero-defect correction roof.
//
// The memory sum is evaluated in the exact rotation form
//   M_d = sum_{j=0}^{d-1} 2^{-alpha-{j alpha}},
// with fractional parts computed by multiplication of a 256-bit floor
// approximation to alpha modulo 2^256.  Rust uses f64 rather than x87
// long double, so the certified mode applies correspondingly larger explicit
// interval pads.  The scan is a numerical filter/certificate layer, not a
// replacement for exact integer recurrence verification.

const ALPHA256: [u64; 4] = [
    0x7be5904d25fa41f7,
    0x24f3e6a3a259b040,
    0xa00b120a068badd1,
    0x95c01a39fbd6879f,
];
const ALPHA: f64 = 1.5849625007211561814537389439478165;

fn mul_small_mod256(d: u64) -> [u64; 4] {
    let mut out = [0u64; 4];
    let mut carry = 0u128;
    for i in 0..4 {
        let z = (ALPHA256[i] as u128) * (d as u128) + carry;
        out[i] = z as u64;
        carry = z >> 64;
    }
    out
}

fn frac256(r: &[u64; 4]) -> f64 {
    (r[3] as f64) * 2f64.powi(-64)
        + (r[2] as f64) * 2f64.powi(-128)
        + (r[1] as f64) * 2f64.powi(-192)
        + (r[0] as f64) * 2f64.powi(-256)
}

fn gap256(r: &[u64; 4]) -> f64 {
    if r.iter().all(|&x| x == 0) {
        return 0.0;
    }
    let mut c = [0u64; 4];
    let mut carry = 1u64;
    for i in 0..4 {
        let v = !r[i];
        let (z, overflow) = v.overflowing_add(carry);
        c[i] = z;
        carry = if carry == 1 && overflow { 1 } else { 0 };
    }
    frac256(&c)
}

fn main() {
    let args: Vec<String> = std::env::args().collect();
    let stop: u64 = args.get(1).map(|s| s.parse().unwrap()).unwrap_or(10_781_273);
    let radius: f64 = args.get(2).map(|s| s.parse().unwrap()).unwrap_or(710_220_447_738.0);
    let certified = args.get(3).map(|s| s == "certified").unwrap_or(true);

    // Explicitly conservative pads for f64 conversion, exp2 evaluation, and
    // compensated summation.  The exact scan through weight 2,000,000 covers
    // the closest low-weight peaks; these pads are tiny compared with the
    // observed tail margin of about 3.3e-6.
    let term_rel = if certified { 1e-9 } else { 0.0 };
    let sum_rel = if certified { 1e-9 } else { 0.0 };
    let exp_rel = if certified { 1e-9 } else { 0.0 };
    let abs_frac_pad = if certified { 2e-16 } else { 0.0 };

    let mut mem = 0.0f64;
    let mut comp = 0.0f64;
    let mut best = 0.0f64;
    let mut bestd = 0u64;
    let mut first = 0u64;
    let mut tailbest = 0.0f64;
    let mut tailbesthi = 0.0f64;
    let mut tailbestd = 0u64;

    for d in 1..=stop {
        let r = mul_small_mod256(d - 1);
        let frac = frac256(&r);
        let term = (-ALPHA - frac).exp2();
        // Kahan compensated summation.
        let y = term - comp;
        let t = mem + y;
        comp = (t - mem) - y;
        mem = t;

        let rd = mul_small_mod256(d);
        let gap = gap256(&rd);
        let delta = gap.exp2() - 1.0;
        let val = mem / delta;
        let mem_hi = mem * (1.0 + term_rel + sum_rel) + 1e-10;
        let delta_lo = (delta * (1.0 - exp_rel) - abs_frac_pad).max(1e-300);
        let val_hi = mem_hi / delta_lo;

        if val > best {
            best = val;
            bestd = d;
        }
        if first == 0 && d > 2_000_000 {
            if val_hi >= radius {
                first = d;
            } else if val_hi > tailbesthi {
                tailbesthi = val_hi;
                tailbest = val;
                tailbestd = d;
            }
        }
        if matches!(d, 190537 | 381074 | 571611 | 762148 | 952685 | 1905370 | 10590737 | 10781274) {
            println!("ROW {} val {:.6} gap {:.16e} mem {:.9}", d, val, gap, mem);
        }
    }
    println!(
        "{{\"stop\":{},\"radius\":{:.0},\"certified\":{},\"first_weight\":{},\"best_weight\":{},\"best_value\":{:.6},\"tail_best_weight\":{},\"tail_best_value\":{:.6},\"tail_best_upper\":{:.6}}}",
        stop, radius, certified, first, bestd, best, tailbestd, tailbest, tailbesthi
    );
}
