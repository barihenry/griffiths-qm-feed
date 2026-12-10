---
title: "Stationary states: where nothing happens"
number: 9
chapter: 2
source: "Griffiths §2.1 (first half)"
summary: "Splitting the Schrödinger equation into a space part and a time part yields special solutions in which every measurable quantity is frozen in time and the energy is perfectly definite."
---

Chapter 1 was about what to do with a wave function once you have it. Chapter 2 tackles the logically prior question: how do you *get* the wave function in the first place? You have to solve the Schrödinger equation for whatever potential energy landscape *V* your particle lives in.

For most of the book, Griffiths assumes that landscape doesn't change over time: the hills and valleys stay put. In that case there's a standard first line of attack, called **separation of variables**.

## Splitting space from time

The idea is to look for solutions that are a simple *product* of two pieces: a function of position alone, written with a lowercase ψ(x), times a function of time alone, φ(t).

On its face, that looks absurdly restrictive. Most functions of space and time don't split into a product like that, so you'd expect to catch only a tiny sliver of the possible solutions. Griffiths says to hang on, for two reasons. The solutions you do catch turn out to be enormously important. And at the end, you can stitch them together to build *every* solution.

Plug the product into the Schrödinger equation and rearrange. You get an equation whose left side depends only on time and whose right side depends only on position. Griffiths calls the next step "subtle but crucial." The only way a function of time can always equal a function of position is if both are equal to the same *constant*. Otherwise, you could change the time, alter the left side without touching the right, and the equality would break.

Call that constant *E*, for reasons that will become clear. The single, hard equation now splits into two easier ones.

The **time part** is simple to solve. Its solution is a pure oscillation, e^(−iEt/ħ), a complex number spinning steadily around in a circle at a rate set by *E*. A colleague of Griffiths dubbed this the "wiggle factor," and it is the characteristic time dependence of quantum mechanics.

The **space part** is called the **time-independent Schrödinger equation**:

> −(ħ²/2m) d²ψ/dx² + Vψ = Eψ

You can't go further with it until you specify the potential *V*. The rest of Chapter 2 is mostly about solving it for various simple potentials.

## Why these solutions matter

Before diving in, Griffiths asks the obvious question: *what's so great about separable solutions?* He gives three answers. The first two are physical.

**1. They are stationary states.** The full wave function, ψ(x) times the wiggle factor, does change with time. But the wiggle factor has a size of exactly 1 at every moment; it only rotates. When you compute the probability density |Ψ|², the wiggle factor cancels completely, and you are left with |ψ(x)|², which doesn't depend on time at all. The same happens for the expectation value of *any* measurable quantity: every one of them is constant in time. In particular, the average position never moves, so the average momentum is zero. As Griffiths puts it, "Nothing ever *happens* in a stationary state."

(People often call ψ itself "the wave function," which Griffiths flags as sloppy and potentially dangerous. The *true* wave function always carries the wiggle factor.)

**2. They are states of definite energy.** In classical mechanics the total energy, kinetic plus potential, is called the **Hamiltonian**, written *H*. Turn it into an operator using the Chapter 1 recipe, replacing momentum with the derivative operator, and you get the Hamiltonian operator Ĥ. (The hat marks an operator.) Then the time-independent Schrödinger equation is simply

> Ĥψ = Eψ

The Hamiltonian operator, acting on ψ, gives back ψ multiplied by the number *E*. From this you can show two things. First, the expectation value of the energy is *E*. Second, the expectation value of the energy *squared* is *E*², so the variance, the average of the square minus the square of the average, is exactly zero.

Recall what zero spread means: every member of the ensemble has the same value. So **every measurement of the energy of a particle in a stationary state is certain to return the value *E*.** That's why Griffiths chose that letter for the separation constant. Here, for once, quantum mechanics gives a definite answer instead of odds.

The third answer, which is mathematical and maybe the most powerful, is that every other solution can be built out of stationary states. That is the subject of the next article.
