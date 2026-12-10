---
title: "Climbing the quantum ladder"
number: 15
chapter: 2
source: "Griffiths §2.3.1"
summary: "Two operators that raise or lower a state's energy by one fixed step reveal all of the oscillator's energy levels without solving a single differential equation, and show that even the lowest level isn't zero."
---

The previous article left us with two operators, â₊ and â₋, built from position and momentum. Using the commutator [x, p̂] = iħ, the oscillator's Hamiltonian can be written in terms of them:

> Ĥ = ħω (â₊â₋ + ½)

The factoring isn't perfect; that "+½" is left over. And the order matters: writing â₋â₊ instead gives a "−½." In fact the two ladder operators have their own simple commutator, [â₋, â₊] = 1.

## The crucial step

Now comes the key claim. Suppose ψ is a solution of the Schrödinger equation with energy *E*. Then **â₊ψ is also a solution, with energy E + ħω.** And â₋ψ is a solution with energy E − ħω.

The proof is a few lines of algebra. You let the Hamiltonian act on â₊ψ, use the commutator to swap the order of the ladder operators, and find that it gives back â₊ψ times (E + ħω). It works because the Hamiltonian is built from these same operators, and swapping their order costs exactly one unit of ħω.

That gives "a wonderful machine," as Griffiths calls it, for generating new solutions. If you can find just *one* solution, you can apply â₊ to climb up in energy, one step of ħω at a time, or â₋ to climb down. That's why they're called **ladder operators**: â₊ is the **raising operator** and â₋ is the **lowering operator**.

## The bottom rung

But wait. If you keep applying the lowering operator, you'll eventually reach a state with negative energy. Griffiths proved earlier that no such state can exist: a normalizable state can't have less energy than the bottom of the potential, and for the oscillator that bottom is zero. So the machine *must* break down somewhere. How?

The theorem says that â₋ψ solves the Schrödinger equation. It doesn't promise that â₋ψ is normalizable. It might be infinite, or it might be zero. In practice, it's zero. There has to be a lowest rung, call it ψ₀, where the lowering operator gives nothing at all:

> â₋ψ₀ = 0

This condition is a simple first-order differential equation, and solving it is easy. The ground state is a **Gaussian**, the familiar bell curve:

> ψ₀(x) = (mω/πħ)^¼ e^(−mωx²/2ħ)

Plug it back into the Schrödinger equation and its energy comes out to

> E₀ = ½ħω

## The full ladder

With one foot planted on the bottom rung, you just climb. Each application of â₊ adds ħω. So the allowed energies of the quantum harmonic oscillator are

> Eₙ = (n + ½)ħω, for n = 0, 1, 2, ...

Two features stand out.

First, the rungs are **evenly spaced**, each exactly ħω above the last. That's very different from the particle in a box, where the gaps grew like *n*². It's also a special property of the parabolic potential.

Second, the lowest energy is ½ħω, *not zero*. Even in its ground state, a quantum oscillator still has energy. This is called **zero-point energy**, and it has real physical consequences; for example, atoms in a crystal keep jiggling even at absolute zero. As with the particle in a box, it's the uncertainty principle at work: a particle sitting motionless at the bottom of the bowl would have both a definite position and a definite momentum, which isn't allowed.

Remarkably, all of this was found without ever writing out the excited-state wave functions. The algebra alone delivered every allowed energy. (Griffiths also points out that this ladder catches *every* solution. Any other ladder would need a bottom rung satisfying the same equation, which would make it the same Gaussian, and so the same ladder.)

## Getting the details

You *can* build the excited states explicitly by applying â₊ to the Gaussian over and over. The first excited state, for example, is *x* times the Gaussian: a shape with a single node in the middle. Griffiths admits he wouldn't want to compute the 50th state this way.

With a bit more clever footwork he also finds the normalization. Raising a normalized state ψₙ gives √(n+1) times ψₙ₊₁, and lowering it gives √n times ψₙ₋₁. So ψₙ is (â₊)ⁿψ₀ divided by √(n!). The same algebra proves that the oscillator's stationary states are orthonormal, just like the square well's, so Fourier's trick works here too.

## A party trick with ladder operators

Griffiths ends with a beautiful example of what this algebra buys you. What's the average potential energy of the oscillator in its *n*th state? Instead of doing an ugly integral, rewrite *x* in terms of â₊ and â₋. Then *x*² becomes a sum of four products of ladder operators. Two of them shift the state up or down by two rungs, which makes it orthogonal to the original state, so those terms contribute nothing. The other two can be evaluated in your head. The result:

> ⟨V⟩ = ½ (n + ½)ħω

That's exactly *half* the total energy. The other half is kinetic. For the harmonic oscillator, energy is split evenly between motion and position, a peculiarity of the parabolic potential that Griffiths returns to in Chapter 3.
