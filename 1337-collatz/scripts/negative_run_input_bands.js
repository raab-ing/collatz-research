// Bound the product contributed by small run inputs in the shifted negative reference tree.
const hits = [];
let maxHitSteps = 0, repeats = 0, timeouts = 0;
for (let d = 4n; d <= 1702n; d += 2n) {
  if (d % 3n === 2n) continue;
  let v = d, steps = 0;
  const seen = new Set();
  while (v !== 1n && !seen.has(v) && steps < 358) {
    seen.add(v);
    steps++;
    if (v % 2n === 0n) v = 3n * v / 2n;
    else v = (v - 1n) / 2n;
  }
  if (v === 1n) { hits.push(d); maxHitSteps = Math.max(maxHitSteps, steps); }
  else if (seen.has(v)) repeats++;
  else timeouts++;
}
let numerator = 2n, denominator = 1n;
for (const v of hits.slice(0, 27)) { numerator *= v + 1n; denominator *= v; }
console.log(JSON.stringify({maxInput:1702, stepLimit:358, hits:hits.length, repeats, timeouts,
  maxHitSteps, first27:hits.slice(0,27).map(Number), numerator:String(numerator), denominator:String(denominator)}));
