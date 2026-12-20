# Topic 5 — Decay Chains and Equilibrium

Few radioactive nuclei decay straight to stability. A heavy nucleus alpha-decays to a daughter that is itself unstable, which decays again, and so on through a chain of transformations until a stable nucleus is reached. Meanwhile production and decay compete at every step: each member of the chain is fed by its parent and drained by its own decay. The mathematics of chains explains why old uranium ore contains radium and radon in fixed proportions, why a hospital generator can supply a six-hour nuclide day after day, and why the radioactivity of a sample can grow, peak, and only then decline. Chains turn the single exponential of Topic 4 into a small dynamical system.

## The natural decay series

Three long chains survive in nature, headed by primordial nuclides whose half-lives are comparable to the age of the Earth. Uranium-238 (half-life 4.47 billion years) leads through 8 alpha and 6 beta decays to stable lead-206. Check the bookkeeping: 8 alpha decays reduce A by 32, from 238 to 206, and Z by 16; 6 beta-minus decays raise Z by 6; net Z change is −10, from 92 to 82, lead. Uranium-235 (half-life 704 million years) reaches lead-207 through 7 alpha and 4 beta decays. Thorium-232 (half-life 14 billion years) reaches lead-208 through 6 alpha and 4 beta decays. A fourth series, headed by neptunium-237, has effectively died out because its head's half-life, about 2 million years, is short compared with the Earth's age; it can now be produced only artificially.

Along the uranium-238 chain sit nuclides of great practical importance: radium-226 (half-life 1,600 years), radon-222 (3.82 days), and polonium-210 (138 days), among others. Because the chain head decays so slowly, the whole chain in undisturbed ore has had geological time to settle into a steady pattern, and every member's activity is essentially equal to the head's activity. That equality, secular equilibrium, is the key idea of this topic.

## Two-member chain mathematics

Consider parent P decaying to daughter D, which decays onward, with decay constants λP and λD. The populations obey

$$ dNP/dt = −λP NP $$

$$ dND/dt = λP NP − λD ND $$

The parent simply decays exponentially. The daughter is produced at rate λP NP and lost at rate λD ND. Solving gives the daughter population as a difference of two exponentials. Starting with pure parent, ND first grows as production outruns decay, peaks when production equals loss, then declines, eventually tracking the parent's slower or faster decay depending on the half-lives. The general solution for longer chains, the Bateman equations, extends this pattern: each population is a sum of exponentials, one per decay constant in the chain up to that point. The structure matters more than the algebra: chains have memory, and a daughter's activity at any moment reflects the whole history of feeding.

Branching complicates chains modestly: if a nuclide decays by two routes, each daughter is fed by the corresponding fraction of the parent's decay rate. Bismuth-214, for instance, beta-decays about 99.98 percent of the time and alpha-decays the rest, so its chain forks, then rejoins. Partial decay constants add: the total λ is the sum over routes, and each branching ratio is that route's λ divided by the total.

## Secular equilibrium

When the parent half-life is far longer than the daughter's, λP is much smaller than λD. After several daughter half-lives, the daughter population adjusts so that its decay rate equals its production rate:

$$ λD ND ≈ λP NP $$

That is, activities are equal, while numbers are in inverse proportion to decay constants, or directly in proportion to half-lives: ND/NP = T½,D / T½,P. In uranium ore at secular equilibrium, radium-226 and uranium-238 have equal activities, but there are only about 1,600 / (4.47 × 10⁹) ≈ 3.6 × 10⁻⁷ radium atoms per uranium atom. Radon-222 in equilibrium with radium-226 has equal activity with a number ratio of 3.82 days / 1,600 years ≈ 6.5 × 10⁻⁶. Tiny numbers of short-lived atoms sustain substantial activity because each atom decays promptly.

Secular equilibrium explains several observations at once. Old uranium ore is far more radioactive than pure uranium-238 would be, because the chain contributes a dozen-odd active members each matching the head's activity, many emitting penetrating gamma rays. Radon gas seeps continuously from soil and rock because radium in the ground constantly regenerates it; sealing a space lets radon accumulate toward equilibrium with its source. Chemically separating one member breaks equilibrium: purified radium grows radon back within weeks, and purified uranium is initially quiet, then slowly regains its daughters over geological time — radium takes millennia to return fully, since its own half-life sets the regrowth timescale for the lower chain.

## Transient equilibrium and generators

When parent and daughter half-lives are comparable, with the parent longer-lived, the daughter activity eventually exceeds the parent's by the factor λD/(λD − λP) and then both decay together with the parent's half-life. This is transient equilibrium. The medical generator exploits it: molybdenum-99 (half-life about 66 hours) decays, about 88 percent of the time, to technetium-99m (half-life 6.0 hours). The activity ratio at transient equilibrium is about 0.88 × λD/(λD − λP) ≈ 0.96, so the technetium activity nearly matches the molybdenum activity. Chemists periodically wash the technetium off the generator column; it regrows, reaching a useful maximum about a day later, while the molybdenum parent decays over roughly two weeks of generator life. The same mathematics, with different numbers, governs strontium-90/yttrium-90 and radium-226/radon-222 sources.

If instead the daughter is longer-lived than the parent, no equilibrium forms: the parent vanishes quickly, leaving the daughter to decay at its own slow rate, a common pattern when a short-lived nuclide decays into a long-lived one that then dominates long-term waste concerns.

