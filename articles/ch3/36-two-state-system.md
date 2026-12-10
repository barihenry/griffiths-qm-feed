---
title: "The simplest quantum system: just two states"
number: 36
chapter: 3
source: "Griffiths §3.6.1, Example 3.8"
summary: "A system with only two possible basis states shows the whole machinery of quantum mechanics with plain 2×2 matrices, and gives a toy model of how neutrinos change identity as they travel."
---

Most of the systems so far have had infinitely many independent states, which is where all the subtleties of infinite-dimensional spaces come from. But Griffiths notes that some quantum systems have only a *finite* number *N* of independent states. For them, the state vector is a column of *N* numbers, operators are ordinary *N*×*N* matrices, and none of the infinite-dimensional subtleties arise. These are the simplest quantum systems of all, and the simplest of the simple is the **two-state system**.

## Setup

Imagine a system with just two independent basis states:

> |1⟩ = (1, 0) and |2⟩ = (0, 1)

written as columns. The most general state is a combination

> |𝒮⟩ = a|1⟩ + b|2⟩ = (a, b), with |a|² + |b|² = 1

so that the total probability is 1. By the generalized statistical interpretation, if "being in |1⟩ versus |2⟩" is something you can measure, then |a|² and |b|² are the odds of each result.

The Hamiltonian is a 2×2 hermitian matrix. Griffiths picks a specific, symmetric form:

> H = ( h g )
> ( g h )

where *h* and *g* are real numbers. The diagonal entry *h* is the energy each basis state would have on its own. The off-diagonal entry *g* **couples** the two states. It's what lets the system move from one to the other.

The question: if the system starts in state |1⟩, what's its state at a later time *t*?

## Step 1: find the stationary states

The recipe is the same as in Chapter 2: solve the time-independent Schrödinger equation first, which here means finding the **eigenvalues and eigenvectors** of the Hamiltonian matrix.

The eigenvalues come from the standard determinant condition, (h − E)² − g² = 0, which gives

> E₊ = h + g, E₋ = h − g

So the two allowed energies are split apart by 2*g*. The coupling breaks the tie between the two states.

The corresponding normalized eigenvectors are

> |s₊⟩ = (1/√2)(1, 1), |s₋⟩ = (1/√2)(1, −1)

the equal-weight sum and the equal-weight difference of the two basis states. Note that *neither* |1⟩ nor |2⟩ is a stationary state. The states of definite energy are mixtures.

## Step 2: expand the starting state

The starting state |1⟩ = (1, 0) can be written as

> |1⟩ = (1/√2)(|s₊⟩ + |s₋⟩)

which you can check by adding the two eigenvectors.

## Step 3: attach the wiggle factors

Each stationary state gets its own time dependence, e^(−iEt/ħ). Adding them up and simplifying with the formulas for cosine and sine in terms of complex exponentials gives

> |𝒮(t)⟩ = e^(−iht/ħ) ( cos(gt/ħ), −i sin(gt/ħ) )

The overall factor e^(−iht/ħ) is a phase with no physical effect. The interesting part is inside. The probability of finding the system in state |1⟩ is cos²(gt/ħ), and in state |2⟩ it's sin²(gt/ħ). The system **oscillates** back and forth between the two basis states. At t = 0 it's definitely in |1⟩. A quarter of the way through a cycle it's definitely in |2⟩. Then it swings back again. The coupling *g* sets the rate.

Griffiths invites you to check the result. Does it satisfy the Schrödinger equation? Does it give |1⟩ at t = 0? Both are quick to verify.

## Neutrino oscillations

In a footnote, Griffiths points out that this is a crude model of **neutrino oscillations**, a real phenomenon. Neutrinos come in different "flavors," such as electron neutrinos and muon neutrinos. Let |1⟩ be the electron neutrino and |2⟩ the muon neutrino. If the Hamiltonian has a nonzero off-diagonal term, so that the flavor states aren't the states of definite energy, then a neutrino born as an electron neutrino will, over time, turn into a muon neutrino and back again.

That's exactly what experiments in the late 1990s and early 2000s found, resolving a long-standing puzzle about why fewer electron neutrinos than expected arrive from the Sun. (The discovery earned the 2015 Nobel Prize in Physics.) The underlying logic is the logic of this two-by-two example. The states you produce and detect (flavors) aren't the states with definite energy, so a state that starts as one flavor evolves into a changing mixture.

## Why it matters

The two-state system strips quantum mechanics down to its bare structure. Everything is there: states as vectors, a Hamiltonian as a hermitian matrix, stationary states as eigenvectors, energies as eigenvalues, time evolution by attaching wiggle factors, and probabilities as squared components. But there are no integrals and no infinite series, just 2×2 matrices. Later in the book this becomes the language of electron spin, and in today's world it's the language of the qubit, the basic unit of a quantum computer.
