/* The SO(n) principle frame: generators, exponentials, detents, legibility.
   n-agnostic; n comes from principles.json, so an SO(n+1) fission event is a
   data change (LANES.md protocol). Pure mathematics, no platform imports. */

export type Mat = number[][];

export function idM(n: number): Mat {
  const M: Mat = [];
  for (let i = 0; i < n; i++) {
    const row: number[] = [];
    for (let j = 0; j < n; j++) row.push(i === j ? 1 : 0);
    M.push(row);
  }
  return M;
}

export function zeroM(n: number): Mat {
  const M: Mat = [];
  for (let i = 0; i < n; i++) M.push(new Array<number>(n).fill(0));
  return M;
}

export function mul(A: Mat, B: Mat): Mat {
  const n = A.length;
  const C = zeroM(n);
  for (let i = 0; i < n; i++)
    for (let k = 0; k < n; k++) {
      const a = A[i][k];
      if (a) for (let j = 0; j < n; j++) C[i][j] += a * B[k][j];
    }
  return C;
}

export function transpose(A: Mat): Mat {
  const n = A.length;
  const C = zeroM(n);
  for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) C[i][j] = A[j][i];
  return C;
}

export function addM(A: Mat, B: Mat): Mat {
  const n = A.length;
  const C = zeroM(n);
  for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) C[i][j] = A[i][j] + B[i][j];
  return C;
}

export function scaleM(A: Mat, s: number): Mat {
  const n = A.length;
  const C = zeroM(n);
  for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) C[i][j] = A[i][j] * s;
  return C;
}

export function frob(A: Mat, B?: Mat): number {
  const n = A.length;
  let s = 0;
  for (let i = 0; i < n; i++)
    for (let j = 0; j < n; j++) {
      const d = A[i][j] - (B ? B[i][j] : 0);
      s += d * d;
    }
  return Math.sqrt(s);
}

/** Matrix exponential by scaling and squaring with a Taylor series. */
export function matExp(M: Mat): Mat {
  const n = M.length;
  let norm = 0;
  for (let i = 0; i < n; i++) {
    let r = 0;
    for (let j = 0; j < n; j++) r += Math.abs(M[i][j]);
    norm = Math.max(norm, r);
  }
  let k = 0;
  while (norm > 0.5) {
    norm /= 2;
    k++;
  }
  const S = scaleM(M, 1 / Math.pow(2, k));
  let term = idM(n);
  let sum = idM(n);
  for (let i = 1; i <= 18; i++) {
    term = scaleM(mul(term, S), 1 / i);
    sum = addM(sum, term);
  }
  for (let i = 0; i < k; i++) sum = mul(sum, sum);
  return sum;
}

/** The n-cycle permutation e_i -> e_{i+1}. */
export function cycleP(n: number): Mat {
  const M = zeroM(n);
  for (let i = 0; i < n; i++) M[(i + 1) % n][i] = 1;
  return M;
}

/** Principal logarithm of the n-cycle (odd n): exp(m * logP) = P^m exactly,
    so integer wheel clicks are exact axis permutations with period n.
    Built in the circulant skew basis B_k = P^k - P^(n-k): on the Fourier plane j
    each B_k acts with frequency 2 sin(2 pi j k / n), and the principal log needs
    plane j to turn at angle 2 pi j / n, giving an m-by-m linear system. */
export function logP(n: number): Mat {
  if (n % 2 === 0)
    throw new Error('logP: even n puts an eigenvalue at -1; choose a detent generator explicitly');
  const m = (n - 1) / 2;
  // S c = rhs, S[j-1][k-1] = 2 sin(2 pi j k / n), rhs[j-1] = 2 pi j / n
  const S: number[][] = [];
  const rhs: number[] = [];
  for (let j = 1; j <= m; j++) {
    const row: number[] = [];
    for (let k = 1; k <= m; k++) row.push(2 * Math.sin((2 * Math.PI * j * k) / n));
    S.push(row);
    rhs.push((2 * Math.PI * j) / n);
  }
  const c = solveLinear(S, rhs);
  const P = cycleP(n);
  let L = zeroM(n);
  let Pk = idM(n);
  for (let k = 1; k <= m; k++) {
    Pk = mul(Pk, P);
    L = addM(L, scaleM(addM(Pk, scaleM(transpose(Pk), -1)), c[k - 1]));
  }
  return L;
}

