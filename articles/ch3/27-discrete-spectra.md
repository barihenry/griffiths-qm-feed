---
title: "Real answers, perpendicular states: the discrete spectrum"
number: 27
chapter: 3
source: "Griffiths §3.3 (introduction) and §3.3.1"
summary: "Two short proofs show that eigenvalues of hermitian operators are always real and that their eigenfunctions are always orthogonal. A third property, completeness, is taken as an axiom of the theory."
---

We now know that determinate states of an observable are eigenfunctions of its hermitian operator. So it pays to understand the eigenfunctions of hermitian operators in general. Griffiths sorts them into two categories.

- If the spectrum is **discrete**, meaning the eigenvalues are separated from one another like the rungs of a ladder, then the eigenfunctions lie in Hilbert space. They're normalizable, and each is a physically possible state.
- If the spectrum is **continuous**, meaning the eigenvalues fill a whole range, then the eigenfunctions aren't normalizable and don't represent possible states on their own. *Combinations* of them, which necessarily involve a spread of eigenvalues, can be normalizable.

Some operators have only a discrete spectrum (the harmonic oscillator's Hamiltonian). Some have only a continuous one (the free particle's Hamiltonian). Some have both, like the finite square well's Hamiltonian, with a few discrete bound states and a continuum of scattering states. The discrete case is easier, because all the inner products are guaranteed to exist, and it closely parallels the familiar finite-dimensional theory of matrices. Griffiths starts there.

## Theorem 1: the eigenvalues are real

Suppose Q̂f = qf, and Q̂ is hermitian. Hermiticity says ⟨f | Q̂f⟩ = ⟨Q̂f | f⟩.

On the left, Q̂f is just *q* times *f*, and since *q* is a number it comes out of the inner product: q⟨f|f⟩.

On the right, Q̂f is also *q* times *f*, but it sits on the *left* side of the inner product, which gets complex-conjugated. So the number comes out as q∗: q∗⟨f|f⟩.

These must be equal. And ⟨f|f⟩ isn't zero, since zero isn't allowed as an eigenfunction. So q = q∗, which means *q* is real.

As Griffiths says, that's comforting: measure an observable on a particle in a determinate state and you'll at least get a real number. It's also a good consistency check. Earlier we required that *averages* be real, and that requirement now implies that every *individual* possible result is real too.

## Theorem 2: different eigenvalues, orthogonal eigenfunctions

Now suppose Q̂f = qf and Q̂g = q′g, with q′ different from q. Apply hermiticity again: ⟨f | Q̂g⟩ = ⟨Q̂f | g⟩.

The left side is q′⟨f|g⟩. The right side is q∗⟨f|g⟩, and since *q* is real by Theorem 1, that's just q⟨f|g⟩. So

> q′⟨f|g⟩ = q⟨f|g⟩

If q′ and q are different, the only way this can hold is ⟨f|g⟩ = 0. The eigenfunctions are orthogonal.

This explains something we saw repeatedly in Chapter 2. The stationary states of the infinite square well and of the harmonic oscillator were orthogonal because they are eigenfunctions of a hermitian operator, the Hamiltonian, with different eigenvalues. Nothing about those particular potentials was special. The same holds for the determinate states of *any* observable.

## What about ties?

Theorem 2 says nothing about **degenerate** eigenfunctions, different states that share the same eigenvalue. But there's a fix. Any combination of eigenfunctions with the same eigenvalue is itself an eigenfunction with that eigenvalue. Within that group, you can use a standard linear-algebra procedure called **Gram–Schmidt orthogonalization** to build a set that *is* mutually orthogonal: repeatedly subtract off the parts of each function that point along the ones you've already chosen. Griffiths admits it's almost never necessary to do this explicitly ("thank God!"), but it can always be done in principle. So the eigenfunctions can always be *chosen* to be orthonormal, and Griffiths assumes from here on that they have been. That's what makes Fourier's trick work.

## The third property, taken on faith

In finite dimensions, the eigenvectors of a hermitian matrix have one more key property: they **span** the space. Every vector can be written as a combination of them. Unfortunately, the proof doesn't carry over to infinite-dimensional spaces.

But the property is essential to the internal consistency of quantum mechanics. Without it, you couldn't expand an arbitrary wave function in terms of an observable's eigenfunctions, and the whole probabilistic framework would fall apart. So, following Paul Dirac, Griffiths takes it as an **axiom**, or more precisely, as a restriction on which hermitian operators are allowed to represent observables:

> **Axiom:** The eigenfunctions of an observable operator are *complete*. Any function in Hilbert space can be written as a combination of them.

Griffiths notes, a little sheepishly, that in some cases completeness can actually be proven. For the infinite square well, Dirichlet's theorem about Fourier series proves it. Calling something an "axiom" that's sometimes provable is awkward, he admits, but he knows no better way to put it.

## Taken together

Put the three properties together. The eigenvalues are real, the eigenfunctions are orthonormal, and they are complete. Then the eigenfunctions of any observable form a set of perpendicular axes for Hilbert space, and any state can be written uniquely in terms of them. That's the structure that the generalized statistical interpretation, two articles from now, is built on.
