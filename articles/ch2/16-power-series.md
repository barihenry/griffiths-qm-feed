---
title: "The brute-force route, and why energies are quantized"
number: 16
chapter: 2
source: "Griffiths §2.3.2"
summary: "Solving the oscillator by power series gives the same energies as the ladder method, and makes clear what quantization really is: only special energies produce wave functions that don't blow up."
---

The ladder-operator method is slick, but it depends on a lucky algebraic structure that most potentials don't have. So Griffiths also solves the harmonic oscillator the hard way, by attacking the differential equation directly with a **power series**. The method is general; it is the one he later uses for the hydrogen atom. It also gives a new, intuitive picture of *why* energy is quantized.

## Tidying up

First, a change of variables. Instead of position *x*, use a dimensionless version ξ ("xi"), which is *x* measured in natural units for the oscillator. Instead of the energy *E*, use *K*, the energy measured in units of ½ħω. The Schrödinger equation then becomes clean:

> d²ψ/dξ² = (ξ² − K) ψ

## Look at the tails first

Very far from the center, at large ξ, the ξ² term overwhelms the constant *K*, and the equation is roughly d²ψ/dξ² ≈ ξ²ψ. That has two kinds of approximate solutions: a Gaussian that dies off, e^(−ξ²/2), and one that explodes, e^(+ξ²/2). The exploding one can't be normalized, so physically acceptable solutions must behave like the dying Gaussian far from the center.

That suggests a strategy: "peel off" the Gaussian. Write ψ = h(ξ) e^(−ξ²/2) and hope that the remaining factor *h* is simpler. (Griffiths notes that although approximations motivated this step, everything from here on is exact.) Substituting gives a new equation for *h*.

## The power series

Now assume *h* can be written as a power series:

> h(ξ) = a₀ + a₁ξ + a₂ξ² + a₃ξ³ + ...

Plug it in. For the equation to hold at every ξ, the coefficient of each power must vanish separately. That produces a **recursion formula**:

> aⱼ₊₂ = (2j + 1 − K) / ((j + 1)(j + 2)) × aⱼ

which is entirely equivalent to the Schrödinger equation. Pick a₀ and the formula generates all the even coefficients. Pick a₁ and it generates all the odd ones. Two free constants are just what you'd expect for a second-order differential equation.

## The catch

But not every solution built this way is acceptable. For large *j*, the recursion is approximately aⱼ₊₂ ≈ (2/j)aⱼ, and a series with those coefficients behaves like e^(ξ²). Then ψ, which is *h* times e^(−ξ²/2), grows like e^(+ξ²/2), precisely the exploding behavior we had to avoid. (It's no surprise the bad solution sneaks back in, Griffiths notes. The recursion *is* the Schrödinger equation, so it has to contain both kinds of tail.)

There's only one way out: **the series must stop.** At some highest power *n*, the recursion must produce aₙ₊₂ = 0. Looking at the formula, that happens only if

> K = 2n + 1

for some whole number *n*. Translating back to energy:

> Eₙ = (n + ½)ħω, n = 0, 1, 2, ...

That is exactly what the ladder operators gave, reached by a completely different road.

## What quantization really is

It might seem odd that quantization should hinge on a technical detail of a power series. Griffiths offers a more intuitive way to see it.

The Schrödinger equation has solutions for *any* energy; in fact, it has two for every energy. But almost all of them blow up at large distances and can't be normalized. Try an energy slightly *below* an allowed value, say 0.49ħω, and compute the solution: its tails shoot off toward infinity in one direction. Try slightly *above*, say 0.51ħω, and the tails shoot off the *other* way. As you dial the energy smoothly from 0.49 to 0.51, the graph flips over, and at exactly 0.50 it threads the needle. Only there do the tails die off politely.

Griffiths calls this the "wag the dog" method: when the tail wags, you've just passed an allowed energy. On a computer it's called the **shooting method**, and it's a practical way to find allowed energies numerically. Allowed energies are simply the special values where the solution is well-behaved.

## Hermite polynomials and the classical limit

The polynomials *h* that survive are, up to an overall constant, the **Hermite polynomials**, a well-studied family in mathematics. The *n*th one has degree *n* and contains only even powers when *n* is even, only odd powers when *n* is odd. The stationary states are Hermite polynomials times the Gaussian.

Griffiths ends by comparing these states with a classical oscillator, and the differences are striking. The quantum particle has some probability of being found *outside* the classical turning points, in regions a classical mass with the same energy could never reach. In every odd-numbered state, the probability of finding the particle at the exact center is *zero*. But at large *n* a resemblance appears. Plot the probability density for *n* = 60 alongside the classical one (a classical mass lingers near the turning points, where it moves slowly), smooth out the quantum wiggles, and the two match quite well. Quantum mechanics shades into classical mechanics at high energies, as it should.
