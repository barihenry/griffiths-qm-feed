---
title: "Making things happen: combining stationary states"
number: 10
chapter: 2
source: "Griffiths §2.1 (second half), Example 2.1"
summary: "Any quantum motion can be built by adding stationary states together. The recipe solves the time evolution problem, and the weights in the mix turn out to be the odds of each possible energy."
---

The time-independent Schrödinger equation usually has not one solution but an infinite collection of them, ψ₁, ψ₂, ψ₃, and so on, each with its own energy *E*₁, *E*₂, *E*₃, .... These are the **allowed energies**. Each one comes with its own stationary state, ψₙ times its own wiggle factor.

Griffiths's third reason for caring about these states is mathematical, and it's the one that makes them so useful. The full Schrödinger equation is **linear**: if you have two solutions, their sum is also a solution, and so is any constant times a solution. So you can take *any* weighted combination of stationary states,

> Ψ(x, t) = c₁ψ₁(x)e^(−iE₁t/ħ) + c₂ψ₂(x)e^(−iE₂t/ħ) + ...

and it will solve the Schrödinger equation. Such a weighted sum is called a **linear combination** (or a **superposition**), and the numbers c₁, c₂, ... are its coefficients.

Here's the remarkable part. *Every* solution of the time-dependent Schrödinger equation can be written this way. It's just a matter of choosing the right coefficients.

## The general recipe

That gives a complete strategy for the standard problem. You're handed a potential and a starting wave function Ψ(x, 0), and you want Ψ at any later time.

1. Solve the time-independent Schrödinger equation to get the stationary states ψₙ and their energies Eₙ.
2. Write the starting wave function as a combination of those states, choosing the coefficients cₙ to match. Griffiths calls it a "miracle" that you can *always* do this, for any starting shape.
3. Attach each term's own wiggle factor, e^(−iEₙt/ħ). That's it: you have Ψ at every later time.

So once you've solved the time-*independent* equation, you're essentially done. Getting the full time evolution from there is, in principle, routine.

## Mixtures move

Each stationary state on its own is static. But a *mixture* of them is not, and the reason is clear once you see it. The different states have different energies, so their wiggle factors spin at different rates. When you compute |Ψ|² for the mixture, the wiggle factors no longer cancel.

Griffiths shows this with the simplest possible case: a particle that starts out as a combination of just two stationary states. Work out |Ψ|² and you get three terms. The first two are the separate densities of each state, and they're constant. The third is a "cross term" that oscillates like a cosine, with angular frequency (*E*₂ − *E*₁)/ħ. The probability density sloshes back and forth at a rate set by the *energy difference*.

That's the key lesson: **it takes a combination of stationary states with different energies to produce any motion at all.** A single energy means a frozen picture. Motion is the beating together of different energies.

## What the coefficients mean

What do the coefficients cₙ mean physically? Griffiths gives the answer now and saves the full justification for Chapter 3:

> |cₙ|² is the probability that a measurement of the energy would return the value Eₙ.

A competent energy measurement always gives *one of the allowed values*, which is where the name comes from. You never get something in between. The squared size of each coefficient is the probability of getting that particular value. Two things follow:

- The probabilities add up to one: |c₁|² + |c₂|² + ... = 1.
- The expectation value of the energy is the probability-weighted average of the allowed values: ⟨H⟩ = |c₁|²E₁ + |c₂|²E₂ + ...

Griffiths is careful about language here. Some people say |cₙ|² is "the probability that the particle is in the *n*th stationary state." He calls that bad phrasing. The particle is in the state Ψ, full stop. In the lab you don't "find a particle in a state"; you measure something and get a *number*. |cₙ|² is the probability of getting that number.

## Energy is conserved

One last observation. The coefficients cₙ don't change with time; all the time dependence lives in the wiggle factors, which are pure phases. So the probability of getting any particular energy is constant, and so is the average energy. That is **energy conservation** in quantum mechanics. It isn't an extra assumption. It's built into the structure of the solutions.
