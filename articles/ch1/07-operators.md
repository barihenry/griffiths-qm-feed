---
title: "Expectation values and the strange new role of operators"
number: 7
chapter: 1
source: "Griffiths §1.5"
summary: "What an expectation value really means (an average over many identical systems), how momentum enters quantum mechanics as an instruction to take a derivative, and why averages still obey Newton's laws."
---

For a particle in some state Ψ, the expectation value of position, ⟨x⟩, is the average of *x* weighted by the probability density |Ψ|². But what does that average actually *mean* physically? Griffiths is emphatic about what it does *not* mean.

## Not repeated measurements on one particle

It does not mean that if you measure one particle's position over and over, the results average to ⟨x⟩. The first measurement collapses the wave function to a spike at whatever value you got. Every quick follow-up measurement just repeats that same value.

Instead, ⟨x⟩ is the average over measurements on many particles that are *all in the same state* Ψ. Griffiths offers a memorable picture. Imagine a row of bottles on a shelf, each containing one particle in exactly the same state Ψ (relative to the center of its bottle). A graduate student with a ruler stands at each bottle. At a signal, they all measure their particle's position. Plot the results as a histogram and it should match the shape of |Ψ|². Average them and you should get ⟨x⟩. The more bottles, the better the match.

This collection of identically prepared systems is called an **ensemble**. The key sentence: *the expectation value is the average of measurements on an ensemble of identically prepared systems, not the average of repeated measurements on one and the same system.*

## How fast does the average move?

As time passes, Ψ changes, so ⟨x⟩ changes too. Using the Schrödinger equation and a couple of integrations by parts (a calculus technique for moving a derivative from one factor of a product onto the other), you can compute how fast ⟨x⟩ moves.

Note carefully what this is: the velocity of the *expectation value*, not of the particle. It's not even clear what "the particle's velocity" would mean in quantum mechanics. If a particle has no definite position before it is measured, it can hardly have a definite velocity. The most you can ask for is the probability of getting each possible velocity, which Griffiths develops in Chapter 3. For now he simply *postulates* that the expectation value of velocity equals the rate of change of the expectation value of position. Physicists usually work with momentum, mass times velocity, instead, and the calculation gives a formula for ⟨p⟩ directly in terms of Ψ.

## Operators enter the stage

Then comes the key observation. Written side by side, the formulas for ⟨x⟩ and ⟨p⟩ have the same shape:

> ⟨x⟩ = ∫ Ψ∗ [x] Ψ dx
> ⟨p⟩ = ∫ Ψ∗ [−iħ ∂/∂x] Ψ dx

(Here Ψ∗ is the complex conjugate of Ψ, the same function with *i* replaced by −*i*.) In each case something sits in the square brackets, "sandwiched" between Ψ∗ and Ψ, and you integrate over all positions.

What's in the brackets is called an **operator**. An operator is an instruction to *do something* to whatever function follows it. The position operator says "multiply by *x*." The momentum operator says "take the derivative with respect to *x*, then multiply by −*iħ*." So in quantum mechanics, momentum is represented by the act of differentiating, which measures how rapidly the wave function wiggles from place to place.

That is a genuinely radical idea. In classical physics, position and momentum are just numbers. In quantum mechanics, each observable quantity is represented by an operator, and you get its expectation value by sandwiching the operator between Ψ∗ and Ψ and integrating.

## Everything else follows

Every classical quantity of interest (kinetic energy, angular momentum, and so on) can be written in terms of position and momentum. Kinetic energy, for instance, is momentum squared divided by twice the mass. So there's a general recipe: to find the expectation value of any quantity Q(x, p), replace every *p* with the momentum operator −*iħ* ∂/∂*x*, sandwich the resulting operator between Ψ∗ and Ψ, and integrate.

Griffiths admits he has only made this recipe *plausible* so far, not proven it. It is "such a radically new way of doing business" that he suggests you treat it as an axiom for now and practice using it. Chapter 3 puts it on firmer theoretical ground.

## Averages obey Newton

One reassuring result closes the section. If you calculate how fast ⟨p⟩ changes, you find it equals the average of the force (minus the slope of the potential energy). That is Newton's second law, with every quantity replaced by its expectation value. Together with ⟨p⟩ = m d⟨x⟩/dt, this is **Ehrenfest's theorem**: *expectation values obey the classical laws.* Individual measurements are random, but the averages move the way Newton says they should. That is a large part of why the everyday world, built from enormous numbers of quantum particles, looks so classical.
