---
title: "Why the harmonic oscillator is everywhere"
number: 14
chapter: 2
source: "Griffiths §2.3 (introduction) and §2.3.1 (start)"
summary: "Almost anything nudged slightly from equilibrium behaves like a mass on a spring. Solving the quantum version begins with a clever factoring idea, and with the discovery that position and momentum don't commute."
---

The classical **harmonic oscillator** is a mass *m* on a spring. Pull it to one side and the spring pulls back with a force proportional to the stretch: that's **Hooke's law**, F = −kx, where *k* is the spring's stiffness. The mass then swings back and forth sinusoidally at a fixed angular frequency ω = √(k/m). The potential energy is ½kx², and its graph is a parabola: a smooth, symmetric bowl.

## Why springs matter so much

No real spring is perfect. Stretch it too far and Hooke's law fails, and eventually the spring breaks. So why is this idealization so central to physics?

Because **practically any potential looks like a parabola near the bottom of a valley.** Take any smooth potential energy curve with a local minimum. Zoom in close to that minimum and expand the curve as a series of powers of the distance from the bottom (a Taylor series). The constant term doesn't matter, since adding a constant to the potential doesn't change any forces. The linear term is zero, because the slope is flat at a minimum. The first term that actually matters is the *quadratic* one, which is exactly a spring's potential. The higher terms are negligible for small displacements.

So *any* system jiggling slightly around a stable equilibrium (atoms in a molecule, atoms in a crystal, the electromagnetic field in a cavity) behaves approximately like a harmonic oscillator, with an effective spring constant equal to the curvature of the potential at the bottom. That's why the oscillator is one of the most important problems in all of physics, classical or quantum.

## The quantum problem

For the quantum version, physicists usually swap the spring constant for the classical frequency and write the potential as V = ½mω²x². The task is to solve the time-independent Schrödinger equation with this *V*.

Griffiths shows two very different methods. One is a "brute force" method: expand the solution as an infinite power series. It's less elegant, but the same strategy cracks the hydrogen atom later in the book. The other is what he calls a "diabolically clever" algebraic method using **ladder operators**. He shows the clever one first, because it's quicker and, he says, "a lot more fun."

## Trying to factor the energy

Written in terms of operators, the oscillator's Hamiltonian, its energy operator, looks like a sum of two squares:

> Ĥ = (1/2m) [ p̂² + (mωx)² ]

If *p* and *x* were ordinary numbers, you could factor a sum of squares the way you factor u² + v² = (iu + v)(−iu + v). So Griffiths defines two new operators, essentially (∓ip̂ + mωx) with a convenient constant in front, and calls them â₊ and â₋. Then he multiplies them together to see whether they reproduce the Hamiltonian.

They *almost* do. There's an extra leftover term, and it involves the expression (xp̂ − p̂x).

## Operators don't commute

With ordinary numbers, xp − px is obviously zero: the order of multiplication doesn't matter. With operators, order can matter. "Multiply by *x*, then take the derivative" is not the same instruction as "take the derivative, then multiply by *x*." The difference between doing two operators in one order and the other is called their **commutator**:

> [Â, B̂] ≡ ÂB̂ − B̂Â

It measures how badly the two operators fail to **commute**.

Griffiths gives practical advice: operators are slippery in the abstract, so always give them a "test function" *f(x)* to act on, and drop it at the end. Apply *x* then p̂ to *f*, then p̂ then *x*, and subtract. The product rule for derivatives leaves one extra term behind, and the answer is

> [x, p̂] = iħ

This is the **canonical commutation relation**. It is a short equation with an outsized role. In a deep sense, Griffiths writes in a footnote, *all* the mysteries of quantum mechanics can be traced to the fact that position and momentum don't commute. Some textbooks take this relation as the starting axiom of the whole theory and derive the momentum operator from it. As later articles show, the uncertainty principle grows directly out of it.

With the commutator in hand, the attempted factoring works out cleanly, apart from a leftover constant. That small imperfection is exactly what makes the method work, and the next article puts it to use.
