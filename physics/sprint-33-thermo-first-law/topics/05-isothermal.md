# Topic 5 — Isothermal Processes

A gas expands slowly in a metal cylinder sitting in a large water bath. As it expands it tries to cool, doing work at the expense of internal energy, but heat flows in from the bath exactly fast enough to hold the temperature steady. The gas ends at the same temperature it started, having converted heat into work one-for-one. This is an **isothermal** process: T constant. It is the cleanest demonstration that heat and work are interchangeable, and it is one leg of the most important cycle in physics, the Carnot cycle of the next sprint.

Convention: Q into the system positive, W done by the system positive, ΔU = Q − W.

## The isothermal ideal-gas process

For an ideal gas U depends only on T (Topic 1). Constant T therefore means

$$ΔU = 0, \qquad Q = W$$

Every joule of heat absorbed leaves as work; every joule of work done on the gas in isothermal compression leaves as heat to the bath. Pressure and volume obey pV = nRT = constant, so the p–V curve is a hyperbola, p = nRT/V, falling as V grows. Work is the area under it:

$$W = \int_{V_1}^{V_2} \frac{nRT}{V} dV = nRT \ln\frac{V_2}{V_1} = nRT \ln\frac{p_1}{p_2}$$

The logarithm is the signature of this process. Doubling the volume always adds the same work, nRT ln 2, whether from 1 L to 2 L or 50 L to 100 L, because pressure falls as volume grows. To extract large work isothermally you need large temperature, large amount of gas, or an enormous volume ratio — ln grows slowly, and that slowness is a real engineering constraint, not a mathematical curiosity.

Isothermal requires thermal contact with a reservoir and slow motion, so heat can keep up. Expand the same gas quickly in an insulated cylinder and you get Topic 6 instead: temperature falls. Real compressors sit between the two limits; industrial air compressors are water-cooled and multi-stage precisely to approach isothermal compression, because it costs the least work for a given pressure ratio. The formula above is the benchmark their electricity bill is compared against.

> **Misconception:** "Isothermal means no heat flows, since temperature does not change." Exactly backwards. Temperature is held constant *because* heat flows, replacing the energy spent as work. No heat flow is **adiabatic** (Topic 6), and there temperature generally changes. Confusing these two words swaps Q = W with Q = 0 and wrecks every calculation downstream. Anchor: isothermal = same T, heat flows; adiabatic = no heat, T changes.

## Worked checks

**Check 1.** One mole of gas at 300 K expands isothermally to twice its volume. W = 1 × 8.314 × 300 × ln 2 = 2494 × 0.693 ≈ 1729 J. Q = +1729 J absorbed from the bath, ΔU = 0. Magnitude: about 1.7 kJ, enough to lift 170 kg by 1 m, from one mole (24 L) of room-temperature gas doubling. Check pressure: it halves. If p₁ = 1.0×10⁵ Pa, V₁ = 0.0249 m³, the rectangle p₁ΔV would be 2490 J; the hyperbola's area, 1729 J, is less, as it must be since pressure drops during expansion. Area sanity checks like this catch logarithm errors.

**Check 2.** The same mole is compressed isothermally at 300 K from 0.050 m³ to 0.010 m³, ratio 1/5. W = 2494 × ln(0.2) = 2494 × (−1.609) ≈ −4014 J. Work done on the gas is 4014 J; Q = −4014 J, that much heat dumped to the bath. If this compression happened in 10 s, average power in is about 400 W and the bath must remove 400 W to hold temperature — a concrete cooling requirement, the kind of number that sizes a compressor's water jacket.

**Check 3.** How large a volume ratio for W = 10,000 J from 1 mol at 300 K? ln(V₂/V₁) = 10000/2494 ≈ 4.01, so V₂/V₁ = e^4.01 ≈ 55. Fifty-five-fold expansion for 10 kJ. The logarithm's slowness, quantified: each further doubling adds only another 1729 J.

Two cautions. First, ΔU = 0 holds for ideal gas; a real gas expanding isothermally changes U slightly because molecular separations change, so Q and W differ slightly. Second, isothermal phase change — ice melting, water boiling at fixed pressure — is also isothermal but is not described by pV = nRT; its heat is latent heat, Topic 7 and the appendix return to it. Do not apply the logarithm formula to boiling water.

A useful comparison fixes the scale. Isothermal expansion of 1 mol at 300 K doubling volume gave 1729 J. The same mole warmed at constant volume by 100 K absorbs 2079 J with no work at all. Similar energies, utterly different fates: one leaves as work with temperature unchanged, the other stays as internal energy with volume unchanged. The first law treats both as entries in one ledger, but the device you build around the gas decides which entry you get. Thermodynamics is largely the art of choosing constraints so the ledger pays out in the currency you want.

