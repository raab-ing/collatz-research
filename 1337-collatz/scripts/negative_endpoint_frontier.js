// Endpoint-only census for the run-input clock bound. No suffixes are enumerated.
const lower = 1333334, upper = 10000000, cutoff = 512;
const cycle = 65535;
const BigIntBound = BigInt(Number.MAX_SAFE_INTEGER);
const NumberBound = Math.floor(Number.MAX_SAFE_INTEGER / 3);
const cache = new Uint16Array(upper + 1);
cache[1] = 1; // hit duration plus one, reserving zero for unknown
let hits = 0, cycles = 0, unresolved = 0, maxHit = 0, maxHitD = null;
let examples = [];
for (let D = lower + 2; D <= upper; D += 2) {
  let v = D, stack = [], seen = new Set();
  let answer = 0;
  for (;;) {
    if (typeof v === "number" && v <= upper && cache[v]) { answer = cache[v]; break; }
    if (seen.has(v)) { answer = cycle; break; }
    if (stack.length === cutoff) break;
    seen.add(v);
    stack.push(v);
    if (typeof v === "bigint") {
      v = v % 2n === 0n ? 3n * (v / 2n) : (v - 1n) / 2n;
      if (v <= BigIntBound) v = Number(v);
    } else if (v % 2 === 0) {
      const half = v / 2;
      v = half <= NumberBound ? 3 * half : 3n * BigInt(half);
    } else v = (v - 1) / 2;
  }
  if (answer === cycle) {
    cycles++;
    for (const w of stack) if (w <= upper) cache[w] = cycle;
  } else if (answer > 0) {
    const steps = stack.length + answer - 1;
    if (steps > cutoff) {
      unresolved++;
      if (examples.length < 10) examples.push(D);
      continue;
    }
    hits++;
    if (steps > maxHit) { maxHit = steps; maxHitD = D; }
    for (let i = stack.length - 1; i >= 0; i--) {
      answer++;
      if (stack[i] <= upper) cache[stack[i]] = answer;
    }
  } else {
    unresolved++;
    if (examples.length < 10) examples.push(D);
  }
}
console.log(JSON.stringify({lowerExclusive:lower,upperInclusive:upper,stepLimit:cutoff,hits,cycles,unresolved,maxHit,maxHitD,examples}));
