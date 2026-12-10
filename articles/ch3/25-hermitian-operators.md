---
title: "Why observables are hermitian operators"
number: 25
chapter: 3
source: "Griffiths §3.2.1"
summary: "Measurements give real numbers. That one requirement forces every observable to be represented by a special kind of operator, called hermitian, and momentum's mysterious factor of i turns out to be exactly what makes it qualify."
---

In inner-product notation, the expectation value of any observable *Q* takes a compact form:

> ⟨Q⟩ = ⟨Ψ | Q̂Ψ⟩

That is: apply the operator Q̂ to the wave function, then take the inner product with Ψ. It's just the "sandwich" recipe from Chapter 1, written more neatly.

## Measurements are real

Here's the starting point, which is almost too obvious to say: the outcome of a measurement is a *real* number. You never read 3 + 2*i* meters off a ruler. So the average of many measurements must be real too. ⟨Q⟩ has to equal its own complex conjugate.

But taking the complex conjugate of an inner product swaps its two sides. So for ⟨Q⟩ to be real, we need

> ⟨Ψ | Q̂Ψ⟩ = ⟨Q̂Ψ | Ψ⟩

for every possible wave function. In words: applying the operator to the right-hand function or to the left-hand function must give the same result. Operators with this property are called **hermitian**, after the French mathematician Charles Hermite.

Many books use a definition that looks stronger: ⟨f | Q̂g⟩ = ⟨Q̂f | g⟩ for *any two* functions *f* and *g*, not just a function paired with itself. Griffiths shows in an exercise that the two definitions are actually equivalent, so you can use either. The essential point is that a hermitian operator can act on either member of an inner product with the same result. Hermitian operators arise naturally in quantum mechanics because their expectation values are guaranteed to be real. Griffiths's boldface rule:

> **Observables are represented by hermitian operators.**

## Checking momentum

Is the momentum operator, −iħ d/dx, hermitian? Let's check. Write out ⟨f | p̂g⟩ as an integral, and use integration by parts to move the derivative from *g* over onto *f*. Integration by parts introduces two things: a boundary term and a minus sign.

The boundary term involves *f* and *g* at plus and minus infinity. For functions in Hilbert space, those values are zero, so the boundary term disappears.

The minus sign is the interesting part. Moving the derivative to *f* flips the sign. But on the left side of the inner product *f* gets complex-conjugated, and so does the operator acting on it, which turns −*i* into +*i*. The two sign flips cancel exactly. The result is ⟨p̂f | g⟩. So yes, momentum is hermitian.

Griffiths draws the lesson: the plain derivative d/dx, without the *i*, is *not* hermitian. Integration by parts would leave an uncanceled minus sign. So the bare derivative can't represent anything measurable. The factor of *i* in the momentum operator, which looked so strange in Chapter 1, is exactly what makes momentum a legitimate observable. It isn't decoration.

## The hermitian conjugate

A more general concept is useful too. For any operator Q̂, its **hermitian conjugate** (or **adjoint**), written Q̂†, is the operator you'd have to use on the left side to get the same result:

> ⟨f | Q̂g⟩ = ⟨Q̂†f | g⟩, for all f and g

Every operator has a hermitian conjugate, and a hermitian operator is one that equals its own: Q̂ = Q̂†. We actually met a non-hermitian pair already. The harmonic oscillator's raising and lowering operators are each other's conjugates. â₊ is the conjugate of â₋ and vice versa, but neither is its own. That's consistent: they aren't observables, just bookkeeping tools for moving between energy levels.

In finite dimensions, a hermitian operator corresponds to a **hermitian matrix**, one that equals its own transpose with every entry complex-conjugated. If you've done linear algebra, hermitian (or, for real matrices, symmetric) matrices are the "nice" ones with real eigenvalues and perpendicular eigenvectors. As the next articles show, that is exactly why they're the right objects for quantum observables.

## A caution

In a footnote, Griffiths warns that hermiticity depends on the space you're working in. The proof for momentum relied on throwing away boundary terms at infinity. On a finite interval, where the functions needn't vanish at the edges, an operator that is hermitian on the whole line might *fail* to be. Whether an operator is hermitian is a property of the operator *together with* the set of functions it acts on. In infinite dimensions, Griffiths keeps reminding readers, details like this matter.
