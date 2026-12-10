---
title: "The finite square well: a box with leaky walls"
number: 22
chapter: 2
source: "Griffiths §2.6 (bound states)"
summary: "Give the particle-in-a-box finite walls and the trapped states spill into the walls, there are only finitely many of them, and there is always at least one, however shallow the well."
---

The last of Chapter 2's model systems is the **finite square well**: a flat-bottomed pit of depth V₀ and width 2*a*, centered at the origin, with zero potential outside. Unlike the infinite well, its walls have finite height. Like the delta-function well, it has both bound states (negative energy, trapped in the pit) and scattering states (positive energy, passing over it). This article covers the bound states.

## Three regions

The well splits space into three regions, each with its own kind of solution.

**Outside, on the left**, the potential is zero and the energy is negative, so solutions are growing and decaying exponentials. Only the one that dies off toward minus infinity is allowed: ψ = B e^(κx), with κ = √(−2mE)/ħ.

**Inside the well**, the potential is −V₀. The energy is negative but still above the bottom of the well (it has to be, since no state can have less energy than the lowest point of the potential). So the kinetic energy inside is positive, and the solutions are oscillating sines and cosines: ψ = C sin(lx) + D cos(lx), where l = √(2m(E + V₀))/ħ.

**Outside, on the right**, it's the mirror image of the left: ψ = F e^(−κx).

So the wave function wiggles inside the well and decays exponentially into the walls on each side. Unlike the infinite well, it doesn't drop to zero at the edges. **It leaks into the walls**, into regions where, classically, the particle doesn't have enough energy to be.

## Using symmetry

Now impose the boundary conditions: ψ and its slope both continuous at *x* = −*a* and *x* = +*a*. Griffiths saves effort with symmetry. Because the well is symmetric, the solutions can always be chosen to be either even or odd, so the conditions only need to be checked on one side. He works out the even solutions (cosines inside) and leaves the odd ones (sines inside) as an exercise.

Matching the cosine inside to the decaying exponential outside at *x* = *a*, with both value and slope continuous, and dividing one condition by the other gives

> κ = l tan(la)

Both κ and *l* depend on the energy, so this is an equation for the allowed energies. To make it cleaner, Griffiths introduces two dimensionless quantities: *z* = la, and z₀ = (a/ħ)√(2mV₀). The second one, z₀, measures the "size" of the well, combining its width and depth into a single number. The condition becomes

> tan z = √((z₀/z)² − 1)

This is a **transcendental equation**. It can't be solved with algebra. You solve it numerically, or graphically: plot both sides against *z* and see where the curves cross. Each crossing is an allowed energy.

## Two limiting cases

The graphical picture makes two limits easy to understand.

**Wide, deep well (large z₀).** The crossings fall just below z = π/2, 3π/2, 5π/2, and so on. Translated back, the energies measured from the bottom of the well approach exactly the energies of an *infinite* square well of width 2*a*: half of them from the even states, the other half from the odd ones. So the finite well becomes the infinite well as its walls grow taller, as it should. But for any finite depth, **there are only finitely many bound states.** Climb high enough and the particle is no longer trapped.

**Shallow, narrow well (small z₀).** As the well shrinks, the bound states disappear one by one, until below z₀ = π/2 only one remains. Griffiths finds the next point striking: **there is always at least one bound state, however weak the well.** No matter how shallow or narrow you make it, a one-dimensional well can always trap a particle in at least one way. (The delta-function well, with its single bound state, fits this picture. It can be thought of as the limit of an ever-narrower, ever-deeper finite well, and it turns out to count as a "weak" well, with z₀ going to zero.)

## What it adds

The finite well is more realistic than its infinite cousin, since real barriers are always finite, and its bound states show the features real trapped particles have. The energy levels are discrete. There's a nonzero lowest energy. Wave functions oscillate inside and fade out exponentially through the walls. And there's a limit on how many states fit. Those leaky exponential tails, as noted earlier, are where tunneling comes from: make the wall thin enough, and some of the tail reaches the other side.
