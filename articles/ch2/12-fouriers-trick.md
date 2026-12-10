---
title: "Orthogonality, completeness, and Fourier's trick"
number: 12
chapter: 2
source: "Griffiths §2.2 (properties of the stationary states)"
summary: "The particle-in-a-box states have four properties that turn out to hold almost everywhere in quantum mechanics. Two of them, orthonormality and completeness, give a neat way to break any wave function into its energy components."
---

The stationary states of the infinite square well, the sine waves ψ₁, ψ₂, ψ₃, ..., aren't just a list of solutions. As a family, they have four properties that turn out to be central to all of quantum mechanics.

## Property 1: alternately even and odd

Measured from the center of the well, the states alternate in symmetry. ψ₁ is **even**: it's a mirror image of itself across the center. ψ₂ is **odd**: one side is the upside-down mirror image of the other. ψ₃ is even again, and so on. This holds whenever the potential itself is symmetric.

## Property 2: one more node each time

As you go up in energy, each state has one more **node**, a point in the interior where the wave function crosses zero. (The walls don't count.) ψ₁ has none, ψ₂ has one, ψ₃ has two. Griffiths notes that this pattern is universal, true no matter what shape the potential has. More wiggles means more curvature, and more curvature means more kinetic energy.

## Property 3: orthonormal

The states are **orthogonal** to each other. The word comes from geometry, where it means "perpendicular," and the analogy is deliberate. For two ordinary arrows, the dot product measures how much one points along the other, and it's zero when they're perpendicular. For two functions, the analogous measure is to multiply them together point by point (with complex conjugation on the first) and add up the result over the whole region. For any two *different* states of the square well, that sum is exactly zero. Their positive and negative regions overlap in a perfectly balanced way.

For a state paired with itself, the same sum is just the normalization integral, which is 1. Griffiths packages both facts into one compact statement using the **Kronecker delta**, a symbol δₘₙ that equals 1 when *m* = *n* and 0 otherwise:

> ∫ ψₘ∗ ψₙ dx = δₘₙ

Functions with this property are called **orthonormal**: orthogonal *and* normalized. Think of them as a set of mutually perpendicular unit arrows, like the *x*, *y*, and *z* axes, except that there are infinitely many of them.

## Property 4: complete

Finally, the states are **complete**. Any reasonable function *f(x)* on the interval can be written as a combination of them:

> f(x) = c₁ψ₁(x) + c₂ψ₂(x) + c₃ψ₃(x) + ...

If you've seen Fourier series, you'll recognize this. Breaking a function into a sum of sine waves is exactly what a Fourier series does, and the mathematical guarantee that it works for "any" function is known as **Dirichlet's theorem**. In the arrow analogy, completeness means the set of axes is big enough: every possible arrow can be built from them, with no direction left out.

## Fourier's trick

Orthonormality and completeness together give an elegant way to find the coefficients. Griffiths calls it **Fourier's trick**.

Suppose you know *f(x)* and want the coefficient c₃. Multiply both sides of the expansion by ψ₃∗ and integrate over the whole interval. On the right side, every term in the sum gets multiplied by ψ₃ and integrated, and by orthogonality every one of those integrals is zero, *except* the one where ψ₃ meets itself, which gives 1. The Kronecker delta "kills every term in the sum" but one. What survives is just c₃. So:

> cₙ = ∫ ψₙ∗ f(x) dx

In arrow language, this is like finding the *x*-component of a vector by taking its dot product with the *x*-axis. The overlap of *f* with each basis state tells you how much of that state is in *f*.

## Why it matters

Griffiths stresses that these properties are not peculiar to the infinite square well. Symmetric potentials give alternately even and odd states. The node pattern is universal. Orthogonality is very general, and he proves it in Chapter 3. Completeness holds for every potential you're likely to meet, although, he admits, the proofs are "nasty and laborious," and most physicists simply assume it "and hope for the best."

These properties are exactly what make the recipe from the previous articles work. Completeness guarantees that *any* starting wave function Ψ(x, 0) can be written as a combination of stationary states. Fourier's trick tells you the coefficients:

> cₙ = √(2/a) ∫ sin(nπx/a) Ψ(x, 0) dx

Attach the wiggle factors and you have Ψ at all later times. "That *does* it," Griffiths writes, and the same ritual works for any potential. Only the particular shape of the ψs and the formula for the allowed energies change from problem to problem.
