---
title: "Bound states, scattering states, and the delta function"
number: 19
chapter: 2
source: "Griffiths §2.5.1 and the start of §2.5.2"
summary: "Two kinds of solutions, discrete and normalizable versus continuous and not, correspond to two kinds of motion: trapped and passing through. And a strange 'function' that is infinitely tall and infinitely thin gives us a laboratory for both."
---

By now we've met two very different kinds of solutions to the time-independent Schrödinger equation.

- For the infinite square well and the harmonic oscillator, the solutions are *normalizable* and labeled by a *discrete* index *n* = 1, 2, 3, .... Each one is a physically possible state, and a general solution is a *sum* over them.
- For the free particle, the solutions are *not* normalizable and are labeled by a *continuous* variable *k*. None of them is physically realizable on its own, and a general solution is an *integral* over them.

Griffiths asks what the physical meaning of this distinction is.

## Classically: trapped or passing through

In classical mechanics, a particle moving in a fixed potential landscape can do one of two things.

If the potential rises higher than the particle's total energy on *both* sides, the particle is stuck in a valley. It rocks back and forth between two **turning points**, where it runs out of kinetic energy and reverses, but it can never escape. That's a **bound state**.

If the particle's energy is higher than the potential on at least one side, it comes in from far away, speeds up or slows down as it crosses the landscape, and leaves again for far away. That's a **scattering state**.

Some potentials allow only bound states (like the harmonic oscillator). Some allow only scattering (a hill with no dips). Many allow both, depending on the particle's energy.

## In quantum mechanics: even cleaner

The two kinds of quantum solutions correspond exactly to these two kinds of motion. Discrete, normalizable solutions are bound states. Continuous, non-normalizable ones are scattering states.

In fact the distinction is *cleaner* in quantum mechanics, because of a phenomenon called **tunneling**: a quantum particle can leak through any *finite* barrier. So a hump partway along doesn't truly trap anything. All that matters is what the potential does far away:

- If the energy is less than the potential at *both* far ends: bound state.
- If the energy exceeds the potential at *either* far end: scattering state.

Most real potentials fall to zero far away, so the rule usually becomes simple: **negative energy means bound; positive energy means scattering.** The infinite well and the oscillator rise to infinity at large distances, so they have bound states only. The free particle has scattering states only. The next two systems Griffiths studies have both.

## The Dirac delta function

To study a potential with both kinds of states using minimal algebra, Griffiths introduces the **Dirac delta function**, δ(x). It is an infinitely tall, infinitely narrow spike at *x* = 0, whose total area is exactly 1. It's zero everywhere except at the origin, and infinite there.

Mathematicians object that this isn't really a function, since no genuine function is infinite at a point yet encloses a finite area. They call it a **generalized function** or **distribution**. You can think of it as the limit of a sequence of ordinary shapes, such as rectangles of area 1, each taller and narrower than the last. Whatever its formal status, it's enormously useful in physics. For instance, the charge density of an idealized point charge is a delta function.

Its key property is what happens under an integral sign. Multiply any ordinary function *f(x)* by δ(x − a), a spike at the point *a*, and integrate. Since the spike is zero everywhere except at *a*, only the value of *f* at that single point survives:

> ∫ f(x) δ(x − a) dx = f(a)

The delta function **picks out** the value of a function at one point. That's its whole purpose, and you'll see it used constantly in quantum mechanics.

## The delta-function well

Now put a delta function into the potential, upside down:

> V(x) = −α δ(x)

where α is a positive constant setting the strength. It is an infinitely deep, infinitely narrow pit at the origin, with flat, zero potential everywhere else. Like the infinite square well, it's an artificial potential. But it's, in Griffiths's words, "delightfully simple to work with," and it illustrates the general theory with a minimum of clutter.

Because the potential is zero far away, the rule above applies directly. Solutions with negative energy are bound states: the particle is trapped near the pit. Solutions with positive energy are scattering states: the particle comes in, encounters the pit, and goes on its way, or bounces back. The next two articles handle each case in turn.
