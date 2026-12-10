---
title: "Wave functions as vectors: Hilbert space"
number: 24
chapter: 3
source: "Griffiths §3.1"
summary: "Chapter 3 recasts quantum mechanics in the language of linear algebra. Wave functions become vectors in an infinite-dimensional space, and the patterns from Chapter 2 start to make sense."
---

The first two chapters turned up a number of interesting patterns in simple quantum systems. Some were accidents of particular potentials, like the evenly spaced energy ladder of the harmonic oscillator. Others kept showing up everywhere: the orthogonality of stationary states, the uncertainty principle, Fourier's trick. Chapter 3's goal is to recast the theory in a more powerful form so those general features can be proven once and for all. Griffiths is candid that there is "not much here that is genuinely *new*." The point is to make coherent sense of what's already been found.

## Two constructs

Quantum theory rests on two kinds of objects. The **state** of a system is represented by its wave function. **Observables**, the measurable quantities, are represented by operators. Mathematically, wave functions behave like **vectors**, and operators act on them like **linear transformations**: they turn one vector into another in a way that respects addition and scaling. So the natural language of quantum mechanics is **linear algebra**.

## Familiar linear algebra

In ordinary linear algebra with *N* dimensions, you describe a vector by listing its *N* components with respect to some set of perpendicular unit axes, called an orthonormal **basis**. The **inner product** of two vectors, the generalization of the dot product, multiplies their matching components and adds the results:

> ⟨α|β⟩ = a₁∗b₁ + a₂∗b₂ + ... + a_N∗b_N

(The asterisks mean complex conjugation, needed because the components can be complex numbers.) Linear transformations are represented by matrices, which act on vectors by matrix multiplication.

## The twist: infinite dimensions

In quantum mechanics, the "vectors" are mostly *functions*, and they live in *infinite*-dimensional spaces. You can think of a function as a vector with one "component" for every point *x*, which means infinitely many components. That makes the list-and-matrix notation awkward, and some operations that are perfectly safe in finite dimensions can go wrong. The basic danger is that a finite sum always exists, but an infinite sum or an integral might not converge. Then an inner product might not exist, and any argument that uses it is suspect. So Griffiths urges caution: the terminology is familiar, but the territory has hidden potholes.

## Which functions count

The collection of *all* functions of *x* is a vector space, but it's far too big for physics. A physical wave function must be normalized: the total of |Ψ|² must be 1. So we restrict attention to **square-integrable** functions, those for which the integral of |f|² is finite. Mathematicians call this space L²; physicists call it **Hilbert space**. Griffiths's boxed slogan:

> **Wave functions live in Hilbert space.**

(A footnote adds that technically a Hilbert space is a "complete inner product space," and L² is just one example. But it's the one physicists mean.)

## The inner product of functions

The inner product of two functions is the natural extension of the component-by-component sum. Multiply them point by point, with the first one conjugated, and add up over all *x*:

> ⟨f|g⟩ = ∫ f(x)∗ g(x) dx

For any two functions in Hilbert space, this integral is guaranteed to exist. That follows from the **Schwarz inequality**, which says the size of the inner product of two functions can't exceed the product of their individual "lengths." Some other facts carry over directly from ordinary vectors:

- Swapping the order gives the complex conjugate: ⟨g|f⟩ = ⟨f|g⟩∗.
- The inner product of a function with itself, ⟨f|f⟩, is the integral of |f|². It is real, never negative, and zero only for the zero function. It plays the role of squared length.

## The vocabulary, made official

Now the terms from Chapter 2 get their proper definitions:

- A function is **normalized** if its inner product with itself is 1. It has length one.
- Two functions are **orthogonal** if their inner product is 0. They are "perpendicular."
- A set of functions is **orthonormal** if each is normalized and every pair is orthogonal.
- A set is **complete** if *any* function in Hilbert space can be written as a combination of them.

And if a complete set is orthonormal, the coefficients are found by Fourier's trick: the *n*th coefficient is just the inner product of the *n*th basis function with the function you're expanding, cₙ = ⟨fₙ|f⟩. It's exactly like finding a vector's component along an axis by taking its dot product with that axis.

The stationary states of the infinite square well form a complete orthonormal set on the interval from 0 to *a*. The harmonic oscillator's form one on the whole real line. In this new language, a wave function is a vector in Hilbert space, the stationary states are a set of perpendicular axes, and the coefficients cₙ are its components along those axes. The machinery of Chapter 2 was linear algebra all along.