## Exercises — calculation

1. One mole at 300 K expands isothermally from 0.020 m³ to 0.060 m³. Find W, Q, ΔU.
2. Two moles at 400 K are compressed isothermally to one third of their volume. Find W and Q with signs.
3. One mole at 350 K expands isothermally; initial pressure 2.0×10⁵ Pa, final pressure 5.0×10⁴ Pa. Find W using the pressure form.
4. How much work is done by 0.50 mol at 300 K expanding isothermally from 10 L to 11 L? Compare with the approximation W ≈ pΔV using initial pressure. Why is the approximation close here but poor in Exercise 1?
5. An isothermal expansion at 300 K of 1 mol produces W = 3000 J. Find the volume ratio V₂/V₁.
6. A compressor takes in air at 1.0×10⁵ Pa, 300 K, and compresses isothermally to 8.0×10⁵ Pa. Per mole, find work input and heat rejected. If it processes 0.10 mol/s, find power.
7. One mole expands isothermally at 300 K doubling volume, then is compressed back isothermally along the same path. Net W and net Q? What if the return path were different — could net work be positive with heat from the single bath? (Answer from the first law alone, then note what the next sprint adds.)
8. Gas at 600 K, 2 mol, expands isothermally with volume ratio 4. Find W. Compare with the same expansion at 300 K and state the proportionality.

## Exercises — essay

1. Explain to a shopkeeper why a slowly squeezed bicycle pump and a quickly squeezed one reach different temperatures, naming which is nearer isothermal and which nearer adiabatic, and where the work input goes in each case.
2. Industrial compressors chase isothermal compression. Using the logarithm formula, argue why isothermal compression to a given pressure costs less work than adiabatic compression, and what practical measures move a real machine toward the isothermal limit.
3. "Heat converted entirely into work" happens in isothermal expansion. Why does this not already give a perfect engine? What is missing — what must happen to the gas to repeat the trick, and what does that cost?

## Solutions to calculation exercises

1. W = 8.314 × 300 × ln 3 = 2494 × 1.099 ≈ 2740 J. Q = +2740 J, ΔU = 0.
2. W = 2 × 8.314 × 400 × ln(1/3) = 6651 × (−1.099) ≈ −7308 J. Q = −7308 J rejected to the bath.
3. W = nRT ln(p₁/p₂) = 8.314 × 350 × ln 4 = 2910 × 1.386 ≈ 4034 J.
4. W = 0.5 × 8.314 × 300 × ln(1.1) = 1247 × 0.0953 ≈ 119 J. Initial p = nRT/V = 1247/0.010 = 1.247×10⁵ Pa; pΔV = 1.247×10⁵ × 0.001 = 125 J. Close because pressure changes only about 9 percent over a 10 percent volume change; in Exercise 1 pressure falls threefold, so constant-p approximation fails badly.
5. ln ratio = 3000/2494 = 1.203; ratio = e^1.203 ≈ 3.33.
6. W = RT ln(p₁/p₂) per mole = 2494 × ln(1/8) = 2494 × (−2.079) ≈ −5186 J. Work input 5186 J/mol, heat rejected 5186 J/mol. At 0.10 mol/s, power ≈ 519 W.
7. Return compression: W = −1729 J, Q = −1729 J; net zero both. A different return path with net positive W and heat from one bath only: first law allows it if Q_net = W_net, with ΔU = 0 over the cycle. The second law (thermo-second-law) forbids exactly this. Knowing the first law cannot rule it out is the point.
8. W = 2 × 8.314 × 600 × ln 4 = 9977 × 1.386 ≈ 13,830 J. At 300 K, half: ≈ 6915 J. W is proportional to absolute temperature at fixed ratio and amount.

## Summary

Isothermal ideal gas: T constant, ΔU = 0, Q = W = nRT ln(V₂/V₁) = nRT ln(p₁/p₂). Expansion absorbs heat and does work; compression needs work input and rejects equal heat. The p–V curve is a hyperbola; work grows only logarithmically with volume ratio. Isothermal is not adiabatic: heat flows precisely to hold T fixed.

**What you can now do:** compute isothermal work from volume or pressure ratios; size compressor power and cooling from the formula; explain why heat-to-work conversion here does not make a perfect cyclic engine.

**Forward:** Topic 6 removes the heat flow entirely. Thermo-second-law builds the Carnot cycle from two isotherms and two adiabats.
