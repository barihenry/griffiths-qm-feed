---
title: "Reflection, transmission, and tunneling"
number: 21
chapter: 2
source: "Griffiths §2.5.2 (scattering states and the delta barrier)"
summary: "Fire a particle at a spike and quantum mechanics gives odds that it bounces back or passes through. Flip the spike into a wall and the particle still gets through sometimes. That is tunneling, the effect behind much of modern electronics."
---

Now the scattering states of the delta-function well: solutions with positive energy, where a particle comes in from far away, meets the spike at the origin, and leaves.

## Four waves

With positive energy and zero potential away from the origin, the solutions are traveling waves, as for the free particle. On each side of the spike there can be a wave moving right and a wave moving left:

- Left side: A e^(ikx) + B e^(−ikx)
- Right side: F e^(ikx) + G e^(−ikx)

This time neither term blows up, so neither can be thrown out. Now interpret the four amplitudes, recalling that e^(ikx) moves right and e^(−ikx) moves left:

- **A**: a wave coming in from the left
- **B**: a wave going back out to the left
- **F**: a wave going out to the right
- **G**: a wave coming in from the right

In a typical scattering experiment, you fire particles from one side only, say the left. Then nothing comes in from the right, so G = 0. That leaves three roles: *A* is the **incident** wave, *B* is the **reflected** wave, and *F* is the **transmitted** wave.

## Applying the boundary conditions

Continuity of ψ at the origin gives one equation linking the amplitudes. The kink condition from the previous article, with the slope jumping in proportion to the delta function's strength times ψ(0), gives another. Two equations aren't enough to determine everything, and we can't normalize, because these waves aren't normalizable. But two equations are enough to find *B* and *F* in terms of *A*, and that's all we need, because only the *ratios* have meaning.

The probability that an incoming particle bounces back is the **reflection coefficient**, R = |B|²/|A|². The probability that it passes through is the **transmission coefficient**, T = |F|²/|A|². For a beam of many particles, *R* and *T* are the fractions reflected and transmitted. Expressed in terms of the particle's energy *E*:

> R = 1 / (1 + 2ħ²E/(mα²)), T = 1 / (1 + mα²/(2ħ²E))

As they must, R + T = 1: every particle either bounces back or gets through. And the higher the energy, the more likely transmission is, which makes sense.

## A matter of principle

Griffiths flags a sticky point. These scattering wave functions aren't normalizable, so strictly speaking they don't represent real particles. The resolution is the same as for the free particle. A real particle is a wave packet, a combination of these solutions over a range of energies. Building such packets and watching them hit the spike is messy enough that it's best done by computer. So *R* and *T* should be read as the *approximate* reflection and transmission probabilities for particles with energies *near E*.

He also notes something almost miraculous. A scattering event is quintessentially time-dependent: a particle comes in, hits, and flies off. Yet we analyzed it using *stationary* states, time-independent waves extending forever in both directions. It works because combinations of those spread-out, static waves can build localized lumps that move and scatter in complicated ways.

## Flipping the spike: tunneling

Now flip the sign of α, turning the infinitely deep pit into an infinitely tall wall, a **delta-function barrier**. The bound state disappears; nothing can be trapped by a wall. But look at the formulas for *R* and *T*. They depend on α², not α, so they're *unchanged*. Strange to say, the particle is just as likely to pass through the infinitely tall barrier as to cross the infinitely deep well.

Classically that's absurd. Classical scattering is dull by comparison. If the particle's energy exceeds the top of the hill, it definitely gets over: T = 1, R = 0. If not, it rolls up, runs out of steam, and rolls back: T = 0, R = 1. Nothing in between.

Quantum scattering is richer. A particle has some nonzero chance of passing through a barrier even when it lacks the energy to get over. That is **tunneling**. It's not a curiosity. It is the mechanism behind much of modern electronics, including tunnel diodes and the flash memory in your phone. It's behind radioactive alpha decay, and behind the scanning tunneling microscope, which can image individual atoms.

The converse holds too. Even when a particle has *more* than enough energy to clear a hill, there is some chance it bounces back. As Griffiths dryly puts it, "I wouldn't advise driving off a cliff in the hope that quantum mechanics will save you."
