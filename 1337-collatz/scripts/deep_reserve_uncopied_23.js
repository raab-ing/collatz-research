// Exact certificate for the 23rd odd inverse beyond a deep-reserve cut.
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

const modulus = 3n ** 23n;
let unit = 1n;
for (let s = 0n; s < 22n; s++) {
  unit = (unit + 3n ** (s + 1n) * unit ** 2n
    + 3n ** (2n * s + 1n) * unit ** 3n) % modulus;
}
const digit = 2n * unit % modulus;
let candidate = digit;
let clock = 0n;
let phases = 0;
const survivors = [];
for (let h = 359n; h <= 1000000n; h++) {
  const e = hi * (h + 23n) / denom;
  if (e * denom <= lo * (h + 22n)) continue;
  phases++;
  while (clock < e + h) {
    candidate = 2n * candidate % modulus;
    clock++;
  }
  if (candidate > 1333334n && candidate < 1665000n && candidate % 2n === 0n) {
    survivors.push([Number(h), Number(e), Number(candidate)]);
  }
}
console.log(JSON.stringify({
  min_h: 359, max_h: 1000000, modulus: Number(modulus),
  digit: Number(digit), phases, survivors,
}));
