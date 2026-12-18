// Exact clock, residue and first-hit screen for uncopied odd inverses 37 through 44.
const scale = 10n ** 24n;
const denom = 10n ** 15n;
const lo = 584962500721155n;
const hi = 584962500721157n;

// Bound log((m+1)/(m-1)) by the first 18 terms of its atanh series.
function logBounds(m) {
  let lower = 0n;
  for (let i = 1n; i <= 35n; i += 2n) {
    lower += 2n * scale / (i * m ** i);
  }
  const tail = 2n * scale * m * m / (37n * m ** 37n * (m * m - 1n));
  return [lower, lower + 19n + tail];
}

const [a, b] = logBounds(5n);
const [c, d] = logBounds(3n);
if (!(lo * d < denom * a && denom * b < hi * c)) {
  throw new Error("Could not enclose log2(3/2)");
}

const M = 10000000n;
const rows = [];
for (let u = 37; u <= 44; u++) {
  const mod = 3n ** BigInt(u);
  let unit = 1n;
  for (let s = 0; s < u - 1; s++) {
    unit = (unit + 3n ** BigInt(s + 1) * unit ** 2n
      + 3n ** BigInt(2 * s + 1) * unit ** 3n) % mod;
  }
  const digit = 2n * unit % mod;
  const inv2 = (mod + 1n) / 2n;
  const weights = Array.from({length: u}, (_, a) =>
    3n ** BigInt(a) * inv2 ** BigInt(a + 1) % mod);
  const maxB = Number(hi * BigInt(u - 36) / denom);

  for (let b = 0; b <= maxB; b++) {
    const upper = 459n * mod / 2n ** BigInt(u + b + 7);
    if (upper <= M) { rows.push({u,b,excludedByHeight:true}); continue; }
    const shifts = new Set();
    function collect(j, aMin, sum, factor) {
      if (j === b) { shifts.add(sum); return; }
      for (let a = aMin; a < u; a++) {
        collect(j + 1, a, (sum + weights[a] * factor) % mod, factor * inv2 % mod);
      }
    }
    collect(0, 0, 0n, 1n);
    const list = [...shifts].sort((a, b) => a < b ? -1 : a > b ? 1 : 0);
    function lowerBound(x) {
      let l = 0, r = list.length;
      while (l < r) {
        const m = (l + r) >> 1;
        if (list[m] < x) l = m + 1; else r = m;
      }
      return l;
    }
    let clock = 0n, phase = digit, pairs = 0, residueHits = 0;
    const survivors = [], examples = [];
    function inspect(left, right, h, e) {
      for (let k = lowerBound(left); k < list.length && list[k] <= right; k++) {
        const D = (phase - list[k] + mod) % mod;
        if (D % 2n !== 0n) continue;
        residueHits++;
        let v = D, t = 0n, q = 0n;
        const seen = new Set();
        while (v !== 1n && !seen.has(v) && t < e + h) {
          seen.add(v);
          t++;
          if (v % 2n === 0n) { v = 3n * v / 2n; q++; }
          else v = (v - 1n) / 2n;
        }
        if (examples.length < 3) examples.push([Number(h), Number(e), Number(D), Number(t), Number(q), v === 1n ? "hit" : seen.has(v) ? "repeat" : "cutoff"]);
        if (v === 1n && t === h + e && q === h) {
          survivors.push([Number(h), Number(e), Number(D)]);
        }
      }
    }
    for (let h = 359n; h <= 1000000n; h++) {
      const min = lo * (h + 36n) / denom + 1n;
      const max = hi * (h + BigInt(u)) / denom - BigInt(b);
      for (let e = min; e <= max; e++) {
        pairs++;
        while (clock > e + h) { phase = phase * inv2 % mod; clock--; }
        while (clock < e + h) { phase = 2n * phase % mod; clock++; }
        const left = phase - upper;
        const right = phase - M - 1n;
        if (right < 0n) inspect(left + mod, right + mod, h, e);
        else if (left < 0n) {
          inspect(0n, right, h, e);
          inspect(left + mod, mod - 1n, h, e);
        } else inspect(left, right, h, e);
      }
    }
    rows.push({u,b,shifts:list.length,pairs,residueHits,examples,survivors});
  }
}
console.log(JSON.stringify(rows));
