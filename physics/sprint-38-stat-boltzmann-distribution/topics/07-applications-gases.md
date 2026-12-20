# Topic 7 — Applications to Gases: Atmosphere and Speeds

Why is air thin on a mountain, why does helium escape Earth while nitrogen stays, and how fast is a typical air molecule in the room where you sit? All three are the Boltzmann factor wearing different clothes: gravitational potential energy in the exponent for the atmosphere, kinetic energy in the exponent for speeds.

## The barometric formula

A molecule of mass m at height h has gravitational potential energy m g h. In thermal equilibrium at temperature T, its probability density carries the Boltzmann factor exp(−m g h/(k_B T)). Number density and pressure therefore fall exponentially with height:

$$p(h) = p(0)\ exp(-m g h/(k_B T)) = p(0)\ exp(-h/H)$$

The **scale height** H = k_B T/(m g) = RT/(M g), with M the molar mass, is the height over which pressure falls by a factor e ≈ 2.718. For air, M = 0.029 kg/mol, T = 288 K: H = 8.314 × 288/(0.029 × 9.81) ≈ 8400 m. Pressure halves every H ln 2 ≈ 5.8 km. At 1000 m, p/p(0) = exp(−1000/8400) = 0.888. At the summit of Everest, about 8850 m, the ratio is exp(−1.05) ≈ 0.35: roughly a third of sea-level pressure, matching the climber's problem — each breath carries a third of the oxygen molecules.

Real atmospheres are not isothermal, so H varies with height and the formula is an approximation. It is still the right first model, and its failures are informative: measured profiles give temperature structure.

Composition follows the same law per species. Helium, M = 0.004 kg/mol, has H about 7 times larger than air's at the same T; hydrogen larger still. Light gases are therefore enriched at high altitude — and, given a tail of fast molecules, they leak to space. Earth has lost most of its primordial hydrogen and helium this way; the Moon, with weaker gravity, could not hold even heavy gases. **Jeans escape** is Boltzmann tail physics: molecules in the high-speed tail above escape velocity leave, the distribution refills the tail, and the atmosphere evaporates molecule by molecule over geological time.

## The Maxwell–Boltzmann speed distribution

Each velocity component is Gaussian by Topic 6: probability density for v_x proportional to exp(−m v_x²/(2 k_B T)). Combining three components and converting to speed v gives the **Maxwell–Boltzmann distribution**:

$$f(v) = 4\pi\ (m/(2\pi k_B T))^{3/2}\ v^2\ exp(-m v^2/(2 k_B T))$$

The v² factor counts the number of velocity directions with a given speed; the exponential is the Boltzmann factor for kinetic energy. Their competition makes a curve that starts at zero, peaks, and tails off. Three characteristic speeds summarise it:

| Speed | Formula | Meaning |
|---|---|---|
| Most probable | sqrt(2 k_B T/m) | peak of f(v) |
| Mean | sqrt(8 k_B T/(π m)) | average of v |
| Root-mean-square | sqrt(3 k_B T/m) | from (1/2) m <v²> = (3/2) k_B T |

For N₂ at 300 K (M = 0.028 kg/mol): most probable 422 m/s, mean 476 m/s, rms 517 m/s. Air molecules move at roughly the speed of a rifle bullet, in random directions, colliding billions of times per second — which is why the air as a whole is still while its molecules are fast. For H₂ at 300 K the rms speed is 1934 m/s; for O₂, 484 m/s. Same temperature, same average kinetic energy, different speeds: equipartition again.

The tail matters more than the peak for chemistry and escape. The fraction of molecules with kinetic energy above some threshold E_0 falls roughly as exp(−E_0/(k_B T)) (with a prefactor). A reaction needing 10 k_B T of collision energy draws on about exp(−10) ≈ 4.5 × 10⁻⁵ of collisions; needing 40 k_B T, on about 4 × 10⁻¹⁸. Temperature's power over reaction rates is the tail growing, which Topic 8 formalises as the Arrhenius law.

## Worked example

Estimate the pressure ratio between sea level and a city at 600 m altitude, taking H = 8400 m, and the rms speed of O₂ at 300 K.

Solution: p/p(0) = exp(−600/8400) = exp(−0.0714) = 0.931. About 7% lower pressure. Rms speed: sqrt(3 RT/M) = sqrt(3 × 8.314 × 300/0.032) = sqrt(233,800) ≈ 484 m/s.

Check: the pressure ratio is near 1 for h small compared with H, and exp(−x) ≈ 1 − x gives 0.929, consistent. The speed exceeds the speed of sound in air (about 343 m/s) — correct, since sound speed is set by molecular speeds reduced by a factor of order unity, specifically sqrt(γ RT/M).

## Effusion and separation

Gas escaping through a tiny hole (**effusion**) has a rate proportional to mean molecular speed, hence to 1/sqrt(M). Graham's law: light gases effuse faster. This is not a curiosity — gaseous diffusion through porous barriers, exploiting the tiny mass difference between uranium-235 and uranium-238 hexafluoride, was an industrial-scale separation technology. The Boltzmann distribution, plus patience and enormous plants, enriches uranium. Small exponentials and square roots, compounded over many stages, become strategic industries.

