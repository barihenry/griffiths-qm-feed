---
title: "The delta-function well: one spike, one bound state"
number: 20
chapter: 2
source: "Griffiths §2.5.2 (bound state)"
summary: "An infinitely deep, infinitely narrow pit traps a particle in exactly one way. Along the way it shows why wave functions normally have no kinks, and what happens where they do."
---

We're looking for bound states of the delta-function well, V(x) = −αδ(x), meaning solutions with negative energy.

## Away from the spike

Everywhere except the origin, the potential is zero. With negative energy, the Schrödinger equation there says the second derivative of ψ is a *positive* constant times ψ. The solutions are growing and decaying exponentials, e^(κx) and e^(−κx), where κ ("kappa") is related to the energy by κ = √(−2mE)/ħ.

On the left side (negative *x*), the decaying-to-the-left solution e^(κx) is allowed, while e^(−κx) would explode as *x* goes to minus infinity, so it's ruled out. On the right side the reverse is true. So:

- Left of the origin: ψ = B e^(κx)
- Right of the origin: ψ = F e^(−κx)

## The rules at a boundary

To stitch the two halves together we need the boundary conditions, which Griffiths now states in general form:

1. **ψ is always continuous.** No jumps.
2. **The slope dψ/dx is continuous**, *except* at points where the potential is infinite.

Rule 1 at the origin forces F = B, so the wave function is a symmetric shape that peaks at the origin and decays exponentially on both sides: ψ = B e^(−κ|x|). Graph it and you'll see a sharp point, a **kink**, at the top. The slope jumps from positive to negative. That's allowed only because the delta function is infinite there.

## Why slopes are usually smooth, and what the spike does

So far the delta function hasn't actually entered the calculation. It turns out its job is to set the *size* of the kink. Griffiths shows how, and in passing explains why slopes are normally continuous.

The trick is to integrate the Schrödinger equation across a tiny interval, from just left of the point to just right of it, then shrink the interval to nothing. Integrating the second derivative gives the *change in slope* across the interval. The energy term vanishes in the limit, because it's the area of a sliver with finite height and zero width. That leaves:

> change in slope = (2m/ħ²) × (integral of Vψ across the sliver)

For an ordinary, finite potential, that integral also shrinks to zero, and the slope doesn't change. That's why dψ/dx is normally continuous. But a delta function is infinitely tall, and integrating across it picks out the value of ψ at the spike. So for our well:

> change in slope = −(2mα/ħ²) ψ(0)

The deeper the spike (bigger α) and the larger the wave function sitting on it, the sharper the kink.

## The answer

Apply this to our solution. Just to the right of the origin the slope is −Bκ; just to the left it's +Bκ. The change is −2Bκ, and ψ(0) = B. Setting the two sides equal fixes κ:

> κ = mα/ħ²

which in turn fixes the energy:

> E = −mα²/(2ħ²)

Normalizing gives B = √(mα)/ħ. So the bound state is

> ψ(x) = (√(mα)/ħ) e^(−mα|x|/ħ²), E = −mα²/(2ħ²)

And here is the punchline: **the delta-function well has exactly one bound state, no matter how strong it is.** A deep well or a shallow one makes no difference. There's always precisely one, with energy proportional to the square of the strength.

## Why it matters

Several general lessons come out of this short calculation.

The boundary conditions, ψ continuous and dψ/dx continuous except at infinite potentials, aren't arbitrary. They follow from the Schrödinger equation itself, and the "integrate across the point" argument shows exactly when and why the second one fails.

The bound state extends *outside* the well. Its exponential tails spread into regions where the potential is zero and the particle's energy is negative, which is classically forbidden: a classical particle with negative kinetic energy is impossible. Quantum particles routinely have some probability of being found where classical ones can't go. Those tails are a first glimpse of tunneling.

And the delta function, the strange infinitely thin spike, turns out to be not just a mathematical convenience but a genuinely useful model: an idealization of any potential that is very short-ranged compared with the particle's wavelength.
