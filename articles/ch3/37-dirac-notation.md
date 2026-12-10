---
title: "Bras, kets, and changing bases"
number: 37
chapter: 3
source: "Griffiths §3.6.2–3.6.3, Examples 3.9 and 3.10"
summary: "Paul Dirac's bra-ket notation splits the inner product in half and turns basis changes into simple bookkeeping. With it, moving from position space to momentum space takes three lines."
---

The physicist Paul Dirac proposed a notation that has become the standard language of quantum mechanics. He took the bracket for the inner product, ⟨α|β⟩, and chopped it into two pieces: a **bra**, ⟨α|, and a **ket**, |β⟩. ("I don't know what happened to the *c*," Griffiths remarks.)

## What a bra is

A ket |β⟩ is a vector, a state. But what is a bra?

A bra is a *linear function of vectors*: something that, when it meets a vector to its right, produces a number, the inner product. An *operator* acting on a vector gives another vector. A *bra* acting on a vector gives a number. In a function space, you can think of the bra ⟨f| as an instruction: "multiply by f∗ and integrate," with a blank waiting to be filled by whatever function follows.

In finite dimensions it's very concrete. Kets are columns of components, and bras are *rows* of complex-conjugated components. The bra-ket ⟨β|α⟩ is then just a row times a column, an ordinary matrix product. The set of all bras forms a vector space of its own, called the **dual space**.

## Projections and completeness

Treating bras as objects in their own right allows some elegant constructions. If |α⟩ is a normalized vector, then the object

> P̂ = |α⟩⟨α|

is an operator. Feed it any vector |β⟩ and you get ⟨α|β⟩ times |α⟩: the bra takes an inner product with β, producing a number, and that number multiplies the ket α. It picks out the part of |β⟩ that lies along |α⟩. This is the **projection operator** onto |α⟩, like finding the shadow of one arrow along another.

Now take a complete orthonormal basis {|eₙ⟩} and add up the projections onto *all* of the basis vectors:

> Σₙ |eₙ⟩⟨eₙ| = 1

The result is the identity operator, the operator that does nothing. Apply it to any vector and you get back that vector's expansion in the basis: Σ (⟨eₙ|α⟩)|eₙ⟩ = |α⟩. Breaking a vector into its components along every axis and adding the pieces back up reconstructs the vector. For a continuous basis the sum becomes an integral:

> ∫ |e_z⟩⟨e_z| dz = 1

Griffiths calls these "the tidiest ways to express *completeness*." They're also the main computational tool of Dirac notation, as we'll see.

## A note on names

Technically, Griffiths says, what goes inside a ket is just a *name* for the vector, a label with no mathematical meaning of its own. It could be α, *n*, or "Alice" or "Bob." It's convenient to name each vector after the function it represents, as in |f⟩. Strictly, an expression like ⟨Q̂f| is nonsense, since operators act on vectors, not names. But since we know how Q̂ acts on the function *f*, it works out. Dirac's notation, like his delta function, is "beautiful, powerful, and obedient," he says: you can abuse it, as everyone does, and it won't bite. But now and then you should stop and ask what the symbols really mean.

## Functions of operators

Operators can be added and multiplied (multiplication means "apply one, then the other," so order matters). You can also define *functions* of operators, such as the exponential of an operator, using power series: e^Q̂ = 1 + Q̂ + Q̂²/2 + Q̂³/6 + .... The right-hand side involves only sums and products, which we know how to handle.

## Changing bases

Dirac notation shines when you switch between bases. The three most useful resolutions of the identity are

> 1 = ∫ |x⟩⟨x| dx (position)
> 1 = ∫ |p⟩⟨p| dp (momentum)
> 1 = Σ |n⟩⟨n| (energy, if discrete)

Insert any of these in front of the state vector and you get its expansion in that basis. The coefficients are exactly Ψ(x), Φ(p), and cₙ: the position-space, momentum-space, and "energy-space" wave functions, now seen plainly as components of one vector |𝒮⟩ along three different sets of axes.

**Example: from position space to momentum space.** We want Φ(p) = ⟨p|𝒮⟩ but know Ψ(x) = ⟨x|𝒮⟩. Insert the position identity in the middle:

> Φ(p) = ⟨p | 𝒮⟩ = ∫ ⟨p|x⟩⟨x|𝒮⟩ dx = ∫ ⟨p|x⟩ Ψ(x) dx

The factor ⟨p|x⟩ is the complex conjugate of ⟨x|p⟩, a momentum eigenstate written in position space, which we know is e^(ipx/ħ)/√(2πħ). Plugging that in gives exactly the Fourier transform from earlier. Three lines, and the transform drops out of pure bookkeeping.

**Example: the position operator in momentum space.** In Dirac notation, "what an operator looks like in a basis" can be written as an equation rather than an arrow: ⟨x|x̂|𝒮⟩ = xΨ(x), and ⟨p|x̂|𝒮⟩ = iħ ∂Φ/∂p. To derive the second, insert the position identity next to x̂, let x̂ act on the position eigenstate |x⟩ (which just produces the number *x*), and notice that *x* times e^(−ipx/ħ) is the same as iħ times the *p*-derivative of e^(−ipx/ħ). Pull the derivative outside the integral, and what remains is Φ(p). So in momentum space, position is iħ ∂/∂p, as claimed earlier.

## End of the series

That concludes the first three chapters of Griffiths. The arc runs from a strange new equation and a probability rule (Chapter 1), through a tour of solvable systems and the patterns they share (Chapter 2), to the abstract framework that explains those patterns (Chapter 3). States are vectors. Observables are hermitian operators. Measurement outcomes are eigenvalues, with probabilities given by squared components. The uncertainty principle comes from non-commuting operators. Dirac's notation ties it together. Everything that follows in the subject, from the hydrogen atom to spin to entanglement, is built on this foundation.