> **Misconception:** "Air pressure falls with height because gravity pulls molecules down and they pile up at the bottom like sand." Molecules are not sand; thermal motion constantly redistributes them. The exponential profile is the balance between gravity's energy cost m g h and thermal energy k_B T, exactly a Boltzmann factor. At T = 0 the pile-up picture would hold; at any real T it does not.

> **Misconception:** "All molecules at temperature T move at the rms speed." The distribution is broad: many move far slower, a tail far faster. Any process with an energy threshold — reaction, escape, evaporation — is controlled by the tail, not the average. Using only the mean speed to judge such processes is a category error.

## Evaporation: the tail leaving a liquid

A puddle evaporates below boiling point because the speed distribution in the liquid has a tail: molecules near the surface with kinetic energy above the binding energy escape, even though the average molecule cannot. The escaping molecules carry away more than average energy, so the remaining liquid cools — evaporative cooling, the physics of sweat, wet-bulb thermometers, and clay-pot refrigerators. The vapour pressure above the liquid follows an Arrhenius-like law, rising roughly exponentially with T because the escaping fraction carries a Boltzmann factor exp(−L/(k_B T)) with L the latent heat per molecule. That exponential is why humidity feels so different at 35 °C than at 25 °C, why pressure cookers work, and why a small temperature rise in climate models puts disproportionately more water vapour into air. One tail, many consequences: whenever a threshold guards an exit, the Boltzmann factor sets the traffic.

## Exercises

### Calculation

1. Compute H for air at 300 K and for CO₂ (M = 0.044 kg/mol) at 300 K.
2. Using H = 8400 m, find p/p(0) at 3000 m and at 5500 m.
3. Find the height where pressure falls to 10% of sea level, H = 8400 m.
4. Compute mean and rms speeds of helium (M = 0.004 kg/mol) at 300 K.
5. At what temperature does N₂ have rms speed 1000 m/s?
6. Compare effusion rates of H₂ and O₂ at the same T and pressure.
7. A planet has escape velocity 11.2 km/s (Earth) and exosphere temperature 1000 K. Compute rms speed of H atoms (M = 0.001 kg/mol) and of N₂ there, and comment on escape.
8. Fraction estimate: what fraction of molecules have kinetic energy above 20 k_B T, roughly, using exp(−20)? Above 5 k_B T?

### Essay

1. Derive the barometric formula in words from the Boltzmann factor, and state two reasons the real atmosphere deviates from a single exponential.
2. Explain Jeans escape and why Earth keeps N₂ and O₂ but loses H and He. Why did the Moon lose nearly everything?
3. "The average molecule cannot react, so the reaction cannot happen." Refute using the speed distribution tail, with a numerical flavour.

## Solutions

1. H_air = RT/(M g) = 2494/(0.029 × 9.81) ≈ 8770 m at 300 K. H_CO₂ = 2494/(0.044 × 9.81) ≈ 5780 m. Heavier gas, smaller scale height.
2. At 3000 m: exp(−0.357) = 0.70. At 5500 m: exp(−0.655) = 0.52, about half an atmosphere.
3. h = H ln 10 = 8400 × 2.303 ≈ 19,300 m.
4. Mean = sqrt(8 RT/(π M)) = sqrt(8 × 2494/(π × 0.004)) ≈ 1260 m/s. Rms = sqrt(3 × 2494/0.004) ≈ 1368 m/s.
5. v_rms² = 3 RT/M, so T = M v²/(3 R) = 0.028 × 10⁶/(24.94) ≈ 1123 K.
6. Rate ratio = sqrt(M_O₂/M_H₂) = sqrt(32/2) = 4. Hydrogen effuses 4 times faster.
7. H atom: sqrt(3 × 8.314 × 1000/0.001) ≈ 4990 m/s. N₂: sqrt(3 × 8314/0.028) ≈ 944 m/s. Escape is 11,200 m/s. For H, escape is only about 2.2 times rms speed, so the tail above escape is populated and H leaks. For N₂, escape is about 12 times rms; the tail factor is astronomically small and N₂ stays.
8. exp(−20) ≈ 2.1 × 10⁻⁹. exp(−5) ≈ 0.0067. (Prefactors modify these by factors of order unity to ten; the exponential dominates.)

## Summary

Gravitational energy in the Boltzmann factor gives the barometric formula p = p(0) exp(−h/H) with H = RT/(M g) ≈ 8.4 km for air. Kinetic energy in the factor gives the Maxwell–Boltzmann speed distribution, with characteristic speeds of order sqrt(k_B T/m), about 500 m/s for air at 300 K. Tails control escape, effusion, and reaction rates.

What you can now do: compute scale heights and pressure ratios, molecular speeds for any gas and temperature, effusion ratios, and judge atmospheric escape from rms speed versus escape velocity.

Forward: Topic 8 moves to solids, defects, and activation barriers; thermo-kinetic-theory and stat-quantum-statistics revisit distributions for dense and quantum gases.
