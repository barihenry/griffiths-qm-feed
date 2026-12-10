---
title: "What Δt really means, and the myth of borrowed energy"
number: 34
chapter: 3
source: "Griffiths §3.5.3 (Examples 3.5–3.7 and discussion)"
summary: "Three examples (an oscillating mixture, a passing wave packet, and a particle that lives 10⁻²³ seconds) show the energy-time relation at work. And no, it doesn't let nature borrow energy."
---

The energy-time uncertainty principle says ΔE Δt ≥ ħ/2, where Δt is how long a system takes to change noticeably. Griffiths gives three examples, each with a different concrete meaning of Δt.

## Example 1: two states sloshing

Start with the extreme case, a single stationary state. Its energy is perfectly definite (ΔE = 0), so the inequality demands Δt = infinity: nothing ever changes. That's exactly what we found in Chapter 2. All expectation values in a stationary state are frozen.

To make anything *happen*, you need a mixture of at least two stationary states with different energies. From Chapter 2, the probability density then sloshes back and forth, with a cross term oscillating at frequency (E₂ − E₁)/ħ. The period of that oscillation is

> τ = 2πħ / (E₂ − E₁)

Roughly, the energy spread is ΔE ≈ E₂ − E₁ (measurements return one or the other), and the time for a substantial change is about one period, Δt ≈ τ. Multiply:

> ΔE Δt ≈ 2πħ

comfortably above ħ/2. Δt here is a **period of oscillation**. A bigger energy gap means faster sloshing.

## Example 2: a packet passing by

Let Δt be the time it takes a free-particle wave packet to pass a particular point. Qualitatively, a packet of width Δx moving at speed *v* = *p/m* takes Δt ≈ mΔx/p to go by. Its energy is E = p²/2m, so a spread Δp in momentum produces an energy spread ΔE ≈ pΔp/m. Multiply:

> ΔE Δt ≈ (pΔp/m)(mΔx/p) = Δx Δp

which is at least ħ/2 by the position-momentum uncertainty principle. Here Δt is a **transit time**. A short, sharp pulse requires a broad spread of energies.

## Example 3: a particle that barely exists

The Δ ("delta") particle is a short-lived cousin of the proton. It lasts about 10⁻²³ seconds before falling apart. Measure its mass many times (converting to energy via E = mc²) and make a histogram, and you don't get a sharp spike. You get a bell-shaped curve centered at 1232 MeV with a width of about 120 MeV.

Why does the rest energy sometimes come out higher than 1232, sometimes lower? Experimental error? No. Take Δt to be the particle's lifetime, which is certainly one measure of "how long it takes the system to change appreciably." Then

> ΔE Δt ≈ (60 MeV)(10⁻²³ s) = 6 × 10⁻²² MeV·s

while ħ/2 is about 3 × 10⁻²² MeV·s. So the spread in mass is about as small as the uncertainty principle allows. **A particle that lives so briefly simply doesn't have a sharply defined mass.** Here Δt is a **lifetime**.

Griffiths confesses in a footnote that the example is "a bit of a fraud." You can't time 10⁻²³ seconds with a stopwatch. In practice, physicists *infer* the lifetime from the width of the mass histogram, using the uncertainty principle as input, so the logic runs backwards. The point still stands, though. If the Δ is roughly proton-sized, 10⁻²³ seconds is about the time light takes to cross it, and it's hard to imagine the lifetime being much shorter.

## The common thread

In the three examples Δt was a period, a transit time, and a lifetime. In every case, it's the time for the system to undergo "substantial" change. That's what unifies them.

## The myth of borrowed energy

Griffiths ends by taking on a popular misreading. You'll often hear that the energy-time uncertainty principle means energy isn't strictly conserved in quantum mechanics: you can "borrow" an amount ΔE as long as you "pay it back" within a time ħ/(2ΔE), so the bigger the loan, the shorter it lasts.

There are many legitimate readings of the energy-time relation, he says, but "this is not one of them." Nowhere does quantum mechanics permit violations of energy conservation, and no such permission entered the derivation. In fact, the derivation sits right next to a proof (from the generalized Ehrenfest theorem) that energy *is* conserved: the Hamiltonian commutes with itself, so ⟨H⟩ never changes.

Why does the myth persist? Griffiths offers a wry explanation. The uncertainty principle is "extraordinarily robust." It can be misused without producing seriously wrong numbers, so physicists have fallen into the habit of applying it carelessly. Order-of-magnitude estimates come out right even when the reasoning behind them doesn't hold up.

The honest reading: energy is conserved, but a state that changes quickly must be a mixture of different energies, and a state with a sharp energy must change slowly.
