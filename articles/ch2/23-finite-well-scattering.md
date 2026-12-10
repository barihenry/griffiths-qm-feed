---
title: "When a well becomes transparent"
number: 23
chapter: 2
source: "Griffiths §2.6 (scattering states)"
summary: "Particles passing over a finite well usually reflect a little, but at certain special energies the well becomes perfectly transparent. Experimenters saw this effect in the 1920s, before quantum mechanics could explain it."
---

To finish the finite square well, Griffiths turns to the **scattering states**, particles with positive energy that pass over the well rather than being trapped in it.

## Setting it up

As with the delta function, picture particles fired in from the left. There are three regions:

- **Left of the well**, an incoming wave and a reflected wave: A e^(ikx) + B e^(−ikx), where k = √(2mE)/ħ.
- **Inside the well**, oscillating sines and cosines: C sin(lx) + D cos(lx). Here l = √(2m(E + V₀))/ħ is larger than *k*. Because the particle has more kinetic energy over the pit, it has a shorter wavelength there.
- **Right of the well**, only a transmitted wave moving away: F e^(ikx). Nothing comes in from the right.

*A* is the incident amplitude, *B* the reflected amplitude, and *F* the transmitted amplitude. (Griffiths notes that even/odd symmetry isn't useful here, because a scattering problem is inherently lopsided: waves come in from one side only. Exponentials, which describe traveling waves, are the natural choice.)

## Four conditions, two answers

There are four boundary conditions: ψ continuous at both edges and its slope continuous at both edges. Use two of them to eliminate the inside amplitudes *C* and *D*, and the other two give *B* and *F* in terms of *A*. The algebra is a bit tedious. The result for the **transmission coefficient**, the probability T = |F|²/|A|² that the particle gets through, is

> 1/T = 1 + [V₀² / (4E(E + V₀))] × sin²((2a/ħ)√(2m(E + V₀)))

You don't need every piece of that to see the main feature. The second term is always zero or positive, so 1/T is at least 1, and T is at most 1, as a probability must be. For most energies the second term is positive, so T is *less* than 1. Some particles get reflected even though there's no barrier at all, just a dip. A classical particle would sail over a dip every time. A quantum wave partly reflects whenever the landscape changes abruptly, the same way light partly reflects off a window.

## Perfect transmission

But look at the sine. Whenever it equals zero, the second term vanishes and **T = 1 exactly**: the well becomes perfectly transparent, with no reflection at all.

The sine is zero when its argument is a whole-number multiple of π. Working that through, the energies of perfect transmission are

> Eₙ + V₀ = n²π²ħ² / (2m(2a)²)

which happen to be *exactly* the allowed energies of an infinite square well of the same width.

There's an intuitive way to see why. The quantity √(2m(E + V₀))/ħ sets the particle's wavelength inside the well. The transparency condition says the well's width is a whole number of half-wavelengths. When that's true, waves reflecting off the front edge and the back edge of the well arrive back out of step and cancel each other. Reflection is wiped out by destructive interference, and everything goes through. It's the same principle as the anti-reflective coating on camera lenses and eyeglasses, which is a film of just the right thickness so that reflections from its two surfaces cancel.

If you plot T against energy, you see a curve that rises toward 1 at high energy, with peaks touching exactly 1 at the special energies and dips in between. At high energies the dips get shallower and T stays close to 1, which is the classical behavior re-emerging.

## Seen in the lab

Griffiths notes in a footnote that this effect was actually *observed* before quantum mechanics existed. In the early 1920s, Carl Ramsauer and John Townsend independently found that slow electrons pass through certain gases, notably the noble gases, almost as though the atoms weren't there: at particular low energies, scattering dropped nearly to zero. Classical physics had no explanation. Quantum mechanics does. To an electron, an atom looks roughly like a potential well, and at the right energy the well is transparent. It's called the **Ramsauer–Townsend effect**.

## End of Chapter 2

That completes Griffiths's tour of one-dimensional potentials: the infinite square well, the harmonic oscillator, the free particle, the delta function, and the finite square well. Together they've shown quantized energies, zero-point energy, superposition, wave packets, bound and scattering states, tunneling, and resonant transmission. Several patterns kept recurring along the way: orthogonal stationary states, Fourier's trick, real energies, and an uncertainty trade-off. Chapter 3 steps back and explains *why* those patterns hold in general.
