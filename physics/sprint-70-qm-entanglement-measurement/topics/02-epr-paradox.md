# Topic 2 — The EPR Paradox

In 1935 Einstein, Podolsky, and Rosen published a four-page paper with a modest title, "Can Quantum-Mechanical Description of Physical Reality Be Considered Complete?", and an immodest aim: to show that the answer is no. Their argument used no new mathematics and no disputed prediction. It took quantum mechanics at its word, applied two assumptions they regarded as beyond reasonable doubt, and derived that the theory must be missing something.

## The criterion of reality and completeness

EPR begin by defining their terms. A theory is **complete** if every element of physical reality has a counterpart in the theory. They then give a sufficient condition for identifying such an element, the **criterion of reality**: if, without in any way disturbing a system, we can predict with certainty (probability equal to 1) the value of a physical quantity, then there exists an element of physical reality corresponding to that quantity.



The second assumption is **locality**, in the form EPR use it: a measurement performed on one system cannot disturb a second system that is spatially separated from the first — in modern language, no influence travels faster than light, so an event here cannot instantaneously change the real state of affairs over there. 

The criterion is only sufficient, not necessary, and "without disturbing" does the heavy lifting: the interesting case is predicting a distant system's property by measuring elsewhere.

## The original argument: position and momentum

EPR's original example used a pair of particles with perfectly correlated positions and momenta. 

Take two particles prepared so x2 − x1 and p1 + p2 each have definite values (allowed, since these two quantities commute). Now the argument runs. Measure the position x1 of particle 1. From the known difference, you can predict x2 with certainty, without touching particle 2. By the criterion of reality, the position of particle 2 is an element of reality.  Since the choice made at particle 1 cannot, by locality, disturb particle 2, both conclusions must hold for particle 2 as it actually is: it possesses simultaneously a definite position and a definite momentum.

Alternatively, measuring p1 lets you predict p2 with certainty, so momentum is also an element of reality. But quantum mechanics contains no state in which a particle has both. The uncertainty relation σx σp ≥ h/(4π) forbids it, and the wavefunction assigns no counterpart to the pair of values. Therefore, EPR conclude, the wavefunction description is incomplete: there are elements of reality — the actual position and momentum of particle 2 — that the theory does not represent. 

## Bohm's version: the spin singlet

Bohm recast the argument in 1951 using spin, making it testable. A source emits pairs of spin-1/2 particles in the singlet state (|↑↓⟩ − |↓↑⟩)/√2, travelling to two distant detectors, A and B. Each detector can be oriented along an axis of the experimenter's choosing and records up or down along that axis.

Suppose both detectors are set along z. The outcomes are always opposite. So if A measures up along z, B's z-result can be predicted with certainty — down — without disturbing B. By EPR's criterion, B's spin component along z is an element of reality: B really has a definite z-spin, whether or not anyone measures it. But A could instead have chosen the x-axis. Then A's result would predict B's x-spin with certainty, making B's x-spin an element of reality. By locality, A's choice cannot change what is real at B. So B must simultaneously possess definite spin components along z, along x, and by the same reasoning along every axis.

Quantum mechanics denies this: a spin-1/2 particle has no state with definite components along two different axes, since the corresponding operators do not commute. The singlet state itself assigns B no definite component along any axis — its reduced state is maximally mixed, 50/50 everywhere. So either the quantum description is incomplete, with hidden variables carrying the definite values for all axes, or one of EPR's assumptions fails. 

EPR chose incompleteness; Bohr objected that combining predictions from mutually exclusive arrangements into one picture of reality is exactly what quantum mechanics forbids. The dispute stayed verbal until Bell found a numerical test.

## What hidden variables would have to do

A local hidden-variable theory, in the form EPR's reasoning suggests, works as follows. Each pair leaves the source carrying some additional information, collectively called λ (the hidden variables), distributed over pairs according to some probability distribution. The outcome at A is determined by λ and A's axis setting; the outcome at B is determined by λ and B's axis setting. Locality means A's outcome does not depend on B's setting or outcome, and vice versa.

For the singlet correlations, such a theory must reproduce three facts: each side alone gives 50/50 for every axis; equal axes give perfect anti-correlation; and axes at angle θ give agreement probability (1 − cos θ)/2. The first two are easy. Imagine each pair carries a random direction, with A instructed to report the sign of its projection onto A's axis and B instructed to report the opposite sign relative to B's axis. Equal axes then always disagree, and each side is 50/50. But the angular dependence comes out wrong: this natural model gives agreement probability θ/π, a straight line in θ, instead of the quantum cosine curve. At θ = 60°, the model predicts agreement 1/3 ≈ 0.333, while quantum mechanics predicts 0.25.



EPR's argument is conditional: locality plus the reality criterion imply incompleteness, with the missing description called a **hidden-variable theory**. If local hidden variables are ruled out, a premise must be abandoned — different interpretations abandon different ones.

> **Misconception:** The EPR paradox is often described as Einstein claiming quantum mechanics makes wrong predictions, or as a puzzle about faster-than-light messaging. Both readings are wrong. EPR accepted every quantum prediction; their claim was that the theory, while correct as far as it goes, is incomplete as a description of reality. And no version of the argument involves sending a signal: A's local results are 50/50 whatever B does, so nothing controllable passes between the detectors.

