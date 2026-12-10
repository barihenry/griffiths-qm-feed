---
title: "The free particle and the trouble with definite energy"
number: 17
chapter: 2
source: "Griffiths §2.4 (first half)"
summary: "A particle with no forces on it should be the easiest case. Instead it turns up a wave moving at the wrong speed and solutions that can't be normalized, and the fix is the wave packet."
---

Next comes what *should* be the simplest case of all: the **free particle**, with no potential anywhere. Classically, a free particle just coasts at constant speed. In quantum mechanics, Griffiths warns, the problem is "surprisingly subtle."

## Traveling waves

With *V* = 0, the time-independent Schrödinger equation is the same one that held inside the infinite square well. This time Griffiths writes the solutions as complex exponentials rather than sines and cosines:

> ψ(x) = A e^(ikx) + B e^(−ikx)

The two forms are mathematically equivalent, but exponentials are more natural here, for reasons that soon become clear. Crucially, there are no walls and so no boundary conditions. Nothing restricts *k*, so **the free particle can have any positive energy**. There's no quantization.

Attach the wiggle factor and something nice happens. The time and space dependence combine into the form *x* − (speed)·*t* in the first term and *x* + (speed)·*t* in the second. Any function of that form is a wave of fixed shape moving at that speed: the first term moves to the right, the second to the left. So the stationary states of the free particle are **traveling waves**. You can cover both directions with a single formula by letting *k* be positive (moving right) or negative (moving left).

These waves have wavelength 2π/|k| and, by de Broglie's formula, momentum

> p = ħk

## Two problems

**Problem one: the wrong speed.** The speed of these waves works out to ħ|k|/2m. But a classical particle with the same energy moves at twice that speed. The quantum wave seems to travel at *half* the speed of the particle it supposedly represents.

**Problem two, more serious: they can't be normalized.** These waves have the same size everywhere, all the way out to infinity in both directions. Add up |Ψ|² over all space and you get infinity. No constant can fix that.

So these separable solutions *don't represent physically possible states*. Griffiths states the consequence bluntly: **there is no such thing as a free particle with a definite energy.**

## Wave packets to the rescue

That doesn't make the traveling waves useless. They still play a *mathematical* role, independent of their physical interpretation. The general solution of the time-dependent Schrödinger equation is still a combination of them. But because *k* can take any value along a continuum, the combination is an *integral* over *k* rather than a sum over a list:

> Ψ(x, t) = (1/√2π) ∫ φ(k) e^(i(kx − ħk²t/2m)) dk

The function φ(k) plays the role that the coefficients cₙ played before: it says how much of each wave goes into the mix.

*This* combination can be normalized. Individual sine waves stretch to infinity, but when you superpose many of them with slightly different wavelengths, they interfere. They reinforce in one region and cancel everywhere else. The result is a localized lump called a **wave packet**. The price is that a wave packet necessarily contains a *range* of *k* values, and so a range of momenta, energies, and speeds. A physical free particle is always a wave packet.

## Finding φ(k): the Fourier transform

To solve a specific problem, you're given the starting shape Ψ(x, 0) and need to find φ(k). This is a classic problem in mathematics, and its answer is called **Plancherel's theorem**. It says that the formula building a function out of waves and the formula extracting the waves from a function have nearly identical forms:

> φ(k) = (1/√2π) ∫ Ψ(x, 0) e^(−ikx) dx

φ(k) is the **Fourier transform** of the starting wave function: it breaks a shape in space down into its component wavelengths. Going back from φ to Ψ is the **inverse Fourier transform**. The two differ only by a sign in the exponent.

## An example

Griffiths works one case: a particle released from a flat, rectangular starting shape, equally likely to be anywhere between −*a* and +*a* and nowhere else. Its Fourier transform is sin(ka)/k, a central peak surrounded by diminishing ripples. Plugging that back in gives an integral for Ψ(x, t) that can't be done with elementary functions but can be computed numerically. As time passes, the sharp-edged rectangle softens and spreads.

Look at how the widths relate. If *a* is small, so the particle starts tightly confined, the Fourier transform φ(k) is *broad*. If *a* is large, φ(k) is narrow. Since *k* is momentum divided by ħ, this is the uncertainty principle in action. You can pin down the position (small *a*) or the momentum (large *a*), but not both. The trade-off from the rope-shaking picture in Chapter 1 shows up directly in the mathematics of the Fourier transform.

The next article resolves the "wrong speed" paradox.
