# Changes made to the lecture notes

The notebooks were made from `Quantum Lectures.tex`. Where something in the notes looked like a slip, it was corrected in the notebook. The original `.tex` file has not been changed, and is in `source/`.

**Please check these.** If you disagree with one, it is easy to put back.

## Lectures 1 and 2: Mathematical overview

| In the notes | Now |
|:---|:---|
| Integers listed as …, −2, 1, 0, 1, … | …, −2, −1, 0, 1, … |
| *n* kets written x₁, …, x_k | x₁, …, x_n |
| Completeness: expansion written with e_j | e_i, to match the sum |
| Outer product example: dimensions of w and v | w is in C⁴ and v is in C³ |
| A_ij: "i is the column, j the row" | i is the row, j is the column |
| **σ_x was printed as the identity matrix** | [[0, 1], [1, 0]] |
| Pauli matrices and I are an "orthonormal" basis | "orthogonal" (each has squared length 2) |
| An entry 1₁ in the tensor product | w₁ |

## Lectures 3 and 4: Basic concepts

| In the notes | Now |
|:---|:---|
| θ in [0, π) | θ in [0, π], so that \|1⟩ is included |
| ħ called Planck's constant | reduced Planck constant |
| **Postulate 3: state after measurement had no square root** | divided by √⟨ψ\|P†P\|ψ⟩ |

## Lectures 5 and 6: Quantum computing

| In the notes | Now |
|:---|:---|
| EPR paper dated 1936 | 1935 |
| State space written H^(2ⁿ) | C^(2ⁿ) |

## Lecture 7: No-cloning

- The sentence ending "depicted as" had nothing after it. It now has a picture of a gate *U*.

## Lecture 8: Teleportation

| In the notes | Now |
|:---|:---|
| **Bob's state for the bits 11: α\|1⟩ + β\|0⟩** | α\|1⟩ − β\|0⟩, with a note that XZ gives \|ψ⟩ up to a global phase of −1 |
| Example state with 1/√2 was not normalised | 1/√3 |

## Lecture 9: Superdense coding

- Added a note that Y ⊗ I gives the state shown up to a global phase of −i.

## Lecture 10: Quantum cryptography

- The outcome in the rectilinear basis was drawn as ↘. It is now →.
- **Step 4 table:** the "Unrevealed" row did not match the bits that were tested (2, 5 and 10). It now shows bits 3, 8 and 9, with values 1, 0 and 1. The "Secret Key" row is blank, as in your notes.

## Lecture 12: Quantum algorithms

- Deutsch, step 4: the final state had a leftover factor of 2/√2. It is now \|0⟩.

## Lecture 13: Deriving the Bloch sphere

- "Unit circle" is now "unit sphere".

## Lecture 14: Bloch sphere II

- **Antipodal state:** the phase e^(iφ) is now e^(i(π+φ)). Without this, the two states are not orthogonal.

## Lecture 15: Schrödinger's equation

| In the notes | Now |
|:---|:---|
| Equation dated 1929 | 1926 |
| **Signs in R_y(θ)** | [[cos, −sin], [sin, cos]] of θ/2 |
| Taylor series: missing factorials, and I where Z was meant | both corrected |
| **H as a product of rotations, starting R_x(π/2)** | H = R_x(π) · R_y(π/2) · Ph(π/2) |
| Phase in ψ(π/2, π/2): e^(iπ/4) | e^(iπ/2) |
| Example dropped a global phase without saying so | phase shown |
| "See 1–2-qubit gates pdf pp. 16–37" | removed, as that file was not included |

## Lectures 16 and 17: Grover's algorithm

| In the notes | Now |
|:---|:---|
| ψ₀ for the marked item | x₀ |
| Double-angle identities for sin²θ and cos²θ | corrected |
| θ = 1/√N | sin θ = 1/√N, so θ ≈ 1/√N for large N |
| Reference to equation (*) | (#) |
| **Cost O(√N log N)** | O(√N (log N)²), since each step costs n² and n = log₂N |
| **Circuit had no Hadamards after the Oracle, or around the multi-controlled X** | redrawn with them |

## Shor's algorithm

| In the notes | Now |
|:---|:---|
| Arthur Miller, 1978 | Gary Miller, 1976 |
| Best classical algorithm "scales exponentially" | grows faster than any polynomial |
| Exponent in β₂ | corrected |
| **QFT called Hermitian** | unitary and symmetric (it is not Hermitian for N > 2) |
| N used both for the number to factor and the register size | register size is now Q = 2ᵗ |
| Phase after the inverse QFT | e^(−2πi l′j₀/r) |
| "Implement this controlled rotation with 4 gates" | "the two-qubit QFT" |
| Some limits of sums | corrected |

One picture (Capture2) appeared twice, and now appears once. Small spelling slips were corrected throughout.

## Left as they are, for you to consider

- **No-cloning proof.** It takes two "linearly independent" states and normalises their sum by 1/√2. That is exact only if they are orthogonal.
- **Shor.** The working assumes that *r* divides *Q*, which is true in the example but not in general.
- **Shor.** Two ways a run can fail are not mentioned: a^(r/2) ≡ −1 (mod N), and l′ sharing a factor with r.
- **Lecture 10.** It says that nobody has yet found a way to send meaningful messages directly by quantum means. There is now research on "quantum secure direct communication".

## Added

- A "Try it in Python" section at the end of each set of notes.
- Plots of the Oracle, the inversion about the mean, and the rotation in Grover's algorithm.
- The circuit diagrams that were drawn in LaTeX have been redrawn as pictures by `figures/draw_circuits.py`.
