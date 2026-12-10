---
title: "The rule for every measurement"
number: 29
chapter: 3
source: "Griffiths §3.4 (first half)"
summary: "One general principle covers every measurement: break the wave function into the eigenfunctions of what you're measuring, and the squared size of each piece is the probability of getting that result. Born's original rule falls out as a special case."
---

By the end of Chapter 2 we had two separate rules. Chapter 1 told us how to find the probability of a position measurement and the expectation value of anything. Chapter 2 told us the possible results of an *energy* measurement and their odds. Griffiths can now state a single principle that covers all of these and every other measurement besides. Together with the Schrödinger equation, which governs how the wave function evolves, he calls it "the foundation of quantum mechanics."

## The generalized statistical interpretation

> If you measure an observable *Q* on a particle in the state Ψ, you are certain to get **one of the eigenvalues** of the hermitian operator Q̂.
>
> If the spectrum is discrete, the probability of getting the particular eigenvalue qₙ, whose eigenfunction is fₙ, is |cₙ|², where cₙ = ⟨fₙ | Ψ⟩.
>
> If the spectrum is continuous, the probability of getting a result in a small range dz around q(z) is |c(z)|² dz, where c(z) = ⟨f_z | Ψ⟩.
>
> Upon measurement, the wave function collapses to the corresponding eigenstate.

(For a continuous spectrum, the collapse is to a narrow range around the measured value, set by the precision of the instrument.)

## Why it's plausible

This is radically unlike anything in classical physics, but a different angle makes it seem natural. Because an observable's eigenfunctions are complete, any wave function can be written as a combination of them:

> Ψ = c₁f₁ + c₂f₂ + c₃f₃ + ...

And because they're orthonormal, Fourier's trick gives each coefficient as an inner product: cₙ = ⟨fₙ | Ψ⟩.

Qualitatively, cₙ tells you "how much of fₙ is contained in Ψ." Given that a measurement *must* return one of the eigenvalues, it seems reasonable that the odds of getting qₙ depend on how much fₙ is in the mix. Since probabilities in quantum mechanics always come from squared magnitudes, the precise measure is |cₙ|². That, Griffiths says, is the essential message.

He also repeats a warning about language. People often say "|cₙ|² is the probability that the particle *is in* the state fₙ." That's wrong. The particle is in the state Ψ, period. |cₙ|² is the probability that a *measurement* of *Q* would give qₙ. It's true that such a measurement will leave the particle in fₙ afterward, but that's a different claim.

## Consistency checks

Two things must work out if this is right, and both do.

**The probabilities must add up to one.** Expand the normalization of Ψ, ⟨Ψ|Ψ⟩ = 1, in terms of the eigenfunctions. Every cross term between different eigenfunctions vanishes by orthogonality, leaving |c₁|² + |c₂|² + ... = 1. Normalization of the wave function guarantees that the measurement odds add up.

**The average must match.** The expectation value of *Q* should be each possible eigenvalue times its probability, summed: ⟨Q⟩ = Σ qₙ|cₙ|². Expanding ⟨Ψ|Q̂Ψ⟩, letting Q̂ act on each eigenfunction (which just multiplies it by its eigenvalue), and using orthonormality again gives exactly that. "So far, at least," Griffiths writes, "everything looks consistent."

## Recovering Born's rule

As a check, it's "overkill, but worth checking," he says: does the general rule reproduce the original statistical interpretation for position?

From the previous article, every real number *y* is an eigenvalue of position, with eigenfunction δ(x − y). The coefficient is

> c(y) = ⟨δ(x − y) | Ψ⟩ = Ψ(y, t)

because the delta function picks out the value of Ψ at *y*. So the probability of finding the particle in a range *dy* is |Ψ(y, t)|² dy. That's exactly Born's original statement. The rule we started with in Chapter 1 is just the position case of the general principle.

The same goes for energy. Expand Ψ in the Hamiltonian's eigenfunctions, the stationary states, and the coefficients are the cₙ of Chapter 2, with |cₙ|² as the energy probabilities. Griffiths had promised a justification for that rule. Here it is.

## What changed

Conceptually, this unifies everything. To predict *any* measurement:

1. Find the eigenfunctions and eigenvalues of the observable's operator.
2. Expand the wave function in those eigenfunctions.
3. The possible results are the eigenvalues; the probabilities are the squared coefficients.
4. After the measurement, the state is the eigenfunction that matched the result.

Position, energy, momentum, angular momentum, spin: all are handled the same way. The next article applies the rule to momentum, which leads to a second, equally valid way of writing the wave function.
