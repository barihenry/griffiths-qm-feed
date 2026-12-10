---
title: "Energy and time: a different kind of uncertainty"
number: 33
chapter: 3
source: "Griffiths §3.5.3 (derivation)"
summary: "The energy-time uncertainty principle looks like Heisenberg's twin but is a different thing altogether. Time isn't something you measure on a particle, and Δt turns out to mean how long the system takes to change noticeably."
---

The position-momentum uncertainty principle is often written loosely as Δx Δp ≥ ħ/2, where "Δx" is casual shorthand for the standard deviation of position measurements on identically prepared systems. It is frequently paired with a companion, the **energy-time uncertainty principle**:

> Δt ΔE ≥ ħ/2

The two look like twins. In relativity, there's even a reason to expect them to come together: position and time belong together in a single four-dimensional vector, as do momentum and energy. So in a relativistic theory, an energy-time version would be a natural companion to the position-momentum one.

But Griffiths points out that we aren't doing relativistic quantum mechanics. The Schrödinger equation treats space and time very differently: it involves the *first* derivative in time but the *second* derivative in space. So the energy-time relation is emphatically *not* implied by the position-momentum one. His goal is to derive it properly, and along the way to convince you it's "an altogether different beast," whose resemblance to Heisenberg's principle is quite misleading.

## Time isn't an observable

Position, momentum, and energy are all **dynamical variables**: measurable properties of the system at a given moment. Time isn't. You don't go out and measure "the time of a particle" the way you measure its position or energy. Time is the *independent variable*, the thing the dynamical quantities are functions *of*.

So whatever Δt means here, it can't be the standard deviation of a set of time measurements. Roughly speaking, Griffiths says, it is **the time it takes the system to change substantially**.

## How fast do things change?

To measure how fast a system changes, compute the rate of change of the expectation value of some observable *Q*. Differentiate ⟨Ψ|Q̂Ψ⟩ with respect to time, use the Schrödinger equation (iħ ∂Ψ/∂t = ĤΨ) to replace the time derivatives of Ψ, and use the hermiticity of the Hamiltonian. The result is

> d⟨Q⟩/dt = (i/ħ) ⟨[Ĥ, Q̂]⟩ + ⟨∂Q̂/∂t⟩

Griffiths notes this has no standard name, "though it surely deserves one," and calls it the **generalized Ehrenfest theorem**. The last term matters only for operators that depend explicitly on time, which is rare. (His example is the potential energy of an oscillator whose spring is stiffening or loosening as the temperature changes.) Typically that term is zero, and the result says:

**The rate at which an observable's average changes is set by its commutator with the Hamiltonian.**

In particular, if Q̂ *commutes* with Ĥ, then ⟨Q⟩ never changes: *Q* is a **conserved quantity**. That's a deep and general link between symmetry and conservation, and it shows up repeatedly later in the book.

## The derivation

Now apply the generalized uncertainty principle from two articles ago, with *A* = the Hamiltonian (energy) and *B* = any observable *Q* that doesn't depend explicitly on time. The right side of the uncertainty principle involves the commutator [Ĥ, Q̂], and the generalized Ehrenfest theorem says that commutator's average is just (ħ/i) times d⟨Q⟩/dt. Substituting:

> σ_H σ_Q ≥ (ħ/2) |d⟨Q⟩/dt|

Now *define* ΔE as σ_H, the spread in energy, and define

> Δt ≡ σ_Q / |d⟨Q⟩/dt|

Then the inequality becomes

> ΔE Δt ≥ ħ/2

That's the energy-time uncertainty principle, derived.

## What Δt means

Look at that definition. σ_Q is the spread in *Q*, and d⟨Q⟩/dt is how fast its average is moving. Their ratio, Δt, is **the time it takes the expectation value of Q to change by one standard deviation**: the time for a noticeable change in *Q*.

Notice that Δt depends on which observable you look at. Some quantities might change quickly, others slowly. But the inequality holds for *every* observable. So if the energy spread ΔE is small, *every* observable must change slowly. Turned around, if *any* observable changes rapidly, the energy must be broadly uncertain.

That's the real content of the energy-time relation: **a state with a sharp energy evolves slowly, and fast change requires an energy spread.** It's a statement about dynamics, not about the scatter of a time measurement. The next article tests this reading on three examples and dismantles a popular misreading.
