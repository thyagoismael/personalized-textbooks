# Topic 4 — Muons: Time Dilation in the Atmosphere

Nature runs the time-dilation experiment continuously, overhead, for free. Cosmic rays striking the upper atmosphere produce **muons**, unstable particles with a mean lifetime at rest of τ₀ = 2.197 μs — about two millionths of a second. Even travelling essentially at light speed, a muon should cover only cτ₀ ≈ 660 m in one mean lifetime. Muons are typically created 10 to 15 km above the ground. By Newtonian reasoning essentially none should survive to sea level; the survival probability over 10 km would be exp(−10,000/660) ≈ exp(−15) ≈ 3 × 10⁻⁷. Yet muons are the dominant charged particles at sea level, arriving at roughly one per square centimetre per minute, easily detected with a tabletop apparatus. The resolution is time dilation, and the numbers work quantitatively, in both frames.

## The decay law

Radioactive and particle decay is exponential: a population of N₀ muons at rest decays as N(t) = N₀ exp(−t/τ₀), where τ₀ is the mean lifetime. After one mean lifetime, a fraction 1/e ≈ 37 percent remains; after two, 13.5 percent; the half-life is τ₀ ln 2 ≈ 1.52 μs. The exponential is statistical — each muon decays randomly, with constant probability per unit **proper time**. That last phrase is the whole story: decay is a clock carried by the muon, ticking in the muon's rest frame. A muon moving at speed v through the laboratory has its internal clock dilated as measured in the laboratory, so its mean lifetime in the laboratory is γτ₀, and its mean decay length — the average distance travelled before decaying — is:

$$ λ = γβcτ₀ $$

At β = 0.995, γ ≈ 10.0, the mean decay length is about 10 × 660 m ≈ 6.6 km, comparable to the height of the atmosphere where muons are born. Survival to the ground becomes plausible instead of absurd.

## The calculation in Earth's frame

Take muons created at 10 km altitude moving downward at 0.995c. The flight time in Earth's frame is 10,000 m/(0.995 × 3.00 × 10⁸ m/s) ≈ 33.5 μs. Without relativity, that is 33.5/2.197 ≈ 15.3 mean lifetimes, and the surviving fraction is exp(−15.3) ≈ 2.3 × 10⁻⁷ — for practical purposes, zero. With time dilation, the muon's mean lifetime in Earth's frame is γτ₀ ≈ 10.0 × 2.197 μs ≈ 22.0 μs, so the flight lasts 33.5/22.0 ≈ 1.52 dilated lifetimes, and the surviving fraction is exp(−1.52) ≈ 0.22. About one muon in five reaches the ground. That matches observation: sea-level muon flux is a substantial fraction of the flux at altitude, not a millionth of it.

Real muons have a spread of energies and production heights, and they lose energy ionizing the air, so the textbook calculation is an idealization. But the effect is so large — seven orders of magnitude in survival — that no detail can rescue the Newtonian prediction or spoil the relativistic one. This was established experimentally in the 1940s (Rossi and Hall measured muon flux at two altitudes and confirmed the dilated lifetime) and in the famous 1963 Frisch–Smith experiment, which selected muons of known speed at a mountaintop and counted how many survived to sea level, agreeing with time dilation and disagreeing catastrophically with no dilation.

## The same calculation in the muon's frame

Now ride with the muon. In its rest frame its lifetime is the ordinary τ₀ = 2.197 μs; nothing about the muon is dilated. Instead, the atmosphere rushes upward at 0.995c, and its thickness is length-contracted: 10 km/γ ≈ 10 km/10.0 = 1.0 km. The ground arrives after 1,000 m/(0.995c) ≈ 3.35 μs of muon proper time, which is 3.35/2.197 ≈ 1.52 mean lifetimes. Surviving fraction exp(−1.52) ≈ 0.22 — identical to the Earth-frame result, as it must be: the number of muons hitting a detector is a count of events, agreed by all frames.

This double accounting is the cleanest illustration in physics of how time dilation and length contraction are two descriptions of one reality. Earth says: the muon's clock runs slow, so it lives long enough to cross 10 km. The muon says: my clock is normal, but the atmosphere is only 1 km thick. Both predict the same detector counts. Any theory that kept one effect and dropped the other would fail in one of the frames.

## Muons in the laboratory

The same physics is measured under controlled conditions. In storage rings, muons circulate at γ ≈ 29.3 (the CERN muon g−2 experiment), and their observed lifetime is 29.3 × 2.197 μs ≈ 64.4 μs, matching the dilated prediction to high precision — and this despite the muons undergoing enormous centripetal acceleration, of order 10¹⁸ times Earth's gravity. That last fact matters for Topic 6: acceleration itself does not disturb the clock rate; only instantaneous speed does (the clock hypothesis). Pions, kaons, and other unstable particles show the same γ scaling of lifetime with energy, across many orders of magnitude in γ; at large accelerators, particles with lifetimes of picoseconds travel metres to kilometres before decaying, and detector design depends on the dilated decay length λ = γβcτ₀ as a routine engineering formula.

There is a practical corollary: the muons reaching the ground are the fast ones. Slow muons decay high in the atmosphere; the sea-level flux is filtered by relativity to select high γ. When you detect a cosmic muon — and a simple scintillator or even a cloud chamber will show them — you are detecting a particle that, by its own clock, left the upper atmosphere about 3 microseconds ago, yet crossed 10 km of yours. Both statements are true; they are the same statement in two frames.

