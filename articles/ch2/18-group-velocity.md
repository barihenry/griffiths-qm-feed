---
title: "Ripples and envelopes: how a wave packet carries a particle"
number: 18
chapter: 2
source: "Griffiths §2.4 (second half)"
summary: "A wave packet has two speeds: the speed of its ripples and the speed of the lump as a whole. The lump moves at exactly the classical particle's speed, which resolves the paradox."
---

The previous article left a loose end. The individual traveling waves that make up a free particle move at *half* the speed of the classical particle they're supposed to represent. Strictly speaking, Griffiths notes, the paradox evaporated as soon as we learned that those single waves aren't physically realizable states. Real particles are wave packets. But it's still worth asking: where in a wave packet *is* the particle's speed encoded?

## Two speeds in one wave

A wave packet looks like a set of ripples inside an **envelope**. There's a fast-wiggling wave underneath, and its overall height rises and falls, forming a lump. Those two features can move at *different speeds*:

- The speed of the individual ripples is called the **phase velocity**.
- The speed of the envelope, the lump as a whole, is called the **group velocity**.

Depending on the kind of wave, the group velocity can be greater than, less than, or equal to the phase velocity. For waves on a string they're equal. For deep water waves the group moves at *half* the speed of the ripples. Griffiths suggests watching closely the next time you toss a rock into a pond. Focus on one ripple and you'll see it appear at the back of the group, move forward through it, and fade away at the front, while the group as a whole spreads outward at half that speed.

It's the *envelope*, not the ripples, that corresponds to where the particle probably is. So the quantity to compare with the classical particle speed is the group velocity. What Griffiths needs to show is that for a quantum free particle, the group velocity is *twice* the phase velocity, the reverse of water waves.

## Working it out

Write a general wave packet as an integral over components e^(i(kx − ωt)), each weighted by φ(k). The relationship between ω (how fast each component oscillates in time) and *k* (how fast it oscillates in space) is called the **dispersion relation**. For the quantum free particle it's ω = ħk²/2m, but the argument works for any kind of wave.

Assume φ(k) is sharply peaked around some central value k₀. (Broad packets are allowed, but they change shape so quickly that the idea of a "group" with a single speed loses meaning.) Since only *k* values near k₀ matter, you can approximate ω(k) by a straight line near k₀: its value there, plus its slope times (k − k₀).

Substitute that approximation and the integral splits neatly into two factors:

- A pure sinusoidal wave with wavenumber k₀ and frequency ω₀. These are the ripples, and they move at ω₀/k₀.
- An integral that depends on *x* and *t* only through the combination x − (dω/dk)t. This is the envelope, and it moves at dω/dk.

So in general:

> phase velocity = ω/k
> group velocity = dω/dk

both evaluated at the center of the packet.

## Applying it to the free particle

For the quantum free particle, ω = ħk²/2m:

- Phase velocity: ω/k = ħk/2m.
- Group velocity: dω/dk = ħk/m.

The group velocity is *twice* the phase velocity. And ħk/m is exactly *p/m*, the speed of a classical particle with momentum *p*. So:

> v(classical) = v(group) = 2 × v(phase)

The paradox dissolves. The wave packet's ripples do move at half the particle speed, but the ripples aren't the particle. The *lump*, the region where you're likely to find the particle, moves at precisely the classical speed. Quantum mechanics and classical intuition agree where they should.

## The bigger picture

This argument is worth knowing because it applies far beyond quantum mechanics. Whenever information or energy travels by waves, whether light in a fiber, sound in a solid, or ocean swells, the signal travels at the group velocity, not the phase velocity. The distinction explains some apparent paradoxes, such as phase velocities that exceed the speed of light in certain materials without letting any signal travel faster than light.

For our purposes, the takeaway is this. A physical particle is a wave packet: a superposition of many traveling waves. Its location is the envelope, its momentum is set by the dominant wavelength inside, and its speed is the speed of the envelope. The individual components, each with a perfectly definite energy and momentum, are mathematical building blocks. They're indispensable, but none of them on its own is a particle.
