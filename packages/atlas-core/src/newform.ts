/* The modular side of the worked curves (VI06). Both have complex
   multiplication by ℤ[i], so their newforms are sums over Gaussian integers.
   scripts/newforms.py expands eta quotients instead. validateEvidence compares
   the two, and neither uses a point count. */

export interface Newform {
  /** The worked curve it belongs to. */
  example: string;
  level: number;
  /** The eta quotient, written out. */
  text: string;
  series: string;
  /** a₁, a₂, … */
  coefficients: number[];
  /** The quadratic symbol (symbol/n) that twists the form of level 32, or null for that form itself. */
  symbol: 2 | null;
  /** The claims for its level and for the form. */
  conductor: string;
  claim: string;
}

/** (2/n) for odd n, 0 for even n. */
const symbolOfTwo = (n: number): number => (n % 2 === 0 ? 0 : n % 8 === 1 || n % 8 === 7 ? 1 : -1);

/** aₙ of Σ α q^N(α) over the Gaussian integers α ≡ 1 mod 2+2i, twisted by the symbol if there is one. */
export function gaussianCoefficient(n: number, symbol: 2 | null): number {
  const r = Math.floor(Math.sqrt(n));
  let sum = 0;
  for (let x = -r; x <= r; x++)
    for (let y = -r; y <= r; y++)
      if (x * x + y * y === n && (x - 1 + y) % 4 === 0 && (y - x + 1) % 4 === 0) sum += x; // the imaginary parts cancel in pairs
  return sum === 0 ? 0 : symbol === 2 ? sum * symbolOfTwo(n) : sum;
}