## Worked examples

**Example 1 — Certainty from correlation.** In a Bohm singlet experiment with both detectors along z, A records up. What is the probability that B, measured along z, records down, and what is B's unconditional probability of down before A's result is known? The singlet contains only |↑↓⟩ and |↓↑⟩, so conditional on A up, B down has probability 1 — this is the certainty EPR's criterion needs. Unconditionally, B is down in half the pairs, probability 1/2.

**Example 2 — A simple hidden-variable model.** Each pair carries a random unit vector; A reports the sign of its projection on A's axis, B reports minus the sign of its projection on B's axis, with axes at angle θ. The agreement probability is θ/π. At θ = 45° = π/4, the model gives agreement 0.25. Quantum mechanics gives (1 − cos 45°)/2 = (1 − 0.707)/2 ≈ 0.146. The model overestimates agreement by about 0.104.

**Example 3 — Uncertainty and the original argument.** Suppose particle 2 in EPR's original setup were assigned a state with σx = 1.0 × 10⁻⁹ m. The uncertainty relation σx σp ≥ h/(4π) then requires σp ≥ (6.626 × 10⁻³⁴)/(4π × 1.0 × 10⁻⁹) ≈ 5.3 × 10⁻²⁶ kg m/s. For an electron of mass 9.11 × 10⁻³¹ kg, that is a velocity spread σv = σp/m ≈ 5.8 × 10^4 m/s.

## Exercises

1. In a singlet experiment, A measures along z and gets down. State the probability that B measured along z gives up, and the probability that B measured along x gives up. Which of these certainties does EPR's criterion use, and for which axis?
2. A hidden-variable model predicts agreement probability θ/π; quantum mechanics predicts (1 − cos θ)/2. Compute both at θ = 30°, 90°, and 150°, and state where they agree.
3. Using the model of Exercise 2, how many pairs are needed so that the statistical uncertainty in the agreement fraction at θ = 60° is below 0.01? Use σ = √(p(1−p)/N) with the quantum value of p.
4. An electron state has σx = 0.10 nm. Compute the minimum σp and the corresponding minimum σv. Compare σv with the speed of light, 3.00 × 10^8 m/s.
5. Suppose a hidden-variable theory assigns B definite spin values for axes z and x, each ±1, with all four combinations equally likely, and A always reports the opposite of B's value for whichever axis A chooses. Compute the agreement probability when A chooses z and B chooses x, and compare with the quantum prediction for θ = 90°.
6. EPR's criterion requires prediction with probability exactly 1. In a real singlet source, imperfect preparation gives anti-correlation of 98 percent along equal axes instead of 100 percent. Does EPR's argument apply unchanged? What changes, and how did Bell's approach handle this?

### Solutions

1. B along z gives up with probability 1, since outcomes along equal axes are always opposite. B along x gives up with probability 1/2, since A's z-result carries no information about B's x-component. EPR's criterion uses the first certainty to declare B's z-spin an element of reality; had A chosen x instead, the same reasoning would declare B's x-spin real.
2. θ = 30°: model 30/180 ≈ 0.167; quantum (1 − 0.866)/2 ≈ 0.067. θ = 90°: model 0.5; quantum (1 − 0)/2 = 0.5. θ = 150°: model 150/180 ≈ 0.833; quantum (1 + 0.866)/2 ≈ 0.933.
3. At θ = 60°, p = 0.25. Requiring √(0.25 × 0.75/N) < 0.01 gives N > 0.1875/0.0001 = 1875 pairs.
4. σp ≥ h/(4πσx) = (6.626 × 10⁻³⁴)/(4π × 1.0 × 10⁻¹⁰) ≈ 5.3 × 10⁻²⁵ kg m/s. Then σv = σp/m ≈ (5.3 × 10⁻²⁵)/(9.11 × 10⁻³¹) ≈ 5.8 × 10^5 m/s, about 0.2 percent of the speed of light.
5. A reports minus B's z-value; B reports its x-value. Since the z and x values are independent and equally likely to match or differ, agreement occurs with probability 1/2. Quantum mechanics at θ = 90° also gives agreement probability (1 − cos 90°)/2 = 1/2.
6. Not unchanged: with 98 percent anti-correlation, prediction is no longer certain, so the criterion of reality does not strictly apply, and a defender could attribute the imperfection to noise in the hidden variables. Bell's inequality was designed for exactly this situation: it is a quantitative bound that local hidden-variable theories must obey even with imperfect correlations, and quantum mechanics violates it by a margin large enough to survive realistic experimental imperfections.

## Essay prompts

1. Reconstruct EPR's argument as a chain of premises and a conclusion, for both the original position–momentum version and Bohm's spin version. Identify exactly which premise each major interpretation of quantum mechanics rejects, and what each rejection costs.
2. "EPR showed quantum mechanics is incomplete, and Bell showed EPR were wrong." Assess this summary. What did EPR actually prove, what did Bell add, and what exactly do experiments rule out?
