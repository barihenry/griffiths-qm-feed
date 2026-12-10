---
title: "Incompatible observables and the minimum-uncertainty packet"
number: 32
chapter: 3
source: "Griffiths §3.5.1 (discussion) and §3.5.2"
summary: "Observables that don't commute can't share a full set of definite-value states, so measuring one spoils the other. And the wave functions that come exactly up against Heisenberg's limit are always bell curves."
---

The generalized uncertainty principle sorts pairs of observables into two classes.

**Incompatible observables** are pairs whose operators don't commute. Every such pair obeys an uncertainty principle. Incompatible observables can't have a complete set of shared eigenfunctions, meaning states in which both have definite values. (The short proof: if they did, applying the two operators in either order to any state would give the same result, which would make the commutator zero.) Position and momentum are the standard example. There is *no* state that is both a position eigenfunction and a momentum eigenfunction. One is an infinitely thin spike and the other an endless wave, and nothing is both.

**Compatible observables** are pairs whose operators *do* commute. They *can* have a complete set of simultaneous eigenfunctions, states in which both are definite. Griffiths previews an example from the hydrogen atom: the energy, the magnitude of the angular momentum, and the angular momentum along one axis are mutually compatible. Their shared eigenstates are labeled by three numbers at once, and those labels are the quantum numbers that organize the periodic table. (In matrix language: commuting hermitian matrices can be diagonalized by the same change of basis; non-commuting ones can't.)

## Not an extra assumption

Griffiths stresses that the uncertainty principle is not an additional rule bolted onto quantum theory. It's a *consequence* of the statistical interpretation. Then how is it enforced in an actual lab? Why can't you just measure the position, then the momentum, and know both?

You can measure the position. But that measurement collapses the wave function to a narrow spike, and a narrow spike, by Fourier analysis, contains a broad range of wavelengths, so a broad range of momenta. Now measure the momentum. The state collapses to a long sinusoidal wave with a well-defined wavelength. But that wave is spread out everywhere, so the particle no longer has the position you found a moment ago. The second measurement makes the first one obsolete.

Only if the state were simultaneously an eigenstate of both observables could you make the second measurement without disturbing the first result. In that case the second collapse wouldn't change anything. That's possible, in general, only for compatible observables.

In a footnote, Griffiths mentions the famous story Bohr and Heisenberg told about *why*: to see a particle you have to hit it with something, say a photon, and the photon gives it an uncontrollable kick. That picture has been influential, but he notes that recent work has called the Bohr–Heisenberg explanation into question. The cleaner account is the one above, which needs no story about kicks. It follows from collapse and Fourier analysis.

## Hitting the limit exactly

Twice already we've met wave functions that hit the limit σₓσₚ = ħ/2 exactly: the ground state of the harmonic oscillator and the Gaussian wave packet for a free particle. Is there a general description of *all* minimum-uncertainty states?

Look back at the proof. Two steps introduced inequalities: the Schwarz inequality and dropping the real part of a complex number. For the uncertainty product to be as small as possible, both must become equalities.

- The Schwarz inequality is an equality when the two vectors are parallel, meaning one is a multiple of the other: g = c·f for some complex number *c*.
- Dropping the real part loses nothing when that real part is zero. That forces *c* to be purely imaginary: c = ia, with *a* real.

So the condition for minimum uncertainty is g = ia·f. For position and momentum, this reads

> (−iħ d/dx − ⟨p⟩) Ψ = ia (x − ⟨x⟩) Ψ

That's a simple differential equation for Ψ, and its general solution is

> Ψ(x) = A e^(−a(x − ⟨x⟩)²/2ħ) e^(i⟨p⟩x/ħ)

A **Gaussian**, a bell curve centered at ⟨x⟩, multiplied by a plane wave carrying the average momentum ⟨p⟩. So the minimum-uncertainty wave packet is always a Gaussian, and sure enough, both of the earlier examples were Gaussians.

Griffiths adds one clarification: this is a statement about a single moment. If at some instant the wave function is Gaussian in *x*, then at that instant the uncertainty product is minimal. The wave function can evolve away from that form as time goes on. A free Gaussian packet, for example, spreads out and its uncertainty product grows. Only special situations, like the oscillator's ground state, stay at the minimum forever.
