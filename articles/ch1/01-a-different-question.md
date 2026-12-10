---
title: "Quantum mechanics asks a different question"
number: 1
chapter: 1
source: "Griffiths §1.1–1.2 (opening)"
summary: "Classical physics wants to know where a particle is. Quantum mechanics settles for something stranger: a wave function, and a rule that turns it into probabilities."
---

Picture a small object, say a bead, that can slide only back and forth along a straight wire. Some force acts on it: a spring, gravity, an electric field. Classical physics, the physics of Newton, sets itself a clear job: figure out where the bead is at every moment. Call that position *x(t)*, "x as a function of time." Once you have it, everything else follows. The velocity is how fast *x* changes. The momentum is mass times velocity. The kinetic energy is one-half mass times velocity squared.

How do you get *x(t)*? You use Newton's second law, force equals mass times acceleration. For the kinds of forces that matter at the atomic scale, the force can always be written in terms of a *potential energy*, a landscape of hills and valleys that the bead rolls around in. The force pushes the bead downhill, and it is steeper where the landscape is steeper. Give Newton's law a starting position and a starting velocity, and it tells you the bead's whole future.

Quantum mechanics takes on the same situation, a particle of some mass moving in one dimension through some potential landscape, but it looks for something entirely different. It doesn't look for a position. It looks for the particle's **wave function**, written with the Greek capital letter psi: Ψ(x, t). This is a function spread across all of space that changes over time. To find it you solve the **Schrödinger equation**:

> iħ ∂Ψ/∂t = −(ħ²/2m) ∂²Ψ/∂x² + VΨ

You don't need to work with this equation to follow what it says. On the left is the rate at which the wave function changes in time. On the right are two terms. One measures how sharply the wave function curves in space, which turns out to be related to kinetic energy. The other is the potential energy *V* multiplied by the wave function itself. The letter *i* is the square root of −1, so the wave function is a *complex* quantity, with a "real" part and an "imaginary" part. The symbol ħ ("h-bar") is Planck's constant divided by 2π. It is a tiny number, about 1.05 × 10⁻³⁴ joule-seconds, and its smallness is why quantum effects stay hidden in everyday life.

Logically, the Schrödinger equation does the job that Newton's law does in classical physics. Give it the wave function at the starting moment, and it tells you the wave function at every later moment. The rules are just as deterministic as Newton's. The surprise is in what you are determining.

## What is a wave function, anyway?

Here is the puzzle. A particle, by its nature, is a thing at a point. A wave function, as its name suggests, is spread out. At any given instant it has some value at every location *x*. How can a spread-out thing describe a point-like particle?

The answer, due to Max Born, is called the **statistical interpretation**. It says that the *square* of the wave function's size, written |Ψ(x, t)|², tells you the *probability* of finding the particle at position *x* at time *t*. More precisely, it is a probability *density*: to get the actual probability that the particle is somewhere between two points *a* and *b*, you add up |Ψ|² over that stretch. Graphically, you take the area under the curve of |Ψ|² between *a* and *b*.

(We need the squared size because Ψ itself is complex, and complex numbers can't be probabilities. But the squared magnitude of any complex number is real and never negative, which is exactly what a probability has to be.)

So if you plotted |Ψ|² for some particle and saw a tall hump near one point and a low, flat stretch near another, you'd say: if I go looking, I'm quite likely to find the particle near the hump and quite unlikely to find it in the flat stretch. You would *not* say the particle is definitely at the hump. Quantum mechanics doesn't offer that.

## The price: indeterminacy

This is the first real break with classical physics, and it is a deep one. Suppose you know everything quantum mechanics can tell you about a particle, which means you know its wave function exactly. You still cannot predict where you'll find it when you measure its position. All the theory gives you is the odds of the various possible results.

Physicists call this **indeterminacy**, and it has bothered physicists and philosophers since the theory was born. The obvious question is whether the uncertainty is a fact about nature or a gap in the theory. Maybe the particle really does have a definite position all along, and the wave function just fails to capture it. Or maybe there is no definite position until someone looks.

That question turns out to have teeth. It has a surprising experimental answer, and it is the subject of the next article. For now the key shift is this. In classical mechanics, the thing you compute *is* the answer: the particle is at *x(t)*. In quantum mechanics, the thing you compute, Ψ, is a kind of catalog of possibilities, weighted by likelihood. The equation that governs Ψ is perfectly orderly and predictable. What isn't predictable is which possibility nature hands you when you ask.

One more point is worth stating plainly, because it will matter again and again. The wave function is not a physical wave rippling through some medium the way sound ripples through air. It is a mathematical object whose job is to encode probabilities. It behaves like a wave in many respects: it spreads, it interferes, it has wavelengths. But what it describes is not a disturbance in a substance. It describes what you are likely to find when you measure.