Two refinements keep the idealized calculation honest. First, muons lose energy as they ionize air molecules — roughly 2 GeV crossing the whole atmosphere vertically — so a muon arriving at sea level with γ ≈ 20 started faster, with γ perhaps 40, and its γ changed during flight. The proper-time integral of Topic 6 handles this: survival depends on ∫ (1/γ(t)) dt along the path, not on any single γ. Second, production is spread over a range of altitudes, not a single shell at 10 km. Neither refinement changes the conclusion, because the relativistic survival fraction is of order tens of percent under any reasonable assumptions, while the Newtonian figure is of order 10⁻⁷. Experiments that select muons in a narrow momentum band at two altitudes remove even these uncertainties and confirm the dilated lifetime directly, which is what Frisch and Smith did.

> **Misconception:** The muon "lives longer" because something about its motion stabilizes it, or because it experiences time "more slowly" in an absolute sense. In the muon's frame its lifetime is completely normal; it is the atmosphere that is contracted. "Lives longer" is a frame-relative statement comparing the muon's clock against Earth's synchronized clocks, exactly as in Topic 3. A second error is to compute survival with the half-life in the exponential, or to treat the mean lifetime as a fixed lifespan after which all muons decay. Decay is exponential and statistical: exp(−1.52) ≈ 0.22 survive the flight, not zero and not all.

## Worked examples

**Example 1 — Survival from 15 km.** Muons created at 15 km altitude move at 0.998c (γ ≈ 15.8). Earth frame: flight time 15,000/(0.998c) ≈ 50.1 μs; dilated lifetime 15.8 × 2.197 ≈ 34.7 μs; ratio 50.1/34.7 ≈ 1.44; survival exp(−1.44) ≈ 0.24. Muon frame: contracted altitude 15,000/15.8 ≈ 949 m; time for ground to arrive 949/(0.998c) ≈ 3.17 μs; ratio to τ₀: 3.17/2.197 ≈ 1.44; same survival. Without relativity the survival would be exp(−50.1/2.197) = exp(−22.8) ≈ 1.2 × 10⁻¹⁰.

**Example 2 — Required γ.** What γ must a muon have for its mean decay length to equal 10 km? λ = γβcτ₀ ≈ γ × 660 m (β ≈ 1), so γ ≈ 10,000/660 ≈ 15.2, corresponding to β = √(1 − 1/15.2²) ≈ 0.9978. Muons slower than this mostly decay before reaching the ground from 10 km; faster ones mostly survive. The observed sea-level muon energy spectrum indeed peaks at a few GeV, corresponding to γ of a few tens (the muon rest energy is 105.7 MeV, so γ = 15 means total energy about 1.6 GeV).

**Example 3 — Counting survivors.** A detector at altitude registers 10,000 muons per hour of speed 0.995c heading down from 10 km. From the text, survival fraction ≈ 0.22, so a sea-level detector of the same area should register roughly 2,200 per hour from this population (ignoring energy loss and geometry). The Newtonian prediction is 10,000 × 2.3 × 10⁻⁷ ≈ 0.002 per hour — one muon per three weeks. The discrepancy is not subtle, which is why this experiment convinced skeptics: it is a counting experiment with an answer differing by a factor of a million.

## Exercises

1. A muon moves at 0.99c (γ ≈ 7.09). Find its mean lifetime in the laboratory and its mean decay length.
2. Muons are created at 12 km altitude moving at 0.99c. Compute the survival fraction to the ground in Earth's frame, and verify it in the muon frame.
3. What fraction of muons at rest survive after 4.394 μs? After 6.59 μs? Express in terms of mean lifetimes first.
4. A pion has mean lifetime 26 ns at rest. Moving at γ = 100, what is its mean decay length? (β ≈ 1.)
5. A storage ring circulates muons at γ = 29.3. How long (laboratory time) until only 1 percent of an injected bunch remains?
6. Sea-level muons typically have γ around 20. Estimate the altitude from which a typical sea-level muon was created, assuming it survived about one dilated mean lifetime of flight.

### Solutions

1. Laboratory lifetime: 7.09 × 2.197 μs ≈ 15.6 μs. Decay length: 0.99c × 15.6 μs ≈ 4.6 km.
2. Earth frame: flight time 12,000/(0.99c) ≈ 40.4 μs; dilated lifetime 15.6 μs; ratio 2.59; survival exp(−2.59) ≈ 0.075. Muon frame: contracted altitude 12,000/7.09 ≈ 1,692 m; arrival time 1,692/(0.99c) ≈ 5.70 μs; ratio 5.70/2.197 = 2.59; survival 0.075. Agreement. (Newtonian survival: exp(−40.4/2.197) ≈ 1 × 10⁻⁸.)
3. 4.394 μs is two mean lifetimes: exp(−2) ≈ 0.135, about 13.5 percent. 6.59 μs is three: exp(−3) ≈ 0.050, about 5 percent.
4. Dilated lifetime 100 × 26 ns = 2.6 μs; decay length ≈ c × 2.6 μs ≈ 780 m. This is why pion beams for neutrino production use decay pipes hundreds of metres long.
5. Dilated lifetime 64.4 μs. For 1 percent survival, t = τ ln 100 = 64.4 × 4.605 ≈ 297 μs.
6. One dilated lifetime of flight covers λ = γcτ₀ ≈ 20 × 660 m ≈ 13.2 km, so a typical creation altitude of order 10–15 km, consistent with cosmic-ray interactions in the upper atmosphere.

## Essay prompts

1. Explain the muon survival calculation in both frames, and why the agreement of the two accounts shows that time dilation and length contraction cannot be separated.
2. Why is the muon experiment such strong evidence for relativity compared with, say, flying atomic clocks? Discuss the size of the effect, the counting nature of the measurement, and what a Newtonian defender would have to explain away.
