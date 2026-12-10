---
title: "A particle in a box"
number: 11
chapter: 2
source: "Griffiths §2.2 (first part)"
summary: "The simplest quantum system, a particle bouncing between two impenetrable walls, already shows energy quantization, a nonzero minimum energy, and wave functions that look like the vibrations of a guitar string."
---

Griffiths's first worked system is the **infinite square well**. A particle can move freely along a stretch of line from 0 to some width *a*. At the two ends there are infinitely high walls, so the particle can never escape. Inside, the potential energy is zero. Outside, it's infinite.

The classical picture is a cart on a frictionless air track with perfectly springy bumpers at each end. It just bounces back and forth forever, and it can have any energy you like.

This potential is artificial, of course; nothing in nature has truly infinite walls. But Griffiths urges you to treat it with respect. Precisely *because* it's so simple, it is a wonderfully clear test case for all the machinery that comes later, and he returns to it often.

## Solving it

Outside the well the wave function must be zero, since the particle can't be there. Inside, where *V* = 0, the time-independent Schrödinger equation says that the second derivative of ψ is a negative constant times ψ itself. This is the same equation that describes a mass on a spring in classical physics, and its solutions are sines and cosines:

> ψ(x) = A sin(kx) + B cos(kx)

where *k* is related to the energy: k = √(2mE)/ħ. The constants *A* and *B* are set by the **boundary conditions**, the requirements at the edges.

The rule is that the wave function must be **continuous**. It can't jump. (Ordinarily its slope must be continuous too, but that rule is waived where the potential is infinite, as it is at these walls. Griffiths justifies both rules later.) Since ψ is zero outside, it must also be zero right at both walls: ψ(0) = 0 and ψ(a) = 0.

At *x* = 0, the sine is zero and the cosine is 1, so the cosine has to go: *B* = 0. That leaves ψ = A sin(kx).

At *x* = *a*, we need A sin(ka) = 0. We can't set *A* to zero, because then the wave function vanishes everywhere and there's no particle. So sin(ka) must be zero, which happens only when *ka* is a whole-number multiple of π. Discarding the useless and redundant cases (*k* = 0 gives nothing; negative *k* just repeats the positive ones), the possibilities are

> kₙ = nπ/a, with n = 1, 2, 3, ...

## Energy comes in steps

Here's the striking part. The boundary condition didn't pin down the constant *A*, as you might expect. It pinned down *k*, and therefore the energy:

> Eₙ = n²π²ħ² / (2ma²)

In sharp contrast to the classical cart, **a quantum particle in this box cannot have just any energy.** It must have one of these specific values. Energy is **quantized**. And Griffiths notes something almost anticlimactic about it: quantization emerges as a fairly technical consequence of fitting a wave between two walls. Nobody had to postulate it.

Two more features stand out.

- The **lowest** energy, *E*₁, is *not zero*. A quantum particle in a box can never sit perfectly still. That is the uncertainty principle at work: confining the particle to a region of width *a* forces a spread in momentum, and that spread carries kinetic energy.
- The energies grow with the *square* of *n*. The second level has four times the energy of the first, the third nine times, and so on. The rungs get farther apart as you climb.

The constant *A* is set by normalization: requiring the total probability to be 1 gives A = √(2/a). So the stationary states are

> ψₙ(x) = √(2/a) sin(nπx/a)

## Guitar strings

If you sketch the first few, they look exactly like the standing waves on a guitar string of length *a*, which is also pinned at both ends. The lowest state, ψ₁, is a single smooth arch: half a wavelength fills the box. This is the **ground state**. The next, ψ₂, is a full wavelength, one arch up and one down. The third has three half-arches, and so on. All the states above the ground state are called **excited states**.

The analogy is a good one, and it goes deep. On a guitar string, the fixed ends allow only certain wavelengths, which is why a string plays a definite note and its overtones. In the quantum box, the walls allow only certain wavelengths, and since wavelength fixes momentum and momentum fixes energy, they allow only certain energies. Quantum energy levels are the "notes" a confined particle is allowed to play.
