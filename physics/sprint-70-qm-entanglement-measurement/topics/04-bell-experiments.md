# Topic 4 — Bell Experiments, Loopholes, and What Violation Proves

In 1982, in a laboratory in Orsay, France, Alain Aspect and his collaborators sent pairs of photons in opposite directions toward two polarizers about 12 metres apart. Each photon either passed its polarizer or was deflected, giving a binary outcome like the ±1 of Topic 3. From millions of coincidences they computed the CHSH combination and found |S| ≈ 2.70, far above the local hidden-variable bound of 2 and close to the quantum prediction of 2√2 ≈ 2.828. Freedman and Clauser had reported the first violation a decade earlier. Yet physicists kept asking whether a mundane flaw — missed photons, settings known too early, a conspiracy between source and experimenters — could let a local model fake the result. Closing those **loopholes** culminated in 2015.

## What a Bell experiment must establish

A Bell test needs an entangled-pair source, two stations choosing between two settings and recording binary outcomes, and correlations E for the four setting pairs, combined into S. The difficulty is excluding every local explanation of the measured value. Each loophole is a way a local model could exploit an imperfection to produce |S| > 2 in recorded data while respecting |S| ≤ 2 in reality. A loophole-free test closes all major loopholes simultaneously.

The **detection loophole** arises when many pairs go undetected. If detectors miss most photons, the recorded coincidences are a small, possibly biased sample: a local model can arrange that pairs are detected preferentially when their pre-written answers happen to agree with the settings, inflating the apparent correlation. Assuming the detected pairs fairly represent all pairs is the **fair-sampling assumption**, and early photon experiments, with overall efficiencies of a few percent, relied on it heavily. Closing this loophole requires high total efficiency, counting source, transmission, and detector losses together. For a maximally entangled state tested with CHSH, the threshold efficiency is about 82.8 percent. Using a non-maximally entangled state and the Eberhard form of the inequality lowers the threshold toward 66.7 percent, at the price of a smaller violation; the 2015 photon experiments used exactly this trade.

The **locality loophole** arises if one station's setting could influence the other by a signal at or below light speed. With polarizer angles fixed for long runs, as in the earliest experiments, a local model can “know” both settings in advance. Aspect's third experiment switched settings while photons were in flight, though periodically rather than randomly. Weihs and collaborators in 1998 used fast random switching over 400 metres. Proper closure requires each setting choice and measurement to be **spacelike separated** from the distant measurement: distance divided by c must exceed the time available for any signal to cross.

The **freedom-of-choice loophole** (measurement independence) is subtler. CHSH assumes λ is distributed independently of the settings; a common cause in the past of source and setting devices could correlate them and let a local model fake a violation. Random setting choices made at the last moment, spacelike separated from emission, make this implausible. Later cosmic Bell tests set polarizers using photons from distant stars, then quasars billions of light-years away, pushing any common cause billions of years back. Pure logic can never exclude a conspiratorial universe (superdeterminism), but each test makes the required conspiracy more extreme.

Two further concerns: the **coincidence loophole** (sloppy pairing of events in time can bias the sample, so trials are defined by a clock or heralding signal fixed in advance) and the **memory loophole** (devices might adapt to previous trials, handled by statistics that assume no independent identical trials).

> **Misconception:** “Loophole-free” means assumption-free, and a violation proves that measuring one particle instantly affects the other. Neither is true. Loophole-free means the known experimental escape routes for local models are closed at once; assumptions such as measurement independence remain, pushed to implausibility rather than eliminated. And the violation excludes a class of explanations without demonstrating any usable influence between the stations.

## The 2015 loophole-free tests

In 2015 three groups closed the detection and locality loopholes simultaneously, with independent random settings. Hensen and collaborators in Delft entangled electron spins in nitrogen-vacancy centres in diamond, 1.3 kilometres apart, via heralded entanglement swapping. Every trial produced an outcome — no fair sampling — and the 4.3-microsecond light-travel time comfortably exceeded setting choice and readout. Over 245 trials, S = 2.42 ± 0.20, p-value at most 0.039: statistically modest, conceptually decisive.

The Vienna group of Giustina and collaborators and the NIST Boulder group of Shalm and collaborators used entangled photons with highly efficient superconducting detectors, overall efficiencies around 75 to 79 percent, non-maximally entangled states, and the Eberhard inequality to beat the lowered efficiency threshold. Their event rates were far higher, giving overwhelming statistical significance: the Vienna result corresponded to a p-value below 3.74 × 10⁻³¹, roughly an 11.5 standard-deviation effect. Three different physical systems, three different teams, one conclusion: the correlations are not explainable by local hidden variables, under the stated assumptions.

## What violation does and does not prove

A loophole-free violation proves a negative: no model simultaneously local, assigning outcomes via hidden variables independent of the settings, can reproduce the data. At least one assumption must go; it does not say which. Bohmian mechanics keeps definite positions and determinism but accepts a nonlocal guiding law. Interpretations denying pre-existing outcomes keep no-signalling locality but abandon realism. Superdeterministic and retrocausal models keep locality by abandoning measurement independence or the usual direction of causation. Violation alone does not choose among these, prove many-worlds or Copenhagen, or implicate consciousness.

Crucially, it does not permit **signalling**. For the singlet, Alice's marginal probability of +1 is exactly 1/2 whatever Bob chooses, and vice versa:

$$ P(A = +1 | a, b) = P(A = +1 | a, b′) = 1/2 $$ Bob's choice changes correlations between the records, visible only when they are later compared through an ordinary classical channel. Neither party can encode a message in their setting: the other's local statistics do not change. Quantum correlations are stronger than any local model allows, yet weaker than a telephone.

