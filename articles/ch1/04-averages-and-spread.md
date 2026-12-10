---
title: "A crash course in averages and spread"
number: 4
chapter: 1
source: "Griffiths §1.3.1"
summary: "Because quantum mechanics only gives probabilities, its vocabulary is the vocabulary of statistics. A room full of people shows what 'expectation value' and 'standard deviation' really mean."
---

Since quantum mechanics deals in probabilities, we need some basic vocabulary from probability theory. Griffiths introduces it with a simple, concrete example, and it's worth following closely, because every term here comes back in the physics.

Imagine a room with fourteen people in it. Their ages are:

- one person aged 14
- one aged 15
- three aged 16
- two aged 22
- two aged 24
- five aged 25

Write *N(j)* for the number of people of age *j*. So *N(16)* is 3, *N(25)* is 5, and *N(17)* is zero. The total number of people, *N*, is 14.

## Five questions

**If you pick someone at random, what's the probability they're 15?** One in 14: there are 14 equally likely choices and only one is 15. In general, the probability of age *j* is *P(j) = N(j)/N*. Two facts follow. The probability of getting *either* of two ages is the sum of their probabilities. And the probabilities of *all* ages add up to exactly 1, because the person you pick has to have *some* age.

**What's the most probable age?** 25, since five people share it.

**What's the median age?** 23. Seven people are younger than 23 and seven are older. The median is the value with equal chances of landing above or below it.

**What's the average (or mean) age?** Add up everyone's age and divide by 14: 294 ÷ 14 = 21. Equivalently, multiply each age by its probability and add the results. We write the average of *j* with angle brackets, ⟨j⟩.

Notice that nobody in the room is 21, and nobody is 23. The average and the median don't have to be values anyone actually has.

In quantum mechanics, the average is usually what you care about, and it goes by a special name: the **expectation value**. Griffiths warns that the name is misleading. It suggests the result you'd "expect" from a single measurement, but that would be the *most probable* value, which is a different thing. The expectation value is just the average over many trials. We're stuck with the name anyway.

**What's the average of the *squares* of the ages?** Square each age, weight it by its probability, and add. In general you can find the average of any function of *j* this way: apply the function to each value, weight by probability, sum.

One warning that matters later: the average of the squares is *not* the square of the average. If a room holds just two babies aged 1 and 3, the average of the squares is (1 + 9)/2 = 5, but the square of the average is 2² = 4.

## Measuring spread

Now imagine two different rooms whose age distributions have the same median, the same average, the same most probable value, and the same number of people. In one, almost everyone is close to the average, like a big-city classroom of students the same age. In the other, ages are scattered widely, like a rural one-room schoolhouse. These distributions are obviously different, and we need a number that captures how spread out they are.

The first idea is to measure how far each person is from the average and then average those distances. But that gives exactly zero every time: the people above the average and those below it cancel out perfectly. You could average the *absolute* distances instead, but absolute values are awkward to work with mathematically. The standard fix is to *square* each distance first, which makes them all positive, and then average.

The result is called the **variance**, written σ² (sigma squared). Its square root, σ, is the **standard deviation**. Griffiths describes it as "the square root of the average of the square of the deviation from the average—gulp!" It is the standard measure of how spread out a distribution is around its average.

There's a handy shortcut. With a little algebra, the variance turns out to equal the average of the squares minus the square of the average:

> σ² = ⟨j²⟩ − ⟨j⟩²

This is usually the fastest way to compute it. It also explains the earlier warning. Since a variance can never be negative, the average of the squares is always at least as big as the square of the average. The two are equal only when the spread is zero, meaning every single member of the group has exactly the same value.

That last fact will matter. In quantum mechanics, a standard deviation of zero for some quantity means every measurement of that quantity gives the same answer. In other words, the quantity has a definite value. Much of the drama of the subject comes down to which quantities can have zero spread at the same time, and which can't.
