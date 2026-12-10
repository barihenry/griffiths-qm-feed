---
title: "Momentum space: the wave function's other face"
number: 30
chapter: 3
source: "Griffiths §3.4 (second half), Example 3.4"
summary: "Applying the general measurement rule to momentum produces a second wave function, the Fourier transform of the first, that gives the odds of each momentum the way the ordinary one gives the odds of each position."
---

Apply the generalized statistical interpretation to momentum. The eigenfunctions of momentum are the waves (1/√(2πħ)) e^(ipx/ħ), and the coefficient for each momentum *p* is the inner product of that wave with Ψ:

> c(p) = (1/√(2πħ)) ∫ e^(−ipx/ħ) Ψ(x, t) dx

This quantity is so important it gets its own name and symbol: the **momentum-space wave function**, Φ(p, t) (capital phi). It is, essentially, the **Fourier transform** of the ordinary wave function. By Plancherel's theorem, the transform runs both ways: Ψ is the inverse Fourier transform of Φ.

> Φ(p, t) = (1/√(2πħ)) ∫ e^(−ipx/ħ) Ψ(x, t) dx
> Ψ(x, t) = (1/√(2πħ)) ∫ e^(ipx/ħ) Φ(p, t) dp

By the general rule, the probability that a momentum measurement gives a result in a small range *dp* is

> |Φ(p, t)|² dp

So |Φ|² is to momentum exactly what |Ψ|² is to position: a probability density.

## Two faces of the same state

To keep them apart, the ordinary Ψ(x, t) is now called the **position-space wave function**. Ψ and Φ contain *exactly the same information*. Each can be computed from the other, so neither is more fundamental. They're two views of one underlying state. One is organized by "how likely is each position," the other by "how likely is each momentum."

The uncertainty principle is built into this relationship. A function that is narrow in *x* has a Fourier transform that is broad in *p*, and vice versa. That's a mathematical fact about Fourier transforms, and it is why a sharply localized particle has a widely uncertain momentum.

## A worked example

Griffiths computes a concrete case. A particle is in the single bound state of the delta-function well from Chapter 2. Its position-space wave function is a symmetric peak, decaying exponentially on both sides. What's the probability that a momentum measurement gives a value larger than p₀ = mα/ħ, a natural momentum scale for this problem?

First, Fourier-transform the position wave function. The integral can be looked up, and the result is

> Φ(p, t) = √(2/π) · p₀^(3/2) / (p² + p₀²) × (wiggle factor)

In momentum space, the sharp, kinked peak in position becomes a smooth, rounded bump centered at zero momentum. It has a characteristic width p₀ and falls off like 1/p² at large momenta.

Then square it and add up the probability from p₀ to infinity. The integral can also be looked up:

> probability = 1/4 − 1/(2π) ≈ 0.0908

So about **9 percent** of momentum measurements on this state would give a value above p₀. (By symmetry, another 9 percent fall below −p₀.)

## Operators in momentum space

Griffiths closes with an exercise that highlights the symmetry. Everything in position space has a twin in momentum space. In position space, position acts by *multiplying by x*, and momentum acts by *differentiating*: −iħ ∂/∂x. In momentum space the roles swap. Momentum acts by *multiplying by p*, and position acts by *differentiating*:

> x̂ → iħ ∂/∂p (in momentum space)

(The sign flips compared with momentum in position space.) So the expectation value of any observable can be computed in either space, sandwiching the appropriate form of the operator between Φ∗ and Φ and integrating over *p*. In principle, Griffiths notes, you can do every calculation in momentum space just as well as in position space, though not always as easily.

## The deeper point

This is a first glimpse of an idea Chapter 3 is building toward. The "wave function" isn't uniquely Ψ(x). It's one particular *representation* of the state, the one organized by position. Φ(p) is another, organized by momentum. The list of energy coefficients cₙ from Chapter 2 is a third. They're like describing the same arrow with different sets of axes. That idea, a state vector that exists independently of any representation, is made precise in the final articles of this series.
