# Topic 1 — Absorption and the Band Gap

A solar cell is a semiconductor junction arranged so that light creates charge carriers and an internal field separates them before they recombine. The first step is absorption. A photon of energy E = hc/λ can promote an electron from the valence band to the conduction band only if E ≥ E_g, the band gap. For silicon E_g = 1.12 eV at room temperature, so the longest absorbable wavelength is λ_g = hc/E_g ≈ 1240/1.12 ≈ 1107 nm, in the near infrared. Photons of longer wavelength — about 19% of AM1.5G power — cannot create a pair in silicon at all; they pass through the wafer, reflect from the rear, or are absorbed parasitically as heat in contacts and free carriers. Photons of shorter wavelength are absorbed, but each produces exactly one electron–hole pair in ordinary cells, and the excess energy above E_g is surrendered to the lattice as heat within about a picosecond, a process called thermalisation. A 400 nm photon carries 3.10 eV and yields at most 1.12 eV of potential electrical energy per pair; 64% is heat before any other loss is counted. These two facts — sub-gap transmission and thermalisation — are the fundamental tax on a single-junction cell, quantified in Topic 8.

Absorption is not a step function at the gap. The absorption coefficient α(λ), in inverse centimetres, describes how intensity decays with depth x: I(x) = I_0 exp(−αx). The absorption depth 1/α is the distance over which intensity falls to 37%. Silicon is an indirect-band-gap semiconductor: the valence-band maximum and conduction-band minimum occur at different crystal momenta, so a photon alone cannot conserve both energy and momentum; a phonon must assist. Near the gap this makes absorption weak. At 1000 nm, α for silicon is only about 60 cm⁻¹, an absorption depth near 170 μm — comparable to a whole wafer thickness. At 800 nm, α ≈ 1000 cm⁻¹, depth 10 μm. At 600 nm, α ≈ 4000 cm⁻¹, depth 2.5 μm. At 400 nm, α exceeds 10⁵ cm⁻¹ and light is absorbed within 0.1 μm of the surface. A silicon cell must therefore be thick enough, or optically clever enough, to trap near-infrared light, while its front surface must be passivated well enough that blue light absorbed near the surface does not recombine there.

Direct-gap materials behave differently. Gallium arsenide (E_g = 1.42 eV) and cadmium telluride (1.45 eV) absorb strongly just above the gap, with α above 10⁴ cm⁻¹ within a few tenths of an electron-volt of the edge, so a film 2–5 μm thick absorbs nearly all usable light. Perovskite absorbers (gap about 1.55 eV for common compositions) similarly absorb in under 1 μm. Thin-film cells are thin because their physics permits it; crystalline silicon wafers, typically 150–180 μm in current production, are thick because indirect absorption demands it, and the industry's drive to thinner wafers is a fight against the 1000 nm absorption depth, assisted by light trapping.

Light trapping extends the optical path without extending the wafer. Texturing the front surface into micrometre-scale pyramids refracts incoming light obliquely and gives reflected light a second chance to enter; a reflective rear surface bounces weakly absorbed infrared back through the wafer at angles that can be trapped by total internal reflection at the front. The theoretical path-length enhancement for Lambertian (fully randomised) light is 4n², where n ≈ 3.5 for silicon, a factor near 49. Practical cells approach a good fraction of this in the near infrared. The same texturing, with an antireflection coating of silicon nitride about 75 nm thick, cuts front reflectance from silicon's bare value above 30% to a few percent across the visible, and under 2% averaged over the usable spectrum in good production cells. Every reflected photon is a certain loss; reflectance is therefore measured and specified like any other parameter.

Where carriers are generated matters as much as how many. The generation rate at depth x is proportional to α exp(−αx) times the entering photon flux. Blue photons generate carriers within a micrometre of the front surface, where surface recombination can destroy them unless the surface is passivated and the emitter is shallow and well designed. Red and infrared photons generate throughout the wafer, and the minority carriers must diffuse to the junction — often 100 μm or more — before recombining, which demands long minority-carrier lifetime (Topic 3). Cell architecture is the negotiation between these optical and electrical demands: front passivation and selective emitters for the blue, bulk lifetime and rear passivation for the infrared, texture and coatings for reflection, and thickness set by the weakest-absorbed useful wavelengths.

