---
title: "Putting the box to work: a worked example"
number: 13
chapter: 2
source: "Griffiths §2.2, Examples 2.2 and 2.3"
summary: "A particle starts in a smooth hump inside the box. Fourier's trick breaks it into energy states and shows that a measurement of its energy will give the lowest allowed value 99.8 percent of the time."
---

Let's watch the machinery from the last few articles run on an actual problem. Griffiths sets up a particle in the infinite square well whose starting wave function is a simple, smooth hump:

> Ψ(x, 0) = A x (a − x), for x between 0 and a

This is a parabola. It's zero at both walls, rises to a peak in the middle, and is zero outside the well. The question: what is the wave function at every later time?

## Step 1: normalize

First, fix the constant *A* so the total probability is 1. Square the function, add it up over the well, and set the result to 1. That gives A = √(30/a⁵). The exact value isn't important; what matters is that the starting state is now a legitimate, normalized wave function.

## Step 2: find the coefficients

Now use Fourier's trick. To find how much of each stationary state ψₙ the starting hump contains, multiply the hump by the corresponding sine wave and integrate across the well. The integral takes some calculus, two rounds of integration by parts, but the answer is clean:

- For **even** *n* (2, 4, 6, ...), cₙ = 0.
- For **odd** *n* (1, 3, 5, ...), cₙ = 8√15 / (nπ)³.

Why do the even ones vanish? Symmetry. The hump is symmetric about the middle of the well. The even-numbered states are antisymmetric about the middle: one half is the upside-down copy of the other. A symmetric shape contains *none* of an antisymmetric one; their overlap cancels exactly. So only the symmetric states, *n* = 1, 3, 5, ..., appear in the mix.

Also notice how fast the coefficients shrink: as 1/*n*³. The higher states contribute very little.

## Step 3: attach the wiggle factors

Each term gets its own time dependence, e^(−iEₙt/ħ), with Eₙ = n²π²ħ²/2ma². The full answer is an infinite sum of odd-numbered sine waves, each weighted by 1/*n*³ and each spinning at its own rate. That *is* the wave function at all times. It is exact, even if it isn't a closed-form expression.

## What would you measure?

Now the physics. If you measure the energy of this particle, what are you likely to get?

Look at the starting shape: a smooth single hump. It looks a lot like the ground state ψ₁, which is also a single smooth arch. So you'd expect the ground state to dominate the mix. It does, overwhelmingly:

> |c₁|² = (8√15/π³)² ≈ 0.998555

More than **99.8 percent** of energy measurements will return the ground-state energy *E*₁. The remaining 0.14 percent or so is spread over *E*₃, *E*₅, and higher. Griffiths checks that all the probabilities add to exactly 1, using a known infinite sum (1 + 1/3⁶ + 1/5⁶ + ... = π⁶/960). They do.

The expectation value of the energy, the probability-weighted average, comes out to

> ⟨H⟩ = 5ħ²/(ma²)

Compare that with the ground-state energy, *E*₁ = π²ħ²/(2ma²) ≈ 4.935 ħ²/(ma²). The average is very close to *E*₁, as you'd expect, but slightly *higher*: 5 instead of about 4.935. The small admixture of higher states pulls the average up a bit.

## Why the bookkeeping always works

Griffiths closes by showing these checks aren't lucky. That the probabilities |cₙ|² always add to 1 follows directly from the normalization of Ψ combined with orthonormality. When you expand the total probability, all the cross terms between different states vanish, and what's left is just the sum of the |cₙ|². In the same way, the expectation value of the Hamiltonian always reduces to the weighted sum of the energies, because each stationary state is an eigenstate of the Hamiltonian. The whole structure, with odds of each energy given by |cₙ|² and an average energy given by Σ|cₙ|²Eₙ, is self-consistent.

The lesson of the example goes beyond this one box. Given any starting shape, you can say exactly what an energy measurement might give and with what odds, and you can write down how the state will evolve. Everything follows from the stationary states and Fourier's trick.
