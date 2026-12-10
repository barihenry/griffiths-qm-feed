---
title: "The uncertainty principle, first pass"
number: 8
chapter: 1
source: "Griffiths §1.6"
summary: "Shake a rope and you learn that no wave can have both a sharp location and a sharp wavelength. Combine that with de Broglie's formula and you get Heisenberg's uncertainty principle, along with a clear sense of what it does and doesn't claim."
---

Imagine holding one end of a very long rope and shaking it up and down in a steady rhythm. A wave runs down the rope. If someone asked you, "Where precisely is that wave?" you'd think the question was a bit odd. The wave isn't precisely anywhere; it is spread out over maybe fifty feet. But if they asked, "What's its wavelength?" you could give a reasonable answer: about six feet, say.

Now give the rope a single sudden jerk instead. A narrow bump travels down the line. This time "Where is the wave?" is a perfectly sensible question; it's right *there*. But "What's its wavelength?" seems silly. The bump isn't repeating, so how could you assign it a wavelength?

You can make in-between cases: a wave that is *fairly* well located and has a *fairly* well-defined wavelength. But there's an unavoidable trade-off. **The more precisely a wave's position is defined, the less precisely its wavelength is defined, and vice versa.** A branch of mathematics called Fourier analysis makes this rigorous, but the rope tells the whole story qualitatively.

Griffiths offers a lovely musical footnote. A piccolo player has to be right on pitch, but a double-bass player can practically wear garden gloves. A very short note on a piccolo still contains many full vibrations, so its frequency, its pitch, is well defined. The same short note on a bass, in a much lower register, contains only a few vibrations. All you hear is a general sort of "oomph" with no clear pitch. That's the same trade-off, in time rather than space: short duration, fuzzy frequency.

## From waves to particles

This applies to *any* wave, so it applies to the quantum wave function. And here's the connection that turns it into physics. The wavelength of a particle's wave function is tied to the particle's *momentum* by the **de Broglie formula**:

> p = h/λ = 2πħ/λ

where λ (lambda) is the wavelength. Short wavelength means large momentum; long wavelength means small momentum. So a spread in wavelength *is* a spread in momentum.

Put the two facts together. A wave function sharply concentrated at one place must contain a wide range of wavelengths, and therefore a wide range of momenta. A wave function with a sharply defined wavelength, and therefore momentum, must be spread out in space. Quantitatively:

> σₓ σₚ ≥ ħ/2

Here σₓ is the standard deviation of position, σₚ is the standard deviation of momentum, and their product can never be smaller than ħ/2. This is Heisenberg's famous **uncertainty principle**. Griffiths proves it properly in Chapter 3; he states it here so readers can test it on examples along the way.

## What it actually means

It's important to be precise about what the uncertainty principle says, because it is very often misdescribed.

It does *not* say that measurements are fuzzy. A position measurement gives a precise number. So does a momentum measurement. The "spread" refers to something else: **measurements made on identically prepared systems don't all give the same result.** Go back to the row of bottles from the previous article. If every bottle holds a particle in the same state and every student measures position, the results scatter with some standard deviation σₓ. If, in another identical row, everyone measures momentum instead, those results scatter with some σₚ. The uncertainty principle says the product of those two spreads can't fall below ħ/2.

So you face a real choice when preparing a state. You can make Ψ a narrow spike, so that position measurements all land close together. The price is that momentum measurements on that state will be widely scattered. Or you can make Ψ a long, regular wave with a definite wavelength, so momentum measurements agree closely. Then position measurements will be all over the place.

And, Griffiths adds, "if you're in a really bad mood" you can make a state where *neither* position nor momentum is well defined. Just make Ψ a long, wiggly line full of bumps and potholes with no regular structure. The uncertainty principle is an *inequality*. It puts a floor under the product of the two spreads, but no ceiling. There's no limit on how uncertain things can be, only on how *certain* they can be together.