/** Gaussian elimination with partial pivoting for the small logP system. */
function solveLinear(A: number[][], b: number[]): number[] {
  const m = A.length;
  const M = A.map((row, i) => [...row, b[i]]);
  for (let col = 0; col < m; col++) {
    let piv = col;
    for (let r = col + 1; r < m; r++) if (Math.abs(M[r][col]) > Math.abs(M[piv][col])) piv = r;
    [M[col], M[piv]] = [M[piv], M[col]];
    const d = M[col][col];
    if (Math.abs(d) < 1e-12) throw new Error('logP: singular system');
    for (let j = col; j <= m; j++) M[col][j] /= d;
    for (let r = 0; r < m; r++) {
      if (r === col) continue;
      const f = M[r][col];
      if (f) for (let j = col; j <= m; j++) M[r][j] -= f * M[col][j];
    }
  }
  return M.map((row) => row[m]);
}

/** The original cyclic generator P - P^T, scaled so its fastest plane matches
    log P's fastest plane. Quasi-periodic for n = 5 (golden-ratio frequencies):
    kept as the contrast case. */
export function origGenerator(n: number): Mat {
  const P = cycleP(n);
  const A1 = addM(P, scaleM(transpose(P), -1));
  const m = Math.floor(n / 2);
  const thetaMax = (2 * Math.PI * m) / n;
  let a1max = 0;
  for (let k = 1; k <= m; k++) a1max = Math.max(a1max, Math.abs(2 * Math.sin((2 * Math.PI * k) / n)));
  return scaleM(A1, thetaMax / a1max);
}

export type FrameMode = 'logp' | 'orig' | 'givens';

export interface FrameEngine {
  n: number;
  frameAt(mode: FrameMode, theta: number): Mat;
}

/** Stateful only for the Givens schedule cache; all outputs deterministic. */
export function createFrameEngine(n: number, visible = 3): FrameEngine {
  const L = logP(n);
  const A = origGenerator(n);
  const HALFPI = Math.PI / 2;
  const modn = (m: number) => ((m % n) + n) % n;

  const rotVH = (v: number, h: number, ang: number): Mat => {
    const R = idM(n);
    const c = Math.cos(ang);
    const s = Math.sin(ang);
    R[v][v] = c;
    R[h][h] = c;
    R[h][v] = s;
    R[v][h] = -s;
    return R;
  };
  const coordOf = (D: Mat, axis: number): number => {
    let bi = 0;
    let bv = 0;
    for (let j = 0; j < n; j++) {
      const a = Math.abs(D[j][axis]);
      if (a > bv) {
        bv = a;
        bi = j;
      }
    }
    return bi;
  };

  const G: { min: number; max: number; D: Record<number, Mat>; step: Record<number, { v: number; h: number; sig: number }> } = {
    min: 0,
    max: 0,
    D: { 0: idM(n) },
    step: {},
  };
  const gForward = () => {
    const m = G.max;
    const D = G.D[m];
    const out = modn(m);
    const inn = modn(m + visible);
    const v = coordOf(D, out);
    const h = coordOf(D, inn);
    const s = Math.sign(D[h][inn]) || 1;
    const sig = -s;
    G.step[m] = { v, h, sig };
    G.D[m + 1] = mul(rotVH(v, h, sig * HALFPI), D);
    G.max = m + 1;
  };
  const gBackward = () => {
    const m = G.min - 1;
    const Dn = G.D[m + 1];
    const out = modn(m);
    const inn = modn(m + visible);
    const v = coordOf(Dn, inn);
    const h = coordOf(Dn, out);
    G.step[m] = { v, h, sig: 1 };
    G.D[m] = mul(transpose(rotVH(v, h, HALFPI)), Dn);
    G.min = m;
  };
  const frameG = (th: number): Mat => {
    th = Math.max(-380, Math.min(380, th));
    const m = Math.floor(th);
    const t = th - m;
    while (G.max < m + 1) gForward();
    while (G.min > m) gBackward();
    const st = G.step[m];
    return mul(rotVH(st.v, st.h, st.sig * t * HALFPI), G.D[m]);
  };

  return {
    n,
    frameAt(mode: FrameMode, theta: number): Mat {
      if (mode === 'givens') return frameG(theta);
      if (mode === 'orig') return matExp(scaleM(A, theta));
      return matExp(scaleM(L, theta));
    },
  };
}

export function purity(F: Mat, i: number): number {
  let m = 0;
  for (let j = 0; j < F.length; j++) m = Math.max(m, Math.abs(F[j][i]));
  return m;
}

export function legibility(F: Mat): number {
  let s = 0;
  for (let i = 0; i < F.length; i++) s += purity(F, i);
  return s / F.length;
}

/** Norm of an axis column's projection into the visible window (first `visible` rows). */
export function visibility(F: Mat, i: number, visible = 3): number {
  let s = 0;
  for (let r = 0; r < visible; r++) s += F[r][i] * F[r][i];
  return Math.sqrt(s);
}

export function matPow(P: Mat, k: number): Mat {
  const n = P.length;
  const kk = ((k % n) + n) % n;
  let M = idM(n);
  for (let i = 0; i < kk; i++) M = mul(M, P);
  return M;
}
