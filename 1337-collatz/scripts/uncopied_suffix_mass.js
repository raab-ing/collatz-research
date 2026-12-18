// Exact sum of the suffix mass bound, grouped by odd/even counts rather than placements.
const denominator = 160n * (1n << 800n);
let numerator = 0n;
for (let u = 37; u <= 500; u++) {
  let binomial = 1n;
  for (let b = 0; 5 * b < 3 * (u - 36); b++) {
    const clocks = Math.floor((3 * (u - 36) - 5 * b + 4) / 5);
    numerator += 297n * BigInt(clocks) * binomial * (1n << BigInt(800 - u - b));
    binomial = binomial * BigInt(u + b) / BigInt(b + 1);
  }
}
// For the tail, use the positive geometric bound with r=20/21.
const tailNumerator = 297n * 10941n * 20n ** 501n;
const tailDenominator = 160n * 21n ** 501n;
console.log(JSON.stringify({firstDepth:37,lastSummedDepth:500,
  finiteLessThan17PerMillion: numerator * 1000000n < 17n * denominator,
  tailLessThan1PerMillion: tailNumerator * 1000000n < tailDenominator,
  finiteUpperTrillionths: Number((numerator * 10n**12n + denominator - 1n) / denominator),
  tailUpperTrillionths: Number((tailNumerator * 10n**12n + tailDenominator - 1n) / tailDenominator)
}));