## Chains, age, and heat

Decay chains are clocks and furnaces. The accumulation of stable lead at a chain's end, relative to remaining uranium, dates rocks billions of years old — uranium-lead dating, the most reliable method for the oldest materials, cross-checked by the two independent uranium chains. Inside the Earth, the uranium and thorium chains, plus potassium-40, generate radiogenic heat, of order tens of terawatts in total, a major part of the planet's internal heat budget driving geology. In a sealed sample, chain ingrowth also means radioactivity is not a fixed property of a material but a state with a history: when it was purified, what was removed, and how long ago, all matter for predicting its present activity and spectrum.

> **Misconception:** In secular equilibrium the numbers of parent and daughter atoms are equal. The activities are equal; the atom numbers differ by the ratio of half-lives, often by factors of millions. A related error is that a chain's total activity is just the head's activity. At equilibrium each member contributes roughly that activity, so a chain of a dozen members is roughly a dozen times as active as its head alone, with a much richer radiation spectrum.

## Worked examples

**Example 1 — Radon ingrowth.** A sealed container holds radium-226 with activity 1,000 Bq, initially with no radon-222. Radon half-life is 3.82 days, and radium barely decays over weeks, so radon activity grows as A = 1,000 × (1 − exp(−λt)) Bq. After 3.82 days it reaches 500 Bq; after about 12.7 days, 90 percent, 900 Bq; equilibrium near 1,000 Bq within a few weeks. Ventilating the container breaks the accumulation by removing radon faster than decay.

**Example 2 — Numbers at equilibrium.** Uranium ore contains 1.0 kg of uranium-238 at secular equilibrium. Its activity is about 1.2 × 10⁷ Bq (1.2 × 10⁴ Bq per gram). Radium-226 has the same activity, but its mass follows from the half-life ratio: mass ratio ≈ (1,600/4.47 × 10⁹) × (226/238) ≈ 3.4 × 10⁻⁷, so about 0.34 mg of radium accompanies each kilogram of uranium. That trace amount historically required processing tonnes of ore to isolate gram quantities of radium.

**Example 3 — Generator timing.** A molybdenum-99/technetium-99m generator is eluted at noon, removing essentially all technetium. Regrowth follows the daughter half-life of 6.0 hours toward transient equilibrium with the slowly decaying parent: after 6 hours about half the equilibrium technetium activity is present, after 12 hours about three quarters, after 24 hours about 94 percent. Daily elution therefore harvests near-maximum yield, while waiting longer gains little and loses parent to decay.

## Exercises

1. Verify the thorium-232 chain bookkeeping: starting at A = 232, Z = 90, apply 6 alpha and 4 beta-minus decays and confirm the endpoint is lead-208.
2. A sample of pure strontium-90 (half-life 28.8 years) is prepared with no yttrium-90 (half-life 64 hours). After roughly how long is yttrium-90 activity within 1 percent of strontium-90 activity? Use about 6.64 daughter half-lives.
3. At secular equilibrium, a chain head has activity 5.0 × 10⁶ Bq and the chain has 12 radioactive members. Estimate the total activity, and state the main assumption.
4. Radon-222 (3.82 days) decays to polonium-218 (3.10 minutes) and onward to lead-210 (22 years). In undisturbed soil at equilibrium, rank the three by atom number and by activity.
5. A parent half-life is 10 hours, daughter half-life 5.0 hours, branching 100 percent. Compute the transient-equilibrium activity ratio AD/AP.
6. Chemically purified uranium-238 is stored. Explain why its gamma activity is initially low and which timescale governs the return of radium-226, and why full equilibrium takes far longer than the radium half-life alone might suggest. Hint: intermediate members such as uranium-234 and thorium-230 have half-lives of about 245,000 and 75,000 years.

### Solutions

1. A: 232 − 6×4 = 208. Z: 90 − 6×2 + 4×1 = 90 − 12 + 4 = 82, lead. Endpoint lead-208, stable.
2. About 6.64 × 64 hours ≈ 425 hours, roughly 18 days. Strontium decay over that span is negligible, so this is secular-equilibrium ingrowth.
3. Roughly 12 × 5.0 × 10⁶ = 6.0 × 10⁷ Bq, assuming every member is in secular equilibrium with the head and branching does not divert activity out of the counted members.
4. Activities are all approximately equal at secular equilibrium. Atom numbers scale with half-life: lead-210 most numerous, then radon-222, then polonium-218 fewest, despite equal decay rates.
5. λD/(λD − λP): λ proportional to 1/T½, so λD = 2λP, giving ratio 2λP/(2λP − λP) = 2. Daughter activity settles at twice the parent's, both then decaying with the 10-hour parent half-life.
6. Purification removes the gamma-emitting daughters, leaving mainly uranium alpha activity. Radium regrowth is bottlenecked by long-lived intermediates thorium-230 and uranium-234; full secular equilibrium requires several of their half-lives, of order a million years, not merely a few radium half-lives.

## Essay prompts

1. Secular equilibrium makes trace amounts of short-lived nuclides as active as vast amounts of their ancestors. Explain the mathematics and draw out consequences for ore radioactivity, radon in buildings, and the history-dependence of a sample's activity.
2. Compare secular equilibrium, transient equilibrium, and the case of a longer-lived daughter. For each, give the half-life condition, the activity ratio approached, and a concrete system that illustrates it.
