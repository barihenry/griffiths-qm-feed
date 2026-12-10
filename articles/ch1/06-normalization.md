---
title: "The particle has to be somewhere"
number: 6
chapter: 1
source: "Griffiths §1.4"
summary: "The total probability of finding a particle somewhere must be exactly one, and it must stay one forever. The Schrödinger equation turns out to guarantee this, and without that guarantee the theory would collapse."
---

Now back to physics. Born's statistical interpretation says that |Ψ(x, t)|² is the probability density for finding the particle at position *x* at time *t*. One consequence follows immediately: if you add up |Ψ|² over *all* positions, you must get exactly 1. The particle has to be *somewhere*.

> ∫ |Ψ(x, t)|² dx = 1 (over all x)

Without this, the statistical interpretation would be nonsense. But Griffiths points out that this requirement ought to make you a little nervous. The wave function is supposed to be determined by the Schrödinger equation. We can't just go slapping extra conditions on it without checking that the two are compatible.

## Fixing the scale

The first worry has an easy answer. Look at the Schrödinger equation and you'll see that if Ψ is a solution, then so is any constant multiple of Ψ: twice it, a tenth of it, *i* times it. Every term in the equation contains Ψ exactly once, so a constant factor passes straight through.

That means a solution comes with a free overall scale, and we can choose that scale so the total probability comes out to exactly 1. This is called **normalizing** the wave function.

Some solutions can't be normalized. If the total area under |Ψ|² is *infinite*, no constant factor will bring it down to 1. The same goes for the trivial solution Ψ = 0, whose total is zero no matter what you multiply it by. These **non-normalizable** solutions can't represent real particles, and we throw them out. Physically meaningful states correspond to **square-integrable** solutions, the ones where the area under |Ψ|² is finite. In practice that means the wave function must fade to zero far away, and fairly quickly.

One small note: normalization fixes only the *size* of the constant, not its complex "phase." Multiplying a normalized wave function by a pure phase factor leaves |Ψ|² unchanged. As we'll see, that phase has no physical meaning anyway.

## Does it stay normalized?

The second worry is subtler and more serious. Suppose you normalize the wave function at time zero. The wave function then evolves according to the Schrödinger equation. How do you know the total probability is *still* 1 a minute later?

You can't keep renormalizing it. If the scaling factor changed with time, the result would no longer be a solution of the Schrödinger equation. So if the equation let total probability drift up or down over time, quantum mechanics would contradict itself. The statistical interpretation would say "total probability must be 1" while the equation of motion said "total probability is now 0.93."

Fortunately the Schrödinger equation has a remarkable built-in property: **it automatically preserves normalization**. Griffiths calls this crucial. Without it, he says, the Schrödinger equation would be incompatible with the statistical interpretation, "and the whole theory would crumble."

## Sketch of the proof

The proof is short. You ask how fast the total probability changes in time. Using the Schrödinger equation (and its complex conjugate) you can rewrite the rate of change of |Ψ|² at each point as the *slope* of a certain other quantity built from Ψ and its derivative.

When you add up a slope over the whole line, everything cancels except the values at the two far ends, at plus and minus infinity. And at the far ends, the wave function is zero, because otherwise it couldn't be normalized in the first place. So the total rate of change is zero. If the total probability is 1 at the start, it stays 1 forever.

Physically, the quantity whose slope appears here can be read as a *flow* of probability from place to place. Probability can slosh around, draining from one region and piling up in another, but it can't appear from nowhere or vanish into nothing. It is conserved, the way water is conserved as it flows through pipes.

This is a typical move in Griffiths, and in physics generally. A requirement that seemed to be imposed from outside, "the probabilities must add to one," turns out to be guaranteed by the dynamics themselves. The two halves of the theory, the equation of motion and the interpretation, fit together the way they must.