This yields **device independence**. If two black-box devices violate CHSH, assuming only that they cannot signal to each other during the test and settings are chosen independently, their outputs are certified to contain genuine randomness not predetermined by any local mechanism — without trusting their internals. Stronger violation means more certified randomness and stronger security for device-independent quantum key distribution.

## Worked examples

**Example 1 — Timing budget in Delft.** The stations were 1.3 kilometres apart, so light needs 1300 m divided by 3.00 × 10⁸ m/s, which is 4.33 × 10⁻⁶ s, about 4.3 microseconds, to cross between them. If setting choice plus readout takes 1.0 microsecond, it finishes about 3.3 microseconds before any light-speed signal from the other station could arrive. The measurement events are spacelike separated, and the locality loophole is closed with margin to spare.

**Example 2 — The detection-efficiency threshold.** For a maximally entangled state, closing the detection loophole in a CHSH test requires efficiency above 2/(1 + √2). Computing: 1 + √2 ≈ 2.414, and 2/2.414 ≈ 0.828, so about 82.8 percent of pairs must be registered overall. An experiment with 75 percent efficiency therefore cannot close the loophole with a maximally entangled state, which is why the 2015 photon tests used non-maximally entangled states, where the threshold falls toward 2/3 ≈ 66.7 percent and 75 percent suffices.

**Example 3 — No signalling in numbers.** Take the singlet with settings separated by θ = 45°, so E = −cos 45° ≈ −0.707. Then P(same) = (1 − 0.707)/2 ≈ 0.146 and P(different) ≈ 0.854, split symmetrically: P(+,+) = P(−,−) ≈ 0.073 and P(+,−) = P(−,+) ≈ 0.427. Alice's marginal is P(A = +) = 0.073 + 0.427 = 0.500. Now Bob switches to a setting with θ = 135°, so E = +0.707, P(same) ≈ 0.854, and P(+,+) = P(−,−) ≈ 0.427 while P(+,−) = P(−,+) ≈ 0.073. Alice's marginal is again 0.427 + 0.073 = 0.500. The joint distribution changed completely; Alice's local statistics did not change at all. That is no-signalling.

## Exercises

1. A Bell test switches settings and completes measurement in 2.0 microseconds. How far apart must the stations be, at minimum, for the measurements to be spacelike separated? Use c = 3.00 × 10⁸ m/s.
2. Each station in a photon test has overall efficiency 0.75. What fraction of emitted pairs yields a coincidence at both stations? Compare 0.75 with the maximally entangled threshold 0.828 and the Eberhard limit 0.667.
3. The Delft result was S = 2.42 ± 0.20. By how many standard deviations does it exceed the local bound 2? Why is the quoted p-value, 0.039, not exactly the Gaussian tail probability for that many standard deviations?
4. For the singlet at θ = 60°, compute the four joint probabilities P(+,+), P(−,−), P(+,−), P(−,+), and verify that Alice's marginal P(A = +) equals 1/2.
5. Aspect's stations were about 12 metres apart. Compute the light-travel time between them in nanoseconds, and explain why fixed polarizer settings left the locality loophole open despite this separation.
6. In the CHSH game, the winning probability is P(win) = 1/2 + S/8. Compute P(win) for S = 2, for S = 2.42, and for S = 2√2, and state what each value represents.

### Solutions

1. The distance must exceed c times the time: 3.00 × 10⁸ m/s × 2.0 × 10⁻⁶ s = 600 m. Stations more than about 600 metres apart are needed, with additional margin in practice.
2. Both stations must register the pair, so the coincidence fraction is 0.75 × 0.75 = 0.5625, about 56 percent. The efficiency 0.75 is below the maximally entangled threshold 0.828, so that strategy fails, but above the Eberhard limit 0.667, so a non-maximally entangled state can close the loophole.
3. The excess is 2.42 − 2 = 0.42, which is 0.42/0.20 = 2.1 standard deviations. The p-value 0.039 comes from a rigorous analysis that does not assume Gaussian statistics or independent identical trials, guarding against the memory loophole, so it need not match a Gaussian tail.
4. E = −cos 60° = −0.5, so P(same) = 0.25 and P(different) = 0.75. By symmetry P(+,+) = P(−,−) = 0.125 and P(+,−) = P(−,+) = 0.375. Alice's marginal is P(A = +) = 0.125 + 0.375 = 0.500, as required.
5. The light-travel time is 12 m divided by 3.00 × 10⁸ m/s, which is 4.0 × 10⁻⁸ s, or 40 nanoseconds. With fixed settings, the setting information existed long before each pair was emitted, so a local model could incorporate both settings in advance; separation alone does not help unless the settings are chosen randomly within the light-travel window.
6. For S = 2, P(win) = 0.5 + 0.25 = 0.75, the best any local strategy achieves. For S = 2.42, P(win) = 0.5 + 0.3025 ≈ 0.803, the Delft performance. For S = 2√2 ≈ 2.828, P(win) = 0.5 + 0.354 ≈ 0.854, the quantum maximum. Higher winning probability certifies more device-independent randomness.

## Essay prompts

1. “Loophole-free” experiments still assume measurement independence. Discuss whether superdeterminism is a serious physical possibility or an unfalsifiable escape hatch, using the cosmic Bell tests as evidence about what experiments can and cannot settle.
2. A Bell violation rules out local realism but permits no signalling, and device-independent cryptography turns that fact into certified randomness from untrusted hardware. Explain how a negative result — the impossibility of a class of explanations — can yield a positive engineering guarantee.
