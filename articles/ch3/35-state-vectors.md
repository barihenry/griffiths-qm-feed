---
title: "The state vector and the choice of basis"
number: 35
chapter: 3
source: "Griffiths §3.6.1 (first part)"
summary: "The wave function isn't really the state. It is one way of writing down an abstract vector, using one particular set of axes. Change the axes and you get momentum space or energy coefficients, all describing the same thing."
---

Imagine an ordinary arrow, a vector **A**, drawn on a page. How would you describe it to someone? You could say, "It's about an inch long and points 20 degrees clockwise from straight up." But that's clumsy. A better way is to draw *x* and *y* axes and give its **components**: how far it goes along *x* and how far along *y*. Each component is the dot product of **A** with the corresponding unit axis.

Of course, someone else, Griffiths suggests "your sister," might draw a different pair of axes, tilted relative to yours. She'd report different components. But it's the same *arrow*. You've just described it with respect to two different **bases**. The vector itself exists "out there in space," independent of anyone's choice of axes.

## The same idea for quantum states

Griffiths says exactly the same is true of a quantum state. The state of a system is a vector in Hilbert space, which he writes |𝒮(t)⟩. It exists independently of any particular way of describing it. You can express it with respect to many different bases.

**The ordinary wave function** Ψ(x, t) is the set of components of |𝒮⟩ along the *position* basis, the eigenfunctions of position, one for each point *x*:

> Ψ(x, t) = ⟨x | 𝒮(t)⟩

Here |x⟩ stands for the position eigenstate with eigenvalue *x*. Each value Ψ(x) is like "î · **A**," the component along one axis.

**The momentum-space wave function** Φ(p, t) is the set of components along the *momentum* basis:

> Φ(p, t) = ⟨p | 𝒮(t)⟩

**The energy coefficients** cₙ(t) from Chapter 2 are the components along the *energy* basis (assuming a discrete spectrum):

> cₙ(t) = ⟨n | 𝒮(t)⟩

"But it's all the same state," Griffiths emphasizes. Ψ, Φ, and the list of cₙ contain exactly the same information. They are three different ways of writing down one vector.

## A confession about earlier language

This prompts Griffiths to admit something about his own earlier wording. When he defined Hilbert space as "the set of square-integrable functions of *x*," that was already too narrow, because it committed us to the position description. He now wants Hilbert space understood as an *abstract* vector space whose members can be expressed in any basis you like.

Likewise, he's often said "the state of a system is represented by its wave function, Ψ(x, t)." That's true in the same sense that an arrow is "represented by" its components, but he should always add "in the position basis." Having said that, most practical work is done in position space, and no serious harm comes from calling the wave function "the state of the system."

## Operators as matrices

Observables are represented by operators that act on state vectors, turning one vector into another: |β⟩ = Q̂|α⟩. Just as a vector is described by its components along a basis, an operator is described by its **matrix elements** with respect to that basis:

> Qₘₙ = ⟨eₘ | Q̂ | eₙ⟩

Read this as: apply Q̂ to the *n*th basis vector, then ask how much of the result lies along the *m*th basis vector. Knowing all these numbers tells you everything the operator does. If |α⟩ has components aₙ, then Q̂|α⟩ has components

> bₘ = Σₙ Qₘₙ aₙ

which is ordinary matrix multiplication. The matrix elements tell you how the components transform. In infinite-dimensional Hilbert space the "matrix" has infinitely many entries, possibly uncountably many if the basis is continuous, but the idea is the same.

## Operators look different in different bases

Just as vectors look different in different bases, so do operators. We've already seen this:

- The position operator is "multiply by *x*" in position space, but iħ ∂/∂p in momentum space.
- The momentum operator is −iħ ∂/∂x in position space, but "multiply by *p*" in momentum space.

So if someone asks, "What is the position operator in quantum mechanics?" you'd probably say "just *x*." An equally correct answer is "iħ ∂/∂p." And the *best* answer, Griffiths suggests, is: "With respect to what basis?"

This is the payoff of Chapter 3's change of perspective. Quantum mechanics isn't fundamentally about functions of position. It's about vectors in an abstract space, and operators acting on them. Position space, momentum space, and energy space are just different coordinate systems for the same geometry.
