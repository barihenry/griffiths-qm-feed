---
title: "When the possibilities are continuous"
number: 5
chapter: 1
source: "Griffiths §1.3.2, Example 1.2"
summary: "Positions don't come in whole numbers, so quantum mechanics needs probability densities. A rock falling off a cliff shows how they work, and why a density can be infinite while a probability can't."
---

The ages in the previous article were whole numbers, a **discrete** variable that takes only certain separate values. Position isn't like that. A particle can be anywhere along a line, so we need to handle **continuous** variables, and that takes one new idea.

## Why "the probability of x" stops making sense

Pick a random person off the street. What's the probability that their age is *exactly* 16 years, 4 hours, 27 minutes, and 3.333... seconds? Zero. With infinitely many possible values, the chance of hitting any one of them exactly is nil. The only sensible question is the probability that their age falls in some *range*, say between 16 and 17.

If the range is short enough, that probability is proportional to its length. The chance that someone's age is between 16 and 16-plus-two-days is about twice the chance it's between 16 and 16-plus-one-day. (Unless, Griffiths notes, there was a freak baby boom on exactly one day sixteen years ago. Then you just use shorter intervals until the rule holds again. Technically, we're talking about *infinitesimally* short intervals.)

So for a tiny interval of width *dx* starting at *x*:

> probability of landing between x and x + dx = ρ(x) dx

The proportionality factor ρ(x) (the Greek letter rho) is called the **probability density**. People often loosely call it "the probability of getting *x*," but that's sloppy. It is a probability *per unit length*. To get an actual probability for a finite range from *a* to *b*, you add up ρ over that range, which means taking the area under its graph between *a* and *b*.

All the rules from the discrete case carry over, with sums replaced by areas (integrals):

- The total area under ρ over all possible values is 1. The outcome has to be *something*.
- The average ⟨x⟩ is found by weighting each *x* by its density and adding everything up.
- The average of any function of *x* works the same way.
- The variance is still the average of the square minus the square of the average.

## A rock off a cliff

Griffiths makes this concrete with a nice example. Someone drops a rock off a cliff of height *h*. As it falls, you snap a million photographs at random moments. On each photo you measure how far the rock has fallen. What's the average of all those distances?

You might guess *h*/2, halfway down. But the rock starts at rest and speeds up as it falls, so it spends more time near the top than near the bottom. More photos will catch it high up, and the average should come out less than *h*/2.

To work it out: ignoring air resistance, the distance fallen grows with the square of the time. Each photo is equally likely to be taken at any moment during the fall. Converting "equally likely in time" into "how likely at each distance" gives the probability density

> ρ(x) = 1 / (2√(hx)), for x between 0 and h,

and zero outside that range. You can check that the total area under this curve is exactly 1, as it must be. The average distance comes out to **h/3**, comfortably less than *h*/2, just as the intuition suggested.

## A density can be infinite

Look at that formula at *x* = 0. The density blows up to infinity at the top of the cliff. That reflects something physical: the rock is momentarily at rest at the very start, so it lingers there. Is an infinite value a problem?

No, and this is worth understanding. A probability *density* can be infinite at a point, but probability *itself*, the area under the curve, must always be finite, and in fact no greater than 1. The spike at the top is infinitely tall but infinitely narrow, and the area it encloses is perfectly finite. The density tells you how concentrated the probability is. Only areas are actual probabilities.

This is exactly the role |Ψ|² plays in quantum mechanics. It is a probability density for the particle's position. The probability of finding the particle in any range is the area under |Ψ|² over that range, and the expectation value ⟨x⟩ is the density-weighted average of position. Everything in this article transfers to the wave function directly.

A brief aside Griffiths adds for statisticians: the average of a million photographs is a *sample* average, which only approximates the "true" average over the continuum of possible moments. With a large sample the two are close, and here it's the true average we care about. That distinction comes back when we talk about what an expectation value means for a real experiment.
