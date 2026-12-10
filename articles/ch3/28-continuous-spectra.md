---
title: "States of perfect position and perfect momentum"
number: 28
chapter: 3
source: "Griffiths §3.3.2, Examples 3.2 and 3.3"
summary: "Momentum and position have continuous spectra, and their eigenfunctions (endless waves and infinitely thin spikes) aren't real physical states. They still work as a basis, and they finally justify de Broglie's formula."
---

When an operator's spectrum is **continuous**, its eigenfunctions can't be normalized. That means the proofs of the last article, which depended on inner products existing, break down. Even so, Griffiths says, there's a sense in which reality, orthogonality, and completeness still hold. He approaches it through the two most important examples.

## Momentum

What are the eigenfunctions of momentum? Solve

> −iħ df/dx = p f

The solution is f(x) = A e^(ipx/ħ). For real *p*, it is a pure sinusoidal wave with constant size, stretching forever in both directions.

That isn't square-integrable for *any* value of *p*: the integral of |f|² over the whole line is infinite. So **momentum has no eigenfunctions in Hilbert space.** No physical state has a perfectly definite momentum.

And yet, if you stick to *real* values of *p*, you recover something close to orthonormality. The inner product of two different momentum eigenfunctions, one with momentum *p* and one with *p′*, turns out to be proportional to a Dirac delta function, δ(p − p′). Choosing the constant A = 1/√(2πħ) makes it exactly

> ⟨f_p′ | f_p⟩ = δ(p − p′)

Compare this to ordinary orthonormality, ⟨fₘ|fₙ⟩ = δₘₙ. The structure is the same, except the labels are now continuous, so the Kronecker delta (1 or 0) has become a Dirac delta (an infinite spike or 0). Griffiths calls this **Dirac orthonormality**.

Most importantly, these eigenfunctions are **complete**, with the sum replaced by an integral. Any square-integrable function can be written as

> f(x) = ∫ c(p) f_p(x) dp

and the "coefficients," now a function *c(p)*, come from Fourier's trick, just as before. In fact the expansion is nothing but a Fourier transform. The momentum eigenfunctions are exactly the sine waves Fourier analysis breaks functions into.

## De Broglie, finally justified

The momentum eigenfunctions are waves with wavelength

> λ = 2πħ/p

That's the de Broglie formula from Chapter 1, which Griffiths had promised to justify. Here it falls out of the momentum operator. But Griffiths adds a refinement: it's "a little more subtle than de Broglie imagined," because we now know there is *no such thing* as a particle with perfectly definite momentum. What's physically real is a wave packet with a narrow *range* of momenta, and de Broglie's relation applies to it approximately.

He offers a nice image. Although none of the momentum eigenfunctions lives *in* Hilbert space, the ones with real eigenvalues live in its "suburbs." They're close enough to be "quasi-normalizable," and enormously useful (they were the free-particle waves of Chapter 2), even though they're not physical states themselves. (Eigenfunctions with *complex* eigenvalues are worse: they actually blow up at infinity, far outside town.)

## Position

What are the eigenfunctions of position? We need a function *g(x)* such that multiplying it by *x* is the same as multiplying it by a fixed number *y*:

> x g(x) = y g(x)

Think about what that requires. At every point where *x* isn't equal to *y*, the only way it can hold is if *g* is zero there. So *g* must be zero everywhere except at the single point *x* = *y*. It's a spike: the Dirac delta function,

> g_y(x) = δ(x − y)

A state of perfectly definite position, *y*, is an infinitely narrow spike at *y*. Its eigenvalue has to be real. It isn't normalizable, since the square of a delta function has no finite integral, but these spikes satisfy Dirac orthonormality: ⟨g_y′ | g_y⟩ = δ(y − y′).

They're complete, too, in an almost trivial way. Any function *f(x)* can be written as an integral of spikes, with the "coefficient" at each point *y* being just *f(y)*, the function's own value there. A function is the sum of its values at every point.

## The general lesson

When an observable has a continuous spectrum, its eigenfunctions:

- aren't normalizable,
- don't belong to Hilbert space,
- don't represent physically possible states,

**but** the ones with real eigenvalues are Dirac-orthonormal and complete, with integrals in place of sums. "Luckily," Griffiths writes, "this is all we really require." Perfect momentum states are endless waves and perfect position states are infinitely thin spikes. Neither can exist physically, yet both serve as reference axes for describing every state that can.