Temperature shifts the gap itself. Silicon's gap shrinks by about 0.28 meV per kelvin near room temperature, so a hot cell absorbs slightly further into the infrared and generates slightly more current, while its voltage falls for reasons developed in Topic 5. The current gain is small, about +0.04% per kelvin in short-circuit current; the voltage loss dominates, which is why module power falls with temperature despite better absorption.

Absorption also sets the cell's thermal load. Of 1000 W/m² incident, roughly 190 W is sub-gap light that largely becomes heat in glass, encapsulant, contacts and rear layers, and roughly 330 W is thermalisation heat released inside the semiconductor itself. Only the remainder can leave as electricity or be reflected. This is why module temperature rises 25 to 30 K in full Sun and why higher-efficiency modules run measurably cooler: every additional watt converted is a watt not heating the laminate. Optical design and thermal design are therefore the same budget viewed from two sides, and band-gap choice influences both, since a wider gap rejects more sub-gap power to heat elsewhere while converting absorbed photons at higher voltage.

> **Misconception:** A more energetic photon produces proportionally more electricity, so blue light is worth several times red light per photon. In a single-junction cell each absorbed photon yields at most one pair and roughly the band-gap energy; excess photon energy becomes heat, and photons below the gap yield nothing.

## Worked examples

1. **Cutoff and photon energy.** E_g = 1.45 eV (CdTe): λ_g = 1240/1.45 = 855 nm. A 700 nm photon has E = 1240/700 = 1.77 eV; minimum thermalisation loss = 1.77 − 1.45 = 0.32 eV, 18% of photon energy.
2. **Absorption depth.** α = 60 cm⁻¹ at 1000 nm in silicon. Depth = 1/60 cm = 167 μm. After traversing a 160 μm wafer once, surviving fraction = exp(−60 × 0.016) = exp(−0.96) = 0.38; 62% absorbed in one pass, the rest needing rear reflection and trapping.
3. **Reflection loss.** Incident usable irradiance 850 W/m² (above-gap portion of 1000 W/m²). Bare silicon reflecting 32% loses 272 W/m²; an antireflection-coated textured surface reflecting 3% loses 26 W/m².

## Exercises

1. Find λ_g for E_g = 1.12, 1.42 and 1.55 eV.
2. A 500 nm photon is absorbed in silicon. Find its energy and minimum thermalisation fraction.
3. α = 4000 cm⁻¹. Find absorption depth in μm and fraction absorbed in the first 2 μm. (exp(−0.8) ≈ 0.45.)
4. A wafer is 150 μm thick; α = 100 cm⁻¹ at some wavelength. Find single-pass absorbed fraction. (exp(−1.5) ≈ 0.22.)
5. Light-trapping enhancement 4n² for n = 3.5; if effective path becomes 20× wafer thickness for 150 μm, state effective path in mm.
6. Front reflectance falls from 30% to 2.5% on 1000 W/m² incident. Find recovered irradiance and, at 22% cell efficiency on absorbed light, approximate extra electrical power per m².

## Solutions

1. 1240/1.12 = 1107 nm; 1240/1.42 = 873 nm; 1240/1.55 = 800 nm.
2. E = 1240/500 = 2.48 eV. Loss fraction ≥ (2.48 − 1.12)/2.48 = 0.55.
3. Depth = 1/4000 cm = 2.5 μm. Absorbed in 2 μm: 1 − exp(−4000 × 2×10⁻⁴) = 1 − exp(−0.8) = 0.55.
4. αx = 100 × 0.015 = 1.5. Absorbed = 1 − 0.22 = 0.78.
5. 4 × 12.25 = 49. Effective path = 20 × 150 μm = 3000 μm = 3.0 mm.
6. Recovered = (0.30 − 0.025) × 1000 = 275 W/m². Extra electricity ≈ 0.22 × 275 = 61 W/m².

## Essay prompts

1. Explain sub-gap transmission and thermalisation as complementary losses, and why an optimal band gap exists for a single junction under the solar spectrum.
2. Silicon is indirect and CdTe direct. Trace the consequences for thickness, light trapping, surface passivation and manufacturing form.
