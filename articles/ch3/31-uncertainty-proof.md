---
title: "Proving the uncertainty principle"
number: 31
chapter: 3
source: "Griffiths §3.5.1 (the proof)"
summary: "A short, elegant argument shows that any two observables whose operators don't commute must obey an uncertainty principle. Heisenberg's version for position and momentum drops out as one case."
---

Back in Chapter 1, Griffiths *stated* the uncertainty principle, σₓσₚ ≥ ħ/2, and readers checked it on several examples. But it was never *proved*. Now he proves a much more general version. "The argument is beautiful," he writes, "but rather abstract, so watch closely."

## The setup

Take any observable *A*. Its variance can be written as an inner product. As we saw with determinate states, σ_A² is the squared "length" of the function

> f = (Â − ⟨A⟩)Ψ

that is, σ_A² = ⟨f | f⟩. In words, *f* is the part of Ψ that "deviates" from having a definite value of *A*. Similarly, for any other observable *B*, σ_B² = ⟨g | g⟩, where g = (B̂ − ⟨B⟩)Ψ.

## Inequality one: Schwarz

The **Schwarz inequality** from earlier says that the size of the inner product of two vectors can't exceed the product of their lengths. Picture two arrows: their dot product is at most as large as the product of their lengths, with equality when they point the same way. So

> σ_A² σ_B² = ⟨f|f⟩⟨g|g⟩ ≥ |⟨f|g⟩|²

## Inequality two: drop the real part

Any complex number *z* has a real part and an imaginary part, and its squared magnitude is the sum of their squares. Throwing away the real part can only make it smaller:

> |z|² ≥ (Im z)² = [ (z − z∗) / 2i ]²

Apply this with z = ⟨f|g⟩, noting that z∗ = ⟨g|f⟩:

> σ_A² σ_B² ≥ ( (⟨f|g⟩ − ⟨g|f⟩) / 2i )²

## Computing the difference

Now work out ⟨f|g⟩. Because Â − ⟨A⟩ is hermitian, it can be moved from the left side of the inner product to the right. Multiply out, remembering that ⟨A⟩ and ⟨B⟩ are just numbers, and most of the terms cancel:

> ⟨f|g⟩ = ⟨ÂB̂⟩ − ⟨A⟩⟨B⟩

The same calculation in the other order gives

> ⟨g|f⟩ = ⟨B̂Â⟩ − ⟨A⟩⟨B⟩

Subtract, and the products of averages cancel completely:

> ⟨f|g⟩ − ⟨g|f⟩ = ⟨ÂB̂ − B̂Â⟩ = ⟨[Â, B̂]⟩

There's the commutator again. The result:

> **σ_A² σ_B² ≥ ( ⟨[Â, B̂]⟩ / 2i )²**

This is the **generalized uncertainty principle**. You might worry that the *i* in the denominator makes the right side negative, and so trivially satisfied. It doesn't. The commutator of two hermitian operators always carries its own factor of *i* (technically, it is "anti-hermitian," and its expectation value is purely imaginary), so the two *i*'s cancel. The quantity in parentheses is real, and its square is positive.

## Heisenberg as a special case

Now set *A* to position and *B* to momentum. Their commutator, worked out in Chapter 2, is [x, p̂] = iħ. Plug it in:

> σₓ² σₚ² ≥ (iħ / 2i)² = (ħ/2)²

Take the square root (standard deviations are positive):

> σₓ σₚ ≥ ħ/2

That's Heisenberg's uncertainty principle, now *derived* rather than asserted. And it turns out to be just one application of a much more general theorem.

## What the proof reveals

Look at where the inequality came from. The bound isn't about clumsy instruments or the measuring apparatus disturbing the particle. It comes from two facts: probabilities are computed from inner products in Hilbert space, and certain operators don't commute. The only physics input is the commutator.

That gives a clear rule. **For any two observables whose operators don't commute, there's an uncertainty principle**: their spreads can't both be made arbitrarily small in the same state. If two operators *do* commute, the right side is zero, and nothing in principle stops both from being sharp at once.

It also explains why Griffiths called the commutation relation [x, p̂] = iħ the root of quantum mysteries. The uncertainty principle is the commutator, translated into a statement about the scatter of measurement results. The next article looks at what this means for measurement and asks which wave functions come as close as possible to the limit.
