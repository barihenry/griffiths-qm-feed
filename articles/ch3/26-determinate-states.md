---
title: "States with a guaranteed answer"
number: 26
chapter: 3
source: "Griffiths §3.2.2, Example 3.1"
summary: "Can you prepare a particle so that measuring some quantity always gives the same result? Yes, exactly when the wave function is an eigenfunction of that quantity's operator. That makes the eigenvalue problem the center of quantum mechanics."
---

Normally, when you measure some observable *Q* on an ensemble of identically prepared particles, you *don't* get the same answer every time. That's quantum indeterminacy. But Griffiths asks: is it possible to prepare a state in which *every* measurement of *Q* is certain to give the same value, call it *q*? He calls that a **determinate state** for *Q*.

We already know one example. A stationary state is a determinate state of the energy: measuring the energy of a particle in the state ψₙ always gives Eₙ.

## The condition

In a determinate state, the spread of results is zero, so the standard deviation of *Q* is zero, and the average ⟨Q⟩ is just *q*. Write the variance in inner-product form:

> σ² = ⟨Ψ | (Q̂ − q)² Ψ⟩

Since Q̂ is hermitian, so is Q̂ − q, and one copy of it can be moved over to the left side of the inner product:

> σ² = ⟨(Q̂ − q)Ψ | (Q̂ − q)Ψ⟩

That's the inner product of the function (Q̂ − q)Ψ with itself, its "squared length." And the only vector with zero length is the zero vector. So for σ to be zero, we need (Q̂ − q)Ψ = 0, or in other words

> Q̂Ψ = qΨ

This is the **eigenvalue equation** for the operator Q̂. Ψ is called an **eigenfunction** of Q̂ ("eigen" is German for "own" or "characteristic"), and *q* is the corresponding **eigenvalue**. The operator acting on its eigenfunction doesn't change the function's shape; it just multiplies it by a number.

> **Determinate states of Q are eigenfunctions of Q̂.**

A measurement of *Q* on such a state is certain to give the eigenvalue *q*.

## Some fine print

A few definitions are worth getting straight.

- An eigen*value* is a *number*. It is not a function and not an operator.
- Multiply an eigenfunction by any constant and it's still an eigenfunction, with the same eigenvalue.
- Zero doesn't count as an eigen*function*. If it did, every number would be an eigenvalue, since any operator acting on zero gives zero. But zero is perfectly fine as an eigen*value*.
- The full collection of an operator's eigenvalues is called its **spectrum**.
- If two or more genuinely different eigenfunctions share the same eigenvalue, the spectrum is called **degenerate**.

Look at energy in this light. Determinate states of energy are eigenfunctions of the Hamiltonian:

> Ĥψ = Eψ

That is precisely the time-independent Schrödinger equation. So everything in Chapter 2, finding stationary states and allowed energies, was solving an eigenvalue problem. The allowed energies are the Hamiltonian's spectrum.

## Example: a bead on a ring

Griffiths gives an example. Consider the operator Q̂ = i d/dφ, where φ is an angle around a circle, as for a bead sliding on a circular wire. Functions here must be **periodic**: going all the way around, from φ to φ + 2π, brings you back to the same physical point, so f(φ + 2π) = f(φ).

*Is Q̂ hermitian?* Do the usual integration by parts. This time the boundary term disappears not because the functions vanish at infinity but because they match up at 0 and 2π. So yes, it's hermitian.

*What are its eigenfunctions?* Solving i df/dφ = qf gives f(φ) = A e^(−iqφ). But periodicity puts a condition on *q*: going around once must bring the function back to itself, so e^(−2πiq) = 1. That's true only when *q* is a whole number: 0, ±1, ±2, ....

So the spectrum of this operator is the set of all integers, and it's nondegenerate (each integer has just one eigenfunction). Notice how the integers arose. They weren't put in by hand; they came from the requirement that the function close up on itself going around the ring. It's the same mechanism that quantized the energies of the particle in a box. Discrete answers come from waves that have to fit.

## Why this matters

This short argument moves the eigenvalue equation to the center of the theory. Quantum indeterminacy isn't universal. For any observable there are special states, its eigenfunctions, in which that observable has a perfectly definite value, and that value is an eigenvalue. That raises the next questions: what are the eigenfunctions of a hermitian operator like, and how do they relate to the states we actually care about? The next articles take those up.
